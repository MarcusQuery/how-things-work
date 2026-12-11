from src.config import Settings
from src.utils import PathManager
from src.storyboard.builder import Storyboard, build_storyboard
from src.scripting.generator import generate_script

def run_storyboard_generation(settings: Settings, topic_slug: str) -> Storyboard:
    path_manager = PathManager(settings, topic_slug)
    script = generate_script(settings, topic_slug, path_manager)
    storyboard = build_storyboard(settings, topic_slug, script, path_manager)
    return storyboard