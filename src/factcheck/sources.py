from __future__ import annotations

import hashlib
import json
import logging
import re
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import requests
from bs4 import BeautifulSoup

from src.config import Settings
from src.utils import get_logger, validate_url

logger = get_logger(__name__)


@dataclass
class SourceRef:
    url: str
    title: str
    author: Optional[str]
    publication: str
    published_date: Optional[datetime]
    accessed_date: datetime
    relevant_excerpt: str
    content_hash: str

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["published_date"] = self.published_date.isoformat() if self.published_date else None
        d["accessed_date"] = self.accessed_date.isoformat()
        return d

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SourceRef:
        data = data.copy()
        # Filter to only fields that SourceRef accepts
        allowed_fields = {"url", "title", "author", "publication", "published_date", "accessed_date", "relevant_excerpt", "content_hash"}
        filtered = {k: v for k, v in data.items() if k in allowed_fields}
        if filtered.get("published_date"):
            filtered["published_date"] = datetime.fromisoformat(filtered["published_date"])
        filtered["accessed_date"] = datetime.fromisoformat(filtered["accessed_date"])
        return cls(**filtered)


class SourceCache:
    def __init__(self, cache_dir: Path):
        self.cache_dir = cache_dir
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _cache_key(self, url: str) -> str:
        return hashlib.sha256(url.encode()).hexdigest()[:16]

    def get(self, url: str) -> Optional[SourceRef]:
        key = self._cache_key(url)
        cache_file = self.cache_dir / f"{key}.json"
        if cache_file.exists():
            try:
                data = json.loads(cache_file.read_text())
                return SourceRef.from_dict(data)
            except Exception:
                pass
        return None

    def set(self, source: SourceRef) -> None:
        key = self._cache_key(source.url)
        cache_file = self.cache_dir / f"{key}.json"
        cache_file.write_text(json.dumps(source.to_dict(), indent=2))


def fetch_source(url: str, cache: SourceCache, timeout: int = 30) -> Optional[SourceRef]:
    if not validate_url(url):
        logger.warning(f"Invalid URL: {url}")
        return None

    cached = cache.get(url)
    if cached:
        logger.debug(f"Cache hit: {url}")
        return cached

    try:
        resp = requests.get(url, timeout=timeout, headers={"User-Agent": "HowThingsWork/1.0"})
        resp.raise_for_status()
    except Exception as e:
        logger.warning(f"Failed to fetch {url}: {e}")
        return None

    content_type = resp.headers.get("Content-Type", "")
    text = ""

    if "text/html" in content_type:
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
            tag.decompose()
        text = soup.get_text(separator="\n", strip=True)
    elif "application/pdf" in content_type:
        try:
            import fitz
            doc = fitz.open(stream=resp.content, filetype="pdf")
            text = "\n".join(page.get_text() for page in doc)
            doc.close()
        except Exception:
            text = resp.text[:10000]
    else:
        text = resp.text[:10000]

    title = extract_title(resp.text, url)
    author, publication = extract_meta(resp.text, url)
    published = extract_published_date(resp.text, url)

    content_hash = hashlib.sha256(text.encode()).hexdigest()[:16]

    source = SourceRef(
        url=url,
        title=title,
        author=author,
        publication=publication,
        published_date=published,
        accessed_date=datetime.utcnow(),
        relevant_excerpt=text[:2000],
        content_hash=content_hash,
    )

    cache.set(source)
    return source


def extract_title(html: str, url: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("title")
    if title_tag and title_tag.string:
        return title_tag.string.strip()
    og_title = soup.find("meta", property="og:title")
    if og_title and og_title.get("content"):
        return og_title["content"].strip()
    h1 = soup.find("h1")
    if h1:
        return h1.get_text(strip=True)
    return urlparse(url).path.split("/")[-1] or "Untitled"


def extract_meta(html: str, url: str) -> tuple[Optional[str], str]:
    soup = BeautifulSoup(html, "html.parser")
    author = None
    for sel in ['[rel="author"]', '[itemprop="author"]', '.author', '.byline', '[name="author"]']:
        el = soup.select_one(sel)
        if el:
            author = el.get_text(strip=True) or el.get("content", "").strip()
            if author:
                break

    publication = ""
    og_site = soup.find("meta", property="og:site_name")
    if og_site and og_site.get("content"):
        publication = og_site["content"].strip()
    else:
        from urllib.parse import urlparse
        publication = urlparse(url).netloc.replace("www.", "")

    return author, publication


def extract_published_date(html: str, url: str) -> Optional[datetime]:
    soup = BeautifulSoup(html, "html.parser")
    for sel in ['[property="article:published_time"]', '[itemprop="datePublished"]', 'time[datetime]', '.published', '.date']:
        el = soup.select_one(sel)
        if el:
            dt_str = el.get("datetime") or el.get("content") or el.get_text(strip=True)
            if dt_str:
                try:
                    from dateutil import parser
                    return parser.parse(dt_str)
                except Exception:
                    continue
    return None


from urllib.parse import urlparse