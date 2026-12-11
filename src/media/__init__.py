from pathlib import Path
from src.config import Settings
from src.utils import PathManager

def run_assembly(settings: Settings, topic_slug: str, version: int = 1) -> Path:
    from src.media.assembly import assemble_video
    path_manager = PathManager(settings, topic_slug)
    return assemble_video(settings, topic_slug, path_manager, version)