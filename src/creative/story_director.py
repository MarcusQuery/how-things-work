from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.factcheck.report import TechnicalReport
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class StoryBeat:
    name: str
    time_start: float
    time_end: float
    purpose: str
    key_revelation: str
    narration: str = ""
    visual_reveal: str = ""


@dataclass
class StoryBlueprint:
    topic: str
    slug: str
    core_question: str
    curiosity_hook: str
    hook_visual: str
    why_care: str
    central_mechanism: str
    beats: list[StoryBeat]
    visual_reveal_strategy: str
    constraints: list[str] = field(default_factory=list)
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["generated_at"] = self.generated_at.isoformat()
        d["beats"] = [asdict(b) for b in self.beats]
        return d

    def to_markdown(self) -> str:
        lines = [
            f"# STORY_BLUEPRINT.md — {self.topic}",
            "",
            f"**Slug**: {self.slug}",
            f"**Generated**: {self.generated_at.isoformat()}",
            "",
            "## Core Question",
            self.core_question,
            "",
            "## Curiosity Hook",
            f"**Opening line**: {self.curiosity_hook}",
            f"**Opening visual**: {self.hook_visual}",
            "",
            "## Why Should They Care?",
            self.why_care,
            "",
            "## Central Mechanism",
            self.central_mechanism,
            "",
            "## Information Architecture",
            "| Beat | Time | Purpose | Key Revelation |",
            "|------|------|---------|----------------|",
        ]
        for beat in self.beats:
            lines.append(
                f"| {beat.name} | {beat.time_start:.1f}-{beat.time_end:.1f}s | {beat.purpose} | {beat.key_revelation} |"
            )
        lines.extend([
            "",
            "## Visual Reveal Strategy",
            self.visual_reveal_strategy,
            "",
            "## Constraints",
        ])
        for c in self.constraints:
            lines.append(f"- {c}")
        return "\n".join(lines)


def create_story_blueprint(
    settings: Settings,
    topic_slug: str,
    technical_report: TechnicalReport,
    path_manager: PathManager,
) -> StoryBlueprint:
    topic_display = topic_slug.replace("_", " ")

    core_question = f"How does a {topic_display} actually work at the physical level?"
    curiosity_hook = f"Every second, {topic_display} handles {get_scale_fact(topic_slug)} — but almost no one knows how."
    hook_visual = f"Extreme close-up of the {topic_display}'s critical interface, then pull back to reveal scale"
    why_care = get_relevance_statement(topic_slug)
    central_mechanism = extract_central_mechanism(technical_report)

    beats = design_beats(topic_slug, technical_report, central_mechanism)
    visual_reveal = design_visual_reveal(topic_slug, central_mechanism)

    blueprint = StoryBlueprint(
        topic=topic_display,
        slug=topic_slug,
        core_question=core_question,
        curiosity_hook=curiosity_hook,
        hook_visual=hook_visual,
        why_care=why_care,
        central_mechanism=central_mechanism,
        beats=beats,
        visual_reveal_strategy=visual_reveal,
        constraints=[
            "One central mechanism only",
            "No fictional stories",
            "Technical accuracy over drama",
            "Visuals must match narration beat-for-beat",
            "30 seconds ± 2 seconds total",
            "Vertical 9:16 composition throughout",
        ],
    )

    # Save
    creative_dir = path_manager.topic_dir() / "creative"
    creative_dir.mkdir(parents=True, exist_ok=True)
    (creative_dir / "STORY_BLUEPRINT.md").write_text(blueprint.to_markdown())
    import json
    (creative_dir / "story_blueprint.json").write_text(json.dumps(blueprint.to_dict(), indent=2))

    logger.info(f"Created STORY_BLUEPRINT for {topic_slug}")
    return blueprint


def get_scale_fact(topic_slug: str) -> str:
    facts = {
        "submarine_internet_cables": "99% of intercontinental data",
        "wind_turbine_generator": "enough electricity for 1,500 homes",
        "jet_engine": "100,000 lbs of thrust",
        "refrigerator": "heat moved against entropy 24/7",
        "elevator": "billions of safe trips per year",
    }
    return facts.get(topic_slug, "massive scale")


def get_relevance_statement(topic_slug: str) -> str:
    statements = {
        "submarine_internet_cables": "Your video call, bank transfer, and this video all travel through fiber thinner than a hair at the bottom of the ocean.",
        "wind_turbine_generator": "The electricity powering your home likely passed through a generator spinning at 1500 RPM, driven by nothing but moving air.",
        "jet_engine": "Every commercial flight relies on controlled continuous explosion — the same principle as a firework, but engineered for 20,000 hours between overhauls.",
    }
    return statements.get(topic_slug, f"{topic_slug.replace('_', ' ')} is everywhere, yet its inner workings remain invisible to most.")


def extract_central_mechanism(report: TechnicalReport) -> str:
    if report.claims:
        mech_claims = [c.claim_text for c in report.claims if c.category.value == "mechanical_operation"]
        if mech_claims:
            return mech_claims[0]
    return f"The {report.topic} operates through a precise sequence of energy conversion steps, each governed by fundamental physics principles."


def design_beats(topic_slug: str, report: TechnicalReport, mechanism: str) -> list[StoryBeat]:
    beats = [
        StoryBeat(
            name="Hook",
            time_start=0.0,
            time_end=4.0,
            purpose="Create immediate curiosity with a counter-intuitive fact",
            key_revelation="The surprising scale or invisibility of the mechanism",
            narration="",
            visual_reveal="",
        ),
        StoryBeat(
            name="Discovery",
            time_start=4.0,
            time_end=9.0,
            purpose="Orient the viewer: what is it, where is it, why does it exist?",
            key_revelation="The physical reality and location of the mechanism",
            narration="",
            visual_reveal="",
        ),
        StoryBeat(
            name="Mechanism",
            time_start=9.0,
            time_end=17.0,
            purpose="Reveal the central mechanism step by step",
            key_revelation=mechanism[:200],
            narration="",
            visual_reveal="",
        ),
        StoryBeat(
            name="Deep Dive",
            time_start=17.0,
            time_end=25.0,
            purpose="Show the non-obvious detail that makes it actually work",
            key_revelation="The engineering insight that solves the core constraint",
            narration="",
            visual_reveal="",
        ),
        StoryBeat(
            name="Payoff",
            time_start=25.0,
            time_end=30.0,
            purpose="Resolve the hook question with a memorable takeaway",
            key_revelation="Answer to opening question + why this matters",
            narration="",
            visual_reveal="",
        ),
    ]

    topic_specific = get_topic_specific_beats(topic_slug)
    if topic_specific:
        return topic_specific

    return beats


def get_topic_specific_beats(topic_slug: str) -> list[StoryBeat] | None:
    if topic_slug == "submarine_internet_cables":
        return [
            StoryBeat(
                name="Hook",
                time_start=0.0,
                time_end=4.0,
                purpose="Create curiosity about invisible global infrastructure",
                key_revelation="Your internet crosses oceans through glass thinner than hair",
                narration="Right now, this video is traveling through a strand of glass at the bottom of the Atlantic.",
                visual_reveal="Macro shot of fiber core → pull back to ocean floor cable",
            ),
            StoryBeat(
                name="Discovery",
                time_start=4.0,
                time_end=9.0,
                purpose="Show what the cable actually is physically",
                key_revelation="It's not one wire — it's a layered sandwich of protection",
                narration="But it's not a single wire. It's a precision sandwich: steel armor, copper power, and at the center — hair-thin glass fibers.",
                visual_reveal="Cutaway from ship deck cable → cross-section revealing layers",
            ),
            StoryBeat(
                name="Mechanism",
                time_start=9.0,
                time_end=17.0,
                purpose="Explain light propagation and amplification",
                key_revelation="Light bounces inside the fiber core for thousands of kilometers",
                narration="Light doesn't travel straight — it bounces. Total internal reflection traps it in a 9-micron core. Every 80 kilometers, an erbium-doped amplifier rebuilds the signal without converting to electricity.",
                visual_reveal="Laser pulse in fiber core → EDFA repeater cutaway",
            ),
            StoryBeat(
                name="Deep Dive",
                time_start=17.0,
                time_end=25.0,
                purpose="Reveal the wavelength division multiplexing insight",
                key_revelation="80+ channels on one fiber — each a different color of infrared",
                narration="Here's the key: they don't send one signal. They send 80 simultaneously — each a slightly different infrared wavelength. One fiber becomes 80 lanes. That's how your 4K stream shares glass with a bank transfer and a billion other packets.",
                visual_reveal="WDM spectrum visualization → multiple colored pulses in single fiber",
            ),
            StoryBeat(
                name="Payoff",
                time_start=25.0,
                time_end=30.0,
                purpose="Resolve: the internet is physical, engineered, and remarkable",
                key_revelation="Every click travels through engineered glass at light speed",
                narration="So the next time you click a link — remember: your request just rode a rainbow of laser light through glass at the bottom of the ocean. That's not magic. That's engineering. Subscribe for more.",
                visual_reveal="Global cable map → landing station → your device",
            ),
        ]
    elif topic_slug == "wind_turbine_generator":
        return [
            StoryBeat(
                name="Hook",
                time_start=0.0,
                time_end=4.0,
                purpose="Contrast visible simplicity with hidden complexity",
                key_revelation="The blades are just the visible tip of a precision drivetrain",
                narration="These blades look like they just spin. But inside that nacelle? A gearbox turning 15 RPM into 1500, and a generator where magnets dance past copper at precisely the right speed.",
                visual_reveal="Blades spinning → cut into nacelle interior",
            ),
            StoryBeat(
                name="Discovery",
                time_start=4.0,
                time_end=9.0,
                purpose="Show the drivetrain architecture",
                key_revelation="Three stages: rotor → gearbox → generator",
                narration="Three stages. The rotor captures wind at 15 RPM. The gearbox multiplies it 100x. The generator converts rotation to electricity via Faraday's law — spinning magnets, stationary copper, induced current.",
                visual_reveal="Exploded view: rotor → gearbox → generator",
            ),
            StoryBeat(
                name="Mechanism",
                time_start=9.0,
                time_end=17.0,
                purpose="Explain electromagnetic induction in the generator",
                key_revelation="Changing magnetic flux induces AC current in stator windings",
                narration="As the rotor spins, its magnetic field sweeps past copper coils. That changing flux pushes electrons back and forth — 50 or 60 times per second. That's AC power, born from motion and magnetism.",
                visual_reveal="Rotor magnets passing stator coils → sine wave visualization",
            ),
            StoryBeat(
                name="Deep Dive",
                time_start=17.0,
                time_end=25.0,
                purpose="Reveal the power electronics that make grid connection possible",
                key_revelation="Wild AC → DC → Clean grid-synchronized AC",
                narration="But turbine speed varies with wind. So the wild AC gets rectified to DC, then inverted back to perfect 60Hz AC — phase-locked to the grid. That's the secret: power electronics tame the wind into utility-grade electricity.",
                visual_reveal="Rectifier → DC link → Inverter → Grid synchronization",
            ),
            StoryBeat(
                name="Payoff",
                time_start=25.0,
                time_end=30.0,
                purpose="Connect to viewer's experience",
                key_revelation="Your lights are powered by engineered wind capture",
                narration="Next time you flip a switch — some of those electrons were pushed by wind across a magnetic field, tamed by power electronics, and delivered through the grid. That's not luck. That's engineering. Subscribe for more.",
                visual_reveal="Turbine in landscape → transmission lines → home light switch",
            ),
        ]
    return None


def design_visual_reveal(topic_slug: str, mechanism: str) -> str:
    reveals = {
        "submarine_internet_cables": "The moment the fiber cross-section reveals laser light propagating — making the invisible visible",
        "wind_turbine_generator": "The rotor magnets passing stator coils, visualized as magnetic field lines inducing current — the moment motion becomes electricity",
    }
    return reveals.get(topic_slug, f"The moment the {mechanism} is revealed in action")


import json