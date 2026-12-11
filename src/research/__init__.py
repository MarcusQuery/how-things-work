from src.config import Settings
from src.utils import PathManager, get_logger
from src.research.discovery import WeeklyReport

logger = get_logger(__name__)


def run_research(
    settings: Settings,
    days: int = 7,
    min_score: float = 0.3,
) -> WeeklyReport:
    from src.research.discovery import discover_topics
    from src.research.report import generate_weekly_report

    path_manager = PathManager(settings)
    candidates = discover_topics(settings, days=days, min_score=min_score)
    report = generate_weekly_report(settings, candidates, path_manager)
    return report