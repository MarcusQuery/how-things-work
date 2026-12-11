from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any

from src.config import Settings
from src.factcheck.report import TechnicalReport
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class Script:
    topic: str
    narration_full: str
    word_count: int
    estimated_duration: float
    hook: str
    mechanism: str
    summary: str
    cta: str
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["generated_at"] = self.generated_at.isoformat()
        return d


SCRIPT_TEMPLATE = """# Script Template for 30-Second Short

## Structure (Target: ~75 words @ 150 WPM = 30 seconds)

### HOOK (0-3s) ~8 words
**Visual**: {{hook_visual}}
**Audio**: "{{hook_text}}"

### MECHANISM (3-25s) ~55 words
**Core explanation**: One central mechanism, 4-5 sentences
{{mechanism_text}}

### SUMMARY + CTA (25-30s) ~12 words
**Visual**: {{summary_visual}}
**Audio**: "{{summary_text}} {{cta_text}}"

---

## Source Material
- Technical Report: {{topic}}
- Key Claims: {{claim_count}}
- Components: {{components}}

---

## Generated Script
"""


def generate_script(
    settings: Settings,
    topic_slug: str,
    path_manager: PathManager,
) -> Script:
    report_path = path_manager.technical_report_path()
    if not report_path.exists():
        raise FileNotFoundError(f"No technical report for {topic_slug}")

    import yaml
    report_data = yaml.safe_load(report_path.read_text())

    claims = report_data.get("claims", [])
    components = report_data.get("key_components", [])

    topic_display = topic_slug.replace("_", " ")

    hook_text = f"Ever wondered how a {topic_display} actually works?"
    hook_visual = f"Close-up of {topic_display} in operation"

    mechanism_parts = []
    for i, claim in enumerate(claims[:5]):
        text = claim.get("claim_text", "").strip()
        if text:
            mechanism_parts.append(text)

    mechanism_text = " ".join(mechanism_parts) if mechanism_parts else (
        f"A {topic_display} operates through a series of precisely engineered components. "
        f"Each part plays a critical role in converting energy into useful work. "
        f"The mechanism relies on fundamental physics principles that have been refined over decades."
    )

    summary_text = f"That's how a {topic_display} works."
    summary_visual = f"Full {topic_display} in context"
    cta_text = "Subscribe for more!"

    narration_full = f"{hook_text} {mechanism_text} {summary_text} {cta_text}"
    word_count = len(narration_full.split())
    estimated_duration = word_count / 150 * 60

    script = Script(
        topic=topic_display,
        narration_full=narration_full,
        word_count=word_count,
        estimated_duration=estimated_duration,
        hook=hook_text,
        mechanism=mechanism_text,
        summary=summary_text,
        cta=cta_text,
    )

    script_path = path_manager.narration_path()
    script_path.parent.mkdir(parents=True, exist_ok=True)
    script_path.write_text(narration_full)

    script_json_path = path_manager.topic_script_dir() / "script.json"
    import json
    script_json_path.write_text(json.dumps(script.to_dict(), indent=2))

    return script


def estimate_duration(text: str, wpm: float = 150.0) -> float:
    words = len(text.split())
    return words / wpm * 60


def split_into_chunks(text: str, max_chunk_words: int = 25) -> list[str]:
    words = text.split()
    chunks = []
    for i in range(0, len(words), max_chunk_words):
        chunks.append(" ".join(words[i:i + max_chunk_words]))
    return chunks