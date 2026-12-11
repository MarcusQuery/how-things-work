from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Literal

import yaml
from pydantic import BaseModel, Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class FeedConfig(BaseModel):
    name: str
    url: str
    type: Literal["rss", "atom", "json"] = "rss"
    enabled: bool = True
    category: str = "general"
    keywords: list[str] = Field(default_factory=list)
    weight: float = 1.0
    max_items: int = 50


class ResearchConfig(BaseModel):
    lookback_days: int = 7
    min_relevance_score: float = 0.3
    max_candidates_per_week: int = 20
    cache_dir: str = "cache/feeds"
    cache_ttl_hours: int = 24
    request_timeout_seconds: int = 30
    max_retries: int = 3
    retry_backoff_seconds: int = 5
    user_agent: str = "HowThingsWork/1.0"


class ScoringConfig(BaseModel):
    keyword_match_weight: float = 0.5
    recency_weight: float = 0.3
    feed_authority_weight: float = 0.2
    recency_half_life_days: int = 3
    max_keyword_matches: int = 10

    @model_validator(mode="after")
    def check_weights_sum(self) -> ScoringConfig:
        total = (
            self.keyword_match_weight
            + self.recency_weight
            + self.feed_authority_weight
        )
        if abs(total - 1.0) > 0.001:
            raise ValueError("Scoring weights must sum to 1.0")
        return self


class PiperConfig(BaseModel):
    binary_path: str = "piper"
    model_dir: str = "models/piper"
    length_scale: float = 1.0
    noise_scale: float = 0.667
    noise_w_scale: float = 0.8


class CoquiConfig(BaseModel):
    model_name: str = "tts_models/multilingual/multi-dataset/xtts_v2"
    speaker_wav: str = ""
    language: str = "en"


class EspeakConfig(BaseModel):
    voice: str = "en-us"
    speed: int = 175
    pitch: int = 50
    gap: int = 10


class TTSConfig(BaseModel):
    engine: Literal["piper", "coqui", "espeak"] = "piper"
    voice: str = "en_US-lessac-medium"
    sample_rate: int = 44100
    output_format: Literal["wav", "mp3"] = "wav"
    chunk_by_scene: bool = True
    silence_between_chunks_ms: int = 500
    piper: PiperConfig = Field(default_factory=PiperConfig)
    coqui: CoquiConfig = Field(default_factory=CoquiConfig)
    espeak: EspeakConfig = Field(default_factory=EspeakConfig)


class VideoConfig(BaseModel):
    target_resolution: str = "720x1280"
    fps: int = 30
    codec: str = "libx264"
    audio_codec: str = "aac"
    crf: int = 20
    preset: str = "medium"
    pix_fmt: str = "yuv420p"
    movflags: str = "+faststart"
    profile: str = "high"
    level: str = "4.1"

    @field_validator("target_resolution")
    @classmethod
    def validate_resolution(cls, v: str) -> str:
        valid = {"720x1280", "1080x1920"}
        if v not in valid:
            raise ValueError(f"Resolution must be one of {valid}")
        return v


class SubtitleConfig(BaseModel):
    enabled: bool = True
    font_size: int = 48
    font_color: str = "white"
    outline_color: str = "black"
    outline_width: int = 2
    position: Literal["bottom", "center"] = "bottom"
    margin_v: int = 100
    max_chars_per_line: int = 32
    max_lines: int = 2


class AssemblyConfig(BaseModel):
    transition_type: Literal["cut", "crossfade"] = "cut"
    crossfade_duration: float = 0.3
    narration_lufs: float = -16.0
    music_duck_db: float = -24.0
    sfx_loudness_db: float = -12.0
    normalize_audio: bool = True
    subtitle: SubtitleConfig = Field(default_factory=SubtitleConfig)


class PathsConfig(BaseModel):
    production_root: str = "production"
    outputs_root: str = "outputs"
    assets_root: str = "assets"
    reference_fallbacks: str = "assets/diagrams"
    sound_effects: str = "assets/sfx"
    music: str = "assets/music"
    cache_root: str = "cache"
    logs_root: str = "logs"
    temp_root: str = "tmp"


class LLMConfig(BaseModel):
    enabled: bool = False
    provider: Literal["kilo", "openai", "anthropic", "local"] = "kilo"
    model: str = "kilo-auto/free"
    temperature: float = 0.1
    max_tokens: int = 4096
    timeout_seconds: int = 60


class LoggingConfig(BaseModel):
    level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"
    format: Literal["json", "console"] = "json"
    file_enabled: bool = True
    file_path: str = "logs/how_things_work.log"
    file_max_bytes: int = 10_485_760
    file_backup_count: int = 5
    console_enabled: bool = True
    console_format: Literal["colored", "plain"] = "colored"


class ProjectConfig(BaseModel):
    name: str = "How Things Work"
    output_resolution: str = "720x1280"
    target_fps: int = 30
    target_duration_seconds: int = 30
    aspect_ratio: str = "9:16"

    @field_validator("output_resolution")
    @classmethod
    def validate_resolution(cls, v: str) -> str:
        valid = {"720x1280", "1080x1920"}
        if v not in valid:
            raise ValueError(f"Resolution must be one of {valid}")
        return v

    @field_validator("aspect_ratio")
    @classmethod
    def validate_aspect(cls, v: str) -> str:
        if v != "9:16":
            raise ValueError("Only 9:16 aspect ratio supported for Shorts")
        return v


class Settings(BaseModel):
    project: ProjectConfig = Field(default_factory=ProjectConfig)
    feeds: list[FeedConfig] = Field(default_factory=list)
    research: ResearchConfig = Field(default_factory=ResearchConfig)
    scoring: ScoringConfig = Field(default_factory=ScoringConfig)
    tts: TTSConfig = Field(default_factory=TTSConfig)
    video: VideoConfig = Field(default_factory=VideoConfig)
    assembly: AssemblyConfig = Field(default_factory=AssemblyConfig)
    paths: PathsConfig = Field(default_factory=PathsConfig)
    llm: LLMConfig = Field(default_factory=LLMConfig)
    logging: LoggingConfig = Field(default_factory=LoggingConfig)

    @classmethod
    def from_yaml(cls, path: str | Path) -> Settings:
        with open(path, "r") as f:
            data = yaml.safe_load(f) or {}
        return cls(**data)

    @classmethod
    def from_yaml_with_env(cls, path: str | Path) -> Settings:
        base = cls.from_yaml(path)
        return cls._apply_env_overrides(base)

    @classmethod
    def _apply_env_overrides(cls, settings: Settings) -> Settings:
        data = settings.model_dump()
        prefix = "HTW_"
        for key, value in os.environ.items():
            if not key.startswith(prefix):
                continue
            path = key[len(prefix) :].lower().split("_")
            cls._set_nested(data, path, value)
        return cls(**data)

    @staticmethod
    def _set_nested(data: dict, path: list[str], value: str) -> None:
        current = data
        for i, part in enumerate(path[:-1]):
            if part.isdigit():
                part = int(part)
            if isinstance(current, list):
                while len(current) <= part:
                    current.append({})
                current = current[part]
            else:
                if part not in current:
                    current[part] = {}
                current = current[part]
        last = path[-1]
        if last.isdigit():
            last = int(last)
        if isinstance(current, list):
            while len(current) <= last:
                current.append(None)
            current[last] = cls._parse_value(value)
        else:
            current[last] = cls._parse_value(value)

    @staticmethod
    def _parse_value(value: str) -> Any:
        if value.lower() in ("true", "false"):
            return value.lower() == "true"
        try:
            if "." in value:
                return float(value)
            return int(value)
        except ValueError:
            return value

    def validate_consistency(self) -> list[str]:
        errors = []
        if self.project.output_resolution != self.video.target_resolution:
            errors.append(
                f"project.output_resolution ({self.project.output_resolution}) "
                f"!= video.target_resolution ({self.video.target_resolution})"
            )
        if self.project.target_fps != self.video.fps:
            errors.append(
                f"project.target_fps ({self.project.target_fps}) "
                f"!= video.fps ({self.video.fps})"
            )
        enabled_feeds = [f for f in self.feeds if f.enabled]
        if not enabled_feeds:
            errors.append("No enabled feeds configured")
        return errors