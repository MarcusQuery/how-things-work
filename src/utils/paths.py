from __future__ import annotations

from pathlib import Path
from typing import Optional

from src.config import Settings


class PathManager:
    def __init__(self, settings: Settings, topic_slug: Optional[str] = None):
        self.settings = settings
        self.topic_slug = topic_slug
        self._base = Path.cwd()
        self._ensure_base_dirs()

    def _ensure_base_dirs(self) -> None:
        for attr in [
            "production_root",
            "outputs_root",
            "assets_root",
            "reference_fallbacks",
            "sound_effects",
            "music",
            "cache_root",
            "logs_root",
            "temp_root",
        ]:
            path = getattr(self.settings.paths, attr)
            (self._base / path).mkdir(parents=True, exist_ok=True)

    @property
    def base(self) -> Path:
        return self._base

    @property
    def production_root(self) -> Path:
        return self._base / self.settings.paths.production_root

    @property
    def outputs_root(self) -> Path:
        return self._base / self.settings.paths.outputs_root

    @property
    def assets_root(self) -> Path:
        return self._base / self.settings.paths.assets_root

    @property
    def cache_root(self) -> Path:
        return self._base / self.settings.paths.cache_root

    @property
    def logs_root(self) -> Path:
        return self._base / self.settings.paths.logs_root

    @property
    def temp_root(self) -> Path:
        return self._base / self.settings.paths.temp_root

    def require_topic(self) -> str:
        if not self.topic_slug:
            raise ValueError("Topic slug not set")
        return self.topic_slug

    def topic_dir(self, topic_slug: Optional[str] = None) -> Path:
        slug = topic_slug or self.require_topic()
        return self.production_root / slug

    def topic_research_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "research"

    def topic_script_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "script"

    def topic_prompts_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "prompts"

    def topic_image_prompts_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_prompts_dir(topic_slug) / "images"

    def topic_flow_prompts_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_prompts_dir(topic_slug) / "google_flow"

    def topic_references_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "references"

    def topic_clips_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "clips"

    def topic_audio_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "audio"

    def topic_narration_chunks_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_audio_dir(topic_slug) / "narration_chunks"

    def topic_sound_effects_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_audio_dir(topic_slug) / "sound_effects"

    def topic_music_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_audio_dir(topic_slug) / "music"

    def topic_subtitles_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "subtitles"

    def topic_flow_dir(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "flow"

    def reference_fallbacks_dir(self) -> Path:
        return self._base / self.settings.paths.reference_fallbacks

    def sound_effects_assets_dir(self) -> Path:
        return self._base / self.settings.paths.sound_effects

    def music_assets_dir(self) -> Path:
        return self._base / self.settings.paths.music

    def feed_cache_dir(self) -> Path:
        return self._base / self.settings.research.cache_dir

    def log_file(self) -> Path:
        return self._base / self.settings.logging.file_path

    def output_file(self, topic_slug: Optional[str] = None, version: int = 1) -> Path:
        slug = topic_slug or self.require_topic()
        return self.outputs_root / f"{slug}_v{version}.mp4"

    def manifest_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_dir(topic_slug) / "manifest.json"

    def research_report_path(self, topic_slug: Optional[str] = None) -> Path:
        if topic_slug:
            return self.topic_research_dir(topic_slug) / "weekly_report.json"
        return self.production_root / "research" / "weekly_report.json"

    def sources_path(self, topic_slug: Optional[str] = None) -> Path:
        if topic_slug:
            return self.topic_research_dir(topic_slug) / "sources.jsonl"
        return self.production_root / "research" / "sources.jsonl"

    def technical_report_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_research_dir(topic_slug) / "technical_report.md"

    def claim_ledger_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_research_dir(topic_slug) / "claim_ledger.jsonl"

    def narration_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_script_dir(topic_slug) / "narration.txt"

    def storyboard_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_script_dir(topic_slug) / "storyboard.json"

    def scene_manifest_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_script_dir(topic_slug) / "scene_manifest.json"

    def image_inventory_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_image_prompts_dir(topic_slug) / "inventory.json"

    def flow_manifest_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_flow_prompts_dir(topic_slug) / "manifest.json"

    def generation_log_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_flow_dir(topic_slug) / "generation_log.json"

    def cue_sheet_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_audio_dir(topic_slug) / "cue_sheet.json"

    def narration_full_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_audio_dir(topic_slug) / "narration.wav"

    def subtitles_path(self, topic_slug: Optional[str] = None) -> Path:
        return self.topic_subtitles_dir(topic_slug) / "subtitles.srt"