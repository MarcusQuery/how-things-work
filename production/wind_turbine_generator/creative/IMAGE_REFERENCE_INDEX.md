# IMAGE_REFERENCE_INDEX.md — wind turbine generator

**Slug**: wind_turbine_generator
**Generated**: 2026-12-11T16:31:16.099067

## Reference Image Inventory
| Ref ID | Purpose | Subject | View Type | Scenes | Status |
|--------|---------|---------|-----------|--------|--------|
| REF-001 | Establish turbine at scale in landscape | Utility-scale wind turbine in open terrain, golden hour | Wide, low angle (15° up), slight off-center | S01, S05 | Required |
| REF-002 | Reveal complete drivetrain architecture | Nacelle cutaway: Rotor → main shaft → 3-stage planetary gearbox → generator | Exploded isometric, 30° elevation, 45° azimuth | S02 | Required |
| REF-003 | Show electromagnetic induction at air gap | Generator air gap macro: Rotor magnets (NdFeB) passing stator teeth. Magnetic field lines animated. | Extreme macro, perpendicular to air gap | S03 | Required |
| REF-004 | Show power converter signal flow | Power converter cabinet cutaway: Rectifier → DC link → Inverter → Filter → Grid | Cutaway cabinet, slight isometric 20° | S04 | Required |
| REF-005 | Show grid connection to home | Transmission lines → substation → distribution → neighborhood transformer → home service drop → light switch | Sequence: Wide TX → Substation → Distro → Pole → Switch macro → Landscape pull-back | S05 | Required |

## Deduplication Rules
- No two REFs show the same view of the same subject at the same scale
- Exterior views reused across scenes via camera movement, not new REFs
- Internal views are distinct REFs (cutaway ≠ macro ≠ schematic)

## Composition Requirements per Ref
- **REF-001**: Rule of thirds: nacelle at upper-left intersection. Blades form dynamic diagonals. Horizon at 1/3.
- **REF-002**: Symmetrical vertical stack. Rotation arrows: 15 RPM → 1500 RPM → 60Hz. Gear ratio labels.
- **REF-003**: Air gap centered. Magnet approaching tooth at 1/3. Sine wave bottom 20%.
- **REF-004**: Left-to-right flow. Signal overlay: Wild AC → Rectifier → DC → IGBT PWM → 60Hz sine → Grid sync scope. Green checkmark.
- **REF-005**: Vertical lines dominate (lines, poles, switch). Final pull-back centers turbine array.