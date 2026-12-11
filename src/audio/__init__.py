from src.config import Settings
from src.utils import PathManager

def run_cue_sheet(settings: Settings, topic_slug: str) -> None:
    from src.audio.cues import generate_cue_sheet
    path_manager = PathManager(settings, topic_slug)
    generate_cue_sheet(settings, topic_slug, path_manager)