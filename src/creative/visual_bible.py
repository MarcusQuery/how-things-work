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
class MaterialSpec:
    name: str
    color_hex: str
    roughness: float
    reflectivity: float
    notes: str = ""


@dataclass
class ComponentGeometry:
    name: str
    dimensions: str
    proportions: str
    shape: str
    material: str


@dataclass
class LightingPreset:
    name: str
    color_temp_k: int
    description: str
    key_direction: str
    fill_ratio: float
    volumetric: bool = False


@dataclass
class EnvironmentSpec:
    name: str
    description: str
    lighting: LightingPreset
    atmosphere: str
    scale_references: list[str]


@dataclass
class VisualBible:
    topic: str
    slug: str
    master_subject: str
    canonical_name: str
    variants: list[str]
    geometry: list[ComponentGeometry]
    materials: list[MaterialSpec]
    color_palette: dict[str, list[str]]
    lighting_presets: list[LightingPreset]
    environments: list[EnvironmentSpec]
    scale_references: dict[str, str]
    camera_art_direction: dict[str, Any]
    reference_relationships: list[dict[str, Any]]
    consistency_rules: list[str]
    generated_at: datetime = field(default_factory=datetime.utcnow)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["generated_at"] = self.generated_at.isoformat()
        return d

    def to_markdown(self) -> str:
        lines = [
            f"# VISUAL_BIBLE.md — {self.topic}",
            "",
            f"**Slug**: {self.slug}",
            f"**Generated**: {self.generated_at.isoformat()}",
            "",
            "## Master Subject Identity",
            f"**Subject**: {self.master_subject}",
            f"**Canonical Name**: {self.canonical_name}",
            f"**Variants**: {', '.join(self.variants) if self.variants else 'N/A'}",
            "",
            "## Physical Geometry",
            "| Component | Dimensions | Proportions | Shape |",
            "|-----------|------------|-------------|-------|",
        ]
        for g in self.geometry:
            lines.append(f"| {g.name} | {g.dimensions} | {g.proportions} | {g.shape} |")
        lines.extend([
            "",
            "## Materials & Surface Properties",
            "| Material | Color (Hex) | Roughness | Reflectivity | Notes |",
            "|----------|-------------|-----------|--------------|-------|",
        ])
        for m in self.materials:
            lines.append(f"| {m.name} | {m.color_hex} | {m.roughness} | {m.reflectivity} | {m.notes} |")
        lines.extend([
            "",
            "## Color Palette",
        ])
        for k, v in self.color_palette.items():
            lines.append(f"- **{k}**: {', '.join(v)}")
        lines.extend([
            "",
            "## Lighting Language",
        ])
        for lp in self.lighting_presets:
            lines.append(f"- **{lp.name}**: {lp.color_temp_k}K — {lp.description}")
            lines.append(f"  - Key: {lp.key_direction}, Fill ratio: {lp.fill_ratio}, Volumetric: {lp.volumetric}")
        lines.extend([
            "",
            "## Environment Definitions",
        ])
        for env in self.environments:
            lines.append(f"### {env.name}")
            lines.append(f"{env.description}")
            lines.append(f"- Lighting: {env.lighting.name} ({env.lighting.color_temp_k}K)")
            lines.append(f"- Atmosphere: {env.atmosphere}")
            lines.append(f"- Scale refs: {', '.join(env.scale_references)}")
        lines.extend([
            "",
            "## Scale References",
        ])
        for k, v in self.scale_references.items():
            lines.append(f"- **{k}**: {v}")
        lines.extend([
            "",
            "## Camera & Art Direction",
        ])
        for k, v in self.camera_art_direction.items():
            lines.append(f"- **{k}**: {v}")
        lines.extend([
            "",
            "## Reference Image Relationships",
            "| Ref ID | Subject | View Type | Derived From | Used In Scenes |",
            "|--------|---------|-----------|--------------|----------------|",
        ])
        for r in self.reference_relationships:
            lines.append(f"| {r.get('ref_id', '')} | {r.get('subject', '')} | {r.get('view_type', '')} | {r.get('derived_from', '')} | {r.get('used_in', '')} |")
        lines.extend([
            "",
            "## Consistency Rules",
        ])
        for i, rule in enumerate(self.consistency_rules, 1):
            lines.append(f"{i}. {rule}")
        return "\n".join(lines)


def create_visual_bible(
    settings: Settings,
    topic_slug: str,
    technical_report: TechnicalReport,
    story_blueprint: Any,
    path_manager: PathManager,
) -> VisualBible:
    topic_display = topic_slug.replace("_", " ")

    vb = VisualBible(
        topic=topic_display,
        slug=topic_slug,
        master_subject=get_master_subject(topic_slug),
        canonical_name=get_canonical_name(topic_slug),
        variants=get_variants(topic_slug),
        geometry=get_geometry(topic_slug),
        materials=get_materials(topic_slug),
        color_palette=get_color_palette(topic_slug),
        lighting_presets=get_lighting_presets(topic_slug),
        environments=get_environments(topic_slug),
        scale_references=get_scale_references(topic_slug),
        camera_art_direction=get_camera_art_direction(topic_slug),
        reference_relationships=get_reference_relationships(topic_slug),
        consistency_rules=get_consistency_rules(topic_slug),
    )

    # Save
    creative_dir = path_manager.topic_dir() / "creative"
    creative_dir.mkdir(parents=True, exist_ok=True)
    (creative_dir / "VISUAL_BIBLE.md").write_text(vb.to_markdown())
    import json
    (creative_dir / "visual_bible.json").write_text(json.dumps(vb.to_dict(), indent=2))

    logger.info(f"Created VISUAL_BIBLE for {topic_slug}")
    return vb


def get_master_subject(topic_slug: str) -> str:
    subjects = {
        "submarine_internet_cables": "Submarine fiber-optic cable system",
        "wind_turbine_generator": "Wind turbine drivetrain and generator",
        "led_lighting": "LED lighting system — from quantum well to room illumination",
        "jet_engine": "Turbofan jet engine",
        "refrigerator": "Vapor-compression refrigeration cycle",
        "elevator": "Traction elevator system",
    }
    return subjects.get(topic_slug, f"{topic_slug.replace('_', ' ')} system")


def get_canonical_name(topic_slug: str) -> str:
    names = {
        "submarine_internet_cables": "Armored submarine fiber-optic cable",
        "wind_turbine_generator": "Utility-scale wind turbine generator",
        "led_lighting": "White LED package with phosphor conversion and driver",
        "jet_engine": "High-bypass turbofan engine",
        "refrigerator": "Domestic vapor-compression refrigerator",
        "elevator": "Traction elevator with counterweight",
    }
    return names.get(topic_slug, topic_slug.replace("_", " ").title())


def get_variants(topic_slug: str) -> list[str]:
    variants = {
        "submarine_internet_cables": [
            "Armored shallow-water (double armor)",
            "Lightweight deep-water (single armor)",
            "Repeater housing (EDFA module)",
            "Branching unit (splitter)",
            "Landing station termination",
        ],
        "wind_turbine_generator": [
            "Rotor assembly (3-blade)",
            "Nacelle exterior",
            "Gearbox (3-stage planetary)",
            "Generator (doubly-fed induction / permanent magnet)",
            "Power converter cabinet",
        ],
        "led_lighting": [
            "LED die (bare, wire-bonded)",
            "LED package (phosphor-converted, 3.5mm)",
            "LED package with remote phosphor",
            "COB (chip-on-board) array",
            "Driver-integrated smart bulb",
        ],
    }
    return variants.get(topic_slug, [])


def get_geometry(topic_slug: str) -> list[ComponentGeometry]:
    if topic_slug == "submarine_internet_cables":
        return [
            ComponentGeometry("Optical fiber core", "8-10 µm diameter", "1:12.5 vs cladding", "Cylindrical", "Silica glass"),
            ComponentGeometry("Cladding", "125 µm diameter", "1:2 vs coating", "Cylindrical", "Silica glass (lower index)"),
            ComponentGeometry("Acrylate coating", "245 µm diameter", "-", "Cylindrical", "UV-cured acrylate"),
            ComponentGeometry("Buffer tube", "2-3 mm diameter", "-", "Cylindrical", "PBT/PP thermoplastic"),
            ComponentGeometry("Central strength member", "3-5 mm diameter", "-", "Cylindrical", "Steel wire or FRP"),
            ComponentGeometry("Steel armor wires", "2-4 mm diameter", "12-18 wires helical", "Helical wrap", "Galvanized steel"),
            ComponentGeometry("Copper power conductor", "10-15 mm diameter", "-", "Cylindrical", "Copper or aluminum"),
            ComponentGeometry("Polyethylene sheath", "20-30 mm diameter", "-", "Cylindrical", "MDPE/HDPE"),
            ComponentGeometry("EDFA repeater housing", "~300mm L x 150mm Dia", "2:1", "Cylindrical pressure vessel", "Titanium alloy / stainless steel"),
        ]
    elif topic_slug == "wind_turbine_generator":
        return [
            ComponentGeometry("Rotor blades", "45-80m length", "Tapered airfoil", "Airfoil profile", "GFRP/CFRP composite"),
            ComponentGeometry("Hub", "3-4m diameter", "-", "Spheroidal", "Ductile iron"),
            ComponentGeometry("Main shaft", "300-500mm dia x 2-3m", "-", "Cylindrical", "Forged alloy steel"),
            ComponentGeometry("Gearbox", "3-stage planetary", "1:100 ratio", "Rectangular housing", "Cast iron / steel"),
            ComponentGeometry("Generator rotor", "1-2m diameter", "-", "Cylindrical", "Electrical steel + magnets/copper"),
            ComponentGeometry("Generator stator", "1-2m diameter", "-", "Cylindrical", "Electrical steel + copper windings"),
            ComponentGeometry("Power converter", "Cabinet 2x1x0.5m", "-", "Rectangular", "Sheet steel enclosure"),
            ComponentGeometry("Tower", "80-120m height", "Tapered", "Conical", "Steel plate / concrete"),
        ]
    return []


def get_materials(topic_slug: str) -> list[MaterialSpec]:
    if topic_slug == "submarine_internet_cables":
        return [
            MaterialSpec("Silica glass (fiber core)", "#E8E8F0", 0.02, 0.04, "Nearly transparent, slight blue tint"),
            MaterialSpec("Silica glass (cladding)", "#D0D0D0", 0.03, 0.05, "Slightly lower index than core"),
            MaterialSpec("Acrylate coating", "#B0B0B0", 0.15, 0.08, "Matte, protective"),
            MaterialSpec("PBT buffer tube", "#808080", 0.25, 0.10, "Semi-matte engineering plastic"),
            MaterialSpec("Steel armor wires", "#5A5A5A", 0.45, 0.65, "Galvanized, slight surface texture"),
            MaterialSpec("Copper conductor", "#B87333", 0.10, 0.85, "Bright when fresh, oxidizes to green"),
            MaterialSpec("PE sheath", "#1A1A2E", 0.30, 0.15, "Matte black/blue, UV resistant"),
            MaterialSpec("Titanium repeater housing", "#3A3A3A", 0.25, 0.40, "Pressure-resistant, brushed finish"),
            MaterialSpec("Erbium-doped fiber (internal)", "#E8E8FF", 0.02, 0.04, "Pinkish glow when pumped"),
        ]
    elif topic_slug == "wind_turbine_generator":
        return [
            MaterialSpec("GFRP/CFRP blade", "#E0E0E0", 0.20, 0.15, "White/light gray, gelcoat finish"),
            MaterialSpec("Ductile iron hub", "#4A4A4A", 0.50, 0.55, "Machined surfaces, painted"),
            MaterialSpec("Forged steel shaft", "#555555", 0.30, 0.60, "Polished journals"),
            MaterialSpec("Cast iron gearbox", "#3A3A3A", 0.40, 0.35, "Machined flanges, painted"),
            MaterialSpec("Electrical steel laminations", "#707070", 0.60, 0.20, "Insulated, stacked"),
            MaterialSpec("Copper windings", "#B87333", 0.10, 0.85, "Enamel insulated"),
            MaterialSpec("NdFeB magnets", "#1A1A1A", 0.30, 0.70, "Nickel-coated, glossy black"),
            MaterialSpec("Tower steel", "#4A4A4A", 0.35, 0.40, "Galvanized or painted white"),
        ]
    elif topic_slug == "led_lighting":
        return [
            MaterialSpec("Sapphire substrate", "#E8E8F0", 0.02, 0.04, "Transparent, slight blue tint"),
            MaterialSpec("GaN buffer", "#D0D0D0", 0.05, 0.08, "Transparent, slight texture"),
            MaterialSpec("n-GaN (Si-doped)", "#2D3A4A", 0.10, 0.20, "Dark blue-gray, doped"),
            MaterialSpec("InGaN quantum well", "#00D4FF", 0.02, 0.05, "Glowing blue during recombination"),
            MaterialSpec("GaN barrier", "#2D3A4A", 0.10, 0.15, "Dark blue-gray, undoped"),
            MaterialSpec("p-GaN (Mg-doped)", "#4A4A4A", 0.15, 0.25, "Dark gray, hole-rich"),
            MaterialSpec("ITO contact", "#B0B0B0", 0.05, 0.30, "Transparent conductive, slight haze"),
            MaterialSpec("Metal contacts (Ti/Al/Ni/Au)", "#C0C0C0", 0.10, 0.80, "Reflective metal stack"),
            MaterialSpec("YAG:Ce phosphor", "#FFD700", 0.10, 0.40, "Yellow-orange, converts blue to yellow"),
            MaterialSpec("Silicone encapsulant", "#E8E8E8", 0.05, 0.10, "Transparent, soft"),
            MaterialSpec("Ceramic package", "#2D3A4A", 0.20, 0.15, "Dark gray, thermal conductor"),
            MaterialSpec("Ferrite core", "#3A3A3A", 0.40, 0.30, "Dark gray, magnetic"),
        ]
    return []


def get_color_palette(topic_slug: str) -> dict[str, list[str]]:
    palettes = {
        "submarine_internet_cables": {
            "primary": ["#1A1A2E", "#5A5A5A", "#B87333"],
            "accent": ["#00D4FF", "#FF6B35", "#00FF88"],
            "ui": ["#FFFFFF", "#FFD700", "#FF4444"],
        },
        "wind_turbine_generator": {
            "primary": ["#2D3A4A", "#4A4A4A", "#B87333"],
            "accent": ["#00BFFF", "#FF8C00", "#32CD32"],
            "ui": ["#FFFFFF", "#FFD700", "#FF4444"],
        },
        "led_lighting": {
            "primary": ["#2D3A4A", "#4A4A4A", "#FFD700"],
            "accent": ["#00D4FF", "#FF8C00", "#32CD32"],
            "ui": ["#FFFFFF", "#FFD700", "#FF4444"],
        },
    }
    return palettes.get(topic_slug, {"primary": ["#1A1A2E", "#5A5A5A"], "accent": ["#00D4FF"]})


def get_lighting_presets(topic_slug: str) -> list[LightingPreset]:
    presets = {
        "submarine_internet_cables": [
            LightingPreset("underwater_deep", 4500, "Deep ocean ambient with caustics", "Overhead (sun)", 0.3, True),
            LightingPreset("underwater_shelf", 6500, "Continental shelf with surface light", "45° from surface", 0.5, True),
            LightingPreset("ship_deck", 5600, "Harsh direct sunlight on deck", "High overhead", 0.2, False),
            LightingPreset("repeater_internal", 5000, "Technical cutaway lighting", "Even frontal", 0.8, False),
            LightingPreset("fiber_macro", 5500, "Dark-field + ring for macro", "Ring + side accent", 0.1, False),
        ],
        "wind_turbine_generator": [
            LightingPreset("turbine_exterior", 5600, "Daylight on white blades", "45° elevation", 0.3, False),
            LightingPreset("nacelle_interior", 5000, "Technical even lighting", "Frontal + top", 0.7, False),
            LightingPreset("generator_macro", 5500, "Ring + accent for magnetic viz", "Ring + side", 0.2, False),
            LightingPreset("gearbox_cutaway", 5000, "Edge highlights on cut faces", "Perpendicular to cut", 0.5, False),
        ],
    }
    return presets.get(topic_slug, [])


def get_lighting_presets(topic_slug: str) -> list[LightingPreset]:
    presets = {
        "submarine_internet_cables": [
            LightingPreset("underwater_deep", 4500, "Deep ocean ambient with caustics", "Overhead (sun)", 0.3, True),
            LightingPreset("underwater_shelf", 6500, "Continental shelf with surface light", "45° from surface", 0.5, True),
            LightingPreset("ship_deck", 5600, "Harsh direct sunlight on deck", "High overhead", 0.2, False),
            LightingPreset("repeater_internal", 5000, "Technical cutaway lighting", "Even frontal", 0.8, False),
            LightingPreset("fiber_macro", 5500, "Dark-field + ring for macro", "Ring + side accent", 0.1, False),
        ],
        "wind_turbine_generator": [
            LightingPreset("turbine_exterior", 5600, "Daylight on white blades", "45° elevation", 0.3, False),
            LightingPreset("nacelle_interior", 5000, "Technical even lighting", "Frontal + top", 0.7, False),
            LightingPreset("generator_macro", 5500, "Ring + accent for magnetic viz", "Ring + side", 0.2, False),
            LightingPreset("gearbox_cutaway", 5000, "Edge highlights on cut faces", "Perpendicular to cut", 0.5, False),
        ],
        "led_lighting": [
            LightingPreset("led_macro", 5500, "Dark-field + ring for quantum macro", "Ring + side accent", 0.1, False),
            LightingPreset("led_package", 5500, "Ring + directional for package", "Ring + top", 0.2, False),
            LightingPreset("led_cross_section", 5000, "Even frontal for cross-section", "Even frontal", 0.8, False),
            LightingPreset("phosphor_conversion", 5500, "Ring + directional blue source", "Ring + directional", 0.2, False),
            LightingPreset("driver_pcb", 5000, "Even technical for PCB", "Even frontal", 0.7, False),
            LightingPreset("room_illumination", 3500, "Warm 2700K room ambient", "Overhead + lamp", 0.4, False),
        ],
    }
    return presets.get(topic_slug, [])


def get_environments(topic_slug: str) -> list[EnvironmentSpec]:
    if topic_slug == "submarine_internet_cables":
        return [
            EnvironmentSpec(
                "deep_ocean",
                "4000m depth, near-zero ambient light",
                get_lighting_presets(topic_slug)[0],
                "Volumetric scattering, bioluminescence particles, fine silt",
                ["Cable diameter (20-30mm)", "ROV (2-3m)"]
            ),
            EnvironmentSpec(
                "continental_shelf",
                "100m depth, filtered blue-green light",
                get_lighting_presets(topic_slug)[1],
                "Visible surface caustics, marine life",
                ["Cable diameter", "Diver (1.7m)"]
            ),
            EnvironmentSpec(
                "ship_deck",
                "Working deck, cable spooling equipment",
                get_lighting_presets(topic_slug)[2],
                "Industrial, salt spray, safety markings",
                ["Shipping container (12m)", "Human (1.7m)"]
            ),
            EnvironmentSpec(
                "landing_station",
                "Cable termination room, raised floor",
                get_lighting_presets(topic_slug)[3],
                "Clean industrial, cable trays, frames",
                ["Rack (2m)", "Fiber patch panel"]
            ),
        ]
    elif topic_slug == "wind_turbine_generator":
        return [
            EnvironmentSpec(
                "turbine_field",
                "Open terrain, multiple turbines",
                get_lighting_presets(topic_slug)[0],
                "Atmospheric perspective, ground clutter",
                ["Tower (80m)", "Human (1.7m)", "Container (12m)"]
            ),
            EnvironmentSpec(
                "nacelle_interior",
                "Compact machinery space",
                get_lighting_presets(topic_slug)[1],
                "Technical, organized, labeled",
                ["Generator (1.5m)", "Gearbox (1m)"]
            ),
        ]
    elif topic_slug == "led_lighting":
        return [
            EnvironmentSpec(
                "led_macro_studio",
                "Clean macro studio, zero vibration",
                get_lighting_presets(topic_slug)[0],
                "Dark field, zero vibration, anti-static",
                ["Quantum well (3nm)", "Photon (wavelength)"]
            ),
            EnvironmentSpec(
                "led_package_lab",
                "Clean technical lab, anti-static",
                get_lighting_presets(topic_slug)[1],
                "Technical, organized, labeled",
                ["Package (3.5mm)", "Wire bond (25µm)"]
            ),
            EnvironmentSpec(
                "phosphor_lab",
                "Controlled blue illumination, clean",
                get_lighting_presets(topic_slug)[3],
                "Controlled blue source, particle visualization",
                ["Phosphor particle (15µm)", "Blue photon (450nm)"]
            ),
            EnvironmentSpec(
                "driver_lab",
                "Technical bench, instruments visible",
                get_lighting_presets(topic_slug)[4],
                "Technical, organized, labeled",
                ["Flyback (10mm)", "MOSFET (5mm)"]
            ),
            EnvironmentSpec(
                "bedroom_night",
                "Cozy bedroom, 3AM, warm lamp",
                get_lighting_presets(topic_slug)[5],
                "Warm 2700K, cozy, intimate",
                ["Lamp (20cm)", "Window (1m)", "Stars (infinity)"]
            ),
        ]
    return []


def get_scale_references(topic_slug: str) -> dict[str, str]:
    refs = {
        "submarine_internet_cables": {
            "Cable diameter": "20-30mm (thumb-sized)",
            "Fiber core": "8-10 µm (1/10 human hair)",
            "Repeater": "300mm x 150mm (shoebox)",
            "Laying ship": "100-150m length",
            "Ocean depth": "4000m (abyssal plain)",
        },
        "wind_turbine_generator": {
            "Blade length": "45-80m (half football field)",
            "Rotor diameter": "90-160m",
            "Tower height": "80-120m (25-40 stories)",
            "Generator": "1-2m diameter",
            "Gearbox": "2x1x1m (car engine size)",
        },
        "led_lighting": {
            "Quantum well thickness": "3nm (1/30,000 human hair)",
            "Phosphor particle": "15µm (1/5 human hair)",
            "LED package": "3.5mm (grain of rice)",
            "Flyback transformer": "10mm (pencil eraser)",
            "LED die": "1mm (pinhead)",
            "Quantum well photon": "450nm wavelength",
        },
    }
    return refs.get(topic_slug, {})


def get_camera_art_direction(topic_slug: str) -> dict[str, Any]:
    base = {
        "aspect_ratio": "9:16 vertical",
        "style": "Cinematic engineering documentary — not explainer animation",
        "depth_of_field": "Shallow for macro, deep for establishing",
        "annotations": "Minimal, clean, technical font (IBM Plex Mono)",
        "composition_rules": [
            "Rule of thirds for establishing shots",
            "Centered for technical cutaways",
            "Leading lines for process flows",
            "Negative space for scale",
        ],
    }
    if topic_slug == "submarine_internet_cables":
        base["color_grading"] = "Teal-orange split for underwater/industrial contrast"
    elif topic_slug == "wind_turbine_generator":
        base["color_grading"] = "Teal-orange split for sky/industrial contrast"
    elif topic_slug == "led_lighting":
        base["color_grading"] = "Blue-yellow split for quantum/phosphor contrast"
    return base


def get_reference_relationships(topic_slug: str) -> list[dict[str, Any]]:
    if topic_slug == "submarine_internet_cables":
        return [
            {"ref_id": "REF-001", "subject": "Armored cable on ship deck", "view_type": "Wide, low angle", "derived_from": "Primary reference", "used_in": "S01, S05"},
            {"ref_id": "REF-002", "subject": "Cable cross-section", "view_type": "Cutaway, orthographic", "derived_from": "Derived from REF-001 geometry", "used_in": "S02"},
            {"ref_id": "REF-003", "subject": "Optical fiber core/cladding macro", "view_type": "Extreme macro, dark field", "derived_from": "New generation (zoom into REF-002)", "used_in": "S03"},
            {"ref_id": "REF-004", "subject": "EDFA repeater module cutaway", "view_type": "Isometric cutaway", "derived_from": "New generation (technical ref)", "used_in": "S04"},
            {"ref_id": "REF-005", "subject": "Landing station termination", "view_type": "Wide environmental", "derived_from": "Derived from REF-001 context", "used_in": "S05"},
        ]
    elif topic_slug == "wind_turbine_generator":
        return [
            {"ref_id": "REF-001", "subject": "Turbine exterior in landscape", "view_type": "Wide, low angle", "derived_from": "Primary reference", "used_in": "S01, S05"},
            {"ref_id": "REF-002", "subject": "Nacelle cutaway - drivetrain", "view_type": "Isometric cutaway", "derived_from": "Derived from REF-001", "used_in": "S02"},
            {"ref_id": "REF-003", "subject": "Generator rotor/stator macro", "view_type": "Extreme close-up", "derived_from": "Zoom into REF-002", "used_in": "S03"},
            {"ref_id": "REF-004", "subject": "Power converter cabinet", "view_type": "Cutaway, schematic", "derived_from": "New generation", "used_in": "S04"},
            {"ref_id": "REF-005", "subject": "Grid connection / transmission", "view_type": "Wide environmental", "derived_from": "Context from REF-001", "used_in": "S05"},
        ]
    elif topic_slug == "led_lighting":
        return [
            {"ref_id": "REF-001", "subject": "LED die extreme macro — quantum wells + phosphor", "view_type": "Angled macro, 30° off-axis", "derived_from": "Primary reference", "used_in": "S01, S05"},
            {"ref_id": "REF-002", "subject": "LED layer stack orthographic cross-section", "view_type": "Orthographic side view", "derived_from": "Derived from REF-001 geometry", "used_in": "S02"},
            {"ref_id": "REF-003", "subject": "Single quantum well extreme macro — wavefunctions + photon", "view_type": "Extreme macro, dark field", "derived_from": "New generation (zoom into REF-002)", "used_in": "S03"},
            {"ref_id": "REF-004", "subject": "YAG:Ce phosphor layer macro — blue→yellow conversion", "view_type": "Macro 50mm, 30° angle", "derived_from": "New generation (zoom into REF-001 phosphor)", "used_in": "S04"},
            {"ref_id": "REF-005", "subject": "Flyback driver + LED package → room illumination", "view_type": "Sequence: macro → medium → wide → 16mm pull-back", "derived_from": "New generation (driver + context)", "used_in": "S05"},
        ]
    return []


def get_consistency_rules(topic_slug: str) -> list[str]:
    rules = {
        "submarine_internet_cables": [
            "Cable outer diameter NEVER changes between shots (always 20-30mm)",
            "Steel armor color ALWAYS #5A5A5A (galvanized steel)",
            "Copper conductor color ALWAYS #B87333 (fresh copper)",
            "PE sheath color ALWAYS #1A1A2E (matte black/blue)",
            "Fiber core/cladding ratio ALWAYS 1:12.5 (9µm:125µm)",
            "Repeater housing geometry IDENTICAL across all views",
            "Water color/clarity consistent within each environment",
            "Lighting direction consistent within each scene",
            "Laser light in fiber ONLY visible in macro view (REF-003)",
            "No gears, drive shafts, bearings, or rotor/stator in cable visuals",
        ],
        "wind_turbine_generator": [
            "Blade length and taper consistent across all views",
            "Hub geometry identical in exterior and cutaway views",
            "Gearbox ratio visually represented (small to large gears)",
            "Generator rotor/stator proportions consistent",
            "Tower taper and color consistent",
            "Magnetic field visualization style consistent",
        ],
        "led_lighting": [
            "Quantum well thickness ALWAYS 3nm (5 wells × 3nm)",
            "Phosphor particle size ALWAYS 15µm (YAG:Ce)",
            "LED package dimensions ALWAYS 3.5×3.5×2mm",
            "Quantum well count ALWAYS 5 (InGaN/GaN MQWs)",
            "Photon wavelength ALWAYS 450nm (blue) from QWs",
            "Phosphor conversion ALWAYS blue→yellow (450nm→550-580nm)",
            "Package geometry IDENTICAL across REF-001, S01, S05",
            "Driver topology ALWAYS flyback with primary-side regulation",
            "No gears, rotors, stators, or mechanical rotation in LED visuals",
            "CCT range 2700K–6500K via phosphor thickness only",
        ],
    }
    return rules.get(topic_slug, [])