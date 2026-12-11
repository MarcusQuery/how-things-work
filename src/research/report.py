from __future__ import annotations

from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from typing import Any

from src.config import Settings
from src.research.discovery import TopicCandidate, WeeklyReport, discover_topics, generate_weekly_report
from src.utils import PathManager


def run_research(
    settings: Settings,
    days: int = 7,
    min_score: float = 0.3,
) -> WeeklyReport:
    candidates = discover_topics(settings, days=days, min_score=min_score)
    path_manager = PathManager(settings)
    report = generate_weekly_report(settings, candidates, path_manager)
    return report