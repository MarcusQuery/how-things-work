# VISUAL_BIBLE.md — led lighting

**Slug**: led_lighting
**Generated**: 2026-12-11T16:25:34.391953

## Master Subject Identity
**Subject**: LED lighting system — from quantum well to room illumination
**Canonical Name**: White LED package with phosphor conversion and driver
**Variants**: LED die (bare, wire-bonded), LED package (phosphor-converted, 3.5mm), LED package with remote phosphor, COB (chip-on-board) array, Driver-integrated smart bulb

## Physical Geometry
| Component | Dimensions | Proportions | Shape |
|-----------|------------|-------------|-------|

## Materials & Surface Properties
| Material | Color (Hex) | Roughness | Reflectivity | Notes |
|----------|-------------|-----------|--------------|-------|
| Sapphire substrate | #E8E8F0 | 0.02 | 0.04 | Transparent, slight blue tint |
| GaN buffer | #D0D0D0 | 0.05 | 0.08 | Transparent, slight texture |
| n-GaN (Si-doped) | #2D3A4A | 0.1 | 0.2 | Dark blue-gray, doped |
| InGaN quantum well | #00D4FF | 0.02 | 0.05 | Glowing blue during recombination |
| GaN barrier | #2D3A4A | 0.1 | 0.15 | Dark blue-gray, undoped |
| p-GaN (Mg-doped) | #4A4A4A | 0.15 | 0.25 | Dark gray, hole-rich |
| ITO contact | #B0B0B0 | 0.05 | 0.3 | Transparent conductive, slight haze |
| Metal contacts (Ti/Al/Ni/Au) | #C0C0C0 | 0.1 | 0.8 | Reflective metal stack |
| YAG:Ce phosphor | #FFD700 | 0.1 | 0.4 | Yellow-orange, converts blue to yellow |
| Silicone encapsulant | #E8E8E8 | 0.05 | 0.1 | Transparent, soft |
| Ceramic package | #2D3A4A | 0.2 | 0.15 | Dark gray, thermal conductor |
| Ferrite core | #3A3A3A | 0.4 | 0.3 | Dark gray, magnetic |

## Color Palette
- **primary**: #2D3A4A, #4A4A4A, #FFD700
- **accent**: #00D4FF, #FF8C00, #32CD32
- **ui**: #FFFFFF, #FFD700, #FF4444

## Lighting Language
- **led_macro**: 5500K — Dark-field + ring for quantum macro
  - Key: Ring + side accent, Fill ratio: 0.1, Volumetric: False
- **led_package**: 5500K — Ring + directional for package
  - Key: Ring + top, Fill ratio: 0.2, Volumetric: False
- **led_cross_section**: 5000K — Even frontal for cross-section
  - Key: Even frontal, Fill ratio: 0.8, Volumetric: False
- **phosphor_conversion**: 5500K — Ring + directional blue source
  - Key: Ring + directional, Fill ratio: 0.2, Volumetric: False
- **driver_pcb**: 5000K — Even technical for PCB
  - Key: Even frontal, Fill ratio: 0.7, Volumetric: False
- **room_illumination**: 3500K — Warm 2700K room ambient
  - Key: Overhead + lamp, Fill ratio: 0.4, Volumetric: False

## Environment Definitions
### led_macro_studio
Clean macro studio, zero vibration
- Lighting: led_macro (5500K)
- Atmosphere: Dark field, zero vibration, anti-static
- Scale refs: Quantum well (3nm), Photon (wavelength)
### led_package_lab
Clean technical lab, anti-static
- Lighting: led_package (5500K)
- Atmosphere: Technical, organized, labeled
- Scale refs: Package (3.5mm), Wire bond (25µm)
### phosphor_lab
Controlled blue illumination, clean
- Lighting: phosphor_conversion (5500K)
- Atmosphere: Controlled blue source, particle visualization
- Scale refs: Phosphor particle (15µm), Blue photon (450nm)
### driver_lab
Technical bench, instruments visible
- Lighting: driver_pcb (5000K)
- Atmosphere: Technical, organized, labeled
- Scale refs: Flyback (10mm), MOSFET (5mm)
### bedroom_night
Cozy bedroom, 3AM, warm lamp
- Lighting: room_illumination (3500K)
- Atmosphere: Warm 2700K, cozy, intimate
- Scale refs: Lamp (20cm), Window (1m), Stars (infinity)

## Scale References
- **Quantum well thickness**: 3nm (1/30,000 human hair)
- **Phosphor particle**: 15µm (1/5 human hair)
- **LED package**: 3.5mm (grain of rice)
- **Flyback transformer**: 10mm (pencil eraser)
- **LED die**: 1mm (pinhead)
- **Quantum well photon**: 450nm wavelength

## Camera & Art Direction
- **aspect_ratio**: 9:16 vertical
- **style**: Cinematic engineering documentary — not explainer animation
- **depth_of_field**: Shallow for macro, deep for establishing
- **annotations**: Minimal, clean, technical font (IBM Plex Mono)
- **composition_rules**: ['Rule of thirds for establishing shots', 'Centered for technical cutaways', 'Leading lines for process flows', 'Negative space for scale']
- **color_grading**: Blue-yellow split for quantum/phosphor contrast

## Reference Image Relationships
| Ref ID | Subject | View Type | Derived From | Used In Scenes |
|--------|---------|-----------|--------------|----------------|
| REF-001 | LED die extreme macro — quantum wells + phosphor | Angled macro, 30° off-axis | Primary reference | S01, S05 |
| REF-002 | LED layer stack orthographic cross-section | Orthographic side view | Derived from REF-001 geometry | S02 |
| REF-003 | Single quantum well extreme macro — wavefunctions + photon | Extreme macro, dark field | New generation (zoom into REF-002) | S03 |
| REF-004 | YAG:Ce phosphor layer macro — blue→yellow conversion | Macro 50mm, 30° angle | New generation (zoom into REF-001 phosphor) | S04 |
| REF-005 | Flyback driver + LED package → room illumination | Sequence: macro → medium → wide → 16mm pull-back | New generation (driver + context) | S05 |

## Consistency Rules
1. Quantum well thickness ALWAYS 3nm (5 wells × 3nm)
2. Phosphor particle size ALWAYS 15µm (YAG:Ce)
3. LED package dimensions ALWAYS 3.5×3.5×2mm
4. Quantum well count ALWAYS 5 (InGaN/GaN MQWs)
5. Photon wavelength ALWAYS 450nm (blue) from QWs
6. Phosphor conversion ALWAYS blue→yellow (450nm→550-580nm)
7. Package geometry IDENTICAL across REF-001, S01, S05
8. Driver topology ALWAYS flyback with primary-side regulation
9. No gears, rotors, stators, or mechanical rotation in LED visuals
10. CCT range 2700K–6500K via phosphor thickness only