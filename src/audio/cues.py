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
class SoundCue:
    cue_id: str
    scene_id: str
    description: str
    trigger: str
    visual_cue: str
    timestamp: float
    duration: float
    relative_loudness_db: float
    file_suggestion: str
    background_music: bool


@dataclass
class CueSheet:
    topic: str
    generated_at: datetime
    cues: list[SoundCue]

    def to_dict(self) -> dict[str, Any]:
        return {
            "topic": self.topic,
            "generated_at": self.generated_at.isoformat(),
            "cues": [asdict(c) for c in self.cues],
        }


SFX_TEMPLATES = {
    "wind": "wind_ambience.wav",
    "mechanical": "gear_whir.wav",
    "electrical": "electrical_hum.wav",
    "impact": "metal_clank.wav",
    "whoosh": "air_whoosh.wav",
    "click": "switch_click.wav",
    "hum": "low_hum.wav",
    "beep": "digital_beep.wav",
}


def generate_cue_sheet(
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

    cues = []
    cue_counter = 0

    bgm_cue = SoundCue(
        cue_id="BGM-001",
        scene_id="ALL",
        description="Subtle lo-fi ambient background music",
        trigger="at_timestamp",
        visual_cue="video_start",
        timestamp=0.0,
        duration=storyboard_data.get("total_duration", 30.0),
        relative_loudness_db=-24,
        file_suggestion="assets/music/lofi_ambient_30s.wav",
        background_music=True,
    )
    cues.append(bgm_cue)

    for scene in scenes:
        scene_id = scene["scene_id"]
        visual = scene.get("visual_description", "").lower()
        start = scene.get("narration_start", 0)
        duration = scene.get("duration", 5.0)

        sfx_type = "mechanical"
        if "wind" in visual or "air" in visual or "turbine" in topic_slug:
            sfx_type = "wind"
        elif "electrical" in visual or "generator" in visual or "magnet" in visual or "coil" in visual:
            sfx_type = "electrical"
        elif "impact" in visual or "gear" in visual or "mesh" in visual:
            sfx_type = "impact"
        elif "flow" in visual or "fluid" in visual:
            sfx_type = "whoosh"
        elif "switch" in visual or "button" in visual or "contact" in visual:
            sfx_type = "click"

        cue_counter += 1
        cue = SoundCue(
            cue_id=f"SFX-{cue_counter:03d}",
            scene_id=scene_id,
            description=f"{sfx_type.capitalize()} sound for {visual[:50]}",
            trigger="on_visual",
            visual_cue=sfx_type,
            timestamp=start + 0.5,
            duration=min(duration - 0.5, 3.0),
            relative_loudness_db=-12,
            file_suggestion=f"assets/sfx/{SFX_TEMPLATES.get(sfx_type, 'mechanical_hum.wav')}",
            background_music=False,
        )
        cues.append(cue)

    cue_sheet = CueSheet(
        topic=topic_slug,
        generated_at=datetime.utcnow(),
        cues=cues,
    )

    cue_path = path_manager.cue_sheet_path()
    cue_path.parent.mkdir(parents=True, exist_ok=True)
    cue_path.write_text(json.dumps(cue_sheet.to_dict(), indent=2))

    logger.info(f"Generated cue sheet with {len(cues)} cues for {topic_slug}")