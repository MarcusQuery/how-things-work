# IMAGE_REFERENCE_INDEX.md — led lighting

**Slug**: led_lighting
**Generated**: 2026-12-11T16:25:34.395729

## Reference Image Inventory
| Ref ID | Purpose | Subject | View Type | Scenes | Status |
|--------|---------|---------|-----------|--------|--------|
| REF-001 | Establish LED die at quantum scale — the photon birthplace | LED die extreme macro: InGaN/GaN multiple quantum wells, phosphor layer, package outline | Angled macro, 30° off-axis, showing layer stack depth | S01, S05 | Required |
| REF-002 | Reveal LED layer stack and carrier flow — the semiconductor sandwich | LED die orthographic cross-section. All layers labeled. Electron/hole flow arrows. | Orthographic side view, perpendicular to layers | S02 | Required |
| REF-003 | Show quantum wavefunction overlap and photon emission in a single well | Single InGaN quantum well (3nm) extreme macro. Electron/hole wavefunctions, recombination event, photon. | Extreme macro, perpendicular to well plane, dark field | S03 | Required |
| REF-004 | Show phosphor conversion — blue photons become white light | YAG:Ce phosphor layer macro. Blue photons (450nm) incident. Yellow photons (550-580nm) emitted. CCT slider. | Macro 50mm, 30° angle to surface, showing particle depth | S04 | Required |
| REF-005 | Show driver electronics and room-scale illumination — from quantum to home | Flyback driver + LED package → room illumination. AC mains → PFC → flyback → constant current → LED → room. | Sequence: driver macro → LED package → room wide → window pull-back | S05 | Required |

## Deduplication Rules
- No two REFs show the same view of the same subject at the same scale
- Exterior views reused across scenes via camera movement, not new REFs
- Internal views are distinct REFs (cutaway ≠ macro ≠ schematic)

## Composition Requirements per Ref
- **REF-001**: Rule of thirds: QW stack left third, phosphor center, leads right. Leading lines from contacts to QWs.
- **REF-002**: Symmetrical layer stack. Labels for each layer (thin technical font). Carrier flow arrows. Scale bar: 1µm.
- **REF-003**: Well centered horizontally. Overlap at 1/3. Band diagram overlay top. Photon exits right.
- **REF-004**: Phosphor particles fill left. Blue→yellow conversion at center. Spectral graph right with CCT slider.
- **REF-005**: Sequence: driver left → package center → lamp right. Final: stars centered.