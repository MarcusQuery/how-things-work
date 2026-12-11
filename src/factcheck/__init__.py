from src.config import Settings
from src.utils import PathManager
from src.creative import (
    create_story_blueprint,
    create_visual_bible,
    create_storyboard,
    create_image_prompts,
    create_flow_prompts,
    run_quality_audit,
)

def run_factcheck(settings: Settings, topic_slug: str):
    from src.factcheck.report import TechnicalReport, generate_technical_report
    path_manager = PathManager(settings, topic_slug)
    report = generate_technical_report(settings, topic_slug, path_manager)

    # Now generate the creative engine outputs
    story_blueprint = create_story_blueprint(settings, topic_slug, report, path_manager)
    visual_bible = create_visual_bible(settings, topic_slug, report, story_blueprint, path_manager)
    storyboard = create_storyboard(settings, topic_slug, story_blueprint, visual_bible, report, path_manager)
    image_prompts, image_index = create_image_prompts(settings, topic_slug, storyboard, visual_bible, path_manager)
    flow_prompts = create_flow_prompts(settings, topic_slug, storyboard, visual_bible, path_manager)
    qa_report = run_quality_audit(settings, topic_slug, storyboard, visual_bible, image_prompts, flow_prompts, path_manager)

    return {
        "technical_report": report,
        "story_blueprint": story_blueprint,
        "visual_bible": visual_bible,
        "storyboard": storyboard,
        "image_prompts": image_prompts,
        "image_index": image_index,
        "flow_prompts": flow_prompts,
        "qa_report": qa_report,
    }