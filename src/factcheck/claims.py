from __future__ import annotations

import uuid
from dataclasses import dataclass, asdict, field
from datetime import datetime
from enum import Enum
from typing import Any, Optional

from src.factcheck.sources import SourceRef


class ConfidenceLevel(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    DISPUTED = "disputed"


class ClaimCategory(str, Enum):
    MECHANICAL_OPERATION = "mechanical_operation"
    SPECIFICATION = "specification"
    HISTORICAL = "historical"
    PHYSICS_PRINCIPLE = "physics_principle"


@dataclass
class TechnicalClaim:
    claim_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    claim_text: str = ""
    category: ClaimCategory = ClaimCategory.MECHANICAL_OPERATION
    confidence: ConfidenceLevel = ConfidenceLevel.MEDIUM
    sources: list[SourceRef] = field(default_factory=list)
    notes: str = ""
    verified: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["category"] = self.category.value
        d["confidence"] = self.confidence.value
        d["sources"] = [s.to_dict() for s in self.sources]
        d["created_at"] = self.created_at.isoformat()
        d["updated_at"] = self.updated_at.isoformat()
        return d

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TechnicalClaim:
        data = data.copy()
        data["category"] = ClaimCategory(data["category"])
        data["confidence"] = ConfidenceLevel(data["confidence"])
        data["sources"] = [SourceRef.from_dict(s) for s in data.get("sources", [])]
        data["created_at"] = datetime.fromisoformat(data["created_at"])
        data["updated_at"] = datetime.fromisoformat(data["updated_at"])
        return cls(**data)

    def add_source(self, source: SourceRef) -> None:
        if source not in self.sources:
            self.sources.append(source)
            self.updated_at = datetime.utcnow()

    def set_confidence(self, level: ConfidenceLevel, note: str = "") -> None:
        self.confidence = level
        if note:
            self.notes = note
        self.updated_at = datetime.utcnow()

    def mark_verified(self) -> None:
        self.verified = True
        self.updated_at = datetime.utcnow()