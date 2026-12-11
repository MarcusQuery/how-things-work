# QA_REPORT.md — wind turbine generator

**Slug**: wind_turbine_generator
**Generated**: 2026-12-11T16:31:16.151795
**Overall Status**: WARNING
**Checks**: 86 | **Passed**: 40 | **Failed**: 0 | **Warnings**: 6

## Issues
### INFO: Narrative Purpose
**Message**: Scene S01 has unique purpose: Hook: Contrast visible simplicity with hidden comp...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S02 has unique purpose: Discovery: Drivetrain architecture revealed...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S03 has unique purpose: Mechanism: Electromagnetic induction in action...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S04 has unique purpose: Deep Dive: Power electronics tame the wild wind...
**File**: STORYBOARD.md

### INFO: Narrative Purpose
**Message**: Scene S05 has unique purpose: Payoff: Connect to viewer's light switch...
**File**: STORYBOARD.md

### INFO: Visual Distinctness
**Message**: All 5 reference images have unique compositions
**File**: prompts/images/

### INFO: Camera Choreography
**Message**: Good variety: 5 movement types: {'1) Locked (0-3s). 2) Rack focus magnet→coil (3-4s). 3) Slow orbit 10° (4-8s).', 'Dolly forward 40m over 4s, slight crane up', 'Slow orbit 20°, signal flow arrows animate', 'Slow orbit 15° over 5s, components animate in', '1) Tracking along lines (0-2s). 2) Macro on switch (2-3s). 3) Crane pull-back to wide (3-5s).'}
**File**: STORYBOARD.md

### INFO: Camera Choreography
**Message**: Good angle variety: 5 angles: {'Isometric, 30° elevation, 45° azimuth', 'Cutaway cabinet, isometric 30°', 'Low angle, 35mm, 50m from turbine', 'Macro, perpendicular to air gap, 5cm', 'Tracking along lines → macro switch → pull back to landscape'}
**File**: STORYBOARD.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Blade length and taper consistent across all views
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Hub geometry identical in exterior and cutaway views
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Gearbox ratio visually represented (small to large gears)
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Generator rotor/stator proportions consistent
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Tower taper and color consistent
**File**: VISUAL_BIBLE.md

### INFO: Technical Accuracy
**Message**: Consistency rule enforced: Magnetic field visualization style consistent
**File**: VISUAL_BIBLE.md

### INFO: Visual Consistency
**Message**: Primary color palette defined: ['#2D3A4A', '#4A4A4A', '#B87333']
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
**Message**: Scene S01: narration (12.4s) vs scene (4.0s) diff: 8.4s
**File**: STORYBOARD.md

**Details**:
- words: 31
- est_duration: 12.4
- scene_duration: 4.0

### WARNING: Narration Sync
**Message**: Scene S02: narration (12.0s) vs scene (5.0s) diff: 7.0s
**File**: STORYBOARD.md

**Details**:
- words: 30
- est_duration: 12.0
- scene_duration: 5.0

### WARNING: Narration Sync
**Message**: Scene S03: narration (13.6s) vs scene (8.0s) diff: 5.6s
**File**: STORYBOARD.md

**Details**:
- words: 34
- est_duration: 13.6
- scene_duration: 8.0

### WARNING: Narration Sync
**Message**: Scene S04: narration (14.8s) vs scene (8.0s) diff: 6.8s
**File**: STORYBOARD.md

**Details**:
- words: 37
- est_duration: 14.8
- scene_duration: 8.0

### WARNING: Narration Sync
**Message**: Scene S05: narration (14.4s) vs scene (5.0s) diff: 9.4s
**File**: STORYBOARD.md

**Details**:
- words: 36
- est_duration: 14.399999999999999
- scene_duration: 5.0

### INFO: Transition Logic
**Message**: SS01→SS02: Match cut specified
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS02→SS03: Zoom into generator air gap (REF-002 → REF-003)
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS03→SS04: Pull back from generator → power converter cabinet (REF-004)
**File**: STORYBOARD.md

### INFO: Transition Logic
**Message**: SS04→SS05: Pull back from cabinet → transmission lines → landscape (REF-001, REF-005)
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S01: 2 cues, BGM: True
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S02: 2 cues, BGM: False
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S03: 2 cues, BGM: False
**File**: STORYBOARD.md

### INFO: Sound Design
**Message**: Scene S04: 3 cues, BGM: False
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
