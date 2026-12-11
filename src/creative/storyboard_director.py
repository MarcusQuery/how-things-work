from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.creative.story_director import StoryBlueprint
from src.creative.visual_bible import VisualBible
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class CameraSpec:
    position: str
    movement: str
    speed: str
    lens: str
    focus: str
    framing: str


@dataclass
class SoundCue:
    cue_id: str
    description: str
    trigger: str
    timestamp: float
    duration: float
    relative_loudness_db: float
    file_suggestion: str
    background_music: bool


@dataclass
class Scene:
    scene_id: str
    order: int
    narrative_purpose: str
    time_start: float
    time_end: float
    duration: float
    narration: str
    opening_visual: str
    main_action: str
    closing_visual: str
    camera: CameraSpec
    reference_images: list[str]
    flow_generation_method: str
    transition_to_next: str
    sound_cues: list[SoundCue] = field(default_factory=list)
    continuity_requirements: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["camera"] = asdict(self.camera)
        d["sound_cues"] = [asdict(s) for s in self.sound_cues]
        return d


@dataclass
class Storyboard:
    topic: str
    slug: str
    total_duration: float
    scene_count: int
    scenes: list[Scene]
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["generated_at"] = self.generated_at.isoformat()
        d["scenes"] = [s.to_dict() for s in self.scenes]
        return d

    def to_markdown(self) -> str:
        lines = [
            f"# STORYBOARD.md — {self.topic}",
            "",
            f"**Slug**: {self.slug}",
            f"**Total Duration**: {self.total_duration:.1f}s",
            f"**Scene Count**: {self.scene_count}",
            f"**Generated**: {self.generated_at.isoformat()}",
            "",
        ]
        for scene in self.scenes:
            lines.extend([
                f"## {scene.scene_id} — {scene.narrative_purpose}",
                f"**Time**: {scene.time_start:.1f}-{scene.time_end:.1f}s ({scene.duration:.1f}s)",
                f"**Narration**: \"{scene.narration}\"",
                f"**Opening Visual**: {scene.opening_visual}",
                f"**Main Action**: {scene.main_action}",
                f"**Closing Visual**: {scene.closing_visual}",
                "",
                "**Camera**:",
                f"- Position: {scene.camera.position}",
                f"- Movement: {scene.camera.movement}",
                f"- Speed: {scene.camera.speed}",
                f"- Lens: {scene.camera.lens}",
                f"- Focus: {scene.camera.focus}",
                f"- Framing: {scene.camera.framing}",
                "",
                f"**Reference Images**: {', '.join(scene.reference_images)}",
                f"**Flow Generation**: {scene.flow_generation_method}",
                f"**Duration**: {scene.duration:.1f}s",
                f"**Transition to Next**: {scene.transition_to_next}",
                "",
                "**Sound Cues**:",
            ])
            for cue in scene.sound_cues:
                lines.append(f"- {cue.cue_id}: {cue.description} @ {cue.timestamp:.1f}s ({cue.duration:.1f}s, {cue.relative_loudness_db}dB)")
            if scene.continuity_requirements:
                lines.extend(["", "**Continuity Requirements**:"])
                for req in scene.continuity_requirements:
                    lines.append(f"- {req}")
            lines.append("")
        return "\n".join(lines)


def create_storyboard(
    settings: Settings,
    topic_slug: str,
    story_blueprint: StoryBlueprint,
    visual_bible: VisualBible,
    technical_report: Any,
    path_manager: PathManager,
) -> Storyboard:
    topic_display = topic_slug.replace("_", " ")

    scenes = design_scenes(topic_slug, story_blueprint, visual_bible, technical_report)
    total_duration = sum(s.duration for s in scenes)

    storyboard = Storyboard(
        topic=topic_display,
        slug=topic_slug,
        total_duration=round(total_duration, 1),
        scene_count=len(scenes),
        scenes=scenes,
    )

    # Save
    creative_dir = path_manager.topic_dir() / "creative"
    creative_dir.mkdir(parents=True, exist_ok=True)
    (creative_dir / "STORYBOARD.md").write_text(storyboard.to_markdown())
    import json
    (creative_dir / "storyboard.json").write_text(json.dumps(storyboard.to_dict(), indent=2))

    # Also save scene manifest for downstream modules
    scene_manifest = {
        "topic": topic_slug,
        "total_duration": round(total_duration, 1),
        "scenes": [
            {
                "scene_id": s.scene_id,
                "duration": s.duration,
                "narration_start": s.time_start,
                "narration_end": s.time_end,
                "narration_text": s.narration,
                "reference_image_ids": s.reference_images,
                "flow_generation_method": s.flow_generation_method,
                "transition_to_next": s.transition_to_next,
            }
            for s in scenes
        ],
    }
    # Ensure script directory exists
    path_manager.topic_script_dir().mkdir(parents=True, exist_ok=True)
    path_manager.scene_manifest_path().write_text(json.dumps(scene_manifest, indent=2))

    logger.info(f"Created STORYBOARD with {len(scenes)} scenes for {topic_slug}")
    return storyboard


def design_scenes(
    topic_slug: str,
    blueprint: StoryBlueprint,
    visual_bible: VisualBible,
    technical_report: Any,
) -> list[Scene]:
    if topic_slug == "submarine_internet_cables":
        return design_submarine_cable_scenes(blueprint, visual_bible)
    elif topic_slug == "wind_turbine_generator":
        return design_wind_turbine_scenes(blueprint, visual_bible)
    elif topic_slug == "led_lighting":
        return design_led_lighting_scenes(blueprint, visual_bible)
    else:
        return design_generic_scenes(blueprint, visual_bible)


def design_submarine_cable_scenes(
    blueprint: StoryBlueprint,
    visual_bible: VisualBible,
) -> list[Scene]:
    return [
        Scene(
            scene_id="S01",
            order=1,
            narrative_purpose="Hook: Reveal the invisible global infrastructure",
            time_start=0.0,
            time_end=4.0,
            duration=4.0,
            narration="Right now, this video is traveling through a strand of glass at the bottom of the Atlantic.",
            opening_visual="Macro shot: 9-micron fiber core, laser pulse visible. Camera pulls back through layers: coating → buffer → armor → PE sheath → ocean water.",
            main_action="Continuous pull-back from macro fiber core to armored cable on ocean floor, revealing scale.",
            closing_visual="Wide shot: Cable disappearing into dark ocean, ROV in distance for scale.",
            camera=CameraSpec(
                position="Macro, 50mm equiv, 2cm from fiber end-face",
                movement="Smooth pull-back + dolly out (continuous 4s)",
                speed="Slow, steady (covers 2cm → 10m virtual distance)",
                lens="Macro → wide transition (24mm equiv at end)",
                focus="Rack from core center → cable exterior → environment",
                framing="Vertical 9:16, centered fiber → rule of thirds cable",
            ),
            reference_images=["REF-001"],
            flow_generation_method="Image-to-Video (REF-001)",
            transition_to_next="Match cut: Cable entering water → underwater cross-section",
            sound_cues=[
                SoundCue("SFX-001", "Ocean ambient + ship engine rumble", "on_visual", 0.0, 4.0, -18, "assets/sfx/ocean_deep.wav", False),
                SoundCue("BGM-001", "Subtle sub-bass drone", "at_timestamp", 0.0, 30.0, -28, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Cable color #1A1A2E consistent",
                "Steel armor glint visible at 2.5s",
                "Water clarity matches deep_ocean environment",
            ],
        ),
        Scene(
            scene_id="S02",
            order=2,
            narrative_purpose="Discovery: Reveal the cable's layered anatomy",
            time_start=4.0,
            time_end=9.0,
            duration=5.0,
            narration="But it's not a single wire. It's a precision sandwich: steel armor, copper power, and at the center — hair-thin glass fibers.",
            opening_visual="Clean orthographic cross-section of armored cable. Layers peel apart like an onion: PE sheath → copper → steel armor → buffer tubes → fiber cores.",
            main_action="Animated layer separation: each layer lifts away to reveal the next, pausing on fiber bundle.",
            closing_visual="Fiber bundle centered, individual fibers visible. Label: '9 µm core / 125 µm cladding'.",
            camera=CameraSpec(
                position="Orthographic, 30cm, side view",
                movement="Static (layer separation is subject animation)",
                speed="N/A",
                lens="Orthographic / 50mm equiv",
                focus="Deep, all layers sharp",
                framing="Vertical 9:16, cross-section 80% height, centered",
            ),
            reference_images=["REF-002"],
            flow_generation_method="Image-to-Video (REF-002) + Text-to-Video for layer animation",
            transition_to_next="Macro zoom into single fiber core (REF-002 → REF-003)",
            sound_cues=[
                SoundCue("SFX-002", "Mechanical layer separation sounds", "on_visual", 4.5, 4.5, -12, "assets/sfx/layer_peel.wav", False),
                SoundCue("SFX-003", "Subtle 'click' as fiber bundle locks center", "on_visual", 8.5, 0.5, -10, "assets/sfx/lock_click.wav", False),
            ],
            continuity_requirements=[
                "Layer colors: PE #1A1A2E, Copper #B87333, Steel #5A5A5A",
                "Fiber core/cladding ratio 1:12.5",
                "Same cable geometry as REF-001",
            ],
        ),
        Scene(
            scene_id="S03",
            order=3,
            narrative_purpose="Mechanism: Light propagation and amplification",
            time_start=9.0,
            time_end=17.0,
            duration=8.0,
            narration="Light doesn't travel straight — it bounces. Total internal reflection traps it in a 9-micron core. Every 80 kilometers, an erbium-doped amplifier rebuilds the signal without converting to electricity.",
            opening_visual="Extreme macro: Single fiber end-face. 1550nm laser pulse (visible blue proxy) enters core. Total internal reflection at core-cladding boundary.",
            main_action="1) Laser pulse enters core → TIR visualization. 2) Pulse travels 80km (time-compressed). 3) EDFA repeater cutaway: pump laser → erbium fiber → signal gain. 4) Amplified pulse exits.",
            closing_visual="Amplified pulse exits repeater, continues down fiber. WDM channels hinted (subtle color shift).",
            camera=CameraSpec(
                position="Extreme macro, dark field, ring light",
                movement="1) Locked on fiber end (0-2s). 2) Rack focus to core center + slow dolly (2-4s). 3) Cut to repeater isometric (4-6s). 4) Dolly back to fiber exit (6-8s)",
                speed="Rack focus 1.5s, dolly 2s, cut, pull-back 1s",
                lens="Macro 100mm → isometric 35mm → macro 100mm",
                focus="Rack: cladding → core center → erbium fiber → output core",
                framing="Vertical 9:16, fiber centered. Repeater: cutaway fills frame.",
            ),
            reference_images=["REF-003", "REF-004"],
            flow_generation_method="Image-to-Video (REF-003) + Image-to-Video (REF-004)",
            transition_to_next="WDM visualization: pulse splits into colored channels → map view",
            sound_cues=[
                SoundCue("SFX-004", "Laser pulse 'ping' (subtle)", "on_visual", 10.0, 0.2, -8, "assets/sfx/laser_ping.wav", False),
                SoundCue("SFX-005", "EDFA pump laser hum + gain whoosh", "on_visual", 13.0, 2.0, -14, "assets/sfx/edfa_gain.wav", False),
                SoundCue("SFX-006", "WDM channel separation chime", "on_visual", 16.5, 0.5, -10, "assets/sfx/wdm_chime.wav", False),
            ],
            continuity_requirements=[
                "Fiber core #E8E8F0, cladding #D0D0D0",
                "Laser pulse speed consistent (visual proxy for c/1.5)",
                "EDFA housing #3A3A3A, erbium fiber #E8E8FF glow",
                "Pulse never disperses or leaks into cladding",
            ],
        ),
        Scene(
            scene_id="S04",
            order=4,
            narrative_purpose="Deep Dive: Wavelength Division Multiplexing — 80 lanes on one fiber",
            time_start=17.0,
            time_end=25.0,
            duration=8.0,
            narration="Here's the key: they don't send one signal. They send 80 simultaneously — each a slightly different infrared wavelength. One fiber becomes 80 lanes. That's how your 4K stream shares glass with a bank transfer and a billion other packets.",
            opening_visual="Single fiber core. Laser pulse splits into 80 colored pulses (WDM channels). Each travels parallel without crossing.",
            main_action="Spectral visualization: spectrum analyzer view → 80 peaks. Pulse train shows channel separation. Map overlay: global traffic routes.",
            closing_visual="Global submarine cable map. Pulses travel routes. Landing station appears.",
            camera=CameraSpec(
                position="Macro fiber → spectral view → global map (3-stage)",
                movement="1) Locked macro (0-2s). 2) Pull back to spectral analyzer (2-4s). 3) Crane up to globe (4-8s).",
                speed="Slow crane, smooth transitions",
                lens="Macro 100mm → 50mm → 16mm (globe)",
                focus="Fiber → spectrum peaks → map routes",
                framing="Vertical 9:16, fiber centered → spectrum vertical → globe centered",
            ),
            reference_images=["REF-003", "REF-005"],
            flow_generation_method="Image-to-Video (REF-003) + Text-to-Video (map animation)",
            transition_to_next="Crane down from globe to landing station (REF-005)",
            sound_cues=[
                SoundCue("SFX-007", "80-channel harmonic chord (subtle)", "on_visual", 18.0, 3.0, -20, "assets/sfx/wdm_chord.wav", False),
                SoundCue("SFX-008", "Globe rotation whoosh", "on_visual", 21.0, 2.0, -15, "assets/sfx/globe_spin.wav", False),
            ],
            continuity_requirements=[
                "WDM colors distinct but harmonious",
                "Cable routes match real map (Telegeography)",
                "Landing station matches REF-005",
            ],
        ),
        Scene(
            scene_id="S05",
            order=5,
            narrative_purpose="Payoff: Connect engineering to viewer's experience",
            time_start=25.0,
            time_end=30.0,
            duration=5.0,
            narration="So the next time you click a link — remember: your request just rode a rainbow of laser light through glass at the bottom of the ocean. That's not magic. That's engineering. Subscribe for more.",
            opening_visual="Landing station: Cable enters building, termination frame, strain relief. Technician connects patch cord.",
            main_action="Patch cord connected → light pulses into local fiber → transition to user's device screen → video plays.",
            closing_visual="User's phone screen shows this video. Pull back to globe: cable network pulses with light. Text: 'Engineered. Not magic.'",
            camera=CameraSpec(
                position="Landing station medium → macro patch cord → device screen → globe pull-back",
                movement="1) Tracking shot along cable tray. 2) Macro on connector. 3) Match cut to screen. 4) Globe crane pull-back.",
                speed="Tracking 1s, macro 0.5s, crane 2s",
                lens="35mm → 100mm → 16mm",
                focus="Connector → screen text → globe network",
                framing="Vertical 9:16, vertical cable tray lines → screen centered → globe centered",
            ),
            reference_images=["REF-001", "REF-005"],
            flow_generation_method="Image-to-Video (REF-001, REF-005) + Text-to-Video (device/globe)",
            transition_to_next="End — fade to black with channel logo",
            sound_cues=[
                SoundCue("SFX-009", "Patch cord click + fiber link light", "on_visual", 25.5, 0.5, -6, "assets/sfx/connector_click.wav", False),
                SoundCue("SFX-010", "Success chime", "on_visual", 27.0, 0.5, -8, "assets/sfx/success_chime.wav", False),
                SoundCue("BGM-001", "Music swell and resolve", "at_timestamp", 25.0, 5.0, -20, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Cable color matches REF-001",
                "Globe pulses use WDM colors from S04",
                "Final frame holds 1s for end screen",
            ],
        ),
    ]




def design_led_lighting_scenes(
    blueprint: StoryBlueprint,
    visual_bible: VisualBible,
) -> list[Scene]:
    return [
        Scene(
            scene_id="S01",
            order=1,
            narrative_purpose="Hook: Reveal the quantum magic inside every light bulb",
            time_start=0.0,
            time_end=4.0,
            duration=4.0,
            narration="Right now, trillions of electrons are falling across a quantum cliff inside this bulb — and each fall emits a single photon of light.",
            opening_visual="Macro shot: LED die surface. Electrons (blue) and holes (red) flow toward the active region. Camera pushes through phosphor layer → quantum wells.",
            main_action="Electrons and holes accelerate toward InGaN quantum wells. Recombination flashes — photons born at the quantum level.",
            closing_visual="Photons escape the die, hit yellow phosphor, emerge as white light. Pull back to reveal full LED package.",
            camera=CameraSpec(
                position="Extreme macro, 100mm, 1mm from die surface",
                movement="Smooth push through layers: phosphor → encapsulant → quantum wells",
                speed="Steady 0.25mm/s virtual",
                lens="Macro 100mm → 50mm transition",
                focus="Rack: phosphor surface → quantum well plane",
                framing="Vertical 9:16, quantum well centered, phosphor above",
            ),
            reference_images=["REF-001"],
            flow_generation_method="Image-to-Video (REF-001)",
            transition_to_next="Match cut: photon leaving die → cross-section of LED package",
            sound_cues=[
                SoundCue("SFX-001", "Quantum 'pop' of photon emission (subtle)", "on_visual", 0.5, 0.1, -12, "assets/sfx/photon_pop.wav", False),
                SoundCue("BGM-001", "Subtle crystalline ambient drone", "at_timestamp", 0.0, 30.0, -28, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Photon color #00D4FF (blue) consistent",
                "Phosphor #FFD700 (YAG:Ce yellow)",
                "Quantum well layers 2-3nm thick visually distinct",
            ],
        ),
        Scene(
            scene_id="S02",
            order=2,
            narrative_purpose="Discovery: The semiconductor sandwich that makes light",
            time_start=4.0,
            time_end=9.0,
            duration=5.0,
            narration="But it's not magic. It's a precision sandwich: n-type electrons, p-type holes, and between them — quantum wells thinner than a virus where light is born.",
            opening_visual="Orthographic cross-section of LED die. Layers peel: sapphire substrate → n-GaN → InGaN/GaN MQWs (5 wells) → p-GaN → metal contact.",
            main_action="Animated layer separation: each layer lifts to reveal quantum wells. Electrons flow down, holes flow up. They meet in the wells.",
            closing_visual="Quantum wells centered. Labels: '2-3nm InGaN wells', 'GaN barriers', 'Electron-hole recombination here'.",
            camera=CameraSpec(
                position="Orthographic side view, 5mm from die edge",
                movement="Static (subject animates: layer peel + carrier flow)",
                speed="Layer peel 1.5s, carrier animation loops",
                lens="Orthographic / 50mm equivalent",
                focus="Deep, all layers sharp",
                framing="Vertical 9:16, cross-section 80% height, centered",
            ),
            reference_images=["REF-002"],
            flow_generation_method="Image-to-Video (REF-002) + Text-to-Video (carrier animation)",
            transition_to_next="Macro zoom into single quantum well (REF-002 → REF-003)",
            sound_cues=[
                SoundCue("SFX-002", "Layer separation 'click'", "on_visual", 4.5, 0.2, -10, "assets/sfx/layer_click.wav", False),
                SoundCue("SFX-003", "Carrier flow whoosh (electrons + holes)", "on_visual", 5.5, 3.0, -15, "assets/sfx/carrier_flow.wav", False),
            ],
            continuity_requirements=[
                "Layer colors: n-GaN #2D3A4A, MQWs #00D4FF, p-GaN #4A4A4A",
                "5 quantum wells visible, 2-3nm each",
                "Carrier flow direction consistent (electrons down, holes up)",
            ],
        ),
        Scene(
            scene_id="S03",
            order=3,
            narrative_purpose="Mechanism: Quantum confinement and photon birth",
            time_start=9.0,
            time_end=17.0,
            duration=8.0,
            narration="Inside each 3-nanometer well, quantum mechanics traps electrons and holes. Their wavefunctions overlap. When they recombine — bang — a blue photon is born. Billions of times per second.",
            opening_visual="Extreme macro: Single InGaN quantum well (3nm). Electron wavefunction (blue cloud) and hole wavefunction (red cloud) overlap. Recombination event: photon emitted.",
            main_action="1) Wavefunction overlap visualization. 2) Recombination event: photon emitted at bandgap energy (2.7eV → 450nm blue). 3) Photon escapes well, travels through p-GaN. 4) Multiple quantum wells firing in sequence (staggered timing).",
            closing_visual="Array of 5 quantum wells firing. Photons funnel toward surface. Label: '5 MQWs × 10¹⁹ recombinations/sec'.",
            camera=CameraSpec(
                position="Extreme macro, dark field, perpendicular to well plane",
                movement="1) Locked on well (0-2s). 2) Rack focus to wavefunction overlap (2-4s). 3) Slow orbit 15° (4-6s). 4) Pull back to show all 5 wells (6-8s).",
                speed="Orbit 3.75°/s, pull-back 1.5mm/s",
                lens="Macro 200mm (1:0.5)",
                focus="Rack: barrier → well center → adjacent well",
                framing="Vertical 9:16, well horizontal center, photon trajectory diagonal",
            ),
            reference_images=["REF-003"],
            flow_generation_method="Image-to-Video (REF-003)",
            transition_to_next="Photon exits die → phosphor layer macro (REF-004)",
            sound_cues=[
                SoundCue("SFX-004", "Photon emission chime (450nm pitch)", "on_visual", 10.0, 0.1, -8, "assets/sfx/photon_chime.wav", False),
                SoundCue("SFX-005", "MQW cascade rhythm (5 beats)", "on_visual", 13.0, 2.0, -12, "assets/sfx/mqw_rhythm.wav", False),
                SoundCue("SFX-006", "Photon escape whoosh", "on_visual", 16.0, 0.5, -10, "assets/sfx/photon_escape.wav", False),
            ],
            continuity_requirements=[
                "InGaN well #00D4FF, GaN barrier #2D3A4A",
                "Photon wavelength 450nm visualized as #00D4FF",
                "5 wells visible, staggered firing",
                "No photon leakage into barriers",
            ],
        ),
        Scene(
            scene_id="S04",
            order=4,
            narrative_purpose="Deep Dive: Phosphor conversion — blue becomes white",
            time_start=17.0,
            time_end=25.0,
            duration=8.0,
            narration="But blue alone isn't white. The secret: a yellow phosphor blanket. Blue photons hit cerium-doped yttrium aluminum garnet — each collision spawns a yellow photon. Blue + yellow = white. Tuning the mix gives warm 2700K or cool 6500K.",
            opening_visual="Macro: Blue photons (450nm) rain down on YAG:Ce phosphor layer. Each impact: blue in → yellow out (550-580nm). Stokes shift visualized.",
            main_action="1) Blue photon absorption → Ce³⁺ excitation. 2) Yellow photon emission (550-580nm). 3) Unabsorbed blue + converted yellow mix. 4) CCT slider: 2700K (more phosphor) → 6500K (less phosphor). 4) CRI visualization: R9 red fidelity.",
            closing_visual="Phosphor layer glowing uniform white. Spectral power distribution overlay: blue peak + broad yellow hump. CRI 90+ badge.",
            camera=CameraSpec(
                position="Macro 50mm, angled 30° to phosphor surface",
                movement="1) Locked (0-2s). 2) Slow pull back + rotate 20° (2-5s). 3) Rack focus: phosphor particles → spectral graph (5-8s).",
                speed="Pull back 1mm/s, rotation 6.6°/s",
                lens="Macro 50mm → 35mm (graph)",
                focus="Rack: phosphor surface → spectral distribution",
                framing="Vertical 9:16, phosphor left, graph right split",
            ),
            reference_images=["REF-004"],
            flow_generation_method="Image-to-Video (REF-004) + Text-to-Video (spectral animation)",
            transition_to_next="Photon stream exits package → bulb → room (REF-001, REF-005)",
            sound_cues=[
                SoundCue("SFX-007", "Phosphor conversion 'shimmer'", "on_visual", 18.0, 3.0, -14, "assets/sfx/phosphor_shimmer.wav", False),
                SoundCue("SFX-008", "CCT slider 'tick' (2700K→6500K)", "on_visual", 22.0, 0.2, -10, "assets/sfx/cct_tick.wav", False),
            ],
            continuity_requirements=[
                "YAG:Ce phosphor #FFD700, particle size 10-20µm visible",
                "Blue photon #00D4FF, yellow photon #FFD700",
                "Spectral graph: 450nm peak + 550-580nm broad hump",
            ],
        ),
        Scene(
            scene_id="S05",
            order=5,
            narrative_purpose="Payoff: From quantum cliff to your bedside lamp",
            time_start=25.0,
            time_end=30.0,
            duration=5.0,
            narration="Next time you flip a switch — remember: you just sent electrons tumbling down a quantum cliff, through five atom-thin traps, past a phosphor cloud, to light your room. That's not a bulb. That's quantum engineering. Subscribe for more.",
            opening_visual="LED package → driver circuit (flyback) → AC mains. Light exits package, fills room. Cut to: finger on switch.",
            main_action="1) Driver circuit animation: AC → PFC → flyback → constant current. 2) LED lights up. 3) Room fills with light. 4) Pull back: bedside lamp at 3AM. 5) Text: 'Quantum engineering. Not magic.'",
            closing_visual="Bedside lamp glow. Pull back through window → city lights → starry sky. 'Every photon has a quantum origin.'",
            camera=CameraSpec(
                position="Sequence: Driver macro → LED package → room wide → window pull-back",
                movement="1) Macro driver (0-1s). 2) Cut to package (1-2s). 3) Room wide (2-3s). 4) Crane pull-back through window (3-5s).",
                speed="Crane pull-back 3m/s virtual",
                lens="100mm → 35mm → 16mm",
                focus="Driver → package → room → stars",
                framing="Vertical 9:16, vertical lines dominate (wires, lamp, window)",
            ),
            reference_images=["REF-001", "REF-005"],
            flow_generation_method="Image-to-Video (REF-001, REF-005) + Text-to-Video (driver animation)",
            transition_to_next="End — fade to black with channel logo",
            sound_cues=[
                SoundCue("SFX-009", "Driver startup 'hum' (PFC + switching)", "on_visual", 25.2, 0.5, -12, "assets/sfx/driver_hum.wav", False),
                SoundCue("SFX-010", "LED turn-on 'bloom'", "on_visual", 26.0, 0.3, -8, "assets/sfx/led_bloom.wav", False),
                SoundCue("BGM-001", "Music resolve to major chord", "at_timestamp", 25.0, 5.0, -20, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "LED package matches REF-001",
                "Driver topology: flyback with primary-side regulation visible",
                "Final frame holds for end screen",
            ],
        ),
    ]


def design_generic_scenes(
    blueprint: StoryBlueprint,
    visual_bible: VisualBible,
) -> list[Scene]:
    return [
        Scene(
            scene_id="S01",
            order=1,
            narrative_purpose="Hook: Reveal the invisible global infrastructure",
            time_start=0.0,
            time_end=4.0,
            duration=4.0,
            narration="Right now, this video is traveling through a strand of glass at the bottom of the Atlantic.",
            opening_visual="Macro shot: 9-micron fiber core, laser pulse visible. Camera pulls back through layers: coating → buffer → armor → PE sheath → ocean water.",
            main_action="Continuous pull-back from macro fiber core to armored cable on ocean floor, revealing scale.",
            closing_visual="Wide shot: Cable disappearing into dark ocean, ROV in distance for scale.",
            camera=CameraSpec(
                position="Macro, 50mm equiv, 2cm from fiber end-face",
                movement="Smooth pull-back + dolly out (continuous 4s)",
                speed="Slow, steady (covers 2cm → 10m virtual distance)",
                lens="Macro → wide transition (24mm equiv at end)",
                focus="Rack from core center → cable exterior → environment",
                framing="Vertical 9:16, centered fiber → rule of thirds cable",
            ),
            reference_images=["REF-001"],
            flow_generation_method="Image-to-Video (REF-001)",
            transition_to_next="Match cut: Cable entering water → underwater cross-section",
            sound_cues=[
                SoundCue("SFX-001", "Ocean ambient + ship engine rumble", "on_visual", 0.0, 4.0, -18, "assets/sfx/ocean_deep.wav", False),
                SoundCue("BGM-001", "Subtle sub-bass drone", "at_timestamp", 0.0, 30.0, -28, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Cable color #1A1A2E consistent",
                "Steel armor glint visible at 2.5s",
                "Water clarity matches deep_ocean environment",
            ],
        ),
        Scene(
            scene_id="S02",
            order=2,
            narrative_purpose="Discovery: Reveal the cable's layered anatomy",
            time_start=4.0,
            time_end=9.0,
            duration=5.0,
            narration="But it's not a single wire. It's a precision sandwich: steel armor, copper power, and at the center — hair-thin glass fibers.",
            opening_visual="Clean orthographic cross-section of armored cable. Layers peel apart like an onion: PE sheath → copper → steel armor → buffer tubes → fiber cores.",
            main_action="Animated layer separation: each layer lifts away to reveal the next, pausing on fiber bundle.",
            closing_visual="Fiber bundle centered, individual fibers visible. Label: '9 µm core / 125 µm cladding'.",
            camera=CameraSpec(
                position="Side orthographic, 30cm from cross-section",
                movement="Static (layer separation is subject animation)",
                speed="N/A",
                lens="Orthographic / 50mm equiv",
                focus="Deep, all layers sharp",
                framing="Vertical 9:16, cross-section fills 80% height, centered",
            ),
            reference_images=["REF-002"],
            flow_generation_method="Image-to-Video (REF-002) + Text-to-Video for layer animation",
            transition_to_next="Macro zoom into single fiber core (REF-002 → REF-003)",
            sound_cues=[
                SoundCue("SFX-002", "Mechanical layer separation sounds", "on_visual", 4.5, 4.5, -12, "assets/sfx/layer_peel.wav", False),
                SoundCue("SFX-003", "Subtle 'click' as fiber bundle locks center", "on_visual", 8.5, 0.5, -10, "assets/sfx/lock_click.wav", False),
            ],
            continuity_requirements=[
                "Layer colors: PE #1A1A2E, Copper #B87333, Steel #5A5A5A",
                "Fiber core/cladding ratio 1:12.5",
                "Same cable geometry as REF-001",
            ],
        ),
        Scene(
            scene_id="S03",
            order=3,
            narrative_purpose="Mechanism: Light propagation and amplification",
            time_start=9.0,
            time_end=17.0,
            duration=8.0,
            narration="Light doesn't travel straight — it bounces. Total internal reflection traps it in a 9-micron core. Every 80 kilometers, an erbium-doped amplifier rebuilds the signal without converting to electricity.",
            opening_visual="Extreme macro: Single fiber end-face. 1550nm laser pulse (visible blue proxy) enters core. Total internal reflection at core-cladding boundary.",
            main_action="1) Laser pulse enters core → TIR visualization. 2) Pulse travels 80km (time-compressed). 3) EDFA repeater cutaway: pump laser → erbium fiber → signal gain. 4) Amplified pulse exits.",
            closing_visual="Amplified pulse exits repeater, continues down fiber. WDM channels hinted (subtle color shift).",
            camera=CameraSpec(
                position="Extreme macro, dark field, ring light",
                movement="1) Locked on fiber end (0-2s). 2) Rack focus to core center + slow dolly (2-4s). 3) Cut to repeater isometric (4-6s). 4) Dolly back to fiber exit (6-8s)",
                speed="Rack focus 1.5s, dolly 2s, cut, pull-back 1s",
                lens="Macro 100mm → isometric 35mm → macro 100mm",
                focus="Rack: cladding → core → erbium fiber → output core",
                framing="Vertical 9:16, fiber centered. Repeater: cutaway fills frame.",
            ),
            reference_images=["REF-003", "REF-004"],
            flow_generation_method="Image-to-Video (REF-003) + Image-to-Video (REF-004)",
            transition_to_next="WDM visualization: pulse splits into colored channels → map view",
            sound_cues=[
                SoundCue("SFX-004", "Laser pulse 'ping' (subtle)", "on_visual", 9.5, 0.2, -8, "assets/sfx/laser_ping.wav", False),
                SoundCue("SFX-005", "EDFA pump laser hum + gain whoosh", "on_visual", 13.0, 2.0, -14, "assets/sfx/edfa_gain.wav", False),
                SoundCue("SFX-006", "WDM channel separation chime", "on_visual", 16.5, 0.5, -10, "assets/sfx/wdm_chime.wav", False),
            ],
            continuity_requirements=[
                "Fiber core #E8E8F0, cladding #D0D0D0",
                "Laser pulse speed consistent (visual proxy for c/1.5)",
                "EDFA housing #3A3A3A, erbium fiber #E8E8FF glow",
                "Pulse never disperses or leaks into cladding",
            ],
        ),
        Scene(
            scene_id="S04",
            order=4,
            narrative_purpose="Deep Dive: Wavelength Division Multiplexing — 80 lanes on one fiber",
            time_start=17.0,
            time_end=25.0,
            duration=8.0,
            narration="Here's the key: they don't send one signal. They send 80 simultaneously — each a slightly different infrared wavelength. One fiber becomes 80 lanes. That's how your 4K stream shares glass with a bank transfer and a billion other packets.",
            opening_visual="Single fiber core. Laser pulse splits into 80 colored pulses (WDM channels). Each travels parallel without crossing.",
            main_action="Spectral visualization: spectrum analyzer view → 80 peaks. Pulse train shows channel separation. Map overlay: global traffic routes.",
            closing_visual="Global submarine cable map. Pulses travel routes. Landing station appears.",
            camera=CameraSpec(
                position="Macro fiber → spectral view → global map (3-stage)",
                movement="1) Locked macro (0-2s). 2) Pull back to spectral analyzer (2-4s). 3) Crane up to globe (4-8s).",
                speed="Slow crane, smooth transitions",
                lens="Macro 100mm → 50mm → 16mm (globe)",
                focus="Fiber → spectrum peaks → map routes",
                framing="Vertical 9:16, fiber centered → spectrum vertical → globe centered",
            ),
            reference_images=["REF-003", "REF-005"],
            flow_generation_method="Image-to-Video (REF-003) + Text-to-Video (map animation)",
            transition_to_next="Crane down from globe to landing station (REF-005)",
            sound_cues=[
                SoundCue("SFX-007", "80-channel harmonic chord (subtle)", "on_visual", 18.0, 3.0, -20, "assets/sfx/wdm_chord.wav", False),
                SoundCue("SFX-008", "Globe rotation whoosh", "on_visual", 21.0, 2.0, -15, "assets/sfx/globe_spin.wav", False),
            ],
            continuity_requirements=[
                "WDM colors distinct but harmonious",
                "Cable routes match real map (Telegeography)",
                "Landing station matches REF-005",
            ],
        ),
        Scene(
            scene_id="S05",
            order=5,
            narrative_purpose="Payoff: Connect engineering to viewer's experience",
            time_start=25.0,
            time_end=30.0,
            duration=5.0,
            narration="So the next time you click a link — remember: your request just rode a rainbow of laser light through glass at the bottom of the ocean. That's not magic. That's engineering. Subscribe for more.",
            opening_visual="Landing station: Cable enters building, termination frame, strain relief. Technician connects patch cord.",
            main_action="Patch cord connected → light pulses into local fiber → transition to user's device screen → video plays.",
            closing_visual="User's phone screen shows this video. Pull back to globe: cable network pulses with light. Text: 'Engineered. Not magic.'",
            camera=CameraSpec(
                position="Landing station medium → macro patch cord → device screen → globe pull-back",
                movement="1) Tracking shot along cable tray. 2) Macro on connector. 3) Match cut to screen. 4) Globe crane pull-back.",
                speed="Tracking 1s, macro 0.5s, crane 2s",
                lens="35mm → 100mm → 16mm",
                focus="Connector → screen text → globe network",
                framing="Vertical 9:16, vertical cable tray lines → screen centered → globe centered",
            ),
            reference_images=["REF-001", "REF-005"],
            flow_generation_method="Image-to-Video (REF-005) + Text-to-Video (device/globe)",
            transition_to_next="End — fade to black with channel logo",
            sound_cues=[
                SoundCue("SFX-009", "Patch cord click + fiber link light", "on_visual", 25.5, 0.5, -6, "assets/sfx/connector_click.wav", False),
                SoundCue("SFX-010", "Success chime", "on_visual", 27.0, 0.5, -8, "assets/sfx/success_chime.wav", False),
                SoundCue("BGM-001", "Music swell and resolve", "at_timestamp", 25.0, 5.0, -20, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Cable color matches REF-001",
                "Globe pulses use WDM colors from S04",
                "Final frame holds 1s for end screen",
            ],
        ),
    ]


def design_wind_turbine_scenes(
    blueprint: StoryBlueprint,
    visual_bible: VisualBible,
) -> list[Scene]:
    return [
        Scene(
            scene_id="S01",
            order=1,
            narrative_purpose="Hook: Contrast visible simplicity with hidden complexity",
            time_start=0.0,
            time_end=4.0,
            duration=4.0,
            narration="These blades look like they just spin. But inside that nacelle? A gearbox turning 15 RPM into 1500, and a generator where magnets dance past copper at precisely the right speed.",
            opening_visual="Low angle: Three 60m blades rotating at 15 RPM. Golden hour light. Camera pushes in toward nacelle.",
            main_action="Continuous dolly from blades → nacelle skin → cut into interior.",
            closing_visual="Nacelle cutaway revealed: rotor → main shaft → gearbox → generator.",
            camera=CameraSpec(
                position="Low angle, 35mm, 50m from turbine",
                movement="Dolly forward 40m over 4s, slight crane up",
                speed="Steady 10m/s virtual",
                lens="35mm → 24mm",
                focus="Blade tips → nacelle center",
                framing="Vertical 9:16, blades upper 2/3 → nacelle centered",
            ),
            reference_images=["REF-001"],
            flow_generation_method="Image-to-Video (REF-001)",
            transition_to_next="Match cut: nacelle exterior → nacelle cutaway interior",
            sound_cues=[
                SoundCue("SFX-001", "Wind through blades + distant turbine hum", "on_visual", 0.0, 4.0, -15, "assets/sfx/wind_turbine.wav", False),
                SoundCue("BGM-001", "Subtle ambient drone", "at_timestamp", 0.0, 30.0, -28, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Blade color #E0E0E0, tower #4A4A4A",
                "Rotation 15 RPM (1 rev per 4s)",
                "Golden hour lighting consistent",
            ],
        ),
        Scene(
            scene_id="S02",
            order=2,
            narrative_purpose="Discovery: Drivetrain architecture revealed",
            time_start=4.0,
            time_end=9.0,
            duration=5.0,
            narration="Three stages. The rotor captures wind at 15 RPM. The gearbox multiplies it 100x. The generator converts rotation to electricity via Faraday's law — spinning magnets, stationary copper, induced current.",
            opening_visual="Exploded isometric: Rotor → main shaft → 3-stage planetary gearbox → generator rotor/stator.",
            main_action="Components assemble: rotor locks to shaft → shaft engages gearbox sun gear → planet carrier spins → generator rotor locks.",
            closing_visual="Assembled drivetrain, arrows showing 15 RPM → 1500 RPM → electrical frequency.",
            camera=CameraSpec(
                position="Isometric, 30° elevation, 45° azimuth",
                movement="Slow orbit 15° over 5s, components animate in",
                speed="Orbit 3°/s",
                lens="50mm equiv, orthographic preferred",
                focus="Deep, all components sharp",
                framing="Vertical 9:16, drivetrain centered, rotation arrows overlay",
            ),
            reference_images=["REF-002"],
            flow_generation_method="Image-to-Video (REF-002) + Text-to-Video (assembly animation)",
            transition_to_next="Zoom into generator air gap (REF-002 → REF-003)",
            sound_cues=[
                SoundCue("SFX-002", "Gear meshing whine (rising pitch)", "on_visual", 4.5, 3.0, -14, "assets/sfx/gear_mesh.wav", False),
                SoundCue("SFX-003", "Generator electrical hum begins", "on_visual", 8.0, 2.0, -12, "assets/sfx/gen_hum.wav", False),
            ],
            continuity_requirements=[
                "Gear ratio visually 1:100 (small → large)",
                "Rotor/stator proportions consistent",
                "Shaft alignment perfect",
            ],
        ),
        Scene(
            scene_id="S03",
            order=3,
            narrative_purpose="Mechanism: Electromagnetic induction in action",
            time_start=9.0,
            time_end=17.0,
            duration=8.0,
            narration="As the rotor spins, its magnetic field sweeps past copper coils. That changing flux pushes electrons back and forth — 50 or 60 times per second. That's AC power, born from motion and magnetism.",
            opening_visual="Extreme close-up: Rotor magnets (NdFeB, #1A1A1A) passing stator teeth. Magnetic field lines visualized (animated).",
            main_action="1) Rotor magnet approaches stator tooth → flux builds. 2) Flux peaks → current peak. 3) Magnet passes → flux collapses → current reverses. 4) Sine wave visualization synchronized.",
            closing_visual="Three-phase visualization: 3 sine waves 120° apart. Frequency counter: 60 Hz.",
            camera=CameraSpec(
                position="Macro, perpendicular to air gap, 5cm",
                movement="1) Locked (0-3s). 2) Rack focus magnet→coil (3-4s). 3) Slow orbit 10° (4-8s).",
                speed="Orbit 2.5°/s",
                lens="Macro 100mm",
                focus="Rack: magnet surface → coil winding → field lines",
                framing="Vertical 9:16, air gap centered, sine wave overlay bottom",
            ),
            reference_images=["REF-003"],
            flow_generation_method="Image-to-Video (REF-003) + Text-to-Video (field lines + sine wave)",
            transition_to_next="Pull back from generator → power converter cabinet (REF-004)",
            sound_cues=[
                SoundCue("SFX-004", "60Hz electrical hum (pure tone)", "on_visual", 9.0, 8.0, -10, "assets/sfx/60hz_hum.wav", False),
                SoundCue("SFX-005", "Phase shift click (3-phase)", "on_visual", 12.0, 0.3, -15, "assets/sfx/phase_click.wav", False),
            ],
            continuity_requirements=[
                "Magnet #1A1A1A, copper #B87333, steel #707070",
                "60Hz = 16.67ms period, 3 phases 5.56ms apart",
                "Field line style consistent",
            ],
        ),
        Scene(
            scene_id="S04",
            order=4,
            narrative_purpose="Deep Dive: Power electronics tame the wild wind",
            time_start=17.0,
            time_end=25.0,
            duration=8.0,
            narration="But turbine speed varies with wind. So the wild AC gets rectified to DC, then inverted back to perfect 60Hz AC — phase-locked to the grid. That's the secret: power electronics tame the wind into utility-grade electricity.",
            opening_visual="Power converter cabinet cutaway: Rectifier → DC link (capacitors) → Inverter (IGBTs) → Filter → Grid.",
            main_action="Signal flow animation: Wild AC (variable freq) → Rectifier → Smooth DC → Inverter (PWM) → Clean 60Hz sine → Grid sync.",
            closing_visual="Grid synchronization scope: Inverter output locks to grid phase. Green checkmark.",
            camera=CameraSpec(
                position="Cutaway cabinet, isometric 30°",
                movement="Slow orbit 20°, signal flow arrows animate",
                speed="Orbit 2.5°/s",
                lens="35mm equiv, slight perspective",
                focus="Component sequence: rectifier → DC link → inverter",
                framing="Vertical 9:16, cabinet fills frame, signal overlay",
            ),
            reference_images=["REF-004"],
            flow_generation_method="Image-to-Video (REF-004) + Text-to-Video (signal flow)",
            transition_to_next="Pull back from cabinet → transmission lines → landscape (REF-001, REF-005)",
            sound_cues=[
                SoundCue("SFX-006", "Rectifier diode switching (subtle)", "on_visual", 17.5, 1.0, -18, "assets/sfx/rectifier.wav", False),
                SoundCue("SFX-007", "Inverter PWM whistle (high freq)", "on_visual", 20.0, 2.0, -20, "assets/sfx/pwm_whistle.wav", False),
                SoundCue("SFX-008", "Grid sync 'lock' tone", "on_visual", 24.0, 0.5, -8, "assets/sfx/grid_lock.wav", False),
            ],
            continuity_requirements=[
                "IGBT modules visible in inverter",
                "DC link capacitors #3A3A3A",
                "Grid sync visualization consistent style",
            ],
        ),
        Scene(
            scene_id="S05",
            order=5,
            narrative_purpose="Payoff: Connect to viewer's light switch",
            time_start=25.0,
            time_end=30.0,
            duration=5.0,
            narration="Next time you flip a switch — some of those electrons were pushed by wind across a magnetic field, tamed by power electronics, and delivered through the grid. That's not luck. That's engineering. Subscribe for more.",
            opening_visual="Transmission lines from wind farm → substation → distribution → neighborhood transformer → home service drop.",
            main_action="Camera follows lines → transformer → service panel → light switch. Finger flips switch. Bulb illuminates.",
            closing_visual="Bulb glow → pull back to wind farm at sunset. Text: 'Engineered. Not luck.'",
            camera=CameraSpec(
                position="Tracking along lines → macro switch → pull back to landscape",
                movement="1) Tracking along lines (0-2s). 2) Macro on switch (2-3s). 3) Crane pull-back to wide (3-5s).",
                speed="Tracking 1s, macro 0.5s, crane 2s",
                lens="35mm → 100mm → 16mm",
                focus="Lines → switch mechanism → turbine array",
                framing="Vertical 9:16, lines vertical → switch centered → turbines centered",
            ),
            reference_images=["REF-001", "REF-005"],
            flow_generation_method="Image-to-Video (REF-001, REF-005) + Text-to-Video (switch/bulb)",
            transition_to_next="End — fade to black with channel logo",
            sound_cues=[
                SoundCue("SFX-009", "Switch click + bulb warm-up", "on_visual", 25.5, 0.5, -6, "assets/sfx/switch_bulb.wav", False),
                SoundCue("SFX-010", "Success resolve chord", "on_visual", 27.0, 0.5, -8, "assets/sfx/success_chime.wav", False),
                SoundCue("BGM-001", "Music resolve", "at_timestamp", 25.0, 5.0, -20, "assets/music/lofi_ambient_30s.wav", True),
            ],
            continuity_requirements=[
                "Turbine array matches REF-001",
                "Sunset lighting consistent",
                "Final frame holds for end screen",
            ],
        ),
    ]


def design_generic_scenes(
    blueprint: StoryBlueprint,
    visual_bible: VisualBible,
) -> list[Scene]:
    scenes = []
    for i, beat in enumerate(blueprint.beats):
        scene = Scene(
            scene_id=f"S{i+1:02d}",
            order=i+1,
            narrative_purpose=beat.name,
            time_start=beat.time_start,
            time_end=beat.time_end,
            duration=beat.time_end - beat.time_start,
            narration=beat.narration or f"[Narration for {beat.name}]",
            opening_visual=beat.visual_reveal or f"[Opening visual for {beat.name}]",
            main_action=f"[Main action for {beat.name}]",
            closing_visual=f"[Closing visual for {beat.name}]",
            camera=CameraSpec(
                position="[Camera position]",
                movement="[Camera movement]",
                speed="[Speed]",
                lens="[Lens]",
                focus="[Focus]",
                framing="Vertical 9:16",
            ),
            reference_images=[f"REF-{i+1:03d}"],
            flow_generation_method="Image-to-Video",
            transition_to_next="hard_cut" if i < len(blueprint.beats) - 1 else "fade_to_black",
            sound_cues=[],
            continuity_requirements=[],
        )
        scenes.append(scene)
    return scenes


import json