# QA_REPORT.md — led lighting

**Slug**: led_lighting
**Generated**: 2026-12-11T16:25:53.124924
**Overall Status**: WARNING
**Checks**: 83 | **Passed**: 38 | **Failed**: 0 | **Warnings**: 7

## Issues
### INFO: Narrative Purpose
**Message**: Scene S01 has unique purpose: Hook: Reveal the quantum magic inside every light ...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S02 has unique purpose: Discovery: The semiconductor sandwich that makes l...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S03 has unique purpose: Mechanism: Quantum confinement and photon birth...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S04 has unique purpose: Deep Dive: Phosphor conversion — blue becomes whit...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S05 has unique purpose: Payoff: From quantum cliff to your bedside lamp...
**File**: STORYBOARD.md

### INFO: Visual Distinctness
**Message**: All 5 reference images have unique compositions
**File**: prompts/images/

### INFO: Camera Choreography
**Message**: Good variety: 5 movement types: {'1) Locked (0-2s). 2) Slow pull back + rotate 20° (2-5s). 3) Rack focus: phosphor particles → spectral graph (5-8s).', '1) Macro driver (0-1s). 2) Cut to package (1-2s). 3) Room wide (2-3s). 4) Crane pull-back through window (3-5s).', '1) Locked on well (0-2s). 2) Rack focus to wavefunction overlap (2-4s). 3) Slow orbit 15° (4-6s). 4) Pull back to show all 5 wells (6-8s).', 'Smooth push through layers: phosphor → encapsulant → quantum wells', 'Static (subject animates: layer peel + carrier flow)'}
**File**: STORYBOARD.md

### INFO: Camera Choreography
**Message**: Good angle variety: 5 angles: {'Extreme macro, 100mm, 1mm from die surface', 'Extreme macro, dark field, perpendicular to well plane', 'Orthographic side view, 5mm from die edge', 'Sequence: Driver macro → LED package → room wide → window pull-back', 'Macro 50mm, angled 30° to phosphor surface'}
**File**: STORYBOARD.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Quantum well thickness ALWAYS 3nm (5 wells × 3nm)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Phosphor particle size ALWAYS 15µm (YAG:Ce)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: LED package dimensions ALWAYS 3.5×3.5×2mm
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Quantum well count ALWAYS 5 (InGaN/GaN MQWs)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Photon wavelength ALWAYS 450nm (blue) from QWs
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Phosphor conversion ALWAYS blue→yellow (450nm→550-580nm)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Package geometry IDENTICAL across REF-001, S01, S05
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Driver topology ALWAYS flyback with primary-side regulation
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: No gears, rotors, stators, or mechanical rotation in LED visuals
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: CCT range 2700K–6500K via phosphor thickness only
**File**: VISUAL_BIBLE.md

### INFO: Visual Consistency
**Message**: Primary color palette defined: ['#2D3A4A', '#4A4A4A', '#FFD700']
**File**: VISUAL_BIBLE.md

### WARNING: Narration Sync
**Message**: Scene S01: narration (9.6s) vs scene (4.0s) diff: 5.6s
**File**: STORYBOARD.md

**Details**:
- words: 24
- est_duration: 9.6
- scene_duration: 4.0

### WARNING: Narration Sync
**Message**: Scene S02: narration (10.4s) vs scene (5.0s) diff: 5.4s
**File**: STORYBOARD.md

**Details**:
- words: 26
- est_duration: 10.4
- scene_duration: 5.0

### WARNING: Narration Sync
**Message**: Scene S03: narration (11.6s) vs scene (8.0s) diff: 3.6s
**File**: STORYBOARD.md

**Details**:
- words: 29
- est_duration: 11.6
- scene_duration: 8.0

### WARNING: Narration Sync
**Message**: Scene S04: narration (15.6s) vs scene (8.0s) diff: 7.6s
**File**: STORYBOARD.md

**Details**:
- words: 39
- est_duration: 15.600000000000001
- scene_duration: 8.0

### WARNING: Narration Sync
**Message**: Scene S05: narration (15.6s) vs scene (5.0s) diff: 10.6s
**File**: STORYBOARD.md

**Details**:
- words: 39
- est_duration: 15.600000000000001
- scene_duration: 5.0

### INFO: Transition Logic
**Message**: SS01→SS02: Match cut specified
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS02→SS03: Macro zoom into single quantum well (REF-002 → REF-003)
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS03→SS04: Photon exits die → phosphor layer macro (REF-004)
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS04→SS05: Photon stream exits package → bulb → room (REF-001, REF-005)
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S01: 2 cues, BGM: True
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S02: 2 cues, BGM: False
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S03: 3 cues, BGM: False
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S04: 2 cues, BGM: False
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S05: 3 cues, BGM: True
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: BGM present: 2 cues, first at 0.0s
**File**: STORYBOARD.md

### INFO: Reference Mapping
**Message**: All 5 scene references have matching prompts, no unused prompts
**File**: STORYBOARD.md + prompts/images/

### INFO: Package Completeness
**Message**: Required file present: Story Blueprint
**File**: creative/STORY_BLUEPRINT.md

### INFO: Package Completeness
**Message**: Required file present: Visual Bible
**File**: creative/VISUAL_BIBLE.md

### INFO: Package Completeness
**Message**: Required file present: Storyboard
**File**: creative/STORYBOARD.md

### INFO: Package Completeness
**Message**: Required file present: Image Reference Index
**File**: creative/IMAGE_REFERENCE_INDEX.md

### INFO: Package Completeness
**Message**: Required file present: QA Report
**File**: creative/QA_REPORT.md

### WARNING: Package Completeness
**Message**: Required file missing: Narration
**File**: script/narration.md

### WARNING: Package Completeness
**Message**: Required file missing: Storyboard JSON
**File**: script/storyboard.json

### INFO: Package Completeness
**Message**: Required file present: Scene Manifest
**File**: script/scene_manifest.json

### INFO: Package Completeness
**Message**: Image prompts: 5 files
**File**: prompts/images/

### INFO: Package Completeness
**Message**: Flow prompts: 5 files
**File**: prompts/google-flow/
