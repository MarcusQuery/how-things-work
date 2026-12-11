from __future__ import annotations

import json
import logging
import subprocess
import tempfile
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.utils import (
    PathManager,
    get_logger,
    validate_video_file,
    run_ffprobe,
    normalize_video,
    concat_videos,
    mix_audio,
    add_subtitles,
    final_encode,
    MediaInfo,
)

logger = get_logger(__name__)


@dataclass
class SceneClip:
    scene_id: str
    path: Path
    duration: float
    expected_duration: float
    validated: bool
    errors: list[str]


def validate_clips(
    clips_dir: Path,
    scene_manifest: dict[str, Any],
    target_resolution: tuple[int, int],
    target_fps: int,
) -> list[SceneClip]:
    clips = []
    for scene in scene_manifest.get("scenes", []):
        scene_id = scene["scene_id"]
        expected_duration = scene.get("duration", 0)
        clip_path = clips_dir / f"{scene_id}.mp4"

        if not clip_path.exists():
            clips.append(SceneClip(
                scene_id=scene_id,
                path=clip_path,
                duration=0,
                expected_duration=expected_duration,
                validated=False,
                errors=[f"Missing clip: {clip_path}"],
            ))
            continue

        validation = validate_video_file(clip_path)
        if not validation["valid"]:
            clips.append(SceneClip(
                scene_id=scene_id,
                path=clip_path,
                duration=0,
                expected_duration=expected_duration,
                validated=False,
                errors=[validation["error"]],
            ))
            continue

        info = run_ffprobe(clip_path)
        valid, errors = True, []
        if info.video_streams:
            vs = info.video_streams[0]
            target_w, target_h = target_resolution
            if vs.width != target_w or vs.height != target_h:
                errors.append(f"Resolution: {vs.width}x{vs.height} != {target_w}x{target_h}")
            try:
                num, den = map(int, vs.r_frame_rate.split("/"))
                fps = num / den if den else 0
                if abs(fps - target_fps) > 1:
                    errors.append(f"FPS: {fps:.1f} != {target_fps}")
            except Exception:
                errors.append("Could not parse frame rate")
            if abs(info.duration - expected_duration) > 0.5:
                errors.append(f"Duration: {info.duration:.2f}s != {expected_duration:.2f}s")

        clips.append(SceneClip(
            scene_id=scene_id,
            path=clip_path,
            duration=info.duration,
            expected_duration=expected_duration,
            validated=len(errors) == 0,
            errors=errors,
        ))

    return clips


def normalize_all_clips(
    clips: list[SceneClip],
    target_resolution: tuple[int, int],
    target_fps: int,
    codec: str,
    crf: int,
    preset: str,
    pix_fmt: str,
    temp_dir: Path,
) -> list[Path]:
    normalized = []
    for clip in clips:
        if not clip.validated:
            continue
        out_path = temp_dir / f"{clip.scene_id}_norm.mp4"
        normalize_video(
            clip.path,
            out_path,
            target_resolution,
            target_fps,
            codec=codec,
            crf=crf,
            preset=preset,
            pix_fmt=pix_fmt,
        )
        normalized.append(out_path)
    return normalized


def generate_subtitles(
    storyboard_data: dict[str, Any],
    output_path: Path,
) -> None:
    scenes = storyboard_data.get("scenes", [])
    lines = []
    for i, scene in enumerate(scenes, 1):
        start = scene.get("narration_start", 0)
        end = scene.get("narration_end", start + scene.get("duration", 5))
        text = scene.get("narration_text", "").strip()

        def fmt(t: float) -> str:
            h = int(t // 3600)
            m = int((t % 3600) // 60)
            s = int(t % 60)
            ms = int((t - int(t)) * 1000)
            return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

        lines.append(f"{i}")
        lines.append(f"{fmt(start)} --> {fmt(end)}")
        lines.append(text)
        lines.append("")

    output_path.write_text("\n".join(lines))


def assemble_video(
    settings: Settings,
    topic_slug: str,
    path_manager: PathManager,
    version: int = 1,
) -> Path:
    clips_dir = path_manager.topic_clips_dir()
    if not clips_dir.exists():
        raise FileNotFoundError(f"No clips directory: {clips_dir}")

    scene_manifest_path = path_manager.scene_manifest_path()
    if not scene_manifest_path.exists():
        raise FileNotFoundError(f"No scene manifest: {scene_manifest_path}")

    storyboard_path = path_manager.storyboard_path()
    if not storyboard_path.exists():
        raise FileNotFoundError(f"No storyboard: {storyboard_path}")

    import json
    scene_manifest = json.loads(scene_manifest_path.read_text())
    storyboard_data = json.loads(storyboard_path.read_text())

    target_resolution = tuple(map(int, settings.video.target_resolution.split("x")))
    target_fps = settings.video.fps

    logger.info(f"Validating clips for {topic_slug}...")
    clips = validate_clips(clips_dir, scene_manifest, target_resolution, target_fps)

    invalid = [c for c in clips if not c.validated]
    if invalid:
        errors = []
        for c in invalid:
            errors.append(f"{c.scene_id}: {', '.join(c.errors)}")
        raise RuntimeError(f"Invalid clips found:\n" + "\n".join(errors))

    logger.info(f"All {len(clips)} clips validated")

    with tempfile.TemporaryDirectory(dir=path_manager.temp_root) as tmp:
        temp_dir = Path(tmp)

        logger.info("Normalizing clips...")
        norm_clips = normalize_all_clips(
            clips,
            target_resolution,
            target_fps,
            settings.video.codec,
            settings.video.crf,
            settings.video.preset,
            settings.video.pix_fmt,
            temp_dir,
        )

        logger.info("Concatenating video...")
        concat_path = temp_dir / "concat.mp4"
        concat_videos(
            norm_clips,
            concat_path,
            transition=settings.assembly.transition_type,
            crossfade_duration=settings.assembly.crossfade_duration,
            target_fps=target_fps,
        )

        logger.info("Mixing audio...")
        narration_path = path_manager.narration_full_path()
        if not narration_path.exists():
            raise FileNotFoundError(f"Narration not found: {narration_path}")

        cue_sheet_path = path_manager.cue_sheet_path()
        sfx_cues = []
        if cue_sheet_path.exists():
            cue_data = json.loads(cue_sheet_path.read_text())
            for cue in cue_data.get("cues", []):
                if not cue.get("background_music", False):
                    sfx_path = Path(cue["file_suggestion"])
                    if sfx_path.exists():
                        sfx_cues.append({
                            "path": sfx_path,
                            "start": cue["timestamp"],
                            "duration": cue["duration"],
                            "volume_db": cue["relative_loudness_db"],
                        })

        music_path = None
        if cue_sheet_path.exists():
            cue_data = json.loads(cue_sheet_path.read_text())
            for cue in cue_data.get("cues", []):
                if cue.get("background_music", False):
                    music_path = Path(cue["file_suggestion"])
                    music_volume_db = cue["relative_loudness_db"]
                    break

        mixed_audio_path = temp_dir / "mixed_audio.wav"
        mix_audio(
            narration_path,
            sfx_cues,
            music_path,
            music_volume_db if music_path else -24,
            mixed_audio_path,
            narration_lufs=settings.assembly.narration_lufs,
        )

        logger.info("Adding audio to video...")
        video_with_audio = temp_dir / "with_audio.mp4"
        cmd = [
            "ffmpeg", "-y",
            "-i", str(concat_path),
            "-i", str(mixed_audio_path),
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "128k",
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-shortest",
            str(video_with_audio),
        ]
        subprocess.run(cmd, check=True, capture_output=True)

        logger.info("Generating subtitles...")
        subtitles_path = path_manager.subtitles_path()
        subtitles_path.parent.mkdir(parents=True, exist_ok=True)
        generate_subtitles(storyboard_data, subtitles_path)

        logger.info("Burning subtitles...")
        with_subs = temp_dir / "with_subs.mp4"
        add_subtitles(
            video_with_audio,
            subtitles_path,
            with_subs,
            font_size=settings.assembly.subtitle.font_size,
            font_color=settings.assembly.subtitle.font_color,
            outline_color=settings.assembly.subtitle.outline_color,
            outline_width=settings.assembly.subtitle.outline_width,
            margin_v=settings.assembly.subtitle.margin_v,
        )

        logger.info("Final encoding...")
        output_path = path_manager.output_file(topic_slug, version)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        final_encode(
            with_subs,
            output_path,
            crf=settings.video.crf,
            preset=settings.video.preset,
            movflags=settings.video.movflags,
        )

        final_info = run_ffprobe(output_path)
        logger.info(f"Final video: {output_path} ({final_info.duration:.2f}s, {final_info.video_streams[0].width if final_info.video_streams else '?'}x{final_info.video_streams[0].height if final_info.video_streams else '?'})")

        manifest = path_manager.manifest_path()
        if manifest.exists():
            manifest_data = json.loads(manifest.read_text())
        else:
            manifest_data = {"topic": topic_slug}
        manifest_data.update({
            "final_output": str(output_path),
            "final_duration": final_info.duration,
            "final_resolution": f"{final_info.video_streams[0].width if final_info.video_streams else '?'}x{final_info.video_streams[0].height if final_info.video_streams else '?'}",
            "version": version,
            "assembled_at": datetime.utcnow().isoformat(),
        })
        manifest.write_text(json.dumps(manifest_data, indent=2))

    return output_path