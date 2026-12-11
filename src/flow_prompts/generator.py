from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

from src.config import Settings
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


FLOW_PROMPT_TEMPLATE = """---
scene_id: "{scene_id}"
duration_seconds: {duration:.1f}
reference_image_id: "{ref_id}"
reference_image_path: "{ref_path}"
---
# Google Flow Video Prompt — Scene {scene_id}

**Upload Reference Image**: `{ref_filename}`

**Subject Movement**: {subject_movement}

**Mechanical Actions**: {mechanical_actions}

**Camera**: 
- Start: {camera_start}
- Movement: {camera_movement}
- End: {camera_end}

**Environment**: {environment}

**Lighting**: {lighting}

**Visual Continuity**: {visual_continuity}

**Intended Clip Duration**: {duration:.1f} seconds at 30fps = {frames} frames.

**Transition**: {transition}

**Restrictions**:
- NO: Object deformation, stretching, or morphing
- NO: Inconsistent lighting or color shifts
- NO: Camera shake or unstable motion
- NO: Extra parts appearing/disappearing
- MAINTAIN: {consistency_notes}
"""


def generate_flow_prompts(
    settings: Settings,
    topic_slug: str,
    path_manager: PathManager,
) -> None:
    scene_manifest_path = path_manager.scene_manifest_path()
    if not scene_manifest_path.exists():
        raise FileNotFoundError(f"No scene manifest for {topic_slug}")

    import json
    manifest = json.loads(scene_manifest_path.read_text())
    scenes = manifest.get("scenes", [])

    flow_dir = path_manager.topic_flow_prompts_dir()
    flow_dir.mkdir(parents=True, exist_ok=True)

    flow_manifest = {
        "topic": topic_slug,
        "generated_at": datetime.utcnow().isoformat(),
        "scenes": [],
    }

    for scene in scenes:
        scene_id = scene["scene_id"]
        ref_id = scene.get("reference_image_ids", [None])[0]
        duration = scene.get("duration", 5.0)
        frames = int(duration * 30)

        ref_path = f"production/{topic_slug}/references/{ref_id}.png"
        ref_filename = f"{ref_id}.png"

        camera_map = {
            "wide_establishing": ("Wide establishing shot", "Slow dolly forward", "Medium shot"),
            "medium": ("Medium shot", "Slow push in", "Medium-close"),
            "close_up": ("Close-up", "Static", "Extreme close-up"),
            "extreme_close_up": ("Extreme close-up", "Static", "Macro detail"),
            "cutaway": ("Direct side cutaway", "Static", "Same cutaway"),
            "exploded_view": ("Isometric exploded", "Slow orbit", "Reassembled"),
        }

        cam_start, cam_move, cam_end = camera_map.get(
            scene.get("camera_angle", "medium"),
            ("Medium shot", "Slow push in", "Medium-close"),
        )

        prompt = FLOW_PROMPT_TEMPLATE.format(
            scene_id=scene_id,
            duration=duration,
            ref_id=ref_id,
            ref_path=ref_path,
            ref_filename=ref_filename,
            subject_movement="Natural operational movement per reference image",
            mechanical_actions="Accurate mechanical motion only. No deformation.",
            camera_start=cam_start,
            camera_movement=cam_move,
            camera_end=cam_end,
            environment="Consistent with reference image",
            lighting="Match reference image lighting exactly",
            visual_continuity="Materials, colors, geometry identical to reference",
            frames=frames,
            transition=scene.get("transition_to_next", "hard_cut"),
            consistency_notes="Component geometry, material appearance, lighting direction",
        )

        prompt_file = flow_dir / f"{scene_id}.md"
        prompt_file.write_text(prompt)

        flow_manifest["scenes"].append({
            "scene_id": scene_id,
            "ref_id": ref_id,
            "duration": duration,
            "prompt_file": f"{scene_id}.md",
        })

    flow_manifest["total_duration"] = sum(s.get("duration", 0) for s in scenes)
    flow_manifest_path = path_manager.flow_manifest_path()
    flow_manifest_path.write_text(json.dumps(flow_manifest, indent=2))

    log_path = path_manager.generation_log_path()
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text(json.dumps({
        "topic": topic_slug,
        "generated_at": datetime.utcnow().isoformat(),
        "flow_prompts": len(scenes),
        "notes": "Generated for Google Flow UI. Check current model options.",
    }, indent=2))

    logger.info(f"Generated {len(scenes)} Flow prompts for {topic_slug}")