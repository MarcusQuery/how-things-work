import pytest
from datetime import datetime, timedelta
from src.research.scorer import (
    calculate_keyword_score,
    calculate_recency_score,
    calculate_authority_score,
    determine_topic_type,
    score_candidate,
)
from src.research.feeds import FeedEntry
from src.config import FeedConfig, ScoringConfig


def test_calculate_keyword_score():
    entry = FeedEntry(
        feed_name="test",
        feed_category="tech",
        title="How a Turbine Engine Works",
        summary="The turbine engine mechanism uses a compressor and turbine.",
        url="https://example.com",
        published=datetime.utcnow(),
        guid="123",
    )
    feed_keywords = ["turbine", "engine"]
    global_keywords = ["mechanism", "compressor"]
    score, matched = calculate_keyword_score(entry, feed_keywords, global_keywords, max_matches=10)
    assert score > 0
    assert "turbine" in matched
    assert "engine" in matched
    assert "mechanism" in matched
    assert "compressor" in matched


def test_calculate_recency_score():
    now = datetime.utcnow()
    recent = now - timedelta(days=1)
    old = now - timedelta(days=10)

    score_recent = calculate_recency_score(recent, half_life_days=3)
    score_old = calculate_recency_score(old, half_life_days=3, lookback_days=7)

    assert score_recent > 0.5
    assert score_old == 0.0


def test_calculate_authority_score():
    feed = FeedConfig(name="test", url="https://example.com", weight=1.5)
    score = calculate_authority_score(feed, category_relevance=1.0)
    assert score == 0.75  # min(1.5, 2.0) / 2.0


def test_determine_topic_type_recent():
    entry = FeedEntry(
        feed_name="test",
        feed_category="tech",
        title="New Breakthrough in Turbine Design",
        summary="Researchers unveiled a prototype today.",
        url="https://example.com",
        published=datetime.utcnow(),
        guid="123",
    )
    topic_type = determine_topic_type(entry)
    assert topic_type == "recent_development"


def test_determine_topic_type_evergreen():
    entry = FeedEntry(
        feed_name="test",
        feed_category="tech",
        title="How Turbines Work: Fundamentals",
        summary="This guide explains the principles of turbine operation.",
        url="https://example.com",
        published=datetime.utcnow(),
        guid="123",
    )
    topic_type = determine_topic_type(entry)
    assert topic_type == "evergreen"


def test_score_candidate():
    entry = FeedEntry(
        feed_name="hacker_news",
        feed_category="tech",
        title="How a Jet Engine Works",
        summary="The turbine mechanism converts heat to thrust.",
        url="https://example.com",
        published=datetime.utcnow() - timedelta(days=1),
        guid="123",
    )
    feed_config = FeedConfig(
        name="hacker_news",
        url="https://hnrss.org",
        keywords=["engine", "turbine"],
        weight=1.0,
    )
    scoring = ScoringConfig()
    global_keywords = ["mechanism", "turbine", "engine"]

    scored = score_candidate(entry, feed_config, global_keywords, scoring)

    assert scored.total_score > 0
    assert scored.topic_type in ("recent_development", "evergreen")
    assert len(scored.matched_keywords) > 0