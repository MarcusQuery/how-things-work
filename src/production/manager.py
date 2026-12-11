from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.utils import PathManager, get_logger, create_slug

logger = get_logger(__name__)


@dataclass
class ProductionManifest:
    topic: str
    slug: str
    created_at: str
    status: str
    approved_topic: bool = False
    script_approved: bool = False
    images_generated: bool = False
    clips_downloaded: bool = False
    audio_generated: bool = False
    assembled: bool = False
    scenes: list[dict[str, Any]] = field(default_factory=list)
    checklist: dict[str, bool] = field(default_factory=dict)
    config_overrides: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "topic": self.topic,
            "slug": self.slug,
            "created_at": self.created_at,
            "status": self.status,
            "approved_topic": self.approved_topic,
            "script_approved": self.script_approved,
            "images_generated": self.images_generated,
            "clips_downloaded": self.clips_downloaded,
            "audio_generated": self.audio_generated,
            "assembled": self.assembled,
            "scenes": self.scenes,
            "checklist": self.checklist,
            "config_overrides": self.config_overrides,
        }

    @classmethod
    def load(cls, path: Path) -> ProductionManifest:
        if not path.exists():
            return None
        data = json.loads(path.read_text())
        # Filter to only fields that ProductionManifest accepts
        allowed_fields = {"topic", "slug", "created_at", "status", "approved_topic", 
                          "script_approved", "images_generated", "clips_downloaded",
                          "audio_generated", "assembled", "scenes", "checklist", "config_overrides"}
        filtered = {k: v for k, v in data.items() if k in allowed_fields}
        return cls(**filtered)

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(self.to_dict(), indent=2))


from dataclasses import dataclass, field


def create_production(settings: Settings, topic: str, path_manager: PathManager) -> ProductionManifest:
    slug = create_slug(topic)
    topic_dir = path_manager.topic_dir(slug)
    topic_dir.mkdir(parents=True, exist_ok=True)

    manifest = ProductionManifest(
        topic=topic,
        slug=slug,
        created_at=datetime.utcnow().isoformat(),
        status="topic_created",
        scenes=[],
        checklist={
            "topic_approved": False,
            "script_approved": False,
            "all_refs_generated": False,
            "all_clips_downloaded": False,
            "narration_recorded": False,
            "sound_effects_placed": False,
            "final_rendered": False,
        },
    )
    manifest.save(path_manager.manifest_path(slug))
    logger.info(f"Created production: {slug}")
    return manifest


def approve_topic(manifest: ProductionManifest, path_manager: PathManager, slug: str) -> None:
    manifest.approved_topic = True
    manifest.status = "topic_approved"
    manifest.checklist["topic_approved"] = True
    manifest.save(path_manager.manifest_path(slug))


def update_script_status(manifest: ProductionManifest, path_manager: PathManager, slug: str, approved: bool) -> None:
    manifest.script_approved = approved
    manifest.status = "script_approved" if approved else "script_rejected"
    manifest.checklist["script_approved"] = approved
    manifest.save(path_manager.manifest_path(slug))


def update_images_status(manifest: ProductionManifest, path_manager: PathManager, slug: str, generated: bool) -> None:
    manifest.images_generated = generated
    if generated:
        manifest.status = "images_generated"
    manifest.checklist["all_refs_generated"] = generated
    manifest.save(path_manager.manifest_path(slug))


def update_clips_status(manifest: ProductionManifest, path_manager: PathManager, slug: str, downloaded: bool) -> None:
    manifest.clips_downloaded = downloaded
    if downloaded:
        manifest.status = "clips_downloaded"
    manifest.checklist["all_clips_downloaded"] = downloaded
    manifest.save(path_manager.manifest_path(slug))


def update_audio_status(manifest: ProductionManifest, path_manager: PathManager, slug: str, generated: bool) -> None:
    manifest.audio_generated = generated
    if generated:
        manifest.status = "audio_generated"
    manifest.checklist["narration_recorded"] = generated
    manifest.save(path_manager.manifest_path(slug))


def update_assembled_status(manifest: ProductionManifest, path_manager: PathManager, slug: str, output_path: str) -> None:
    manifest.assembled = True
    manifest.status = "completed"
    manifest.checklist["final_rendered"] = True
    manifest.config_overrides["final_output"] = output_path
    manifest.save(path_manager.manifest_path(slug))


def show_production_status(
    settings: Settings,
    path_manager: PathManager,
    topic_slug: Optional[str] = None,
) -> None:
    from rich.console import Console
    from rich.table import Table

    console = Console()

    if topic_slug:
        slugs = [topic_slug]
    else:
        prod_root = path_manager.production_root
        if not prod_root.exists():
            console.print("[yellow]No productions found[/yellow]")
            return
        slugs = sorted([d.name for d in prod_root.iterdir() if d.is_dir()])

    table = Table(title="Production Status")
    table.add_column("Topic")
    table.add_column("Slug")
    table.add_column("Status")
    table.add_column("Created")
    table.add_column("Topic ✓")
    table.add_column("Script ✓")
    table.add_column("Images ✓")
    table.add_column("Clips ✓")
    table.add_column("Audio ✓")
    table.add_column("Done ✓")

    for slug in slugs:
        manifest_path = path_manager.manifest_path(slug)
        if not manifest_path.exists():
            continue
        manifest = ProductionManifest.load(manifest_path)
        if not manifest:
            continue

        table.add_row(
            manifest.topic,
            manifest.slug,
            manifest.status,
            manifest.created_at[:10],
            "✓" if manifest.approved_topic else "✗",
            "✓" if manifest.script_approved else "✗",
            "✓" if manifest.images_generated else "✗",
            "✓" if manifest.clips_downloaded else "✗",
            "✓" if manifest.audio_generated else "✗",
            "✓" if manifest.assembled else "✗",
        )

    console.print(table)