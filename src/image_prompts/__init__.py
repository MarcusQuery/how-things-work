from src.config import Settings
from src.utils import PathManager

def run_image_prompts(settings: Settings, topic_slug: str) -> None:
    from src.image_prompts.generator import generate_image_prompts
    path_manager = PathManager(settings, topic_slug)
    generate_image_prompts(settings, topic_slug, path_manager)