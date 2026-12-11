from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Any

from src.config import Settings
from src.storyboard.builder import Storyboard
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class ImagePrompt:
    ref_id: str
    scene_ids: list[str]
    purpose: str
    subject: str
    geometry: str
    mechanical_components_visible: list[str]
    environment: str
    lighting: str
    camera_angle: str
    framing: str
    perspective: str
    composition: str
    style: str
    consistency_requirements: str
    negative_prompt: str
    fallback_svg: str

    def to_markdown(self) -> str:
        frontmatter = {
            "ref_id": self.ref_id,
            "scene_ids": self.scene_ids,
            "purpose": self.purpose,
            "subject": self.subject,
            "geometry": self.geometry,
            "mechanical_components_visible": self.mechanical_components_visible,
            "environment": self.environment,
            "lighting": self.lighting,
            "camera_angle": self.camera_angle,
            "framing": self.framing,
            "perspective": self.perspective,
            "composition": self.composition,
            "style": self.style,
            "consistency_requirements": self.consistency_requirements,
            "negative_prompt": self.negative_prompt,
            "fallback_svg": self.fallback_svg,
        }
        import yaml
        fm = yaml.dump(frontmatter, sort_keys=False)
        return f"---\n{fm}---\n"


@dataclass
class ImageInventory:
    topic: str
    generated_at: datetime
    references: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


PROMPT_TEMPLATES = {
    "exterior": {
        "purpose": "Establishing shot: {topic} in its environment",
        "subject": "{topic} in operational context",
        "geometry": "Full {topic} assembly visible, proper proportions",
        "components": ["overall_form", "major_subassemblies", "connection_points"],
        "environment": "Realistic operating environment, clean background",
        "lighting": "Directional key light 30° elevation, fill from opposite side, subtle rim",
        "angle": "Low angle 15° up, slight off-center for depth",
        "framing": "Vertical 9:16, subject lower third, environment upper 2/3",
        "perspective": "Slight wide-angle for scale, minimal distortion",
        "composition": "Rule of thirds, leading lines toward center",
        "style": "Photorealistic, 8k, sharp focus, cinematic color grading",
        "consistency": "Consistent materials, colors, lighting across all exterior shots",
        "negative": "Cartoon, illustration, low poly, distorted proportions, people, text, watermark, clutter",
    },
    "cutaway": {
        "purpose": "Cutaway view: Internal mechanism revealed",
        "subject": "{topic} longitudinal section showing internals",
        "geometry": "Clean cut through centerline, all internal components visible",
        "components": ["drive_shaft", "gears", "bearings", "seals", "housing", "rotor_stator"],
        "environment": "Neutral gradient background, no distractions",
        "lighting": "Even frontal lighting, subtle edge highlights on cut faces",
        "angle": "Direct side view, perpendicular to cut plane",
        "framing": "Vertical 9:16, cutaway fills 80% height, centered",
        "perspective": "Orthographic/parallel projection preferred",
        "composition": "Symmetrical, annotated regions if needed",
        "style": "Technical illustration, clean lines, material callouts, 4k",
        "consistency": "Cut plane consistent, material colors standardized (steel=#555, copper=#B87333, magnet=#111)",
        "negative": "Perspective distortion, exploded view, missing components, decorative elements",
    },
    "closeup": {
        "purpose": "Close-up: Critical mechanism detail",
        "subject": "Key mechanical interface of {topic}",
        "geometry": "Focused on specific component interaction, high detail",
        "components": ["contact_surfaces", "meshing_gears", "bearing_race", "seal_lip", "winding_detail"],
        "environment": "Clean macro studio, neutral gray",
        "lighting": "Ring light + side accent, highlights texture and edges",
        "angle": "Perpendicular to feature of interest",
        "framing": "Vertical 9:16, feature fills 60% frame, context visible",
        "perspective": "Macro perspective, slight depth of field",
        "composition": "Centered feature, rule of thirds for secondary elements",
        "style": "Macro photography, extreme detail, 8k, focus stacked",
        "consistency": "Material appearance matches cutaway/exterior",
        "negative": "Out of focus, motion blur, dust, scratches not representative, artistic bokeh",
    },
    "process": {
        "purpose": "Process flow: Energy transformation sequence",
        "subject": "Schematic flow: {topic} input → process → output",
        "geometry": "Diagram with clear directional flow, labeled stages",
        "components": ["input", "stage_1", "stage_2", "stage_3", "output", "losses"],
        "environment": "Clean white/dark background, high contrast",
        "lighting": "Flat even lighting, no shadows",
        "angle": "Top-down or isometric",
        "framing": "Vertical 9:16, flow top-to-bottom",
        "perspective": "Isometric 30° or pure 2D",
        "composition": "Clear visual hierarchy, numbered stages",
        "style": "Technical diagram, vector style, consistent iconography",
        "consistency": "Arrow style, label font, color coding consistent",
        "negative": "3D perspective, decorative elements, ambiguous flow direction, clutter",
    },
}


def generate_image_prompts(
    settings: Settings,
    topic_slug: str,
    path_manager: PathManager,
) -> None:
    storyboard_path = path_manager.storyboard_path()
    if not storyboard_path.exists():
        raise FileNotFoundError(f"No storyboard for {topic_slug}")

    import json
    storyboard_data = json.loads(storyboard_path.read_text())
    scenes = storyboard_data.get("scenes", [])

    topic_display = topic_slug.replace("_", " ")

    prompts_dir = path_manager.topic_image_prompts_dir()
    prompts_dir.mkdir(parents=True, exist_ok=True)

    ref_counter = 0
    scene_to_refs = {}

    for scene in scenes:
        scene_id = scene["scene_id"]
        camera = scene.get("camera_angle", "medium")
        visual = scene.get("visual_description", "")

        if "establishing" in visual.lower() or "exterior" in visual.lower() or camera == "wide_establishing":
            template_key = "exterior"
        elif "cutaway" in visual.lower() or "internal" in visual.lower() or camera == "cutaway":
            template_key = "cutaway"
        elif "close" in visual.lower() or "detail" in visual.lower() or camera in ("close_up", "extreme_close_up"):
            template_key = "closeup"
        elif "flow" in visual.lower() or "process" in visual.lower() or "schematic" in visual.lower():
            template_key = "process"
        else:
            template_key = "exterior"

        template = PROMPT_TEMPLATES[template_key]

        ref_counter += 1
        ref_id = f"REF-{ref_counter:03d}"

        prompt = ImagePrompt(
            ref_id=ref_id,
            scene_ids=[scene_id],
            purpose=template["purpose"].format(topic=topic_display),
            subject=template["subject"].format(topic=topic_display),
            geometry=template["geometry"].format(topic=topic_display),
            mechanical_components_visible=template["components"],
            environment=template["environment"],
            lighting=template["lighting"],
            camera_angle=template["angle"],
            framing=template["framing"],
            perspective=template["perspective"],
            composition=template["composition"],
            style=template["style"],
            consistency_requirements=template["consistency"],
            negative_prompt=template["negative"],
            fallback_svg=f"assets/diagrams/{topic_slug}_{template_key}.svg",
        )

        prompt_file = prompts_dir / f"{ref_id}.md"
        prompt_file.write_text(prompt.to_markdown())

        scene_to_refs[scene_id] = ref_id

    inventory = ImageInventory(
        topic=topic_slug,
        generated_at=datetime.utcnow(),
        references=[
            {
                "ref_id": ref_id,
                "scene_ids": [sid for sid, rid in scene_to_refs.items() if rid == ref_id],
                "purpose": next(
                    (p.purpose for p in []),
                    "",
                ),
            }
            for ref_id in scene_to_refs.values()
        ],
    )

    inventory_path = path_manager.image_inventory_path()
    inventory_path.write_text(json.dumps(inventory.to_dict(), indent=2, default=str))

    logger.info(f"Generated {ref_counter} image prompts for {topic_slug}")