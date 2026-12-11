from __future__ import annotations

import hashlib
import logging
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import feedparser
import requests

from src.config import FeedConfig, ResearchConfig
from src.utils import get_logger, validate_url

logger = get_logger(__name__)


@dataclass
class FeedEntry:
    feed_name: str
    feed_category: str
    title: str
    summary: str
    url: str
    published: datetime
    guid: str
    tags: list[str] = field(default_factory=list)


@dataclass
class FeedResult:
    feed_name: str
    success: bool
    entries: list[FeedEntry] = field(default_factory=list)
    error: str | None = None
    fetched_at: datetime = field(default_factory=datetime.utcnow)


class FeedFetcher:
    def __init__(self, config: ResearchConfig):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": config.user_agent})
        self.cache_dir = Path(config.cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def fetch_feed(self, feed_config: FeedConfig) -> FeedResult:
        if not feed_config.enabled:
            return FeedResult(feed_name=feed_config.name, success=False, error="Disabled")

        cache_file = self.cache_dir / f"{feed_config.name}.json"
        etag = None
        modified = None

        if cache_file.exists():
            try:
                import json
                cached = json.loads(cache_file.read_text())
                etag = cached.get("etag")
                modified = cached.get("modified")
            except Exception:
                pass

        headers = {}
        if etag:
            headers["If-None-Match"] = etag
        if modified:
            headers["If-Modified-Since"] = modified

        try:
            resp = self.session.get(
                feed_config.url,
                headers=headers,
                timeout=self.config.request_timeout_seconds,
            )

            if resp.status_code == 304:
                return self._load_cached(feed_config, cache_file)

            resp.raise_for_status()
            content = resp.text

            new_etag = resp.headers.get("ETag")
            new_modified = resp.headers.get("Last-Modified")

            parsed = feedparser.parse(content)
            entries = self._parse_entries(parsed, feed_config)

            cache_data = {
                "fetched_at": datetime.utcnow().isoformat(),
                "etag": new_etag,
                "modified": new_modified,
                "entries": [
                    {
                        "title": e.title,
                        "summary": e.summary,
                        "url": e.url,
                        "published": e.published.isoformat(),
                        "guid": e.guid,
                        "tags": e.tags,
                    }
                    for e in entries
                ],
            }
            import json
            cache_file.write_text(json.dumps(cache_data, indent=2))

            return FeedResult(
                feed_name=feed_config.name,
                success=True,
                entries=entries,
            )

        except Exception as e:
            logger.warning(f"Feed fetch failed: {feed_config.name}", extra={"error": str(e)})
            return self._load_cached(feed_config, cache_file) or FeedResult(
                feed_name=feed_config.name, success=False, error=str(e)
            )

    def _parse_entries(self, parsed: Any, feed_config: FeedConfig) -> list[FeedEntry]:
        entries = []
        cutoff = datetime.utcnow() - timedelta(days=self.config.lookback_days)

        for entry in parsed.entries[: feed_config.max_items]:
            try:
                published = self._parse_date(entry)
                if published < cutoff:
                    continue

                guid = entry.get("id", entry.get("link", ""))
                if not guid:
                    guid = hashlib.md5(entry.link.encode()).hexdigest()

                tags = [t.term for t in entry.get("tags", [])] if "tags" in entry else []

                entries.append(
                    FeedEntry(
                        feed_name=feed_config.name,
                        feed_category=feed_config.category,
                        title=entry.get("title", "").strip(),
                        summary=entry.get("summary", entry.get("description", "")).strip(),
                        url=entry.get("link", ""),
                        published=published,
                        guid=guid,
                        tags=tags,
                    )
                )
            except Exception as e:
                logger.debug(f"Failed to parse entry", extra={"error": str(e)})
                continue

        return entries

    def _parse_date(self, entry: Any) -> datetime:
        for key in ("published_parsed", "updated_parsed", "created_parsed"):
            if key in entry and entry[key]:
                try:
                    return datetime(*entry[key][:6])
                except Exception:
                    continue
        for key in ("published", "updated", "created"):
            if key in entry and entry[key]:
                try:
                    from dateutil import parser
                    return parser.parse(entry[key])
                except Exception:
                    continue
        return datetime.utcnow()

    def _load_cached(
        self, feed_config: FeedConfig, cache_file: Path
    ) -> FeedResult | None:
        try:
            import json
            cached = json.loads(cache_file.read_text())
            entries = [
                FeedEntry(
                    feed_name=feed_config.name,
                    feed_category=feed_config.category,
                    title=e["title"],
                    summary=e["summary"],
                    url=e["url"],
                    published=datetime.fromisoformat(e["published"]),
                    guid=e["guid"],
                    tags=e.get("tags", []),
                )
                for e in cached.get("entries", [])
            ]
            return FeedResult(
                feed_name=feed_config.name,
                success=True,
                entries=entries,
            )
        except Exception:
            return None


def fetch_all_feeds(
    feed_configs: list[FeedConfig], research_config: ResearchConfig
) -> list[FeedResult]:
    fetcher = FeedFetcher(research_config)
    results = []

    for feed_config in feed_configs:
        if not feed_config.enabled:
            continue
        for attempt in range(research_config.max_retries):
            result = fetcher.fetch_feed(feed_config)
            if result.success:
                results.append(result)
                break
            if attempt < research_config.max_retries - 1:
                time.sleep(research_config.retry_backoff_seconds * (attempt + 1))
        else:
            results.append(
                FeedResult(
                    feed_name=feed_config.name,
                    success=False,
                    error="Max retries exceeded",
                )
            )

    return results