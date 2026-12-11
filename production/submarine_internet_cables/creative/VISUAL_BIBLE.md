# VISUAL_BIBLE.md — submarine internet cables

**Slug**: submarine_internet_cables
**Generated**: 2026-12-11T16:31:30.753820

## Master Subject Identity
**Subject**: Submarine fiber-optic cable system
**Canonical Name**: Armored submarine fiber-optic cable
**Variants**: Armored shallow-water (double armor), Lightweight deep-water (single armor), Repeater housing (EDFA module), Branching unit (splitter), Landing station termination

## Physical Geometry
| Component | Dimensions | Proportions | Shape |
|-----------|------------|-------------|-------|
| Optical fiber core | 8-10 µm diameter | 1:12.5 vs cladding | Cylindrical |
| Cladding | 125 µm diameter | 1:2 vs coating | Cylindrical |
| Acrylate coating | 245 µm diameter | - | Cylindrical |
| Buffer tube | 2-3 mm diameter | - | Cylindrical |
| Central strength member | 3-5 mm diameter | - | Cylindrical |
| Steel armor wires | 2-4 mm diameter | 12-18 wires helical | Helical wrap |
| Copper power conductor | 10-15 mm diameter | - | Cylindrical |
| Polyethylene sheath | 20-30 mm diameter | - | Cylindrical |
| EDFA repeater housing | ~300mm L x 150mm Dia | 2:1 | Cylindrical pressure vessel |

## Materials & Surface Properties
| Material | Color (Hex) | Roughness | Reflectivity | Notes |
|----------|-------------|-----------|--------------|-------|
| Silica glass (fiber core) | #E8E8F0 | 0.02 | 0.04 | Nearly transparent, slight blue tint |
| Silica glass (cladding) | #D0D0D0 | 0.03 | 0.05 | Slightly lower index than core |
| Acrylate coating | #B0B0B0 | 0.15 | 0.08 | Matte, protective |
| PBT buffer tube | #808080 | 0.25 | 0.1 | Semi-matte engineering plastic |
| Steel armor wires | #5A5A5A | 0.45 | 0.65 | Galvanized, slight surface texture |
| Copper conductor | #B87333 | 0.1 | 0.85 | Bright when fresh, oxidizes to green |
| PE sheath | #1A1A2E | 0.3 | 0.15 | Matte black/blue, UV resistant |
| Titanium repeater housing | #3A3A3A | 0.25 | 0.4 | Pressure-resistant, brushed finish |
| Erbium-doped fiber (internal) | #E8E8FF | 0.02 | 0.04 | Pinkish glow when pumped |

## Color Palette
- **primary**: #1A1A2E, #5A5A5A, #B87333
- **accent**: #00D4FF, #FF6B35, #00FF88
- **ui**: #FFFFFF, #FFD700, #FF4444

## Lighting Language
- **underwater_deep**: 4500K — Deep ocean ambient with caustics
  - Key: Overhead (sun), Fill ratio: 0.3, Volumetric: True
- **underwater_shelf**: 6500K — Continental shelf with surface light
  - Key: 45° from surface, Fill ratio: 0.5, Volumetric: True
- **ship_deck**: 5600K — Harsh direct sunlight on deck
  - Key: High overhead, Fill ratio: 0.2, Volumetric: False
- **repeater_internal**: 5000K — Technical cutaway lighting
  - Key: Even frontal, Fill ratio: 0.8, Volumetric: False
- **fiber_macro**: 5500K — Dark-field + ring for macro
  - Key: Ring + side accent, Fill ratio: 0.1, Volumetric: False

## Environment Definitions
### deep_ocean
4000m depth, near-zero ambient light
- Lighting: underwater_deep (4500K)
- Atmosphere: Volumetric scattering, bioluminescence particles, fine silt
- Scale refs: Cable diameter (20-30mm), ROV (2-3m)
### continental_shelf
100m depth, filtered blue-green light
- Lighting: underwater_shelf (6500K)
- Atmosphere: Visible surface caustics, marine life
- Scale refs: Cable diameter, Diver (1.7m)
### ship_deck
Working deck, cable spooling equipment
- Lighting: ship_deck (5600K)
- Atmosphere: Industrial, salt spray, safety markings
- Scale refs: Shipping container (12m), Human (1.7m)
### landing_station
Cable termination room, raised floor
- Lighting: repeater_internal (5000K)
- Atmosphere: Clean industrial, cable trays, frames
- Scale refs: Rack (2m), Fiber patch panel

## Scale References
- **Cable diameter**: 20-30mm (thumb-sized)
- **Fiber core**: 8-10 µm (1/10 human hair)
- **Repeater**: 300mm x 150mm (shoebox)
- **Laying ship**: 100-150m length
- **Ocean depth**: 4000m (abyssal plain)

## Camera & Art Direction
- **aspect_ratio**: 9:16 vertical
- **style**: Cinematic engineering documentary — not explainer animation
- **depth_of_field**: Shallow for macro, deep for establishing
- **annotations**: Minimal, clean, technical font (IBM Plex Mono)
- **composition_rules**: ['Rule of thirds for establishing shots', 'Centered for technical cutaways', 'Leading lines for process flows', 'Negative space for scale']
- **color_grading**: Teal-orange split for underwater/industrial contrast

## Reference Image Relationships
| Ref ID | Subject | View Type | Derived From | Used In Scenes |
|--------|---------|-----------|--------------|----------------|
| REF-001 | Armored cable on ship deck | Wide, low angle | Primary reference | S01, S05 |
| REF-002 | Cable cross-section | Cutaway, orthographic | Derived from REF-001 geometry | S02 |
| REF-003 | Optical fiber core/cladding macro | Extreme macro, dark field | New generation (zoom into REF-002) | S03 |
| REF-004 | EDFA repeater module cutaway | Isometric cutaway | New generation (technical ref) | S04 |
| REF-005 | Landing station termination | Wide environmental | Derived from REF-001 context | S05 |

## Consistency Rules
1. Cable outer diameter NEVER changes between shots (always 20-30mm)
2. Steel armor color ALWAYS #5A5A5A (galvanized steel)
3. Copper conductor color ALWAYS #B87333 (fresh copper)
4. PE sheath color ALWAYS #1A1A2E (matte black/blue)
5. Fiber core/cladding ratio ALWAYS 1:12.5 (9µm:125µm)
6. Repeater housing geometry IDENTICAL across all views
7. Water color/clarity consistent within each environment
8. Lighting direction consistent within each scene
9. Laser light in fiber ONLY visible in macro view (REF-003)
10. No gears, drive shafts, bearings, or rotor/stator in cable visuals