from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.factcheck.sources import SourceRef, SourceCache, fetch_source
from src.factcheck.claims import TechnicalClaim, ClaimCategory, ConfidenceLevel
from src.factcheck.ledger import ClaimLedger
from src.factcheck.extractor import extract_claims, ExtractedClaim
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class Component:
    name: str
    function: str
    physical_description: str
    connects_to: list[str] = field(default_factory=list)


@dataclass
class DiagramSpec:
    diagram_id: str
    purpose: str
    components_shown: list[str]
    view_type: str  # cutaway, exploded, schematic, flow


@dataclass
class TechnicalReport:
    topic: str
    mechanism_summary: str
    key_components: list[Component]
    operating_principles: list[str]
    claims: list[TechnicalClaim]
    uncertainties: list[str]
    visual_metaphors_to_avoid: list[str]
    diagrams_needed: list[DiagramSpec]
    sources: list[SourceRef]
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["generated_at"] = self.generated_at.isoformat()
        d["claims"] = [c.to_dict() for c in self.claims]
        d["sources"] = [s.to_dict() for s in self.sources]
        return d


def generate_technical_report(
    settings: Settings,
    topic_slug: str,
    path_manager: PathManager,
) -> TechnicalReport:
    sources_path = path_manager.sources_path(topic_slug)
    if not sources_path.exists():
        raise FileNotFoundError(f"No sources found for {topic_slug}")

    import json
    sources = []
    with open(sources_path) as f:
        for line in f:
            if line.strip():
                data = json.loads(line)
                from src.factcheck.sources import SourceRef
                sources.append(SourceRef.from_dict(data))

    cache_dir = Path(settings.paths.cache_root) / "sources"
    cache = SourceCache(cache_dir)

    enriched_sources = []
    for src in sources:
        if not src.relevant_excerpt or len(src.relevant_excerpt) < 500:
            enriched = fetch_source(src.url, cache)
            if enriched:
                enriched_sources.append(enriched)
            else:
                enriched_sources.append(src)
        else:
            enriched_sources.append(src)

    extracted = extract_claims(topic_slug.replace("_", " "), enriched_sources, settings)

    claims = []
    for ext in extracted:
        claim = TechnicalClaim(
            claim_text=ext.claim_text,
            category=ext.category,
            confidence=ext.confidence,
            notes=ext.notes,
        )
        for src in enriched_sources:
            if ext.supporting_excerpt.lower() in src.relevant_excerpt.lower():
                claim.add_source(src)
        claims.append(claim)

    ledger = ClaimLedger(
        topic_slug=topic_slug,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        claims=claims,
    )
    ledger.save(path_manager.claim_ledger_path())

    report = TechnicalReport(
        topic=topic_slug.replace("_", " "),
        mechanism_summary=f"Technical analysis of {topic_slug.replace('_', ' ')}",
        key_components=[],
        operating_principles=[],
        claims=claims,
        uncertainties=[c.notes for c in claims if c.confidence in (ConfidenceLevel.LOW, ConfidenceLevel.DISPUTED)],
        visual_metaphors_to_avoid=["oversimplified analogies", "cartoon physics", "perpetual motion implications"],
        diagrams_needed=[],
        sources=enriched_sources,
    )

    report_path = path_manager.technical_report_path()
    report_path.parent.mkdir(parents=True, exist_ok=True)
    import yaml
    report_path.write_text(yaml.dump(report.to_dict(), sort_keys=False))

    return report