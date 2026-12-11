from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

from src.utils.logging import get_logger

logger = get_logger(__name__)


@dataclass
class VideoStreamInfo:
    index: int
    codec_name: str
    codec_long_name: str
    profile: str
    width: int
    height: int
    display_aspect_ratio: str
    sample_aspect_ratio: str
    r_frame_rate: str
    avg_frame_rate: str
    duration: float
    bit_rate: Optional[int]
    pix_fmt: str
    level: int


@dataclass
class AudioStreamInfo:
    index: int
    codec_name: str
    codec_long_name: str
    sample_rate: int
    channels: int
    channel_layout: str
    duration: float
    bit_rate: Optional[int]


@dataclass
class MediaInfo:
    path: Path
    format_name: str
    format_long_name: str
    duration: float
    size: int
    bit_rate: int
    video_streams: list[VideoStreamInfo]
    audio_streams: list[AudioStreamInfo]


def run_ffprobe(path: Path) -> MediaInfo:
    cmd = [
        "ffprobe",
        "-v",
        "quiet",
        "-print_format",
        "json",
        "-show_format",
        "-show_streams",
        str(path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)

    format_info = data.get("format", {})
    video_streams = []
    audio_streams = []

    for stream in data.get("streams", []):
        if stream.get("codec_type") == "video":
            video_streams.append(
                VideoStreamInfo(
                    index=stream.get("index", 0),
                    codec_name=stream.get("codec_name", ""),
                    codec_long_name=stream.get("codec_long_name", ""),
                    profile=stream.get("profile", ""),
                    width=stream.get("width", 0),
                    height=stream.get("height", 0),
                    display_aspect_ratio=stream.get("display_aspect_ratio", ""),
                    sample_aspect_ratio=stream.get("sample_aspect_ratio", ""),
                    r_frame_rate=stream.get("r_frame_rate", ""),
                    avg_frame_rate=stream.get("avg_frame_rate", ""),
                    duration=float(stream.get("duration", 0)),
                    bit_rate=stream.get("bit_rate"),
                    pix_fmt=stream.get("pix_fmt", ""),
                    level=stream.get("level", 0),
                )
            )
        elif stream.get("codec_type") == "audio":
            audio_streams.append(
                AudioStreamInfo(
                    index=stream.get("index", 0),
                    codec_name=stream.get("codec_name", ""),
                    codec_long_name=stream.get("codec_long_name", ""),
                    sample_rate=stream.get("sample_rate", 0),
                    channels=stream.get("channels", 0),
                    channel_layout=stream.get("channel_layout", ""),
                    duration=float(stream.get("duration", 0)),
                    bit_rate=stream.get("bit_rate"),
                )
            )

    return MediaInfo(
        path=path,
        format_name=format_info.get("format_name", ""),
        format_long_name=format_info.get("format_long_name", ""),
        duration=float(format_info.get("duration", 0)),
        size=int(format_info.get("size", 0)),
        bit_rate=int(format_info.get("bit_rate", 0)),
        video_streams=video_streams,
        audio_streams=audio_streams,
    )


def validate_video_for_assembly(
    path: Path,
    target_resolution: tuple[int, int],
    target_fps: int,
    max_duration_diff: float = 0.5,
    expected_duration: Optional[float] = None,
) -> tuple[bool, list[str]]:
    errors = []
    try:
        info = run_ffprobe(path)
    except subprocess.CalledProcessError as e:
        return False, [f"ffprobe failed: {e.stderr}"]
    except json.JSONDecodeError:
        return False, ["Invalid ffprobe output"]

    if not info.video_streams:
        errors.append("No video stream found")
        return False, errors

    vs = info.video_streams[0]
    target_w, target_h = target_resolution

    if vs.width != target_w or vs.height != target_h:
        errors.append(
            f"Resolution mismatch: {vs.width}x{vs.height} != {target_w}x{target_h}"
        )

    try:
        num, den = map(int, vs.r_frame_rate.split("/"))
        actual_fps = num / den if den else 0
        if abs(actual_fps - target_fps) > 1:
            errors.append(f"FPS mismatch: {actual_fps:.1f} != {target_fps}")
    except Exception:
        errors.append("Could not parse frame rate")

    if expected_duration is not None:
        if abs(info.duration - expected_duration) > max_duration_diff:
            errors.append(
                f"Duration mismatch: {info.duration:.2f}s != {expected_duration:.2f}s "
                f"(diff > {max_duration_diff}s)"
            )

    if vs.pix_fmt not in ("yuv420p", "yuv422p", "yuv444p"):
        errors.append(f"Unsupported pixel format: {vs.pix_fmt}")

    return len(errors) == 0, errors


def run_ffmpeg(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    logger.debug("Running ffmpeg", extra={"cmd": " ".join(cmd)})
    result = subprocess.run(cmd, capture_output=True, text=True)
    if check and result.returncode != 0:
        raise subprocess.CalledProcessError(
            result.returncode, cmd, result.stdout, result.stderr
        )
    return result


def normalize_video(
    input_path: Path,
    output_path: Path,
    target_resolution: tuple[int, int],
    target_fps: int,
    codec: str = "libx264",
    crf: int = 20,
    preset: str = "medium",
    pix_fmt: str = "yuv420p",
) -> None:
    target_w, target_h = target_resolution
    filter_str = (
        f"scale={target_w}:{target_h}:force_original_aspect_ratio=decrease,"
        f"pad={target_w}:{target_h}:(ow-iw)/2:(oh-ih)/2,"
        f"fps={target_fps},"
        f"format={pix_fmt}"
    )
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-vf",
        filter_str,
        "-c:v",
        codec,
        "-crf",
        str(crf),
        "-preset",
        preset,
        "-pix_fmt",
        pix_fmt,
        "-an",
        str(output_path),
    ]
    run_ffmpeg(cmd)


def concat_videos(
    input_paths: list[Path],
    output_path: Path,
    transition: str = "cut",
    crossfade_duration: float = 0.3,
    target_fps: int = 30,
) -> None:
    if len(input_paths) == 1:
        import shutil
        shutil.copy2(input_paths[0], output_path)
        return

    if transition == "cut":
        list_file = output_path.with_suffix(".txt")
        with open(list_file, "w") as f:
            for p in input_paths:
                f.write(f"file '{p.resolve()}'\n")
        cmd = [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-c",
            "copy",
            str(output_path),
        ]
        run_ffmpeg(cmd)
        list_file.unlink(missing_ok=True)
    else:
        filter_parts = []
        for i, p in enumerate(input_paths):
            filter_parts.append(f"[{i}:v]fps={target_fps},format=yuv420p[v{i}]")

        for i in range(len(input_paths) - 1):
            if i == 0:
                filter_parts.append(
                    f"[v0][v1]xfade=transition=fade:duration={crossfade_duration}:offset=0[v01]"
                )
            else:
                offset = sum(
                    float(run_ffprobe(input_paths[j]).duration)
                    for j in range(i + 1)
                ) - (i + 1) * crossfade_duration
                filter_parts.append(
                    f"[v{0}{i}][v{i+1}]xfade=transition=fade:"
                    f"duration={crossfade_duration}:offset={offset:.3f}[v{0}{i+1}]"
                )

        filter_parts.append(f"[v{0}{len(input_paths)-1}]copy[vout]")

        cmd = ["ffmpeg", "-y"]
        for p in input_paths:
            cmd.extend(["-i", str(p)])
        cmd.extend(["-filter_complex", ";".join(filter_parts), "-map", "[vout]", str(output_path)])
        run_ffmpeg(cmd)


def mix_audio(
    narration_path: Path,
    sfx_cues: list[dict],  # {path, start, duration, volume_db}
    music_path: Optional[Path],
    music_volume_db: float,
    output_path: Path,
    narration_lufs: float = -16,
) -> None:
    filter_parts = []
    input_files = [str(narration_path)]
    input_idx = 0

    filter_parts.append(f"[{input_idx}:a]loudnorm=I={narration_lufs}:TP=-1.5:LRA=11[a0]")
    input_idx += 1

    for i, cue in enumerate(sfx_cues):
        input_files.append(str(cue["path"]))
        start_ms = int(cue["start"] * 1000)
        vol = cue.get("volume_db", 0)
        filter_parts.append(
            f"[{input_idx}:a]volume={vol}dB,adelay={start_ms}|{start_ms}[sfx{i}]"
        )
        input_idx += 1

    if music_path:
        input_files.append(str(music_path))
        filter_parts.append(
            f"[{input_idx}:a]volume={music_volume_db}dB,apad[music]"
        )
        input_idx += 1

    all_inputs = "[a0]"
    for i in range(len(sfx_cues)):
        all_inputs += f"[sfx{i}]"
    if music_path:
        all_inputs += "[music]"

    filter_parts.append(f"{all_inputs}amix=inputs={1+len(sfx_cues)+(1 if music_path else 0)}:duration=first:dropout_transition=0[aout]")

    cmd = ["ffmpeg", "-y"]
    for f in input_files:
        cmd.extend(["-i", f])
    cmd.extend(["-filter_complex", ";".join(filter_parts), "-map", "[aout]", "-c:a", "aac", "-b:a", "128k", str(output_path)])
    run_ffmpeg(cmd)


def add_subtitles(
    video_path: Path,
    srt_path: Path,
    output_path: Path,
    font_size: int = 48,
    font_color: str = "white",
    outline_color: str = "black",
    outline_width: int = 2,
    margin_v: int = 100,
) -> None:
    style = (
        f"Fontsize={font_size},"
        f"PrimaryColour=&H{font_color.lstrip('#')},"
        f"OutlineColour=&H{outline_color.lstrip('#')},"
        f"Outline={outline_width},"
        f"MarginV={margin_v}"
    )
    vf = f"subtitles='{srt_path.resolve()}':force_style='{style}'"
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(video_path),
        "-vf",
        vf,
        "-c:v",
        "libx264",
        "-crf",
        "20",
        "-preset",
        "medium",
        "-c:a",
        "copy",
        str(output_path),
    ]
    run_ffmpeg(cmd)


def final_encode(
    input_path: Path,
    output_path: Path,
    crf: int = 20,
    preset: str = "medium",
    movflags: str = "+faststart",
) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-c:v",
        "libx264",
        "-crf",
        str(crf),
        "-preset",
        preset,
        "-movflags",
        movflags,
        "-c:a",
        "aac",
        "-b:a",
        "128k",
        str(output_path),
    ]
    run_ffmpeg(cmd)