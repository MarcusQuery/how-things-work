from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.factcheck.claims import TechnicalClaim, ConfidenceLevel, ClaimCategory
from src.factcheck.sources import SourceRef


@dataclass
class ClaimLedger:
    topic_slug: str
    created_at: datetime
    updated_at: datetime
    claims: list[TechnicalClaim] = field(default_factory=list)

    def add_claim(self, claim: TechnicalClaim) -> None:
        self.claims.append(claim)
        self.updated_at = datetime.utcnow()

    def get_claim(self, claim_id: str) -> Optional[TechnicalClaim]:
        for c in self.claims:
            if c.claim_id == claim_id:
                return c
        return None

    def filter_by_confidence(self, confidence: ConfidenceLevel) -> list[TechnicalClaim]:
        return [c for c in self.claims if c.confidence == confidence]

    def filter_by_category(self, category: ClaimCategory) -> list[TechnicalClaim]:
        return [c for c in self.claims if c.category == category]

    def unverified_claims(self) -> list[TechnicalClaim]:
        return [c for c in self.claims if not c.verified]

    def to_jsonl(self) -> str:
        lines = []
        for claim in self.claims:
            lines.append(json.dumps(claim.to_dict()))
        return "\n".join(lines)

    @classmethod
    def from_jsonl(cls, topic_slug: str, jsonl_text: str) -> ClaimLedger:
        ledger = cls(topic_slug=topic_slug, created_at=datetime.utcnow(), updated_at=datetime.utcnow())
        for line in jsonl_text.strip().split("\n"):
            if line.strip():
                claim = TechnicalClaim.from_dict(json.loads(line))
                ledger.claims.append(claim)
        return ledger

    def save(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.to_jsonl() + "\n")

    @classmethod
    def load(cls, path: Path) -> ClaimLedger:
        if not path.exists():
            return cls(topic_slug=path.stem, created_at=datetime.utcnow(), updated_at=datetime.utcnow())
        text = path.read_text()
        return cls.from_jsonl(path.stem, text)