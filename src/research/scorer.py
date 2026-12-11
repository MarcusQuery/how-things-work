from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

from src.config import FeedConfig, ScoringConfig
from src.research.keywords import get_mechanism_keywords, get_topic_type_keywords
from src.research.feeds import FeedEntry


@dataclass
class ScoredCandidate:
    entry: FeedEntry
    keyword_score: float
    recency_score: float
    authority_score: float
    total_score: float
    topic_type: str
    matched_keywords: list[str]


def calculate_keyword_score(
    entry: FeedEntry,
    feed_keywords: list[str],
    global_keywords: list[str],
    max_matches: int = 10,
) -> tuple[float, list[str]]:
    text = f"{entry.title} {entry.summary}".lower()
    all_keywords = set(feed_keywords + global_keywords)
    matched = [kw for kw in all_keywords if kw.lower() in text]
    match_count = min(len(matched), max_matches)
    score = match_count / max_matches if max_matches > 0 else 0.0
    return score, matched


def calculate_recency_score(
    published: datetime,
    half_life_days: int = 3,
    lookback_days: int = 7,
) -> float:
    now = datetime.utcnow()
    age_days = (now - published).total_seconds() / 86400
    if age_days <= 0:
        return 1.0
    if age_days > lookback_days:
        return 0.0
    return 0.5 ** (age_days / half_life_days)


def calculate_authority_score(
    feed_config: FeedConfig,
    category_relevance: float = 1.0,
) -> float:
    return min(feed_config.weight * category_relevance, 2.0) / 2.0


def determine_topic_type(entry: FeedEntry) -> str:
    text = f"{entry.title} {entry.summary}".lower()
    recent_kws = get_topic_type_keywords()["recent_development"]
    evergreen_kws = get_topic_type_keywords()["evergreen"]

    recent_count = sum(1 for kw in recent_kws if kw in text)
    evergreen_count = sum(1 for kw in evergreen_kws if kw in text)

    if recent_count > evergreen_count:
        return "recent_development"
    return "evergreen"


def score_candidate(
    entry: FeedEntry,
    feed_config: FeedConfig,
    global_keywords: list[str],
    scoring_config: ScoringConfig,
) -> ScoredCandidate:
    kw_score, matched = calculate_keyword_score(
        entry, feed_config.keywords, global_keywords, scoring_config.max_keyword_matches
    )
    recency_score = calculate_recency_score(
        entry.published, scoring_config.recency_half_life_days
    )
    authority_score = calculate_authority_score(feed_config)

    total = (
        kw_score * scoring_config.keyword_match_weight
        + recency_score * scoring_config.recency_weight
        + authority_score * scoring_config.feed_authority_weight
    )

    topic_type = determine_topic_type(entry)

    return ScoredCandidate(
        entry=entry,
        keyword_score=kw_score,
        recency_score=recency_score,
        authority_score=authority_score,
        total_score=total,
        topic_type=topic_type,
        matched_keywords=matched,
    )


def rank_candidates(
    feed_results: list[Any],
    feed_configs: list[FeedConfig],
    global_keywords: list[str],
    scoring_config: ScoringConfig,
    min_score: float = 0.3,
) -> list[ScoredCandidate]:
    feed_map = {f.name: f for f in feed_configs}
    global_kws = get_mechanism_keywords()

    candidates = []
    for result in feed_results:
        if not result.success:
            continue
        feed_config = feed_map.get(result.feed_name)
        if not feed_config:
            continue

        for entry in result.entries:
            scored = score_candidate(
                entry, feed_config, global_kws, scoring_config
            )
            if scored.total_score >= min_score:
                candidates.append(scored)

    candidates.sort(key=lambda c: c.total_score, reverse=True)
    return candidates