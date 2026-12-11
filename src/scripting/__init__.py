from src.config import Settings
from src.utils import PathManager

def run_script_generation(settings: Settings, topic_slug: str) -> "Storyboard":
    from src.scripting.generator import generate_script
    from src.storyboard.builder import build_storyboard

    path_manager = PathManager(settings, topic_slug)
    script = generate_script(settings, topic_slug, path_manager)
    storyboard = build_storyboard(settings, topic_slug, script, path_manager)
    return storyboard