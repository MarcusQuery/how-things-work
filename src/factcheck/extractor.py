from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from typing import Any, Optional

from src.config import Settings
from src.factcheck.claims import TechnicalClaim, ClaimCategory, ConfidenceLevel
from src.factcheck.sources import SourceRef
from src.utils import get_logger

logger = get_logger(__name__)


@dataclass
class ExtractedClaim:
    claim_text: str
    category: ClaimCategory
    confidence: ConfidenceLevel
    supporting_excerpt: str
    notes: str = ""


SYSTEM_PROMPT = """You are a technical fact-checker for an educational YouTube channel about how everyday mechanisms work.

Given a topic and source documents, extract specific, verifiable technical claims.

Rules:
1. Only extract claims that are explicitly stated in the sources
2. Each claim must be specific and verifiable (measurements, mechanisms, principles)
3. Categorize each claim: mechanical_operation, specification, historical, physics_principle
4. Assign confidence: high (multiple authoritative sources), medium (single authoritative source), low (single non-authoritative or inferred), disputed (conflicting sources)
5. Include the exact supporting excerpt from the source
6. Note any uncertainties or simplifications

Output JSON array of claims with fields: claim_text, category, confidence, supporting_excerpt, notes"""


def extract_claims_with_llm(
    topic: str,
    sources: list[SourceRef],
    settings: Settings,
) -> list[ExtractedClaim]:
    if not settings.llm.enabled:
        logger.info("LLM extraction disabled, skipping")
        return []

    try:
        from src.llm import call_llm
    except ImportError:
        logger.warning("LLM module not available")
        return []

    source_texts = "\n\n---\n\n".join(
        f"SOURCE: {s.title} ({s.url})\n{s.relevant_excerpt[:3000]}"
        for s in sources
    )

    prompt = f"""Topic: {topic}

Sources:
{source_texts}

Extract technical claims as JSON array."""

    try:
        response = call_llm(
            system=SYSTEM_PROMPT,
            user=prompt,
            model=settings.llm.model,
            temperature=settings.llm.temperature,
            max_tokens=settings.llm.max_tokens,
            timeout=settings.llm.timeout_seconds,
        )

        claims_data = json.loads(response)
        claims = []
        for item in claims_data:
            claims.append(
                ExtractedClaim(
                    claim_text=item.get("claim_text", ""),
                    category=ClaimCategory(item.get("category", "mechanical_operation")),
                    confidence=ConfidenceLevel(item.get("confidence", "medium")),
                    supporting_excerpt=item.get("supporting_excerpt", ""),
                    notes=item.get("notes", ""),
                )
            )
        return claims
    except Exception as e:
        logger.error(f"LLM extraction failed: {e}")
        return []


def extract_claims_heuristic(
    topic: str,
    sources: list[SourceRef],
) -> list[ExtractedClaim]:
    claims = []
    keywords_by_category = {
        ClaimCategory.MECHANICAL_OPERATION: [
            "rotates", "spins", "turns", "drives", "connects", "transmits",
            "converts", "transforms", "generates", "produces", "creates",
            "mechanism", "assembly", "component", "part", "element",
        ],
        ClaimCategory.SPECIFICATION: [
            "rpm", "horsepower", "torque", "pressure", "temperature", "voltage",
            "current", "frequency", "efficiency", "capacity", "output", "input",
            "ratio", "diameter", "length", "weight", "power", "energy",
        ],
        ClaimCategory.PHYSICS_PRINCIPLE: [
            "faraday", "induction", "magnetic", "field", "flux", "current",
            "voltage", "electromagnetic", "thermodynamic", "pressure", "flow",
            "conservation", "energy", "work", "force", "motion",
        ],
        ClaimCategory.HISTORICAL: [
            "invented", "patented", "developed", "first", "introduced", "history",
            "origin", "created", "designed", "engineered", "built",
        ],
    }

    for source in sources:
        text = source.relevant_excerpt.lower()
        sentences = text.split(".")

        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) < 30 or len(sentence) > 500:
                continue

            matched_cats = []
            for cat, kws in keywords_by_category.items():
                if any(kw in sentence for kw in kws):
                    matched_cats.append(cat)

            if not matched_cats:
                continue

            cat = matched_cats[0]
            conf = ConfidenceLevel.MEDIUM
            if any(w in sentence for w in ["approximately", "typically", "usually", "around", "about"]):
                conf = ConfidenceLevel.LOW

            claims.append(
                ExtractedClaim(
                    claim_text=sentence.capitalize(),
                    category=cat,
                    confidence=conf,
                    supporting_excerpt=sentence[:200],
                    notes=f"Extracted from {source.title}",
                )
            )

    seen = set()
    unique = []
    for c in claims:
        key = c.claim_text[:100]
        if key not in seen:
            seen.add(key)
            unique.append(c)

    return unique[:20]


def extract_claims(
    topic: str,
    sources: list[SourceRef],
    settings: Settings,
) -> list[ExtractedClaim]:
    if settings.llm.enabled:
        return extract_claims_with_llm(topic, sources, settings)
    return extract_claims_heuristic(topic, sources)