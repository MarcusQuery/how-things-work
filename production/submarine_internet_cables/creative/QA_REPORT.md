# QA_REPORT.md — submarine internet cables

**Slug**: submarine_internet_cables
**Generated**: 2026-12-11T16:31:30.777976
**Overall Status**: WARNING
**Checks**: 94 | **Passed**: 44 | **Failed**: 0 | **Warnings**: 6

## Issues
### INFO: Narrative Purpose
**Message**: Scene S01 has unique purpose: Hook: Reveal the invisible global infrastructure...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S02 has unique purpose: Discovery: Reveal the cable's layered anatomy...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S03 has unique purpose: Mechanism: Light propagation and amplification...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S04 has unique purpose: Deep Dive: Wavelength Division Multiplexing — 80 l...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S05 has unique purpose: Payoff: Connect engineering to viewer's experience...
**File**: STORYBOARD.md

### INFO: Visual Distinctness
**Message**: All 5 reference images have unique compositions
**File**: prompts/images/

### INFO: Camera Choreography
**Message**: Good variety: 5 movement types: {'Smooth pull-back + dolly out (continuous 4s)', 'Static (layer separation is subject animation)', '1) Tracking shot along cable tray. 2) Macro on connector. 3) Match cut to screen. 4) Globe crane pull-back.', '1) Locked macro (0-2s). 2) Pull back to spectral analyzer (2-4s). 3) Crane up to globe (4-8s).', '1) Locked on fiber end (0-2s). 2) Rack focus to core center + slow dolly (2-4s). 3) Cut to repeater isometric (4-6s). 4) Dolly back to fiber exit (6-8s)'}
**File**: STORYBOARD.md

### INFO: Camera Choreography
**Message**: Good angle variety: 5 angles: {'Macro, 50mm equiv, 2cm from fiber end-face', 'Macro fiber → spectral view → global map (3-stage)', 'Extreme macro, dark field, ring light', 'Landing station medium → macro patch cord → device screen → globe pull-back', 'Orthographic, 30cm, side view'}
**File**: STORYBOARD.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Cable outer diameter NEVER changes between shots (always 20-30mm)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Steel armor color ALWAYS #5A5A5A (galvanized steel)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Copper conductor color ALWAYS #B87333 (fresh copper)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: PE sheath color ALWAYS #1A1A2E (matte black/blue)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Fiber core/cladding ratio ALWAYS 1:12.5 (9µm:125µm)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Repeater housing geometry IDENTICAL across all views
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Water color/clarity consistent within each environment
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Lighting direction consistent within each scene
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Laser light in fiber ONLY visible in macro view (REF-003)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: No gears, drive shafts, bearings, or rotor/stator in cable visuals
**File**: VISUAL_BIBLE.md

### INFO: Visual Consistency
**Message**: Primary color palette defined: ['#1A1A2E', '#5A5A5A', '#B87333']
**File**: VISUAL_BIBLE.md

### INFO: Flow Duration Match
**Message**: Scene S01 duration 4.0s compatible with 4s generation
**File**: prompts/google-flow/S01.md

### INFO: Flow Duration Match
**Message**: Scene S02 duration 5.0s compatible with 5s generation
**File**: prompts/google-flow/S02.md

### INFO: Flow Duration Match
**Message**: Scene S03 duration 8.0s compatible with 8s generation
**File**: prompts/google-flow/S03.md

### INFO: Flow Duration Match
**Message**: Scene S04 duration 8.0s compatible with 8s generation
**File**: prompts/google-flow/S04.md

### INFO: Flow Duration Match
**Message**: Scene S05 duration 5.0s compatible with 5s generation
**File**: prompts/google-flow/S05.md

### WARNING: Narration Sync
**Message**: Scene S01: narration (6.8s) vs scene (4.0s) diff: 2.8s
**File**: STORYBOARD.md

**Details**:
- words: 17
- est_duration: 6.8
- scene_duration: 4.0

### WARNING: Narration Sync
**Message**: Scene S02: narration (8.8s) vs scene (5.0s) diff: 3.8s
**File**: STORYBOARD.md

**Details**:
- words: 22
- est_duration: 8.8
- scene_duration: 5.0

### WARNING: Narration Sync
**Message**: Scene S03: narration (11.6s) vs scene (8.0s) diff: 3.6s
**File**: STORYBOARD.md

**Details**:
- words: 29
- est_duration: 11.6
- scene_duration: 8.0

### WARNING: Narration Sync
**Message**: Scene S04: narration (16.0s) vs scene (8.0s) diff: 8.0s
**File**: STORYBOARD.md

**Details**:
- words: 40
- est_duration: 16.0
- scene_duration: 8.0

### WARNING: Narration Sync
**Message**: Scene S05: narration (14.0s) vs scene (5.0s) diff: 9.0s
**File**: STORYBOARD.md

**Details**:
- words: 35
- est_duration: 14.0
- scene_duration: 5.0

### INFO: Transition Logic
**Message**: SS01→SS02: Match cut specified
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS02→SS03: Macro zoom into single fiber core (REF-002 → REF-003)
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS03→SS04: WDM visualization: pulse splits into colored channels → map view
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS04→SS05: Crane down from globe to landing station (REF-005)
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

### INFO: Package Completeness
**Message**: Required file present: Storyboard JSON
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
