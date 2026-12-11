# Architecture V2 — Creative Engine Redesign

## Overview

This document describes the redesigned architecture for the How Things Work YouTube Shorts production system. The new architecture implements a **creative engine** with seven distinct roles that work together to produce technically accurate, visually consistent, and narratively compelling educational content.

## The Seven Creative Roles

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        CREATIVE ENGINE PIPELINE                                 │
├─────────────────────────────────────────────────────────────────────────────────┤
│                                                                                 │
│  ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐         │
│  │  STORY DIRECTOR  │───▶│ TECHNICAL RESEARCH│───▶│ CINEMATIC        │         │
│  │                  │    │    DIRECTOR       │    │ STORYBOARD       │         │
│  │ - Hook design    │    │ - Claim ledger    │    │  DIRECTOR        │         │
│  │ - Curiosity arc  │    │ - Source vetting  │    │ - Scene design   │         │
│  │ - Payoff plan    │    │ - Fact verification│   │ - Camera choreo  │         │
│  └──────────────────┘    └──────────────────┘    └────────┬─────────┘         │
│                                                           │                   │
│                                                           ▼                   │
│  ┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐         │
│  │ VISUAL CONTINUITY│◀───│ REFERENCE IMAGE  │◀───│ GOOGLE FLOW      │         │
│  │   SUPERVISOR     │    │    DIRECTOR      │    │ PROMPT ENGINEER  │         │
│  │ - Visual Bible   │    │ - Unique refs    │    │ - Per-scene      │         │
│  │ - Material specs │    │ - Scene mapping  │    │   temporal plans │         │
│  │ - Color palette  │    │ - Composition    │    │ - Upload specs   │         │
│  └──────────────────┘    └──────────────────┘    └────────┬─────────┘         │
│                                                           │                   │
│                                                           ▼                   │
│                                                ┌──────────────────┐             │
│                                                │ PROMPT QUALITY   │             │
│                                                │    AUDITOR       │             │
│                                                │ - Similarity chk │             │
│                                                │ - Completeness   │             │
│                                                │ - Technical acc  │             │
│                                                └──────────────────┘             │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## Role 1: Story Director

**Responsibility**: Design the narrative arc for a 30-second educational short.

**Inputs**: Approved topic, technical summary from research.

**Outputs**: `creative/STORY_BLUEPRINT.md`

### Story Blueprint Structure

```markdown
# STORY_BLUEPRINT.md

## Core Question
What question does this video answer? (One sentence)

## Curiosity Hook
What surprising fact or counter-intuitive reality creates immediate interest?
- Opening line (spoken):
- Opening visual:

## Why Should They Care?
Real-world relevance: Who uses this? What fails without it? What's the scale?

## Central Mechanism
The ONE physical process that explains the topic. (Not a list — one mechanism.)

## Information Architecture
| Beat | Time | Purpose | Key Revelation |
|------|------|---------|----------------|
| Hook | 0-4s | Curiosity | [Specific surprising fact] |
| Discovery | 4-9s | Context | [What/where/why it exists] |
| Mechanism | 9-17s | Core explanation | [How the central mechanism works] |
| Deep Dive | 17-25s | Critical detail | [The non-obvious part that makes it work] |
| Payoff | 25-30s | Resolution | [Answer to hook question + memorable takeaway] |

## Visual Reveal Strategy
The single most memorable visual moment in the video.

## Constraints
- One central mechanism only
- No fictional stories
- Technical accuracy over drama
- Visuals must match narration beat-for-beat
```

---

## Role 2: Technical Research Director

**Responsibility**: Build a verified claim ledger from authoritative sources.

**Inputs**: Topic, source URLs from research phase.

**Outputs**: `research/claim-ledger.csv`, `research/sources.md`

### Claim Ledger Format (CSV)

```csv
claim_id,claim_text,category,confidence,source_urls,notes,verified
CLM-001,"Submarine cables use erbium-doped fiber amplifiers (EDFAs) every 50-100km",specification,high,"https://ieeexplore.ieee.org/doc/12345",,true
CLM-002,"The optical fiber core is 8-10 microns diameter",specification,high,"https://www.corning.com/fiber",,true
CLM-003,"Steel armor wires protect cables in shallow water",mechanical_operation,high,"https://www.submarinecablemap.com/",,true
CLM-004,"Copper conductor carries 10-20kV DC power to repeaters",specification,medium,"https://www.itu.int/submarine","Design-dependent: some cables use aluminum",false
```

### Categories
- `mechanical_operation` — How parts move/interact
- `specification` — Measurements, dimensions, ratings
- `physics_principle` — Fundamental laws (Faraday, thermodynamics, etc.)
- `historical` — Invention, development, first deployment
- `visual_metaphor` — Simplified representation (must be labeled as such)

### Confidence Levels
- `high` — Multiple authoritative sources, direct measurement
- `medium` — Single authoritative source, or consistent across sources
- `low` — Inferred, simplified, or single non-authoritative source
- `disputed` — Conflicting information in sources

---

## Role 3: Cinematic Storyboard Director

**Responsibility**: Translate the story blueprint into a scene-by-scene visual plan with specific camera choreography.

**Inputs**: STORY_BLUEPRINT.md, claim ledger.

**Outputs**: `creative/STORYBOARD.md`

### Storyboard Structure

```markdown
# STORYBOARD.md

## Scene Count
N scenes (determined by content, not fixed at 5)

## Scenes

### S01 — [Narrative Purpose]
**Time**: 0.0-4.0s
**Narration**: "[Exact spoken text]"
**Opening Visual**: [Precise description of first frame]
**Main Action**: [What moves, changes, or is revealed]
**Closing Visual**: [Precise description of last frame]
**Camera**: 
  - Position: [e.g., "Low angle, 2m from cable ship bow"]
  - Movement: [e.g., "Slow dolly forward 3m over 4s"]
  - Lens: [e.g., "24mm equivalent, f/2.8"]
  - Focus: [e.g., "Rack from ship deck to cable entering water"]
**Reference Images**: [REF-001, REF-002]
**Flow Generation**: [Image-to-video / Text-to-video / Video-to-video]
**Duration**: 4.0s
**Transition to S02**: [e.g., "Match cut: cable entering water → underwater cable"]
**Sound Cues**: [SFX-001: "Ocean swell + ship engine hum", BGM-001 start]
**Continuity Requirements**: [Cable color, diameter, water appearance]

### S02 — [Narrative Purpose]
...
```

### Camera Choreography Vocabulary
- **Static** — Locked off, no movement
- **Dolly** — Physical camera movement toward/away
- **Truck** — Lateral physical movement
- **Pedestal** — Vertical physical movement
- **Pan** — Horizontal rotation
- **Tilt** — Vertical rotation
- **Orbit** — Circular around subject
- **Crane** — Vertical + horizontal combined
- **Rack Focus** — Focus shift between planes
- **Zoom** — Optical zoom (avoid unless intentional)
- **Macro Tracking** — Extreme close-up following micro-motion

### Transition Types
- **Hard Cut** — Instant
- **Match Cut** — Visual continuity across cut
- **J-Cut** — Audio leads video
- **L-Cut** — Video leads audio
- **Crossfade** — Dissolve (use sparingly)
- **Morph** — AI-assisted shape transition (Flow-specific)

---

## Role 4: Visual Continuity Supervisor

**Responsibility**: Define the canonical visual identity of every object, material, and environment.

**Inputs**: Storyboard, claim ledger, reference materials.

**Outputs**: `creative/VISUAL_BIBLE.md`

### Visual Bible Structure

```markdown
# VISUAL_BIBLE.md

## Master Subject Identity
**Subject**: [e.g., "Submarine fiber-optic cable system"]
**Canonical Name**: [Used consistently across all prompts]
**Variants**: [e.g., "Armored shallow-water", "Lightweight deep-water", "Repeater housing"]

## Physical Geometry
| Component | Dimensions | Proportions | Shape |
|-----------|------------|-------------|-------|
| Optical fiber core | 8-10 µm | 1:125 vs cladding | Cylindrical |
| Cladding | 125 µm | 1:1.6 vs coating | Cylindrical |
| Coating | 245 µm | - | Cylindrical |
| Buffer tube | 2-3 mm | - | Cylindrical |
| Central strength member | 3-5 mm | - | Cylindrical (steel/FRP) |
| Steel armor wires | 2-4 mm | 12-18 wires | Helical |
| Copper conductor | 10-15 mm | - | Cylindrical |
| Polyethylene sheath | 20-30 mm | - | Cylindrical |

## Materials & Surface Properties
| Material | Color (Hex) | Roughness | Reflectivity | Notes |
|----------|-------------|-----------|--------------|-------|
| Silica glass (fiber) | #E8E8F0 | 0.02 | 0.04 | Nearly transparent |
| Acrylate coating | #D0D0D0 | 0.15 | 0.08 | Matte |
| Steel armor | #5A5A5A | 0.45 | 0.65 | Galvanized, slight texture |
| Copper conductor | #B87333 | 0.10 | 0.85 | Bright when fresh |
| PE sheath | #1A1A2E | 0.30 | 0.15 | Matte black/blue |
| Repeater housing | #3A3A3A | 0.25 | 0.40 | Pressure-resistant alloy |

## Color Palette
- **Primary**: #1A1A2E (deep ocean), #5A5A5A (steel), #B87333 (copper)
- **Accent**: #00D4FF (laser light in fiber), #FF6B35 (thermal), #00FF88 (data pulse)
- **UI/Annotation**: #FFFFFF (white), #FFD700 (gold highlights)

## Lighting Language
- **Underwater**: Directional caustic patterns, 4500K-6500K, volumetric scattering
- **Ship deck**: Harsh sunlight 5600K, hard shadows, specular highlights on metal
- **Repeater interior**: Cool white 5000K, even, technical
- **Macro fiber**: Ring light + dark field, 5500K, high contrast

## Environment Definitions
- **Deep ocean**: 4000m, near-zero light, bioluminescence particles, silt
- **Continental shelf**: 100m, filtered blue-green, visible surface
- **Landing station**: Clean industrial, cable trays, termination frames
- **Cable ship deck**: Working deck, tension machinery, spooling equipment

## Scale References
- **Human**: 1.7m (for ship/deck shots)
- **Shipping container**: 12m (for scale on deck)
- **Cable diameter**: 20-30mm (thumb-sized)
- **Repeater**: 300mm x 150mm (shoebox)

## Camera & Art Direction
- **Aspect ratio**: 9:16 vertical (1080x1920 or 720x1280)
- **Style**: Cinematic engineering documentary — not "explainer animation"
- **Depth of field**: Shallow for macro, deep for establishing
- **Color grading**: Teal-orange split for underwater/industrial contrast
- **Annotations**: Minimal, clean, technical font (IBM Plex Mono)

## Reference Image Relationships
| Ref ID | Subject | View Type | Derived From | Used In Scenes |
|--------|---------|-----------|--------------|----------------|
| REF-001 | Armored cable exterior | Wide, low angle | Primary reference | S01, S05 |
| REF-002 | Cable cross-section | Cutaway, macro | Derived from REF-001 | S02 |
| REF-003 | Optical fiber macro | Extreme close-up | New generation | S03 |
| REF-004 | EDFA repeater module | Cutaway, isometric | New generation | S04 |
| REF-005 | Landing station termination | Wide, environmental | Derived from REF-001 | S05 |

## Consistency Rules
1. Cable diameter NEVER changes between shots
2. Steel armor color ALWAYS #5A5A5A
3. Fiber core ALWAYS visible as distinct from cladding in cross-section
4. Repeater housing geometry IDENTICAL across all views
5. Water color/clarity consistent within each environment
6. Lighting direction consistent within each scene
```

---

## Role 5: Reference Image Director

**Responsibility**: Identify the minimal set of unique reference images needed, define each precisely, and map them to scenes.

**Inputs**: Visual Bible, Storyboard.

**Outputs**: `creative/IMAGE_REFERENCE_INDEX.md`, `prompts/images/REF-XXX.md`

### Image Reference Index

```markdown
# IMAGE_REFERENCE_INDEX.md

## Reference Image Inventory
| Ref ID | Purpose | Subject | View Type | Scenes | Status |
|--------|---------|---------|-----------|--------|--------|
| REF-001 | Establish cable at scale | Armored cable on ship deck | Wide, low angle | S01, S05 | Required |
| REF-002 | Reveal internal structure | Cable cross-section | Cutaway, orthographic | S02 | Required |
| REF-003 | Show light propagation | Optical fiber core/cladding | Extreme macro | S03 | Required |
| REF-004 | Explain amplification | EDFA repeater module | Cutaway, isometric | S04 | Required |
| REF-005 | Show termination | Landing station cable entry | Wide, environmental | S05 | Required |

## Deduplication Rules
- No two REFs show the same view of the same subject at the same scale
- Exterior views reused across scenes via camera movement, not new REFs
- Internal views are distinct REFs (cutaway ≠ macro ≠ schematic)

## Composition Requirements per Ref
- **REF-001**: Cable coils on ship deck, worker for scale, ocean horizon
- **REF-002**: Clean cut through all layers, labeled, orthographic
- **REF-003**: Laser light visible in core, dark cladding, 400x magnification
- **REF-004**: Pump laser → erbium fiber → signal gain, cutaway housing
- **REF-005**: Cable entering building, termination frame, strain relief
```

### Per-Reference Prompt File (`prompts/images/REF-XXX.md`)

Each prompt file contains the complete structured brief AND a final copyable natural-language prompt.

---

## Role 6: Google Flow Prompt Engineer

**Responsibility**: Create detailed, temporally-structured video generation prompts for each scene.

**Inputs**: Storyboard scenes, Visual Bible, Reference Image Index.

**Outputs**: `prompts/google-flow/SXX.md`

### Flow Prompt Structure

```markdown
# SXX.md — Google Flow Video Prompt

## Scene Metadata
- **Scene ID**: S03
- **Duration**: 4.0s (target)
- **Flow Mode**: Image-to-Video (reference: REF-003)
- **Aspect Ratio**: 9:16 (1080x1920)
- **Model**: [User-selected from config/google_flow.yaml]

## Reference Image
- **Upload**: REF-003.png (optical fiber macro)
- **Role**: Primary subject — the fiber cross-section with laser light

## Temporal Action Plan (4.0s)

### 0.0-1.0s — Establish
- **Camera**: Locked macro position, perpendicular to fiber end-face
- **Subject**: Static fiber cross-section, core dark
- **Action**: None — establish geometry
- **Lighting**: Ring light on, dark field

### 1.0-2.5s — Activate
- **Camera**: Begin slow rack focus from cladding to core center
- **Subject**: 1550nm laser pulse enters core (invisible IR → visible blue proxy)
- **Action**: Light propagates down core, total internal reflection visible at boundaries
- **Camera**: Simultaneous slow dolly forward 10% (reveal length)

### 2.5-3.5s — Demonstrate
- **Camera**: Locked at new position
- **Subject**: Multiple pulses in sequence (WDM channels — different colors)
- **Action**: Pulses travel without crossing, maintain separation
- **Annotation**: Brief "WDM: 80 channels" label (fade in/out)

### 3.5-4.0s — Transition
- **Camera**: Pull back + rotate 15° to reveal fiber continuing into cable
- **Subject**: Fiber merges with buffer tube cross-section (link to REF-002)
- **Action**: End on composition matching S04 opening

## Camera Specification
- **Start Position**: Macro, 50mm equivalent, 5cm from subject
- **Movement**: Rack focus (1.0-2.5s) + slow dolly (1.5-3.0s) + pull-back+rotate (3.5-4.0s)
- **Speed**: Rack focus 1.5s, dolly 1.5s, pull-back 0.5s
- **End Position**: Medium-macro, 7cm, 15° rotation

## Technical Restrictions
- NO: Fiber bending beyond 30mm radius
- NO: Light leaking from core into cladding
- NO: Pulse dispersion (keep pulses sharp)
- NO: Color shift between pulses
- MAINTAIN: Core/cladding diameter ratio 1:12.5
- MAINTAIN: Pulse speed consistent (visual proxy for c/1.5)

## Flow Settings Checklist
- [ ] Aspect ratio: 9:16
- [ ] Resolution: 1080x1920 (or model max)
- [ ] Duration: 4s (or closest supported)
- [ ] Reference image uploaded: REF-003.png
- [ ] Seed: [Record for reproducibility]
```

---

## Role 7: Prompt Quality Auditor

**Responsibility**: Automated + manual review of all prompts before production package delivery.

**Inputs**: All generated prompt files.

**Outputs**: `QA_REPORT.md`

### Audit Checks

| Check | Method | Threshold |
|-------|--------|-----------|
| Narrative purpose per scene | LLM semantic analysis | Every scene has unique purpose |
| Visual distinctness | Embedding similarity (CLIP) | < 0.75 between scenes |
| Camera choreography variety | Enum coverage | ≥ 3 movement types per video |
| Technical accuracy | Claim ledger cross-ref | 100% components in claims |
| Visual consistency | Visual Bible compliance | 0 violations |
| Prompt completeness | Schema validation | All required fields present |
| Flow duration match | Config check | Within model capabilities |
| Narration sync | Timeline validation | ±0.5s per scene |
| Transition logic | Storyboard review | Logical visual continuity |

### Automated Similarity Detection

```python
# Pseudocode for prompt auditor
def audit_prompts(image_prompts, flow_prompts, visual_bible):
    issues = []
    
    # Check image prompt similarity
    for i, p1 in enumerate(image_prompts):
        for p2 in image_prompts[i+1:]:
            sim = clip_similarity(p1.full_prompt, p2.full_prompt)
            if sim > 0.85:
                issues.append(f"HIGH similarity: {p1.ref_id} vs {p2.ref_id} ({sim:.2f})")
    
    # Check camera movement variety
    movements = [fp.camera_movement for fp in flow_prompts]
    unique_movements = set(movements)
    if len(unique_movements) < 3:
        issues.append(f"Only {len(unique_movements)} camera movement types")
    
    # Check component accuracy
    for fp in flow_prompts:
        mentioned = extract_components(fp.mechanical_actions)
        claimed = visual_bible.components
        for m in mentioned:
            if m not in claimed:
                issues.append(f"UNVERIFIED component '{m}' in {fp.scene_id}")
    
    return issues
```

---

## Production Package Structure (V2)

```
production/topic-slug/
├── research/
│   ├── sources.md                    # Source documents with excerpts
│   ├── claim-ledger.csv              # Verified claims (CSV)
│   └── source-cache/                 # Cached HTML/PDF
├── script/
│   ├── narration.md                  # Full narration text
│   └── narration-chunks.json         # Per-scene chunks with timing
├── creative/
│   ├── STORY_BLUEPRINT.md            # Story Director output
│   ├── VISUAL_BIBLE.md               # Visual Continuity Supervisor output
│   ├── STORYBOARD.md                 # Cinematic Storyboard Director output
│   └── IMAGE_REFERENCE_INDEX.md      # Reference Image Director output
├── prompts/
│   ├── images/
│   │   ├── REF-001.md                # Complete image prompt
│   │   ├── REF-002.md
│   │   └── ...
│   └── google-flow/
│       ├── S01.md                    # Complete Flow prompt
│       ├── S02.md
│       └── ...
├── references/
│   ├── REF-001.png                   # User-downloaded
│   ├── REF-002.png
│   └── ...
├── flow/
│   ├── handoff-checklist.md          # Step-by-step manual workflow
│   ├── generation-log.csv            # User records: model, seed, credits
│   └── clip-manifest.json            # Expected clips with metadata
├── clips/
│   ├── S01.mp4                       # User-downloaded
│   ├── S02.mp4
│   └── ...
├── audio/
│   ├── narration/
│   │   ├── full.wav
│   │   └── chunks/
│   ├── sfx/
│   ├── music/
│   └── sound-cue-sheet.md
├── subtitles/
├── exports/
├── QA_REPORT.md                      # Prompt Quality Auditor output
└── manifest.json                     # Master tracking
```

---

## Configuration Extensions

### `config/google_flow.yaml`

```yaml
google_flow:
  model: "veo-2"                    # User-selected
  supported_durations: [4, 5, 8]    # Seconds
  max_resolution: "1080x1920"
  aspect_ratio: "9:16"
  credits_per_generation:
    video_4s: 15
    video_5s: 18
    video_8s: 25
    image: 2
  daily_limits:
    video_credits: 100
    image_credits: 50
  reference_image_support: true
  last_verified: "2026-12-10"
  notes: "Free tier limits as of verification date"
```

### `config/visual_bible_defaults.yaml`

```yaml
visual_defaults:
  aspect_ratio: "9:16"
  style: "cinematic_engineering_documentary"
  color_palette:
    primary: ["#1A1A2E", "#5A5A5A", "#B87333"]
    accent: ["#00D4FF", "#FF6B35", "#00FF88"]
  lighting_presets:
    underwater: "caustic_4500K"
    ship_deck: "harsh_sun_5600K"
    technical: "even_5000K"
    macro: "ring_darkfield_5500K"
```

---

## Implementation Status

| Module | Status | Notes |
|--------|--------|-------|
| Story Director | 🔄 In Progress | New module needed |
| Technical Research Director | ✅ Exists | Enhance claim ledger |
| Cinematic Storyboard Director | 🔄 Redesign | Replace builder.py |
| Visual Continuity Supervisor | 🔄 New | Visual Bible module |
| Reference Image Director | 🔄 Redesign | Replace image_prompts |
| Google Flow Prompt Engineer | 🔄 Redesign | Replace flow_prompts |
| Prompt Quality Auditor | 🔄 New | QA module |
| Local TTS | ✅ Exists | Add voice license tracking |
| Sound Design | ✅ Exists | Enhance cue sheet |
| FFmpeg Assembly | ✅ Exists | Add QA validation |
| Production Manager | ✅ Exists | Add new document types |
| CLI | ✅ Exists | Add new commands |

---

## Migration Notes

### Breaking Changes from V1
1. **Fixed 5-scene limit removed** — Scene count now content-determined
2. **Generic templates replaced** — Every prompt is topic-specific
3. **Visual Bible required** — No more ad-hoc consistency
4. **Claim-ledger-driven** — Components must be verified
5. **Per-scene Flow prompts** — Temporal action plans required
6. **QA gate mandatory** — No package delivery without audit

### Backward Compatibility
- Existing `production/*` folders readable but not writable by V2
- Config schema extended, not replaced
- CLI commands preserved with new subcommands