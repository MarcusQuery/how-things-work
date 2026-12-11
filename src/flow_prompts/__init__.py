from src.config import Settings
from src.utils import PathManager

def run_flow_prompts(settings: Settings, topic_slug: str) -> None:
    from src.flow_prompts.generator import generate_flow_prompts
    path_manager = PathManager(settings, topic_slug)
    generate_flow_prompts(settings, topic_slug, path_manager)