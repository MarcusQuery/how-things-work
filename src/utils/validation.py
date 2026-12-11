from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from slugify import slugify


def validate_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme in ("http", "https"), result.netloc])
    except Exception:
        return False


def validate_slug(slug: str) -> bool:
    if not slug:
        return False
    if not re.match(r"^[a-z0-9_]+$", slug):
        return False
    if len(slug) > 100:
        return False
    return True


def create_slug(text: str) -> str:
    return slugify(text, lowercase=True, separator="_")[:100]


def validate_iso_datetime(dt_str: str) -> bool:
    try:
        datetime.fromisoformat(dt_str.replace("Z", "+00:00"))
        return True
    except Exception:
        return False


def validate_resolution(resolution: str) -> bool:
    valid = {"720x1280", "1080x1920"}
    return resolution in valid


def validate_fps(fps: int) -> bool:
    return fps in (24, 25, 30, 50, 60)


def validate_aspect_ratio(ratio: str) -> bool:
    return ratio == "9:16"


def validate_file_exists(path: Path) -> bool:
    return path.exists() and path.is_file()


def validate_dir_exists(path: Path) -> bool:
    return path.exists() and path.is_dir()


def validate_audio_file(path: Path) -> dict[str, Any]:
    result = {"valid": False, "error": None, "info": {}}
    if not validate_file_exists(path):
        result["error"] = "File does not exist"
        return result
    if path.suffix.lower() not in (".wav", ".mp3", ".flac", ".ogg", ".m4a"):
        result["error"] = "Unsupported audio format"
        return result
    result["valid"] = True
    result["info"]["path"] = str(path)
    result["info"]["format"] = path.suffix.lower()
    return result


def validate_video_file(path: Path) -> dict[str, Any]:
    result = {"valid": False, "error": None, "info": {}}
    if not validate_file_exists(path):
        result["error"] = "File does not exist"
        return result
    if path.suffix.lower() not in (".mp4", ".mov", ".mkv", ".webm", ".avi"):
        result["error"] = "Unsupported video format"
        return result
    result["valid"] = True
    result["info"]["path"] = str(path)
    result["info"]["format"] = path.suffix.lower()
    return result


def validate_image_file(path: Path) -> dict[str, Any]:
    result = {"valid": False, "error": None, "info": {}}
    if not validate_file_exists(path):
        result["error"] = "File does not exist"
        return result
    if path.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff"):
        result["error"] = "Unsupported image format"
        return result
    result["valid"] = True
    result["info"]["path"] = str(path)
    result["info"]["format"] = path.suffix.lower()
    return result


def sanitize_filename(name: str) -> str:
    name = re.sub(r"[<>:\"/\\|?*]", "_", name)
    name = re.sub(r"\s+", "_", name)
    return name[:255]


def parse_duration(duration_str: str) -> float:
    parts = duration_str.split(":")
    if len(parts) == 3:
        h, m, s = parts
        return int(h) * 3600 + int(m) * 60 + float(s)
    elif len(parts) == 2:
        m, s = parts
        return int(m) * 60 + float(s)
    else:
        return float(duration_str)