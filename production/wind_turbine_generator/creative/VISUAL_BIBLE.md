# VISUAL_BIBLE.md — wind turbine generator

**Slug**: wind_turbine_generator
**Generated**: 2026-12-11T16:31:16.083935

## Master Subject Identity
**Subject**: Wind turbine drivetrain and generator
**Canonical Name**: Utility-scale wind turbine generator
**Variants**: Rotor assembly (3-blade), Nacelle exterior, Gearbox (3-stage planetary), Generator (doubly-fed induction / permanent magnet), Power converter cabinet

## Physical Geometry
| Component | Dimensions | Proportions | Shape |
|-----------|------------|-------------|-------|
| Rotor blades | 45-80m length | Tapered airfoil | Airfoil profile |
| Hub | 3-4m diameter | - | Spheroidal |
| Main shaft | 300-500mm dia x 2-3m | - | Cylindrical |
| Gearbox | 3-stage planetary | 1:100 ratio | Rectangular housing |
| Generator rotor | 1-2m diameter | - | Cylindrical |
| Generator stator | 1-2m diameter | - | Cylindrical |
| Power converter | Cabinet 2x1x0.5m | - | Rectangular |
| Tower | 80-120m height | Tapered | Conical |

## Materials & Surface Properties
| Material | Color (Hex) | Roughness | Reflectivity | Notes |
|----------|-------------|-----------|--------------|-------|
| GFRP/CFRP blade | #E0E0E0 | 0.2 | 0.15 | White/light gray, gelcoat finish |
| Ductile iron hub | #4A4A4A | 0.5 | 0.55 | Machined surfaces, painted |
| Forged steel shaft | #555555 | 0.3 | 0.6 | Polished journals |
| Cast iron gearbox | #3A3A3A | 0.4 | 0.35 | Machined flanges, painted |
| Electrical steel laminations | #707070 | 0.6 | 0.2 | Insulated, stacked |
| Copper windings | #B87333 | 0.1 | 0.85 | Enamel insulated |
| NdFeB magnets | #1A1A1A | 0.3 | 0.7 | Nickel-coated, glossy black |
| Tower steel | #4A4A4A | 0.35 | 0.4 | Galvanized or painted white |

## Color Palette
- **primary**: #2D3A4A, #4A4A4A, #B87333
- **accent**: #00BFFF, #FF8C00, #32CD32
- **ui**: #FFFFFF, #FFD700, #FF4444

## Lighting Language
- **turbine_exterior**: 5600K — Daylight on white blades
  - Key: 45° elevation, Fill ratio: 0.3, Volumetric: False
- **nacelle_interior**: 5000K — Technical even lighting
  - Key: Frontal + top, Fill ratio: 0.7, Volumetric: False
- **generator_macro**: 5500K — Ring + accent for magnetic viz
  - Key: Ring + side, Fill ratio: 0.2, Volumetric: False
- **gearbox_cutaway**: 5000K — Edge highlights on cut faces
  - Key: Perpendicular to cut, Fill ratio: 0.5, Volumetric: False

## Environment Definitions
### turbine_field
Open terrain, multiple turbines
- Lighting: turbine_exterior (5600K)
- Atmosphere: Atmospheric perspective, ground clutter
- Scale refs: Tower (80m), Human (1.7m), Container (12m)
### nacelle_interior
Compact machinery space
- Lighting: nacelle_interior (5000K)
- Atmosphere: Technical, organized, labeled
- Scale refs: Generator (1.5m), Gearbox (1m)

## Scale References
- **Blade length**: 45-80m (half football field)
- **Rotor diameter**: 90-160m
- **Tower height**: 80-120m (25-40 stories)
- **Generator**: 1-2m diameter
- **Gearbox**: 2x1x1m (car engine size)

## Camera & Art Direction
- **aspect_ratio**: 9:16 vertical
- **style**: Cinematic engineering documentary — not explainer animation
- **depth_of_field**: Shallow for macro, deep for establishing
- **annotations**: Minimal, clean, technical font (IBM Plex Mono)
- **composition_rules**: ['Rule of thirds for establishing shots', 'Centered for technical cutaways', 'Leading lines for process flows', 'Negative space for scale']
- **color_grading**: Teal-orange split for sky/industrial contrast

## Reference Image Relationships
| Ref ID | Subject | View Type | Derived From | Used In Scenes |
|--------|---------|-----------|--------------|----------------|
| REF-001 | Turbine exterior in landscape | Wide, low angle | Primary reference | S01, S05 |
| REF-002 | Nacelle cutaway - drivetrain | Isometric cutaway | Derived from REF-001 | S02 |
| REF-003 | Generator rotor/stator macro | Extreme close-up | Zoom into REF-002 | S03 |
| REF-004 | Power converter cabinet | Cutaway, schematic | New generation | S04 |
| REF-005 | Grid connection / transmission | Wide environmental | Context from REF-001 | S05 |

## Consistency Rules
1. Blade length and taper consistent across all views
2. Hub geometry identical in exterior and cutaway views
3. Gearbox ratio visually represented (small to large gears)
4. Generator rotor/stator proportions consistent
5. Tower taper and color consistent
6. Magnetic field visualization style consistent