from __future__ import annotations

import json
import logging
import subprocess
import tempfile
from pathlib import Path
from typing import Optional

from src.config import Settings
from src.scripting.generator import split_into_chunks
from src.utils import PathManager, get_logger, validate_audio_file

logger = get_logger(__name__)


def check_piper_available(binary: str = "piper") -> tuple[bool, str]:
    try:
        result = subprocess.run(
            [binary, "--help"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        return result.returncode == 0, result.stdout
    except Exception as e:
        return False, str(e)


def check_piper_voice(voice: str, model_dir: str) -> tuple[bool, str]:
    model_path = Path(model_dir) / f"{voice}.onnx"
    config_path = Path(model_dir) / f"{voice}.onnx.json"
    if model_path.exists() and config_path.exists():
        return True, f"Found: {model_path}"
    return False, f"Missing: {model_path} or {config_path}"


def check_voice_license(voice: str, model_dir: str) -> tuple[bool, str]:
    license_path = Path(model_dir) / f"{voice}.onnx.json"
    if not license_path.exists():
        return False, "No license file found"
    try:
        import json
        data = json.loads(license_path.read_text())
        license_info = data.get("license", "Unknown")
        commercial_ok = "commercial" in license_info.lower() or "mit" in license_info.lower() or "apache" in license_info.lower() or "bsd" in license_info.lower()
        return commercial_ok, f"License: {license_info} (commercial_ok={commercial_ok})"
    except Exception:
        return False, "Could not parse license"


def generate_with_piper(
    text: str,
    voice: str,
    model_dir: str,
    output_path: Path,
    binary: str = "piper",
    length_scale: float = 1.0,
    noise_scale: float = 0.667,
    noise_w_scale: float = 0.8,
) -> bool:
    try:
        cmd = [
            binary,
            "--model",
            str(Path(model_dir) / f"{voice}.onnx"),
            "--config",
            str(Path(model_dir) / f"{voice}.onnx.json"),
            "--output_file",
            str(output_path),
            "--length_scale",
            str(length_scale),
            "--noise_scale",
            str(noise_scale),
            "--noise_w_scale",
            str(noise_w_scale),
        ]
        result = subprocess.run(
            cmd,
            input=text,
            text=True,
            capture_output=True,
            timeout=60,
        )
        return result.returncode == 0 and output_path.exists()
    except Exception as e:
        logger.error(f"Piper generation failed: {e}")
        return False


def generate_with_espeak(
    text: str,
    voice: str,
    output_path: Path,
    speed: int = 175,
    pitch: int = 50,
    gap: int = 10,
) -> bool:
    try:
        cmd = [
            "espeak-ng",
            "-v", voice,
            "-s", str(speed),
            "-p", str(pitch),
            "-g", str(gap),
            "-w", str(output_path),
            text,
        ]
        result = subprocess.run(cmd, capture_output=True, timeout=60)
        return result.returncode == 0 and output_path.exists()
    except Exception as e:
        logger.error(f"espeak generation failed: {e}")
        return False


def generate_narration(
    settings: Settings,
    topic_slug: str,
    path_manager: PathManager,
) -> None:
    narration_path = path_manager.narration_path()
    if not narration_path.exists():
        raise FileNotFoundError(f"No narration script for {topic_slug}")

    full_text = narration_path.read_text().strip()
    chunks = split_into_chunks(full_text, max_chunk_words=30)

    audio_dir = path_manager.topic_audio_dir()
    audio_dir.mkdir(parents=True, exist_ok=True)

    chunks_dir = path_manager.topic_narration_chunks_dir()
    chunks_dir.mkdir(parents=True, exist_ok=True)

    tts_config = settings.tts
    engine = tts_config.engine

    if engine == "piper":
        available, msg = check_piper_available(tts_config.piper.binary_path)
        if not available:
            logger.warning(f"Piper not available: {msg}, falling back to espeak")
            engine = "espeak"

        voice_ok, msg = check_piper_voice(tts_config.voice, tts_config.piper.model_dir)
        if not voice_ok:
            logger.warning(f"Piper voice not found: {msg}, falling back to espeak")
            engine = "espeak"

        license_ok, msg = check_voice_license(tts_config.voice, tts_config.piper.model_dir)
        if not license_ok:
            logger.warning(f"Voice license may not allow commercial use: {msg}")

    chunk_files = []
    for i, chunk in enumerate(chunks):
        scene_num = i + 1
        chunk_path = chunks_dir / f"S{scene_num:02d}.wav"

        if engine == "piper":
            success = generate_with_piper(
                chunk,
                tts_config.voice,
                tts_config.piper.model_dir,
                chunk_path,
                binary=tts_config.piper.binary_path,
                length_scale=tts_config.piper.length_scale,
                noise_scale=tts_config.piper.noise_scale,
                noise_w_scale=tts_config.piper.noise_w_scale,
            )
        elif engine == "espeak":
            success = generate_with_espeak(
                chunk,
                tts_config.espeak.voice,
                chunk_path,
                speed=tts_config.espeak.speed,
                pitch=tts_config.espeak.pitch,
                gap=tts_config.espeak.gap,
            )
        else:
            raise ValueError(f"Unknown TTS engine: {engine}")

        if not success:
            raise RuntimeError(f"Failed to generate chunk {scene_num}")

        validation = validate_audio_file(chunk_path)
        if not validation["valid"]:
            raise RuntimeError(f"Invalid audio chunk {scene_num}: {validation['error']}")

        chunk_files.append(str(chunk_path))
        logger.info(f"Generated chunk {scene_num}/{len(chunks)}: {chunk_path}")

    full_path = path_manager.narration_full_path()
    concat_chunks(chunk_files, full_path)

    validation = validate_audio_file(full_path)
    if not validation["valid"]:
        raise RuntimeError(f"Invalid full narration: {validation['error']}")

    logger.info(f"Full narration saved: {full_path} ({len(chunks)} chunks)")


def concat_chunks(chunk_paths: list[str], output_path: Path) -> None:
    import subprocess
    list_file = output_path.with_suffix(".txt")
    with open(list_file, "w") as f:
        for p in chunk_paths:
            f.write(f"file '{Path(p).resolve()}'\n")
    cmd = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", str(list_file),
        "-c", "copy",
        str(output_path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"Failed to concat chunks: {result.stderr}")
    list_file.unlink(missing_ok=True)