from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any

from src.config import Settings
from src.scripting.generator import Script
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class SoundCue:
    cue_id: str
    description: str
    trigger: str
    timestamp: float
    duration: float
    relative_loudness_db: float
    background_music: bool
    file_suggestion: str = ""


@dataclass
class Scene:
    scene_id: str
    order: int
    duration_seconds: float
    narration_text: str
    narration_start: float
    narration_end: float
    visual_description: str
    camera_angle: str
    camera_movement: str
    transition_to_next: str
    sound_effects: list[SoundCue] = field(default_factory=list)
    reference_image_ids: list[str] = field(default_factory=list)
    flow_prompt_id: str | None = None


@dataclass
class Storyboard:
    topic: str
    total_duration: float
    scenes: list[Scene]
    narration_full: str
    word_count: int
    estimated_wpm: float
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["generated_at"] = self.generated_at.isoformat()
        return d


CAMERA_ANGLES = [
    "wide_establishing",
    "medium",
    "close_up",
    "extreme_close_up",
    "low_angle",
    "high_angle",
    "dutch_angle",
    "top_down",
    "cutaway",
    "exploded_view",
]

CAMERA_MOVEMENTS = [
    "static",
    "slow_push_in",
    "slow_pull_out",
    "pan_left",
    "pan_right",
    "tilt_up",
    "tilt_down",
    "dolly_left",
    "dolly_right",
    "orbit",
    "zoom_in",
    "zoom_out",
]

TRANSITIONS = [
    "hard_cut",
    "crossfade",
    "match_cut",
    "j_cut",
    "l_cut",
    "smash_cut",
    "fade_to_black",
    "fade_to_white",
]


def build_storyboard(
    settings: Settings,
    topic_slug: str,
    script: Script,
    path_manager: PathManager,
) -> Storyboard:
    target_duration = settings.project.target_duration_seconds
    narration = script.narration_full
    words = narration.split()

    scene_count = 5
    words_per_scene = len(words) // scene_count
    scene_duration = target_duration / scene_count

    scenes = []
    current_time = 0.0

    visual_templates = [
        "Establishing shot: {topic} in its environment",
        "Cutaway view: Internal components revealed",
        "Close-up: Key mechanism in operation",
        "Process flow: Energy/input → transformation → output",
        "Summary: Complete system in context with CTA",
    ]

    for i in range(scene_count):
        start_word = i * words_per_scene
        end_word = (i + 1) * words_per_scene if i < scene_count - 1 else len(words)
        scene_text = " ".join(words[start_word:end_word])

        scene_duration_i = estimate_duration(scene_text)
        scene_duration_i = max(2.0, min(scene_duration_i, target_duration - current_time - 2.0 * (scene_count - i - 1)))

        scene = Scene(
            scene_id=f"S{i+1:02d}",
            order=i + 1,
            duration_seconds=round(scene_duration_i, 1),
            narration_text=scene_text,
            narration_start=round(current_time, 1),
            narration_end=round(current_time + scene_duration_i, 1),
            visual_description=visual_templates[i].format(topic=topic_slug.replace("_", " ")),
            camera_angle=CAMERA_ANGLES[min(i, len(CAMERA_ANGLES) - 1)],
            camera_movement=CAMERA_MOVEMENTS[min(i, len(CAMERA_MOVEMENTS) - 1)],
            transition_to_next=TRANSITIONS[0] if i < scene_count - 1 else "fade_to_black",
            reference_image_ids=[f"REF-{i+1:03d}"],
            flow_prompt_id=f"S{i+1:02d}",
        )
        scenes.append(scene)
        current_time += scene_duration_i

    total_duration = sum(s.duration_seconds for s in scenes)

    storyboard = Storyboard(
        topic=topic_slug.replace("_", " "),
        total_duration=round(total_duration, 1),
        scenes=scenes,
        narration_full=script.narration_full,
        word_count=script.word_count,
        estimated_wpm=script.word_count / (total_duration / 60) if total_duration > 0 else 150,
    )

    storyboard_path = path_manager.storyboard_path()
    storyboard_path.parent.mkdir(parents=True, exist_ok=True)
    import json
    storyboard_path.write_text(json.dumps(storyboard.to_dict(), indent=2))

    scene_manifest_path = path_manager.scene_manifest_path()
    scene_manifest = {
        "topic": topic_slug,
        "total_duration": round(total_duration, 1),
        "scenes": [
            {
                "scene_id": s.scene_id,
                "duration": s.duration_seconds,
                "narration_start": s.narration_start,
                "narration_end": s.narration_end,
                "reference_image_ids": s.reference_image_ids,
                "flow_prompt_id": s.flow_prompt_id,
            }
            for s in scenes
        ],
    }
    scene_manifest_path.write_text(json.dumps(scene_manifest, indent=2))

    return storyboard


def estimate_duration(text: str, wpm: float = 150.0) -> float:
    words = len(text.split())
    return words / wpm * 60