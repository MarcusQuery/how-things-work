from src.config import Settings
from src.utils import PathManager

def run_tts(settings: Settings, topic_slug: str) -> None:
    from src.tts.pipeline import generate_narration
    path_manager = PathManager(settings, topic_slug)
    generate_narration(settings, topic_slug, path_manager)