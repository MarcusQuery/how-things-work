from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.creative.storyboard_director import Storyboard, Scene
from src.creative.visual_bible import VisualBible
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class TemporalSegment:
    time_start: float
    time_end: float
    description: str
    camera_position: str
    camera_movement: str
    subject_action: str
    mechanical_action: str
    environment_action: str
    lighting: str
    focus: str
    annotations: list[str] = field(default_factory=list)


@dataclass
class FlowPrompt:
    scene_id: str
    scene_purpose: str
    duration_seconds: float
    flow_mode: str
    reference_image_id: str
    reference_image_filename: str
    aspect_ratio: str
    target_resolution: str
    model: str
    opening_frame: str
    initial_subject_state: str
    temporal_plan: list[TemporalSegment]
    camera_spec: dict[str, str]
    lighting: str
    background_behavior: str
    visual_continuity: str
    ending_frame: str
    transition_to_next: str
    motion_restrictions: list[str]
    deformation_restrictions: list[str]
    audio_instructions: str
    flow_settings_checklist: list[str]
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_markdown(self) -> str:
        lines = [
            f"# {self.scene_id}.md — Google Flow Video Prompt",
            "",
            f"**Scene ID**: {self.scene_id}",
            f"**Scene Purpose**: {self.scene_purpose}",
            f"**Duration**: {self.duration_seconds:.1f}s (target)",
            f"**Flow Mode**: {self.flow_mode} (reference: {self.reference_image_id})",
            f"**Aspect Ratio**: {self.aspect_ratio} ({self.target_resolution})",
            f"**Model**: {self.model}",
            "",
            "## Reference Image",
            f"- **Upload**: `{self.reference_image_filename}`",
            f"- **Role**: {self.opening_frame}",
            "",
            "## Temporal Action Plan",
        ]
        for seg in self.temporal_plan:
            lines.extend([
                f"### {seg.time_start:.1f}-{seg.time_end:.1f}s — {seg.description}",
                f"- **Camera**: {seg.camera_position} | Movement: {seg.camera_movement}",
                f"- **Subject**: {seg.subject_action}",
                f"- **Mechanical**: {seg.mechanical_action}",
                f"- **Environment**: {seg.environment_action}",
                f"- **Lighting**: {seg.lighting}",
                f"- **Focus**: {seg.focus}",
            ])
            if seg.annotations:
                lines.append(f"- **Annotations**: {', '.join(seg.annotations)}")
            lines.append("")

        lines.extend([
            "## Camera Specification",
        ])
        for k, v in self.camera_spec.items():
            lines.append(f"- **{k}**: {v}")
        lines.extend([
            "",
            f"## Lighting",
            self.lighting,
            "",
            f"## Background Behavior",
            self.background_behavior,
            "",
            f"## Visual Continuity",
            self.visual_continuity,
            "",
            f"## Ending Frame",
            self.ending_frame,
            "",
            f"## Transition to Next",
            self.transition_to_next,
            "",
            "## Motion & Deformation Restrictions",
        ])
        for r in self.motion_restrictions:
            lines.append(f"- NO: {r}")
        for r in self.deformation_restrictions:
            lines.append(f"- NO: {r}")
        lines.extend([
            "",
            f"## Audio Instructions",
            self.audio_instructions,
            "",
            "## Flow Settings Checklist",
        ])
        for item in self.flow_settings_checklist:
            lines.append(f"- [ ] {item}")
        return "\n".join(lines)


def create_flow_prompts(
    settings: Settings,
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
    path_manager: PathManager,
) -> list[FlowPrompt]:
    flow_config = load_flow_config()
    model = flow_config.get("model", "veo-2")

    prompts = []
    for scene in storyboard.scenes:
        ref_id = scene.reference_images[0] if scene.reference_images else "REF-001"
        ref_filename = f"{ref_id}.png"

        if topic_slug == "submarine_internet_cables":
            prompt = create_submarine_cable_flow_prompt(scene, visual_bible, ref_id, ref_filename, model, flow_config)
        elif topic_slug == "wind_turbine_generator":
            prompt = create_wind_turbine_flow_prompt(scene, visual_bible, ref_id, ref_filename, model, flow_config)
        elif topic_slug == "led_lighting":
            prompt = create_led_lighting_flow_prompt(scene, visual_bible, ref_id, ref_filename, model, flow_config)
        else:
            prompt = create_generic_flow_prompt(scene, visual_bible, ref_id, ref_filename, model, flow_config)

        prompts.append(prompt)

    # Save
    flow_dir = path_manager.topic_flow_prompts_dir()
    flow_dir.mkdir(parents=True, exist_ok=True)

    for p in prompts:
        (flow_dir / f"{p.scene_id}.md").write_text(p.to_markdown())

    # Manifest
    manifest = {
        "topic": topic_slug,
        "generated_at": datetime.utcnow().isoformat(),
        "model": model,
        "scenes": [
            {
                "scene_id": p.scene_id,
                "ref_id": p.reference_image_id,
                "duration": p.duration_seconds,
                "flow_mode": p.flow_mode,
                "prompt_file": f"{p.scene_id}.md",
            }
            for p in prompts
        ],
    }
    path_manager.flow_manifest_path().write_text(json.dumps(manifest, indent=2))

    # Handoff checklist
    handoff = generate_handoff_checklist(prompts, flow_config)
    path_manager.topic_flow_dir().mkdir(parents=True, exist_ok=True)
    (path_manager.topic_flow_dir() / "handoff-checklist.md").write_text(handoff)

    # Generation log template
    log_template = generate_generation_log_template(prompts)
    (path_manager.topic_flow_dir() / "generation-log-template.csv").write_text(log_template)

    logger.info(f"Created {len(prompts)} Flow prompts for {topic_slug}")
    return prompts


def load_flow_config() -> dict[str, Any]:
    import yaml
    config_path = Path("config/google_flow.yaml")
    if config_path.exists():
        with open(config_path) as f:
            return yaml.safe_load(f) or {}
    return {
        "model": "veo-2",
        "supported_durations": [4, 5, 8],
        "max_resolution": "1080x1920",
        "aspect_ratio": "9:16",
        "credits_per_generation": {
            "video_4s": 15,
            "video_5s": 18,
            "video_8s": 25,
            "image": 2,
        },
        "daily_limits": {
            "video_credits": 100,
            "image_credits": 50,
        },
    }


def create_submarine_cable_flow_prompt(
    scene: Scene,
    visual_bible: VisualBible,
    ref_id: str,
    ref_filename: str,
    model: str,
    flow_config: dict,
) -> FlowPrompt:
    base = FlowPrompt(
        scene_id=scene.scene_id,
        scene_purpose=scene.narrative_purpose,
        duration_seconds=scene.duration,
        flow_mode=f"Image-to-Video (reference: {ref_id})",
        reference_image_id=ref_id,
        reference_image_filename=ref_filename,
        aspect_ratio="9:16",
        target_resolution="1080x1920",
        model=model,
        opening_frame=scene.opening_visual,
        initial_subject_state="Static reference image composition",
        temporal_plan=[],
        camera_spec=asdict(scene.camera),
        lighting=scene.camera.lighting if hasattr(scene.camera, 'lighting') else "Per VISUAL_BIBLE",
        background_behavior="Per VISUAL_BIBLE environment",
        visual_continuity="Materials, colors, geometry identical to reference image and VISUAL_BIBLE",
        ending_frame=scene.closing_visual,
        transition_to_next=scene.transition_to_next,
        motion_restrictions=[
            "Object deformation, stretching, or morphing",
            "Inconsistent lighting or color shifts",
            "Camera shake or unstable motion",
            "Extra parts appearing/disappearing",
            "Frame rate fluctuations",
        ],
        deformation_restrictions=[
            "Cable diameter changes",
            "Fiber core/cladding ratio changes",
            "Repeater housing geometry changes",
            "Water color/clarity shifts within scene",
        ],
        audio_instructions="No narration or SFX in Flow generation. All audio added in local post.",
        flow_settings_checklist=[
            f"Aspect ratio: 9:16 (1080x1920)",
            f"Duration: {scene.duration:.1f}s (closest supported: {get_closest_duration(scene.duration, flow_config)})",
            f"Reference image uploaded: {ref_filename}",
            "Model: " + model,
            "Seed: [Record for reproducibility]",
            "Camera movement: As specified in temporal plan",
            "No auto-narration or auto-SFX",
        ],
    )

    if scene.scene_id == "S01":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.0, "Establish macro fiber core",
                "Macro, 50mm, 2cm from fiber end-face", "Locked",
                "Fiber core centered, dark", "None", "Dark field, ring light on",
                "Ring light 5500K, dark field", "Core center", []),
            TemporalSegment(1.0, 2.5, "Pull back through layers",
                "Macro → wide transition", "Smooth pull-back + dolly out",
                "Layers reveal sequentially", "None", "Water appears at edges",
                "Ring → sun 30° elevation", "Rack: core → cable → water", ["Layer labels fade in/out"]),
            TemporalSegment(2.5, 4.0, "Reveal scale on ocean floor",
                "Wide, 24mm, 10m virtual", "Continue pull-back",
                "Cable on seabed, ROV distant", "Silt stirred by ROV",
                "Deep ocean 4500K, caustics", "Cable → ROV", ["Scale: cable=thumb"]),
        ]
    elif scene.scene_id == "S02":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.0, "Establish cross-section",
                "Orthographic, 30cm, side view", "Locked",
                "Full cable cross-section visible", "None", "Neutral bg",
                "Even frontal 5000K", "All layers sharp", []),
            TemporalSegment(1.0, 3.0, "Layer separation animation",
                "Same position", "Locked (subject animates)",
                "Layers peel: sheath→copper→armor→buffers→fibers", "None", "Layers separate radially",
                "Same", "All layers sharp", ["Layer labels fade in"]),
            TemporalSegment(3.0, 4.0, "Fiber bundle focus",
                "Same", "Locked",
                "Fiber bundle centers, individual fibers visible", "None", "Labels: 9µm/125µm",
                "Same", "Fiber bundle centered", ["Scale bar: 10mm"]),
            TemporalSegment(4.0, 5.0, "Hold for transition",
                "Same", "Locked",
                "Fiber bundle stable", "None", "Ready for macro zoom",
                "Same", "Fiber bundle", ["Match cut to S03"]),
        ]
    elif scene.scene_id == "S03":
        base.temporal_plan = [
            TemporalSegment(0.0, 2.0, "Laser pulse enters fiber",
                "Macro 100mm, dark field, 5cm", "Locked on fiber end",
                "1550nm pulse (blue proxy) enters core", "TIR at boundary", "Dark field",
                "Ring light 5500K + pulse self-glow", "Core center, pulse position", ["Pulse speed = c/1.5"]),
            TemporalSegment(2.0, 4.0, "Pulse travels + rack focus",
                "Same, slow dolly 10%", "Slow dolly forward + rack focus",
                "Pulse propagates, TIR visible", "None", "Fiber length revealed",
                "Same + pulse glow", "Rack: cladding → core center", ["Pulse speed consistent"]),
            TemporalSegment(4.0, 6.0, "EDFA repeater cutaway",
                "Isometric 30°, 40cm", "Cut to repeater isometric",
                "Pump laser → WDM → Erbium fiber → Gain", "Erbium glows", "Coil visible",
                "Even 5000K + erbium glow", "Erbium coil center", ["Gain: +20dB"]),
            TemporalSegment(6.0, 8.0, "Amplified pulse exits",
                "Macro 100mm, fiber exit", "Cut to macro, pull-back",
                "Amplified pulse exits, WDM hinted", "None", "Fiber continues",
                "Same", "Output core", ["WDM colors hinted"]),
        ]
    elif scene.scene_id == "S04":
        base.temporal_plan = [
            TemporalSegment(0.0, 2.0, "Single fiber → WDM split",
                "Macro 100mm, fiber centered", "Locked",
                "Pulse splits into 80 colored channels", "None", "Dark field",
                "Dark field + channel colors", "Fiber center", ["80 channels"]),
            TemporalSegment(2.0, 4.0, "Spectral analyzer view",
                "Pull back to spectrum", "Slow pull-back + rotate",
                "Spectrum: 80 peaks, channel separation", "None", "Spectrum vertical",
                "Dark field + peak colors", "Spectrum peaks", ["Channel spacing"]),
            TemporalSegment(4.0, 6.0, "Globe crane up",
                "Crane to globe 16mm", "Crane up + rotate",
                "Cable routes pulse with WDM colors", "Routes animate", "Globe centered",
                "Globe lighting", "Globe routes", ["Real cable routes (Telegeography)"]),
            TemporalSegment(6.0, 8.0, "Landing station reveal",
                "Crane down to landing", "Crane down + rotate",
                "Cable enters building", "Strain relief visible", "Landing station",
                "Indoor 5000K", "Termination frame", ["Match cut to S05"]),
        ]
    elif scene.scene_id == "S05":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.5, "Landing station termination",
                "Medium, 35mm, 3m", "Tracking along cable tray",
                "Cable enters, strain relief, armor removal", "Technician connects", "Industrial 5000K",
                "Even overhead", "Patch panel", []),
            TemporalSegment(1.5, 2.5, "Patch cord connection",
                "Macro 100mm, connector", "Locked, macro",
                "Patch cord clicks in, link light", "Link LED", "Same",
                "Same", "Connector face", ["Click + LED"]),
            TemporalSegment(2.5, 4.0, "Device screen → globe pull-back",
                "Match cut to screen, then 16mm globe", "Cut to screen → crane pull-back",
                "Video plays on screen → globe network pulses", "Globe pulses WDM colors", "Sunset globe",
                "Sunset 3500K + network glow", "Screen → globe", ["Engineered. Not magic."]),
            TemporalSegment(4.0, 5.0, "Final hold",
                "Wide, 16mm, turbine array", "Slow crane, hold",
                "Network pulses, turbines spin", "None", "Hold composition",
                "Sunset golden", "Globe + turbines", ["Hold 1s for end screen"]),
        ]

    return base


def create_wind_turbine_flow_prompt(
    scene: Scene,
    visual_bible: VisualBible,
    ref_id: str,
    ref_filename: str,
    model: str,
    flow_config: dict,
) -> FlowPrompt:
    base = FlowPrompt(
        scene_id=scene.scene_id,
        scene_purpose=scene.narrative_purpose,
        duration_seconds=scene.duration,
        flow_mode=f"Image-to-Video (reference: {ref_id})",
        reference_image_id=ref_id,
        reference_image_filename=ref_filename,
        aspect_ratio="9:16",
        target_resolution="1080x1920",
        model=model,
        opening_frame=scene.opening_visual,
        initial_subject_state="Static reference image composition",
        temporal_plan=[],
        camera_spec=asdict(scene.camera),
        lighting=scene.camera.lighting if hasattr(scene.camera, 'lighting') else "Per VISUAL_BIBLE",
        background_behavior="Per VISUAL_BIBLE environment",
        visual_continuity="Materials, colors, geometry identical to reference image and VISUAL_BIBLE",
        ending_frame=scene.closing_visual,
        transition_to_next=scene.transition_to_next,
        motion_restrictions=[
            "Object deformation, stretching, or morphing",
            "Inconsistent lighting or color shifts",
            "Camera shake or unstable motion",
            "Extra parts appearing/disappearing",
            "Frame rate fluctuations",
            "Blade rotation speed changes",
        ],
        deformation_restrictions=[
            "Blade length/taper changes",
            "Hub geometry changes",
            "Gearbox ratio visual changes",
            "Generator proportions change",
            "Tower taper/color changes",
        ],
        audio_instructions="No narration or SFX in Flow generation. All audio added in local post.",
        flow_settings_checklist=[
            f"Aspect ratio: 9:16 (1080x1920)",
            f"Duration: {scene.duration:.1f}s (closest supported: {get_closest_duration(scene.duration, flow_config)})",
            f"Reference image uploaded: {ref_filename}",
            "Model: " + model,
            "Seed: [Record for reproducibility]",
            "Camera movement: As specified in temporal plan",
            "No auto-narration or auto-SFX",
        ],
    )

    if scene.scene_id == "S01":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.5, "Establish turbine scale",
                "Low angle, 35mm, 50m", "Dolly forward 40m + slight crane",
                "Blades rotate 15 RPM", "None", "Golden hour",
                "Golden hour 3500K, 10° elev", "Blade tips → nacelle", ["15 RPM = 4s/rev"]),
            TemporalSegment(1.5, 3.0, "Approach nacelle",
                "Continue dolly + crane", "Continue dolly + crane up",
                "Blades continue 15 RPM", "Nacelle skin detail", "Same",
                "Same", "Nacelle center", ["Match cut at nacelle skin"]),
            TemporalSegment(3.0, 4.0, "Cut into nacelle",
                "Match cut to interior", "Cut to cutaway interior",
                "Nacelle skin dissolves → interior", "Drivetrain revealed", "Nacelle interior 5000K",
                "Even 5000K", "Drivetrain center", ["Match cut: exterior→interior"]),
        ]
    elif scene.scene_id == "S02":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.5, "Exploded drivetrain establish",
                "Isometric 30°, orthographic", "Slow orbit 15°",
                "Components separated", "None", "Neutral bg",
                "Even 5000K", "Gearbox center", ["Rotation arrows static"]),
            TemporalSegment(1.5, 4.0, "Assembly animation",
                "Same, orbit continues", "Orbit 3°/s + assembly",
                "Components slide together: rotor→shaft→gearbox→gen", "Gear meshing", "Same",
                "Same", "Gearbox center", ["15 RPM → 1500 RPM arrows"]),
            TemporalSegment(4.0, 5.0, "Assembled drivetrain",
                "Same", "Orbit continues",
                "Fully assembled, arrows: 15→1500→60Hz", "None", "Same",
                "Same", "Full drivetrain", ["Match cut to generator air gap"]),
        ]
    elif scene.scene_id == "S03":
        base.temporal_plan = [
            TemporalSegment(0.0, 3.0, "Magnet approaches stator tooth",
                "Macro 100mm, air gap center", "Locked",
                "Rotor magnet (N) approaches stator tooth", "Flux builds", "Dark field + ring",
                "Ring 5500K + field lines", "Air gap center", ["Flux lines #00D4FF"]),
            TemporalSegment(3.0, 4.5, "Rack focus + flux peak",
                "Same", "Rack focus: magnet→coil",
                "Flux peaks → current peak → reverses", "Current sine wave", "Same",
                "Same + field glow", "Rack: magnet→coil", ["60Hz = 16.67ms period"]),
            TemporalSegment(4.5, 7.0, "Three-phase visualization",
                "Same", "Slow orbit 10°",
                "3 magnets, 3 phases, 120° separation", "3 sine waves", "Same",
                "Same + 3 colors", "Orbit shows 3 teeth", ["120° = 5.56ms offset"]),
            TemporalSegment(7.0, 8.0, "Pull back for transition",
                "Same", "Pull back + orbit 10°",
                "Generator context revealed", "None", "Same",
                "Same", "Generator housing", ["Match cut to converter"]),
        ]
    elif scene.scene_id == "S04":
        base.temporal_plan = [
            TemporalSegment(0.0, 2.0, "Wild AC enters rectifier",
                "Cabinet cutaway, left side", "Locked",
                "Variable freq AC → rectifier", "Diodes conduct", "Even 5000K",
                "Even 5000K", "Rectifier diodes", ["Variable freq input"]),
            TemporalSegment(2.0, 4.0, "DC link smoothing",
                "Center cabinet", "Locked",
                "Rectified → capacitors → smooth DC", "Capacitors charge", "Same",
                "Same", "DC link caps", ["Smooth DC"]),
            TemporalSegment(4.0, 6.5, "IGBT PWM inversion",
                "Center-right cabinet", "Locked + PWM viz",
                "DC → IGBT switching → PWM → 60Hz sine", "PWM pattern", "Same",
                "Same + PWM viz", "IGBT modules", ["PWM freq ~10kHz"]),
            TemporalSegment(6.5, 8.0, "Grid sync & filter",
                "Right cabinet → scope", "Locked + scope overlay",
                "LCL filter → 60Hz clean → Grid sync → Green check", "Scope locks", "Same",
                "Same + scope", "Scope overlay", ["Phase lock = green ✓"]),
        ]
    elif scene.scene_id == "S05":
        base.temporal_plan = [
            TemporalSegment(0.0, 2.0, "Transmission journey",
                "16mm, tracking along lines", "Tracking along TX lines",
                "Lines → substation → distro → transformer", "None", "Day → sunset",
                "Natural day → sunset", "Lines → transformer", ["230kV → 12kV → 240V"]),
            TemporalSegment(2.0, 3.0, "Service drop → switch",
                "Macro 100mm, switch", "Locked → macro",
                "Service drop → meter → panel → switch flip", "Bulb warms", "Sunset",
                "Sunset 3500K + bulb glow", "Switch mechanism", ["Click + warm-up"]),
            TemporalSegment(3.0, 5.0, "Pull back to wind farm",
                "16mm, crane pull-back", "Crane pull-back 30m",
                "Bulb glows → pull back → turbine array at sunset", "Turbines spin", "Sunset golden",
                "Sunset 3500K + rim light", "Turbine array centered", ["Hold 1s for end screen"]),
        ]
    return base

def create_led_lighting_flow_prompt(
    scene: Scene,
    visual_bible: VisualBible,
    ref_id: str,
    ref_filename: str,
    model: str,
    flow_config: dict,
) -> FlowPrompt:
    base = FlowPrompt(
        scene_id=scene.scene_id,
        scene_purpose=scene.narrative_purpose,
        duration_seconds=scene.duration,
        flow_mode=f"Image-to-Video (reference: {ref_id})",
        reference_image_id=ref_id,
        reference_image_filename=ref_filename,
        aspect_ratio="9:16",
        target_resolution="1080x1920",
        model=model,
        opening_frame=scene.opening_visual,
        initial_subject_state="Static reference image composition",
        temporal_plan=[],
        camera_spec=asdict(scene.camera),
        lighting="Per VISUAL_BIBLE",
        background_behavior="Per VISUAL_BIBLE environment",
        visual_continuity="Materials, colors, geometry identical to reference image and VISUAL_BIBLE",
        ending_frame=scene.closing_visual,
        transition_to_next=scene.transition_to_next,
        motion_restrictions=[
            "Object deformation, stretching, or morphing",
            "Inconsistent lighting or color shifts",
            "Camera shake or unstable motion",
            "Extra parts appearing/disappearing",
            "Frame rate fluctuations",
        ],
        deformation_restrictions=[
            "Quantum well thickness changes",
            "Phosphor particle size/shape changes",
            "Photon wavelength/color changes",
            "Driver component geometry changes",
        ],
        audio_instructions="No narration or SFX in Flow generation. All audio added in local post.",
        flow_settings_checklist=[
            f"Aspect ratio: 9:16 (1080x1920)",
            f"Duration: {scene.duration:.1f}s (closest supported: {get_closest_duration(scene.duration, flow_config)})",
            f"Reference image uploaded: {ref_filename}",
            "Model: " + model,
            "Seed: [Record for reproducibility]",
            "Camera movement: As specified in temporal plan",
            "No auto-narration or auto-SFX",
        ],
    )

    if scene.scene_id == "S01":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.0, "Establish macro die surface",
                "Macro 100mm, 1mm from die", "Locked",
                "Phosphor surface, QWs faintly visible", "None", "Dark field + ring light",
                "Ring 5500K, dark field", "Phosphor surface", []),
            TemporalSegment(1.0, 2.5, "Push through layers to QWs",
                "Macro 100mm -> 200mm", "Smooth push + rack focus",
                "Layers peel: phosphor -> encapsulant -> n-GaN -> MQWs", "None", "Layers separate",
                "Ring 5500K -> QW glow", "Rack: phosphor -> QW center", ["5 QWs visible"]),
            TemporalSegment(2.5, 4.0, "Quantum recombination flash",
                "Macro 200mm, QW center", "Locked + recombination flash",
                "Electron+hole -> photon (450nm blue)", "Photon emitted", "QW glows #00D4FF",
                "Dark field + pulse glow", "Recombination zone", ["5 QWs, staggered"]),
        ]
    elif scene.scene_id == "S02":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.5, "Orthographic cross-section establish",
                "Orthographic, 5mm, side view", "Locked",
                "Full layer stack visible", "None", "Neutral bg",
                "Even frontal 5000K", "All layers sharp", []),
            TemporalSegment(1.5, 3.5, "Layer peel + carrier flow",
                "Same position", "Locked (subject animates)",
                "Layers separate: substrate->buffer->n-GaN->MQWs->p-GaN", "Electrons down (blue), holes up (red)", "Layers separate radially",
                "Even frontal 5000K + carrier glow", "MQW stack center", ["Electrons down, holes up"]),
            TemporalSegment(3.5, 5.0, "MQW stack focus",
                "Same", "Locked",
                "5 QWs centered, carrier recombination", "Recombination in wells", "Labels: 3nm wells",
                "Same", "MQW stack centered", ["Scale bar: 1um"]),
        ]
    elif scene.scene_id == "S03":
        base.temporal_plan = [
            TemporalSegment(0.0, 2.0, "Wavefunction overlap establish",
                "Macro 200mm, dark field, well center", "Locked",
                "Electron (blue) + hole (red) clouds separate", "None", "Dark field",
                "Ring 5500K + wavefunction self-glow", "Electron cloud", []),
            TemporalSegment(2.0, 4.5, "Overlap + recombination",
                "Same", "Locked + wavefunctions merge",
                "Clouds overlap -> purple -> photon emits", "Photon emits 450nm", "Photon trajectory",
                "Dark field + photon glow", "Rack: barriers -> overlap center", ["Overlap = recombination"]),
            TemporalSegment(4.5, 7.0, "5-well cascade",
                "Same", "Slow orbit 15 deg",
                "5 wells fire sequentially, staggered", "Photons funnel up", "All 5 wells visible",
                "Same + 5 glows", "Orbit shows all wells", ["Staggered = 10^19/s"]),
            TemporalSegment(7.0, 8.0, "Photon escape -> phosphor",
                "Same", "Pull back + rotate 10 deg",
                "Photons exit p-GaN, hit phosphor", "None", "Phosphor surface visible",
                "Same", "Photon exit point", ["Match cut to S04"]),
        ]
    elif scene.scene_id == "S04":
        base.temporal_plan = [
            TemporalSegment(0.0, 2.0, "Blue photons hit phosphor",
                "Macro 50mm, 30 deg, phosphor surface", "Locked",
                "Blue rays (450nm) rain on particles", "Absorption -> emission", "Particles glow yellow",
                "Ring 5500K + blue source", "Particle absorption point", ["450nm -> 550-580nm"]),
            TemporalSegment(2.0, 5.0, "Stokes shift + spectral graph",
                "Pull back + rotate 20 deg", "Slow pull-back + rotate",
                "Particles glow yellow, blue leaks", "Stokes shift viz", "Spectral graph appears",
                "Ring + blue source + graph", "Pull back: particles -> graph", ["450nm peak + 550-580nm hump"]),
            TemporalSegment(5.0, 8.0, "CCT slider + CRI",
                "Same", "Locked + graph animation",
                "CCT slider: 2700K (more yellow) -> 6500K (more blue)", "CRI bar: R9 fidelity", "Graph animates",
                "Same + graph", "Graph centered", ["2700K <-> 6500K, CRI 90+"]),
        ]
    elif scene.scene_id == "S05":
        base.temporal_plan = [
            TemporalSegment(0.0, 1.0, "Driver startup",
                "Macro 100mm, driver PCB", "Locked",
                "PFC -> flyback -> current sense", "Switching begins", "Current ramps",
                "Industrial 5000K", "Control IC", ["PFC + flyback start"]),
            TemporalSegment(1.0, 2.5, "LED bloom -> room fill",
                "Cut to LED package -> room wide", "Cut + room dolly",
                "LED blooms -> room fills 2700K", "Light spreads", "Room warm",
                "Warm 2700K + LED glow", "Lamp center", ["Driver -> LED -> room"]),
            TemporalSegment(2.5, 5.0, "Pull-back: quantum to cosmos",
                "16mm, crane through window", "Crane pull-back 10m",
                "Lamp -> room -> window -> stars", "None", "Sunset -> starlight",
                "Sunset 3500K -> starlight", "Stars centered", ["Quantum origin text"]),
        ]

    return base


def create_generic_flow_prompt(
    scene: Scene,
    visual_bible: VisualBible,
    ref_id: str,
    ref_filename: str,
    model: str,
    flow_config: dict,
) -> FlowPrompt:
    return FlowPrompt(
        scene_id=scene.scene_id,
        scene_purpose=scene.narrative_purpose,
        duration_seconds=scene.duration,
        flow_mode=f"Image-to-Video (reference: {ref_id})",
        reference_image_id=ref_id,
        reference_image_filename=ref_filename,
        aspect_ratio="9:16",
        target_resolution="1080x1920",
        model=model,
        opening_frame=scene.opening_visual,
        initial_subject_state="Static reference image",
        temporal_plan=[],
        camera_spec=asdict(scene.camera),
        lighting="Per VISUAL_BIBLE",
        background_behavior="Per VISUAL_BIBLE",
        visual_continuity="Per VISUAL_BIBLE",
        ending_frame=scene.closing_visual,
        transition_to_next=scene.transition_to_next,
        motion_restrictions=["No deformation, no color shifts, no shake"],
        deformation_restrictions=["No geometry changes"],
        audio_instructions="No audio in Flow generation",
        flow_settings_checklist=[
            f"Aspect ratio: 9:16",
            f"Duration: {scene.duration:.1f}s",
            f"Reference: {ref_filename}",
            f"Model: {model}",
            "Seed: [Record]",
        ],
    )


def get_closest_duration(target: float, flow_config: dict) -> int:
    supported = flow_config.get("supported_durations", [4, 5, 8])
    return min(supported, key=lambda x: abs(x - target))


def generate_handoff_checklist(prompts: list[FlowPrompt], flow_config: dict) -> str:
    lines = [
        "# GOOGLE FLOW HANDOFF CHECKLIST",
        "",
        f"**Generated**: {datetime.utcnow().isoformat()}",
        f"**Model**: {prompts[0].model if prompts else 'Unknown'}",
        f"**Total Scenes**: {len(prompts)}",
        f"**Estimated Credits**: {sum(flow_config.get('credits_per_generation', {}).get(f'video_{int(p.duration_seconds)}s', 20) for p in prompts)}",
        "",
        "## PRE-GENERATION SETUP",
        "- [ ] Google Flow account logged in",
        "- [ ] Correct model selected: " + (prompts[0].model if prompts else "veo-2"),
        "- [ ] Aspect ratio set to 9:16",
        "- [ ] Resolution set to 1080x1920 (or max supported)",
        "- [ ] Duration set per scene (see below)",
        "",
        "## SCENE-BY-SCENE WORKFLOW",
    ]
    for p in prompts:
        duration = get_closest_duration(p.duration_seconds, flow_config)
        credits = flow_config.get('credits_per_generation', {}).get(f'video_{duration}s', '?')
        lines.extend([
            f'',
            f'### {p.scene_id} - {p.scene_purpose} ({p.duration_seconds:.1f}s -> use {duration}s = {credits} credits)',
            f'- [ ] Open prompt: ',
            f'- [ ] Upload reference image: ',
            f'- [ ] Copy **entire prompt** from  into Flow',
            f'- [ ] Set duration to **{duration}s** (target: {p.duration_seconds:.1f}s)',
            f'- [ ] Generate',
            f'- [ ] Review: Check restrictions in prompt (no deformation, correct camera, etc.)',
            f'- [ ] If failed: Regenerate with same seed or adjust prompt',
            f'- [ ] Download best clip as: ',
            f'- [ ] Verify clip: 9:16, ~{duration}s, no major artifacts',
            f'- [ ] Log in generation log: model, seed, duration, credits used, notes',
        ])
    lines.extend([
        '',
        '## POST-GENERATION',
        '- [ ] All clips downloaded to ',
        '- [ ] Clip manifest updated: ',
        '- [ ] Generation log completed: ',
        '- [ ] Run local assembly: ',
        '',
        '## CREDIT TRACKING',
        f"Daily video credit limit: {flow_config.get('daily_limits', {}).get('video_credits', 100)}",
        f"Daily image credit limit: {flow_config.get('daily_limits', {}).get('image_credits', 50)}",
        '',
        '## TROUBLESHOOTING',
        "- If landscape output: Re-generate with stronger 'vertical 9:16' in prompt",
        "- If duration wrong: Check model's supported durations, use closest",
        "- If artifacts: Regenerate with same seed, or simplify prompt",
        "- If reference ignored: Ensure image uploaded correctly, re-paste prompt",
    ])
    return "\n".join(lines)


def generate_generation_log_template(prompts: list[FlowPrompt]) -> str:
    flow_config = load_flow_config()
    lines = [
        "scene_id,model,duration_requested,duration_generated,seed,credits_used,reference_image,generation_time,status,notes",
    ]
    for p in prompts:
        duration = get_closest_duration(p.duration_seconds, flow_config)
        credits = flow_config.get("credits_per_generation", {}).get(f"video_{duration}s", 20)
        lines.append(f"{p.scene_id},{p.model},{p.duration_seconds:.1f},{duration},, {credits},{p.reference_image_filename},,,,")
    return "\n".join(lines)


import json
from datetime import datetime
