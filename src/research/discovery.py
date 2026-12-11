from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any

from src.config import Settings
from src.research.feeds import fetch_all_feeds
from src.research.scorer import rank_candidates, ScoredCandidate
from src.research.keywords import get_mechanism_keywords
from src.utils import create_slug


@dataclass
class TopicCandidate:
    title: str
    summary: str
    source_url: str
    published_date: datetime
    research_date: datetime
    feed_name: str
    relevance_score: float
    topic_type: str
    mechanism_keywords: list[str]
    slug: str

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["published_date"] = self.published_date.isoformat()
        d["research_date"] = self.research_date.isoformat()
        return d


@dataclass
class WeeklyReport:
    generated_at: datetime
    candidates: list[TopicCandidate]
    total_feeds_checked: int
    successful_feeds: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "generated_at": self.generated_at.isoformat(),
            "candidates": [c.to_dict() for c in self.candidates],
            "total_feeds_checked": self.total_feeds_checked,
            "successful_feeds": self.successful_feeds,
        }


def discover_topics(
    settings: Settings,
    days: int = 7,
    min_score: float = 0.3,
) -> list[TopicCandidate]:
    feed_results = fetch_all_feeds(settings.feeds, settings.research)

    successful = [r for r in feed_results if r.success]

    scored = rank_candidates(
        feed_results,
        settings.feeds,
        get_mechanism_keywords(),
        settings.scoring,
        min_score,
    )

    candidates = []
    for scored in scored:
        candidates.append(
            TopicCandidate(
                title=scored.entry.title,
                summary=scored.entry.summary,
                source_url=scored.entry.url,
                published_date=scored.entry.published,
                research_date=datetime.utcnow(),
                feed_name=scored.entry.feed_name,
                relevance_score=scored.total_score,
                topic_type=scored.topic_type,
                mechanism_keywords=scored.matched_keywords,
                slug=create_slug(scored.entry.title),
            )
        )

    return candidates


def generate_weekly_report(
    settings: Settings,
    candidates: list[TopicCandidate],
    path_manager: Any,
) -> WeeklyReport:
    feed_results = fetch_all_feeds(settings.feeds, settings.research)
    successful = sum(1 for r in feed_results if r.success)

    report = WeeklyReport(
        generated_at=datetime.utcnow(),
        candidates=candidates,
        total_feeds_checked=len(settings.feeds),
        successful_feeds=successful,
    )

    report_path = path_manager.research_report_path()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    import json
    report_path.write_text(json.dumps(report.to_dict(), indent=2))

    sources_path = path_manager.sources_path()
    with open(sources_path, "w") as f:
        for c in candidates:
            f.write(json.dumps(c.to_dict()) + "\n")

    return report