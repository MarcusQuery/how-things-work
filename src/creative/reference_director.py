from __future__ import annotations

from dataclasses import dataclass, asdict, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

from src.config import Settings
from src.creative.visual_bible import VisualBible
from src.creative.storyboard_director import Storyboard
from src.utils import PathManager, get_logger

logger = get_logger(__name__)


@dataclass
class ImagePrompt:
    ref_id: str
    filename: str
    purpose: str
    associated_scenes: list[str]
    why_necessary: str
    subject: str
    dimensions: str
    shape_structure: str
    visible_components: list[str]
    material_appearance: str
    component_relationships: str
    viewpoint: str
    camera_angle: str
    camera_height: str
    camera_distance: str
    lens_perspective: str
    focal_point: str
    depth_of_field: str
    vertical_composition: str
    composition: str
    key_lighting: str
    fill_lighting: str
    rim_lighting: str
    environmental_conditions: str
    shadows: str
    reflections: str
    atmosphere: str
    visual_style: str
    consistency_refs: list[str]
    negative_prompt: str
    final_prompt: str = ""

    def to_markdown(self) -> str:
        import yaml
        frontmatter = {
            "ref_id": self.ref_id,
            "filename": self.filename,
            "purpose": self.purpose,
            "associated_scenes": self.associated_scenes,
            "why_necessary": self.why_necessary,
            "subject": self.subject,
            "dimensions": self.dimensions,
            "shape_structure": self.shape_structure,
            "visible_components": self.visible_components,
            "material_appearance": self.material_appearance,
            "component_relationships": self.component_relationships,
            "viewpoint": self.viewpoint,
            "camera_angle": self.camera_angle,
            "camera_height": self.camera_height,
            "camera_distance": self.camera_distance,
            "lens_perspective": self.lens_perspective,
            "focal_point": self.focal_point,
            "depth_of_field": self.depth_of_field,
            "vertical_composition": self.vertical_composition,
            "composition": self.composition,
            "key_lighting": self.key_lighting,
            "fill_lighting": self.fill_lighting,
            "rim_lighting": self.rim_lighting,
            "environmental_conditions": self.environmental_conditions,
            "shadows": self.shadows,
            "reflections": self.reflections,
            "atmosphere": self.atmosphere,
            "visual_style": self.visual_style,
            "consistency_refs": self.consistency_refs,
            "negative_prompt": self.negative_prompt,
            "final_prompt": self.final_prompt,
        }
        fm = yaml.dump(frontmatter, sort_keys=False, allow_unicode=True)
        body = super().to_markdown() if hasattr(super(), 'to_markdown') else self._markdown_body()
        return f"---\n{fm}---\n\n{body}"

    def _markdown_body(self) -> str:
        lines = [
            f"# {self.ref_id}.md — Reference Image Prompt",
            "",
            f"**Filename**: {self.filename}",
            f"**Purpose**: {self.purpose}",
            f"**Associated Scenes**: {', '.join(self.associated_scenes)}",
            f"**Why Necessary**: {self.why_necessary}",
            "",
            "## A. Image Identity",
            f"- Reference ID: {self.ref_id}",
            f"- Filename: {self.filename}",
            f"- Purpose: {self.purpose}",
            f"- Associated Scene IDs: {', '.join(self.associated_scenes)}",
            f"- Required Visual Detail: {self.why_necessary}",
            "",
            "## B. Subject Definition",
            f"- Exact Subject: {self.subject}",
            f"- Physical Dimensions/Proportions: {self.dimensions}",
            f"- Shape and Structural Characteristics: {self.shape_structure}",
            f"- Visible Components: {', '.join(self.visible_components)}",
            f"- Material Appearance: {self.material_appearance}",
            f"- Component Relationships: {self.component_relationships}",
            "",
            "## C. Viewpoint and Camera",
            f"- View Type: {self.viewpoint}",
            f"- Camera Angle: {self.camera_angle}",
            f"- Camera Height: {self.camera_height}",
            f"- Camera Distance: {self.camera_distance}",
            f"- Lens Perspective: {self.lens_perspective}",
            f"- Focal Point: {self.focal_point}",
            f"- Depth of Field: {self.depth_of_field}",
            f"- Vertical Composition: {self.vertical_composition}",
            "",
            "## D. Composition",
            f"- Composition: {self.composition}",
            "",
            "## E. Lighting and Environment",
            f"- Key Lighting: {self.key_lighting}",
            f"- Fill Lighting: {self.fill_lighting}",
            f"- Rim Lighting: {self.rim_lighting}",
            f"- Environmental Conditions: {self.environmental_conditions}",
            f"- Shadows: {self.shadows}",
            f"- Reflections: {self.reflections}",
            f"- Atmosphere: {self.atmosphere}",
            "",
            "## F. Visual Style",
            f"- Style: {self.visual_style}",
            "",
            "## G. Technical Accuracy",
            f"- Based on verified claims: {', '.join(self.consistency_refs) if self.consistency_refs else 'Visual Bible'}",
            "",
            "## H. Consistency Instructions",
            f"- Visual Bible Compliance: {', '.join(self.consistency_refs)}",
            "",
            "## I. Negative Instructions",
            f"- {self.negative_prompt}",
            "",
            "## J. Final Copyable Prompt",
            f"> {self.final_prompt}",
            "",
        ]
        return "\n".join(lines)


@dataclass
class ImageReferenceIndex:
    topic: str
    slug: str
    references: list[dict[str, Any]]
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_markdown(self) -> str:
        lines = [
            f"# IMAGE_REFERENCE_INDEX.md — {self.topic}",
            "",
            f"**Slug**: {self.slug}",
            f"**Generated**: {self.generated_at.isoformat()}",
            "",
            "## Reference Image Inventory",
            "| Ref ID | Purpose | Subject | View Type | Scenes | Status |",
            "|--------|---------|---------|-----------|--------|--------|",
        ]
        for r in self.references:
            lines.append(
                f"| {r.get('ref_id', '')} | {r.get('purpose', '')} | {r.get('subject', '')} | {r.get('view_type', '')} | {', '.join(r.get('scenes', []))} | {r.get('status', 'Required')} |"
            )
        lines.extend([
            "",
            "## Deduplication Rules",
            "- No two REFs show the same view of the same subject at the same scale",
            "- Exterior views reused across scenes via camera movement, not new REFs",
            "- Internal views are distinct REFs (cutaway ≠ macro ≠ schematic)",
            "",
            "## Composition Requirements per Ref",
        ])
        for r in self.references:
            lines.append(f"- **{r.get('ref_id', '')}**: {r.get('composition_req', 'TBD')}")
        return "\n".join(lines)


def create_image_prompts(
    settings: Settings,
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
    path_manager: PathManager,
) -> tuple[list[ImagePrompt], ImageReferenceIndex]:
    topic_display = topic_slug.replace("_", " ")

    if topic_slug == "submarine_internet_cables":
        prompts = create_submarine_cable_prompts(topic_slug, storyboard, visual_bible)
    elif topic_slug == "wind_turbine_generator":
        prompts = create_wind_turbine_prompts(topic_slug, storyboard, visual_bible)
    elif topic_slug == "led_lighting":
        prompts = create_led_lighting_prompts(topic_slug, storyboard, visual_bible)
    else:
        prompts = create_generic_prompts(topic_slug, storyboard, visual_bible)

    # Generate final copyable prompts
    for p in prompts:
        p.final_prompt = build_final_prompt(p)

    # Create index
    index = ImageReferenceIndex(
        topic=topic_display,
        slug=topic_slug,
        references=[
            {
                "ref_id": p.ref_id,
                "purpose": p.purpose,
                "subject": p.subject,
                "view_type": p.viewpoint,
                "scenes": p.associated_scenes,
                "status": "Required",
                "composition_req": p.composition,
            }
            for p in prompts
        ],
    )

    # Save
    prompts_dir = path_manager.topic_image_prompts_dir()
    prompts_dir.mkdir(parents=True, exist_ok=True)

    for p in prompts:
        (prompts_dir / p.filename).write_text(p.to_markdown())

    creative_dir = path_manager.topic_dir() / "creative"
    (creative_dir / "IMAGE_REFERENCE_INDEX.md").write_text(index.to_markdown())
    import json
    (creative_dir / "image_reference_index.json").write_text(json.dumps(asdict(index), indent=2, default=str))

    logger.info(f"Created {len(prompts)} image prompts for {topic_slug}")
    return prompts, index


def create_submarine_cable_prompts(
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
) -> list[ImagePrompt]:
    return [
        ImagePrompt(
            ref_id="REF-001",
            filename="REF-001.md",
            purpose="Establish cable at scale in its operational environment",
            associated_scenes=["S01", "S05"],
            why_necessary="Primary reference for cable exterior. Used in hook (S01) and payoff (S05). All other REFs derive geometry from this.",
            subject="Armored submarine fiber-optic cable on cable ship deck, coils being deployed",
            dimensions="Cable OD: 24mm. Coil diameter: 2.5m. Ship deck width: 15m.",
            shape_structure="Cylindrical cable, helical armor wire pattern visible, coiled on deck",
            visible_components=[
                "PE sheath (#1A1A2E, matte)",
                "Steel armor wires (#5A5A5A, helical, 16 wires)",
                "Copper conductor glimpse at cut end (#B87333)",
                "Buffer tubes (glimpsed at cut)",
            ],
            material_appearance="Salt-sprayed PE sheath, galvanized steel glint in sun, copper fresh at cuts",
            component_relationships="Armor wires wrap at ~30° helix angle. Copper conductor central. Buffer tubes in hexagonal packing around strength member.",
            viewpoint="Wide, low angle (15° up), slight off-center",
            camera_angle="Low angle, 15° elevation",
            camera_height="1.2m (deck level)",
            camera_distance="3m from nearest coil",
            lens_perspective="24mm equivalent, slight wide-angle for scale",
            focal_point="Cable coil center, leading lines to horizon",
            depth_of_field="Deep (f/8), deck to horizon sharp",
            vertical_composition="9:16, coil lower third, ocean/horizon upper 2/3",
            composition="Rule of thirds: coil at lower-left intersection. Leading lines from coil to horizon. Worker at upper-right for scale.",
            key_lighting="Direct sun 30° elevation, 45° azimuth. Hard shadows on coil.",
            fill_lighting="Sky reflection off ocean, 30% fill",
            rim_lighting="Sun glint on armor wire crests",
            environmental_conditions="Working deck, salt spray, safety yellow/black markings",
            shadows="Hard, directional from sun",
            reflections="Specular on armor wires, wet deck reflections",
            atmosphere="Industrial maritime, sense of scale and purpose",
            visual_style="Cinematic engineering documentary, 8k, photorealistic",
            consistency_refs=["VISUAL_BIBLE: cable geometry, materials, color palette"],
            negative_prompt="Cartoon, illustration, low poly, distorted proportions, missing armor wires, wrong cable diameter, people in focus, text, watermark, clutter, distorted helix angle, cartoon physics",
        ),
        ImagePrompt(
            ref_id="REF-002",
            filename="REF-002.md",
            purpose="Reveal internal cable anatomy via clean cross-section",
            associated_scenes=["S02"],
            why_necessary="Only view showing all layers in correct proportion. Orthographic eliminates perspective distortion for technical accuracy.",
            subject="Submarine cable longitudinal cross-section, clean cut through all layers",
            dimensions="Cable OD: 24mm. Core: 9µm. Cladding: 125µm. Coating: 245µm. Buffer: 2.5mm. Armor: 3mm wires. Sheath: 2mm.",
            shape_structure="Concentric cylinders cut in half. Helical armor wires shown in cross-section (dots).",
            visible_components=[
                "PE sheath (outermost)",
                "Steel armor wires (16, cross-section)",
                "Copper conductor (central, 12mm)",
                "Petroleum jelly filling",
                "Buffer tubes (6, hexagonal packing)",
                "Fiber cores (visible in buffers)",
                "Central strength member (steel, 4mm)",
            ],
            material_appearance="Clean cut faces, no deformation. Materials per VISUAL_BIBLE specs.",
            component_relationships="Concentric layers. Armor wires at 30° helix (shown as ellipse cross-sections). 6 buffers around central member.",
            viewpoint="Direct side view, perpendicular to cut plane",
            camera_angle="Orthographic / 90° to cut plane",
            camera_height="Level with cable center",
            camera_distance="30cm (fills frame)",
            lens_perspective="Orthographic / parallel projection preferred. 50mm if perspective.",
            focal_point="Cable center (copper conductor)",
            depth_of_field="Infinite (orthographic)",
            vertical_composition="9:16, cross-section 80% height, centered",
            composition="Symmetrical. Labels for each layer (thin, technical font). Scale bar: 10mm.",
            key_lighting="Even frontal, 5000K. Subtle edge highlight on cut faces.",
            fill_lighting="None needed (even lighting)",
            rim_lighting="Subtle on cut edges",
            environmental_conditions="Neutral gradient background (#2D2D2D → #1A1A1A)",
            shadows="None (flat lighting)",
            reflections="Subtle on copper cut face",
            atmosphere="Technical laboratory, precision",
            visual_style="Technical illustration, clean lines, 4k, vector-style or photoreal cutaway",
            consistency_refs=["VISUAL_BIBLE: all layer dimensions, materials, colors. REF-001 geometry"],
            negative_prompt="Perspective distortion, exploded view, missing layers, wrong proportions, decorative elements, artistic rendering, low poly, cartoon, missing labels, wrong helix angle",
        ),
        ImagePrompt(
            ref_id="REF-003",
            filename="REF-003.md",
            purpose="Show light propagation in fiber core via total internal reflection",
            associated_scenes=["S03", "S04"],
            why_necessary="Only view that makes invisible light propagation visible. Macro scale reveals core/cladding physics.",
            subject="Single optical fiber end-face and 5cm length. 1550nm laser pulse (visible blue proxy) propagating in core.",
            dimensions="Core: 9µm. Cladding: 125µm. Coating: 245µm. Visible length: 5cm.",
            shape_structure="Two concentric cylinders. Laser pulse as bright line in core. TIR at boundary visualized.",
            visible_components=[
                "Core (#E8E8F0, glowing with pulse)",
                "Cladding (#D0D0D0, transparent)",
                "Coating (#B0B0B0, matte)",
                "Laser pulse (bright #00D4FF, animated)",
                "TIR visualization (subtle glow at boundary)",
            ],
            material_appearance="Core glowing during pulse. Cladding invisible except at TIR points. Coating matte.",
            component_relationships="Core centered in cladding. Pulse travels axially. TIR at critical angle.",
            viewpoint="Extreme macro, perpendicular to fiber axis, dark field",
            camera_angle="Perpendicular to fiber, slight 5° off-axis for depth",
            camera_height="Level with fiber",
            camera_distance="5cm (macro 100mm)",
            lens_perspective="Macro 100mm, 1:1 magnification",
            focal_point="Core center, pulse position",
            depth_of_field="Shallow (f/2.8), ~1mm DOF. Pulse sharp, cladding soft.",
            vertical_composition="9:16, fiber horizontal center, pulse moving left-to-right",
            composition="Fiber centered horizontally. Pulse at 1/3 or 2/3 for rule of thirds. Dark background.",
            key_lighting="Dark field + ring light (5500K). Pulse self-illuminating.",
            fill_lighting="None (dark field)",
            rim_lighting="Ring light catch on coating edge",
            environmental_conditions="Clean macro studio, zero vibration",
            shadows="None (dark field)",
            reflections="Ring light catch on coating",
            atmosphere="Scientific visualization, high contrast",
            visual_style="Scientific macro visualization, 8k, focus-stacked, dark field",
            consistency_refs=["VISUAL_BIBLE: core/cladding ratio 1:12.5, materials, pulse color #00D4FF"],
            negative_prompt="Perspective distortion, pulse leaking into cladding, pulse dispersion, wrong core size, artistic bokeh, out of focus, motion blur, dust, scratches, cartoon, low poly",
        ),
        ImagePrompt(
            ref_id="REF-004",
            filename="REF-004.md",
            purpose="Explain EDFA repeater amplification mechanism",
            associated_scenes=["S03", "S04"],
            why_necessary="Only view showing pump laser → erbium fiber → signal gain. Cutaway reveals internal optics.",
            subject="EDFA repeater module longitudinal cutaway. Pump laser (980nm) → WDM coupler → Erbium-doped fiber (10m coil) → Signal output.",
            dimensions="Housing: 300mm L x 150mm Dia. Erbium fiber coil: 10m in 50mm dia. Pump laser: 20mm.",
            shape_structure="Cylindrical pressure housing. Internal: pump laser → coupler → erbium fiber coil (spiral) → output.",
            visible_components=[
                "Titanium housing (#3A3A3A, cutaway)",
                "980nm pump laser diode (20mm)",
                "WDM coupler (fused fiber)",
                "Erbium-doped fiber coil (10m, #E8E8FF glow)",
                "Signal input/output fibers",
                "Isolator (Faraday rotator)",
                "Temperature control (thermoelectric)",
            ],
            material_appearance="Housing brushed titanium. Erbium fiber pinkish glow when pumped. Fibers clean.",
            component_relationships="Pump laser → WDM coupler (combines pump+signal) → Erbium fiber (gain) → Output. Isolator prevents back-reflection.",
            viewpoint="Isometric cutaway, 30° elevation, 45° azimuth",
            camera_angle="Isometric, 30° elevation",
            camera_height="Slightly above housing center",
            camera_distance="40cm (fills frame)",
            lens_perspective="Isometric (orthographic preferred). 35mm if perspective.",
            focal_point="Erbium fiber coil center (glowing)",
            depth_of_field="Deep (f/8), all internals sharp",
            vertical_composition="9:16, housing vertical, coil centered",
            composition="Cutaway reveals spiral coil. Flow arrows: Pump → Coupler → Erbium → Out. Gain annotation: '+20dB'.",
            key_lighting="Even frontal 5000K. Edge highlight on cut housing. Erbium fiber self-glow (#E8E8FF).",
            fill_lighting="Even, 80% fill",
            rim_lighting="Subtle on housing cut edge",
            environmental_conditions="Clean technical, neutral background",
            shadows="Subtle, consistent with key light",
            reflections="Subtle on housing interior",
            atmosphere="Technical cutaway, precision engineering",
            visual_style="Technical cutaway illustration, clean lines, 4k, annotated",
            consistency_refs=["VISUAL_BIBLE: housing #3A3A3A, erbium glow #E8E8FF, housing geometry"],
            negative_prompt="Perspective distortion, missing components, wrong fiber path, missing isolator, decorative, cartoon, low poly, artistic rendering, missing gain annotation",
        ),
        ImagePrompt(
            ref_id="REF-005",
            filename="REF-005.md",
            purpose="Show cable termination at landing station",
            associated_scenes=["S04", "S05"],
            why_necessary="Shows where submarine cable becomes terrestrial. Completes the journey from ocean to user.",
            subject="Landing station cable termination frame. Armored cable enters building, transitions to unarmored, connects to patch panel.",
            dimensions="Cable: 24mm OD. Termination frame: 2m H x 1m W. Patch panel: 1U.",
            shape_structure="Cable enters floor → strain relief → armor removal → buffer tubes fan out → patch panel.",
            visible_components=[
                "Armored cable (from floor)",
                "Strain relief / cable clamp",
                "Armor removal point (sheath cut)",
                "Buffer tube fan-out tray",
                "Fiber patch panel (LC/SC connectors)",
                "Cable tray above",
                "Technician (for scale)",
            ],
            material_appearance="Armored cable #1A1A2E. Unarmored buffers #808080. Patch panel #1A1A1A. Technician in safety gear.",
            component_relationships="Cable → strain relief → sheath removal → buffer fan-out → individual fibers → patch cords → patch panel.",
            viewpoint="Wide environmental, slight low angle",
            camera_angle="Slight low angle (10° up), centered on termination",
            camera_height="1.5m (eye level)",
            camera_distance="3m (frame fills 60% width)",
            lens_perspective="35mm, slight perspective for depth",
            focal_point="Termination point (armor removal)",
            depth_of_field="Medium (f/4), foreground cable to back wall sharp",
            vertical_composition="9:16, cable enters bottom, rises to patch panel at top",
            composition="Vertical cable path. Technician at upper right. Cable tray lines lead eye up.",
            key_lighting="Overhead industrial 5000K. Even, minimal shadows.",
            fill_lighting="Wall bounce, 50%",
            rim_lighting="None",
            environmental_conditions="Clean industrial, raised floor visible, cable trays overhead",
            shadows="Minimal, soft",
            reflections="None",
            atmosphere="Clean industrial, precision, order",
            visual_style="Cinematic engineering documentary, 8k, photorealistic",
            consistency_refs=["VISUAL_BIBLE: cable #1A1A2E, buffers #808080, patch panel #1A1A1A"],
            negative_prompt="Cartoon, clutter, missing strain relief, wrong connector type, messy cables, people in focus, text, watermark, distorted proportions",
        ),
    ]


def create_wind_turbine_prompts(
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
) -> list[ImagePrompt]:
    return [
        ImagePrompt(
            ref_id="REF-001",
            filename="REF-001.md",
            purpose="Establish turbine at scale in landscape",
            associated_scenes=["S01", "S05"],
            why_necessary="Primary reference for turbine exterior. Used in hook and payoff. All internal REFs derive from this.",
            subject="Utility-scale wind turbine in open terrain, golden hour",
            dimensions="Rotor diameter: 120m. Tower: 100m. Blade: 60m. Nacelle: 4x3x3m.",
            shape_structure="Three-bladed rotor, tapered airfoil blades. Conical tower. Streamlined nacelle.",
            visible_components=[
                "Blades (GFRP, #E0E0E0)",
                "Hub (ductile iron, #4A4A4A)",
                "Nacelle (streamlined, white)",
                "Tower (conical steel, #4A4A4A)",
                "Ground (grass/crops)",
            ],
            material_appearance="Blades white with slight texture. Tower galvanized/painted. Golden hour warm light.",
            component_relationships="Blades bolted to hub at 120°. Hub on main shaft. Nacelle on yaw bearing atop tower.",
            viewpoint="Wide, low angle (15° up), slight off-center",
            camera_angle="Low angle, 15° elevation",
            camera_height="1.5m",
            camera_distance="80m (fills frame vertically)",
            lens_perspective="24mm equivalent, slight wide-angle",
            focal_point="Nacelle center",
            depth_of_field="Deep (f/8)",
            vertical_composition="9:16, rotor upper 2/3, tower lower 1/3",
            composition="Rule of thirds: nacelle at upper-left intersection. Blades form dynamic diagonals. Horizon at 1/3.",
            key_lighting="Golden hour sun 10° elevation, warm 3500K. Long shadows.",
            fill_lighting="Sky dome, cool blue, 30%",
            rim_lighting="Sun on blade leading edges",
            environmental_conditions="Open terrain, scattered turbines in distance, clear sky",
            shadows="Long, dramatic from low sun",
            reflections="Specular on blade leading edges",
            atmosphere="Majestic, clean energy, scale",
            visual_style="Cinematic engineering documentary, 8k, photorealistic",
            consistency_refs=["VISUAL_BIBLE: blade geometry, materials, tower taper, color palette"],
            negative_prompt="Cartoon, low poly, distorted blades, wrong rotor diameter, missing blades, people, text, watermark, cartoon physics",
        ),
        ImagePrompt(
            ref_id="REF-002",
            filename="REF-002.md",
            purpose="Reveal complete drivetrain architecture",
            associated_scenes=["S02"],
            why_necessary="Only view showing full drivetrain: rotor → shaft → gearbox → generator. Exploded for clarity.",
            subject="Nacelle cutaway: Rotor → main shaft → 3-stage planetary gearbox → generator",
            dimensions="Rotor: 120m dia. Shaft: 400mm x 3m. Gearbox: 2x1x1m. Generator: 1.5m dia.",
            shape_structure="Exploded isometric. Components separated along axis. Rotation arrows.",
            visible_components=[
                "Rotor/hub assembly",
                "Main shaft (forged steel)",
                "3-stage planetary gearbox (sun/planet/ring)",
                "Generator rotor (magnets)",
                "Generator stator (copper windings)",
                "Bearings (main, gearbox, generator)",
                "Brake disk (on high-speed shaft)",
            ],
            material_appearance="Per VISUAL_BIBLE. Gear teeth visible. Magnets #1A1A1A. Copper #B87333.",
            component_relationships="Rotor → shaft → gearbox input → gearbox output (100x) → generator rotor. Brake on high-speed shaft.",
            viewpoint="Exploded isometric, 30° elevation, 45° azimuth",
            camera_angle="Isometric, 30° elevation",
            camera_height="Component center",
            camera_distance="Fills frame",
            lens_perspective="Orthographic preferred. 50mm if perspective.",
            focal_point="Gearbox center (ratio visualization)",
            depth_of_field="Infinite (orthographic)",
            vertical_composition="9:16, drivetrain vertical, centered",
            composition="Symmetrical vertical stack. Rotation arrows: 15 RPM → 1500 RPM → 60Hz. Gear ratio labels.",
            key_lighting="Even frontal 5000K. Edge highlights on cut faces.",
            fill_lighting="Even, 80%",
            rim_lighting="Subtle on cut edges",
            environmental_conditions="Neutral technical background",
            shadows="Subtle, consistent",
            reflections="Subtle on machined surfaces",
            atmosphere="Technical precision, clarity",
            visual_style="Technical exploded illustration, clean lines, 4k, annotated",
            consistency_refs=["VISUAL_BIBLE: gear ratio 1:100, component proportions, materials"],
            negative_prompt="Perspective distortion, missing stages, wrong gear ratio, missing brake, cartoon, low poly, artistic rendering, missing labels",
        ),
        ImagePrompt(
            ref_id="REF-003",
            filename="REF-003.md",
            purpose="Show electromagnetic induction at air gap",
            associated_scenes=["S03"],
            why_necessary="Only view showing rotor magnets passing stator teeth with field visualization. The moment motion becomes electricity.",
            subject="Generator air gap macro: Rotor magnets (NdFeB) passing stator teeth. Magnetic field lines animated.",
            dimensions="Air gap: 5-10mm. Magnet: 30x20x10mm. Stator tooth: 15mm wide. 3-phase, 4-pole.",
            shape_structure="Cylindrical section. Rotor magnets (N/S alternating). Stator teeth with copper windings.",
            visible_components=[
                "Rotor magnets (NdFeB, #1A1A1A, N/S labeled)",
                "Stator teeth (electrical steel, #707070)",
                "Copper windings in slots (#B87333)",
                "Magnetic field lines (animated, #00D4FF)",
                "Sine wave overlay (3-phase, 120°)",
            ],
            material_appearance="Magnets glossy black. Steel laminations matte. Copper enamel. Field lines glowing #00D4FF.",
            component_relationships="Rotor magnet N → stator tooth → flux peak → current peak. 120° phase separation.",
            viewpoint="Extreme macro, perpendicular to air gap",
            camera_angle="Perpendicular to air gap, 90°",
            camera_height="Air gap center",
            camera_distance="5cm (macro 100mm)",
            lens_perspective="Macro 100mm, 1:1",
            focal_point="Air gap center (magnet face to stator tooth)",
            depth_of_field="Shallow (f/2.8), ~2mm DOF",
            vertical_composition="9:16, air gap horizontal center, sine wave overlay bottom",
            composition="Air gap centered. Magnet approaching tooth at 1/3. Sine wave bottom 20%.",
            key_lighting="Dark field + ring light 5500K. Field lines self-illuminating.",
            fill_lighting="None (dark field)",
            rim_lighting="Ring catch on magnet edges",
            environmental_conditions="Clean macro studio, zero vibration",
            shadows="None (dark field)",
            reflections="Ring catch on magnet edges",
            atmosphere="Scientific macro, high contrast, precision",
            visual_style="Scientific macro visualization, 8k, focus-stacked, dark field",
            consistency_refs=["VISUAL_BIBLE: 60Hz, 3-phase 120°, magnet #1A1A1A, copper #B87333"],
            negative_prompt="Perspective distortion, wrong pole count, missing phases, field line errors, cartoon, out of focus, artistic bokeh",
        ),
        ImagePrompt(
            ref_id="REF-004",
            filename="REF-004.md",
            purpose="Show power converter signal flow",
            associated_scenes=["S04"],
            why_necessary="Only view showing wild AC → DC → clean AC signal flow. The secret to grid compatibility.",
            subject="Power converter cabinet cutaway: Rectifier → DC link → Inverter → Filter → Grid",
            dimensions="Cabinet: 2x1x0.5m. IGBT modules: 100mm. Capacitors: 50mm. Filter: 300mm.",
            shape_structure="Cabinet cutaway. Signal flow left-to-right: Rectifier → DC link caps → IGBT inverter → LCL filter → Output.",
            visible_components=[
                "3-phase rectifier (diodes)",
                "DC link capacitors (electrolytic, #3A3A3A)",
                "IGBT inverter modules (6-pack)",
                "LCL filter (inductors + capacitors)",
                "Grid synchronization relay",
                "Control board (DSP/FPGA)",
                "Cooling (heatsinks + fans)",
            ],
            material_appearance="Cabinet #1A1A1A. Capacitors #3A3A3A. IGBTs #1A1A1A. Inductors #707070. Busbars #B87333.",
            component_relationships="Wild AC (variable freq) → Rectifier → DC link (smooth) → IGBT PWM → Clean 60Hz → LCL filter → Grid sync.",
            viewpoint="Cutaway cabinet, slight isometric 20°",
            camera_angle="Slight isometric, 20° elevation",
            camera_height="Cabinet center",
            camera_distance="Fills frame",
            lens_perspective="Slight perspective, 35mm",
            focal_point="IGBT inverter modules (center)",
            depth_of_field="Medium (f/4)",
            vertical_composition="9:16, cabinet vertical, signal flow left-to-right",
            composition="Left-to-right flow. Signal overlay: Wild AC → Rectifier → DC → IGBT PWM → 60Hz sine → Grid sync scope. Green checkmark.",
            key_lighting="Even 5000K. Highlights on busbars.",
            fill_lighting="Even, 70%",
            rim_lighting="Subtle on cut edges",
            environmental_conditions="Clean technical",
            shadows="Subtle",
            reflections="Busbar highlights",
            atmosphere="Technical precision, signal flow clarity",
            visual_style="Technical cutaway, clean lines, 4k, annotated signal flow",
            consistency_refs=["VISUAL_BIBLE: IGBTs, capacitors, signal flow, grid sync visualization"],
            negative_prompt="Perspective distortion, missing stages, wrong topology, missing filter, cartoon, low poly, artistic, missing sync visualization",
        ),
        ImagePrompt(
            ref_id="REF-005",
            filename="REF-005.md",
            purpose="Show grid connection to home",
            associated_scenes=["S05"],
            why_necessary="Completes the journey: wind farm → transmission → distribution → home switch.",
            subject="Transmission lines → substation → distribution → neighborhood transformer → home service drop → light switch",
            dimensions="Transmission towers: 40m. Distribution poles: 12m. Transformer: 1m. Service drop: 20m.",
            shape_structure="Sequence: Transmission (HV) → Substation → Distribution (MV) → Pole transformer → Service drop → Meter → Panel → Switch → Bulb.",
            visible_components=[
                "Transmission lines (3-phase, 230kV+)",
                "Substation (transformers, breakers)",
                "Distribution lines (3-phase, 12kV)",
                "Pole transformer (cylinder, 1m)",
                "Service drop (triplex)",
                "Meter + panel",
                "Light switch + bulb (close-up)",
            ],
            material_appearance="Transmission: steel towers. Distribution: wood poles. Transformer: gray cylinder. Switch: white plastic. Bulb: warm glow.",
            component_relationships="Wind farm → TX lines → Substation → Distro → Transformer → Service → Panel → Switch → Bulb.",
            viewpoint="Sequence: Wide TX → Substation → Distro → Pole → Switch macro → Landscape pull-back",
            camera_angle="Sequence varies: Wide → Medium → Macro → Wide",
            camera_height="Varies",
            camera_distance="Varies",
            lens_perspective="Varies: 16mm → 35mm → 100mm → 16mm",
            focal_point="Varies: Lines → Transformer → Switch → Turbine array",
            depth_of_field="Varies: Deep → Medium → Shallow → Deep",
            vertical_composition="9:16 throughout. Vertical lines dominate.",
            composition="Vertical lines dominate (lines, poles, switch). Final pull-back centers turbine array.",
            key_lighting="Sequence: Day → Day → Day → Sunset",
            fill_lighting="Natural",
            rim_lighting="Sunset rim on final pull-back",
            environmental_conditions="Realistic progression",
            shadows="Natural",
            reflections="Natural",
            atmosphere="Journey completion, satisfaction",
            visual_style="Cinematic documentary, 8k, photorealistic",
            consistency_refs=["VISUAL_BIBLE: Turbine array matches REF-001, sunset lighting, color palette"],
            negative_prompt="Cartoon, missing stages, wrong voltages, missing transformer, artistic, wrong switch type, cartoon physics",
        ),
    ]


def create_led_lighting_prompts(
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
) -> list[ImagePrompt]:
    return [
        ImagePrompt(
            ref_id="REF-001",
            filename="REF-001.md",
            purpose="Establish LED die at quantum scale — the photon birthplace",
            associated_scenes=["S01", "S05"],
            why_necessary="Primary reference for LED die. Shows quantum wells, phosphor, package. Used in hook (S01) and payoff (S05).",
            subject="LED die extreme macro: InGaN/GaN multiple quantum wells, phosphor layer, package outline",
            dimensions="Die: 1x1mm. QWs: 5 × 3nm. Phosphor: 50µm. Package: 3.5x3.5mm.",
            shape_structure="Planar die. 5 QWs as horizontal lines. Phosphor dome. Rectangular package.",
            visible_components=[
                "Sapphire substrate (transparent)",
                "n-GaN layer (#2D3A4A)",
                "5× InGaN/GaN MQWs (#00D4FF, 3nm each)",
                "p-GaN layer (#4A4A4A)",
                "YAG:Ce phosphor dome (#FFD700)",
                "Metal contacts (anode/cathode)",
                "Package leads",
            ],
            material_appearance="QWs glowing #00D4FF during recombination. Phosphor #FFD700. Contacts reflective.",
            component_relationships="Substrate → n-GaN → 5×(InGaN well + GaN barrier) → p-GaN → contact. Phosphor covers die.",
            viewpoint="Angled macro, 30° off-axis, showing layer stack depth",
            camera_angle="30° elevation, slight off-axis for 3D layer visibility",
            camera_height="1mm above die surface",
            camera_distance="2mm (macro 100mm)",
            lens_perspective="Macro 100mm, 1:1, slight perspective for depth",
            focal_point="Central quantum well (middle of 5)",
            depth_of_field="Shallow (f/2.8), ~0.5mm DOF. Wells sharp, substrate soft.",
            vertical_composition="9:16, layer stack vertical, phosphor dome top 1/3",
            composition="Rule of thirds: QW stack left third, phosphor center, leads right. Leading lines from contacts to QWs.",
            key_lighting="Dark field + ring light (5500K). QW self-glow #00D4FF. Phosphor catch #FFD700.",
            fill_lighting="None (dark field)",
            rim_lighting="Ring catch on phosphor dome edge",
            environmental_conditions="Clean macro studio, anti-vibration table",
            shadows="None (dark field)",
            reflections="Ring catch on phosphor, contact reflections",
            atmosphere="Scientific macro, high contrast, quantum scale",
            visual_style="Scientific macro visualization, 8k, focus-stacked, dark field",
            consistency_refs=["VISUAL_BIBLE: MQW stack, phosphor, package geometry, materials"],
            negative_prompt="Perspective distortion, missing QWs, wrong layer order, artistic bokeh, out of focus, cartoon, low poly",
        ),
        ImagePrompt(
            ref_id="REF-002",
            filename="REF-002.md",
            purpose="Reveal LED layer stack and carrier flow — the semiconductor sandwich",
            associated_scenes=["S02"],
            why_necessary="Only view showing full layer stack with carrier flow. Orthographic eliminates perspective for technical accuracy.",
            subject="LED die orthographic cross-section. All layers labeled. Electron/hole flow arrows.",
            dimensions="Die: 1mm × 1mm × 10µm active region. Substrate: 400µm sapphire.",
            shape_structure="Planar layers. Sapphire → buffer → n-GaN → 5×(InGaN/GaN) → p-GaN → contact.",
            visible_components=[
                "Sapphire substrate (400µm, transparent)",
                "GaN buffer layer",
                "n-GaN (2-3µm, #2D3A4A)",
                "5× InGaN QWs (3nm, #00D4FF) + GaN barriers (10nm, #2D3A4A)",
                "p-GaN (0.2µm, #4A4A4A)",
                "ITO contact (transparent)",
                "Metal anode/cathode pads",
            ],
            material_appearance="Clean layer boundaries. QWs distinct. Carrier flow arrows: electrons down (blue), holes up (red).",
            component_relationships="Electrons injected from n-side → QWs. Holes injected from p-side → QWs. Recombination in wells.",
            viewpoint="Orthographic side view, perpendicular to layers",
            camera_angle="90° to layer plane (orthographic)",
            camera_height="Level with active region",
            camera_distance="5mm (fills frame)",
            lens_perspective="Orthographic / parallel projection preferred",
            focal_point="MQW stack center",
            depth_of_field="Infinite (orthographic)",
            vertical_composition="9:16, cross-section 85% height, centered",
            composition="Symmetrical layer stack. Labels for each layer (thin technical font). Carrier flow arrows. Scale bar: 1µm.",
            key_lighting="Even frontal 5000K. Subtle edge highlight on layer boundaries.",
            fill_lighting="Even, 80%",
            rim_lighting="Subtle on layer edges",
            environmental_conditions="Neutral gradient background (#2D3A4A → #1A1A2E)",
            shadows="None (flat orthographic lighting)",
            reflections="Subtle on ITO/contact surfaces",
            atmosphere="Technical laboratory, precision, clarity",
            visual_style="Technical illustration, clean lines, 4k, annotated, vector-style",
            consistency_refs=["VISUAL_BIBLE: layer stack, carrier flow, MQW count, materials"],
            negative_prompt="Perspective distortion, missing layers, wrong carrier direction, cartoon, artistic rendering, low poly, missing labels",
        ),
        ImagePrompt(
            ref_id="REF-003",
            filename="REF-003.md",
            purpose="Show quantum wavefunction overlap and photon emission in a single well",
            associated_scenes=["S03"],
            why_necessary="Only view visualizing quantum mechanics of recombination. Wavefunctions, photon birth, bandgap energy.",
            subject="Single InGaN quantum well (3nm) extreme macro. Electron/hole wavefunctions, recombination event, photon.",
            dimensions="Well: 3nm InGaN. Barriers: 10nm GaN. Visible: 20nm wide × 10nm deep.",
            shape_structure="Rectangular well. Electron wavefunction (blue cloud) + hole wavefunction (red cloud). Overlap region = recombination zone.",
            visible_components=[
                "InGaN well (#00D4FF, glowing during recombination)",
                "GaN barriers (#2D3A4A, left/right)",
                "Electron wavefunction (blue probability cloud)",
                "Hole wavefunction (red probability cloud)",
                "Overlap region (purple, recombination zone)",
                "Emitted photon (#00D4FF, animated trajectory)",
                "Band diagram overlay (Ec, Ev, Ef)",
            ],
            material_appearance="Well glowing during recombination. Wavefunctions semi-transparent. Photon bright #00D4FF.",
            component_relationships="Electron + hole → overlap → recombination → photon (450nm). Bandgap = 2.7eV.",
            viewpoint="Extreme macro, perpendicular to well plane, dark field",
            camera_angle="Perpendicular to well plane, slight 5° for depth",
            camera_height="Level with well center",
            camera_distance="20nm (macro 200mm equivalent)",
            lens_perspective="Macro 200mm (1:0.5), extreme magnification",
            focal_point="Wavefunction overlap center (recombination zone)",
            depth_of_field="Ultra-shallow (f/1.8), ~5nm DOF. Overlap sharp, barriers soft.",
            vertical_composition="9:16, well horizontal, photon trajectory diagonal up-right",
            composition="Well centered horizontally. Overlap at 1/3. Band diagram overlay top. Photon exits right.",
            key_lighting="Dark field + dual side accents (5500K). Wavefunctions self-illuminating. Photon bright.",
            fill_lighting="None (dark field)",
            rim_lighting="Accent on barrier edges",
            environmental_conditions="Zero vibration, temperature stabilized macro stage",
            shadows="None (dark field)",
            reflections="None",
            atmosphere="Quantum visualization, high contrast, precision",
            visual_style="Quantum scientific visualization, 8k, focus-stacked, animated wavefunctions",
            consistency_refs=["VISUAL_BIBLE: 3nm well, 450nm photon, 2.7eV bandgap, wavefunction style"],
            negative_prompt="Perspective distortion, wavefunction errors, photon in barrier, wrong bandgap, cartoon, out of focus, artistic rendering",
        ),
        ImagePrompt(
            ref_id="REF-004",
            filename="REF-004.md",
            purpose="Show phosphor conversion — blue photons become white light",
            associated_scenes=["S04"],
            why_necessary="Only view showing Stokes shift: blue in, yellow out. Particle-level phosphor conversion.",
            subject="YAG:Ce phosphor layer macro. Blue photons (450nm) incident. Yellow photons (550-580nm) emitted. CCT slider.",
            dimensions="Phosphor layer: 50µm thick. Particles: 10-20µm. Blue: 450nm. Yellow: 550-580nm.",
            shape_structure="Phosphor particles (spherical, 10-20µm) in silicone matrix. Blue rays in → yellow rays out (isotropic).",
            visible_components=[
                "YAG:Ce particles (#FFD700, 10-20µm, semi-transparent)",
                "Silicone matrix (transparent)",
                "Blue photons (450nm, #00D4FF, directional rays)",
                "Yellow photons (550-580nm, #FFD700, isotropic)",
                "Unabsorbed blue leakage",
                "Spectral graph overlay (450nm peak + 550-580nm hump)",
                "CCT slider: 2700K ↔ 6500K",
            ],
            material_appearance="Particles glowing yellow when hit. Blue rays visible entering. Yellow rays diffuse out.",
            component_relationships="Blue photon → Ce³⁺ excitation → yellow photon (Stokes shift). Unabsorbed blue + yellow = white.",
            viewpoint="Macro 50mm, 30° angle to surface, showing particle depth",
            camera_angle="30° elevation, perpendicular to phosphor plane",
            camera_height="50µm above phosphor surface",
            camera_distance="2mm (macro 50mm)",
            lens_perspective="Macro 50mm, 1:1, slight perspective for particle depth",
            focal_point="Phosphor particle at absorption point",
            depth_of_field="Medium (f/4), ~20µm DOF. Particles sharp, matrix soft.",
            vertical_composition="9:16, phosphor left 60%, spectral graph right 40%",
            composition="Phosphor particles fill left. Blue→yellow conversion at center. Spectral graph right with CCT slider.",
            key_lighting="Ring light 5500K + directional blue source (simulated). Particle self-glow yellow.",
            fill_lighting="Ring light, 50%",
            rim_lighting="Catch on particle edges",
            environmental_conditions="Clean macro, controlled blue illumination",
            shadows="Soft, from directional blue source",
            reflections="Blue source reflection on particles",
            atmosphere="Scientific conversion visualization, particle-level detail",
            visual_style="Scientific macro + data visualization hybrid, 8k, annotated",
            consistency_refs=["VISUAL_BIBLE: YAG:Ce #FFD700, 450nm→550-580nm, CCT range, spectral shape"],
            negative_prompt="Perspective distortion, wrong Stokes shift, missing spectral peaks, wrong CCT direction, cartoon, artistic",
        ),
        ImagePrompt(
            ref_id="REF-005",
            filename="REF-005.md",
            purpose="Show driver electronics and room-scale illumination — from quantum to home",
            associated_scenes=["S05"],
            why_necessary="Completes the journey: driver circuit → LED package → room illumination. Full system view.",
            subject="Flyback driver + LED package → room illumination. AC mains → PFC → flyback → constant current → LED → room.",
            dimensions="Driver: 50×30×20mm. LED: 3.5mm. Room: 3×4m. Lamp: 20cm.",
            shape_structure="Left: flyback transformer, PFC inductor, control IC. Center: LED package. Right: room with lamp.",
            visible_components=[
                "Flyback transformer (ferrite core, windings)",
                "PFC inductor + MOSFET",
                "Control IC (primary-side regulation)",
                "Output capacitor + sense resistor",
                "LED package (from REF-001)",
                "Room: bedside lamp, warm 2700K glow",
                "Window → night sky (final pull-back)",
            ],
            material_appearance="Driver: industrial green PCB, copper windings. LED: REF-001 match. Room: warm 2700K, cozy.",
            component_relationships="AC → PFC → flyback → constant current → LED. Light fills room. Pull-back through window.",
            viewpoint="Sequence: driver macro → LED package → room wide → window pull-back",
            camera_angle="Sequence: macro (driver) → medium (package) → wide (room) → 16mm (pull-back)",
            camera_height="Varies: macro 5mm → eye level 1.5m → crane 3m",
            camera_distance="Varies: 5mm → 50mm → 2m → 10m",
            lens_perspective="Varies: 100mm → 35mm → 16mm",
            focal_point="Varies: driver IC → LED die → lamp switch → stars",
            depth_of_field="Varies: shallow (driver) → medium (package) → deep (room)",
            vertical_composition="9:16 throughout. Vertical lines: wires, lamp, window frame.",
            composition="Sequence: driver left → package center → lamp right. Final: stars centered.",
            key_lighting="Sequence: industrial 5000K → package glow → warm 2700K → starlight",
            fill_lighting="Natural per scene",
            rim_lighting="Sunset rim on final pull-back",
            environmental_conditions="Realistic indoor → night exterior",
            shadows="Natural per scene",
            reflections="Natural",
            atmosphere="Journey completion, quantum-to-macro scale",
            visual_style="Cinematic documentary sequence, 8k, photorealistic",
            consistency_refs=["VISUAL_BIBLE: LED package matches REF-001, driver topology, 2700K room, color palette"],
            negative_prompt="Cartoon, missing driver stages, wrong topology, wrong CCT, artistic, missing pull-back, cartoon physics",
        ),
    ]


def create_generic_prompts(
    topic_slug: str,
    storyboard: Storyboard,
    visual_bible: VisualBible,
) -> list[ImagePrompt]:
    prompts = []
    for i, scene in enumerate(storyboard.scenes):
        for ref_id in scene.reference_images:
            p = ImagePrompt(
                ref_id=ref_id,
                filename=f"{ref_id}.md",
                purpose=f"Reference for {scene.scene_id}",
                associated_scenes=[scene.scene_id],
                why_necessary="Generic reference",
                subject=f"{topic_slug.replace('_', ' ')} view for {scene.scene_id}",
                dimensions="[Dimensions]",
                shape_structure="[Structure]",
                visible_components=["[Components]"],
                material_appearance="[Materials]",
                component_relationships="[Relationships]",
                viewpoint="[Viewpoint]",
                camera_angle="[Angle]",
                camera_height="[Height]",
                camera_distance="[Distance]",
                lens_perspective="[Lens]",
                focal_point="[Focus]",
                depth_of_field="[DOF]",
                vertical_composition="9:16",
                composition="[Composition]",
                key_lighting="[Key Light]",
                fill_lighting="[Fill]",
                rim_lighting="[Rim]",
                environmental_conditions="[Environment]",
                shadows="[Shadows]",
                reflections="[Reflections]",
                atmosphere="[Atmosphere]",
                visual_style="Cinematic engineering documentary, 8k",
                consistency_refs=["VISUAL_BIBLE"],
                negative_prompt="Cartoon, low poly, distorted, watermark, text",
            )
            prompts.append(p)
    return prompts


def build_final_prompt(prompt: ImagePrompt) -> str:
    parts = [
        prompt.subject,
        prompt.dimensions,
        prompt.shape_structure,
        f"Visible: {', '.join(prompt.visible_components)}",
        f"Materials: {prompt.material_appearance}",
        f"View: {prompt.viewpoint}, {prompt.camera_angle}, {prompt.camera_distance}",
        f"Lens: {prompt.lens_perspective}, DOF: {prompt.depth_of_field}",
        f"Composition: {prompt.composition}",
        f"Lighting: {prompt.key_lighting}, Fill: {prompt.fill_lighting}, Rim: {prompt.rim_lighting}",
        f"Environment: {prompt.environmental_conditions}, {prompt.atmosphere}",
        f"Style: {prompt.visual_style}",
        f"Negative: {prompt.negative_prompt}",
    ]
    return " | ".join(parts)


import json