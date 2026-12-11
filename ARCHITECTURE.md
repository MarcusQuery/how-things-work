# Architecture Document

## System Overview

**How Things Work** — AI-assisted faceless YouTube Shorts production pipeline for explaining everyday technology mechanisms.

**Target Format**: Vertical 9:16, ~30 seconds, MP4 (H.264/AAC), 720×1280 or 1080×1920

**Core Principle**: Zero mandatory paid services. Local-first with manual Google Flow handoff for video generation.

---

## Module Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    MAIN ORCHESTRATOR (CLI)                      │
│  how_things_work.py  —  run.py  —  production_manager.py       │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│  MODULE A     │    │  MODULE B     │    │  MODULE C     │
│  Topic        │───▶│  Technical    │───▶│  Script &     │
│  Research     │    │  Research &   │    │  Storyboard   │
└───────────────┘    │  Fact Check   │    └───────┬───────┘
        │            └───────────────┘            │
        ▼                                         ▼
┌───────────────┐                        ┌───────────────┐
│  HUMAN        │                        │  MODULE D     │
│  APPROVAL     │                        │  Image Prompt │
│  (topic)      │                        │  Generator    │
└───────────────┘                        └───────┬───────┘
        │                                         │
        ▼                                         ▼
┌───────────────┐                        ┌───────────────┐
│  MODULE E     │◀───────────────────────│  Reference    │
│  Google Flow  │                        │  Image Dir    │
│  Prompt Gen   │                        └───────────────┘
└───────┬───────┘
        │
        ▼
┌───────────────┐    ┌───────────────┐    ┌───────────────┐
│  MANUAL       │    │  PHASE 4      │    │  PHASE 5      │
│  GOOGLE FLOW  │    │  Local TTS    │    │  Sound Design │
│  HANDOFF      │    │  (Piper)      │    │  Cue Sheet    │
└───────┬───────┘    └───────┬───────┘    └───────┬───────┘
        │                    │                    │
        ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                    PHASE 6 — FFmpeg Assembly                    │
│  Clip validation → Normalize → Sequence → Mix audio → Subtitle  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
                    ┌─────────────────┐
                    │  FINAL OUTPUT   │
                    │  outputs/       │
                    └─────────────────┘
```

---

## Module A — Topic Research

**Responsibility**: Discover weekly technology topics from public RSS/Atom feeds and APIs.

### Inputs
- Configured feed URLs (RSS/Atom)
- Keywords for filtering (mechanism, engineering, how-it-works)
- Date range (last 7 days)

### Outputs
- `production/<topic_slug>/research/weekly_report.json`
- `production/<topic_slug>/research/sources.jsonl`

### Data Structures
```python
@dataclass
class FeedSource:
    name: str
    url: str
    type: Literal["rss", "atom", "json"]
    enabled: bool
    category: str

@dataclass
class TopicCandidate:
    title: str
    summary: str
    source_url: str
    published_date: datetime
    research_date: datetime
    feed_name: str
    relevance_score: float  # 0-1, based on keyword match + recency
    topic_type: Literal["recent_development", "evergreen"]
    mechanism_keywords: list[str]

@dataclass
class WeeklyReport:
    generated_at: datetime
    candidates: list[TopicCandidate]
    total_feeds_checked: int
    successful_feeds: int
```

### Feeds to Configure (examples)
- Hacker News (HN front page + "Show HN")
- Ars Technica (Science/Tech sections)
- IEEE Spectrum
- NASA News
- MIT News
- Engineering.com
- Hackaday
- The Verge (Science)
- Popular Mechanics
- Smithsonian Magazine

### Ranking Algorithm (transparent, no invented scores)
1. Keyword match count in title/summary (mechanism, engine, turbine, generator, compressor, etc.)
2. Recency decay (exponential, half-life = 3 days)
3. Feed authority weight (configurable)
4. **No** Google Trends, **no** fabricated "trend scores"

### Human Approval Gate
CLI presents ranked list → user selects topic → creates production directory.

---

## Module B — Technical Research & Fact Checking

**Responsibility**: Deep-dive on approved topic. Build claim ledger with sources.

### Inputs
- Approved topic (title, mechanism keywords)
- Source URLs from Module A

### Outputs
- `production/<topic_slug>/research/technical_report.md`
- `production/<topic_slug>/research/claim_ledger.jsonl`
- `production/<topic_slug>/research/source_documents/` (cached)

### Data Structures
```python
@dataclass
class TechnicalClaim:
    claim_id: str  # UUID
    claim_text: str
    category: Literal["mechanical_operation", "specification", "historical", "physics_principle"]
    confidence: Literal["high", "medium", "low", "disputed"]
    sources: list[SourceRef]
    notes: str
    verified: bool

@dataclass
class SourceRef:
    url: str
    title: str
    author: str | None
    publication: str
    published_date: datetime | None
    accessed_date: datetime
    relevant_excerpt: str

@dataclass
class TechnicalReport:
    topic: str
    mechanism_summary: str  # Plain English explanation
    key_components: list[Component]
    operating_principles: list[str]
    claims: list[TechnicalClaim]
    uncertainties: list[str]
    visual_metaphors_to_avoid: list[str]
    diagrams_needed: list[DiagramSpec]

@dataclass
class Component:
    name: str
    function: str
    physical_description: str
    connects_to: list[str]

@dataclass
class DiagramSpec:
    diagram_id: str
    purpose: str
    components_shown: list[str]
    view_type: Literal["cutaway", "exploded", "schematic", "flow"]
```

### Fact-Check Rules
- Every technical claim → at least one credible source
- Distinguish: measured spec vs. typical range vs. theoretical
- Flag: marketing claims, simplified analogies, disputed mechanisms
- Separate: actual mechanical operation vs. visual metaphor
- No hallucination — if uncertain, mark `confidence: "low"` with note

---

## Module C — Script & Storyboard

**Responsibility**: Generate 30-second narration + scene-by-scene storyboard.

### Inputs
- Technical report (Module B)
- Approved topic

### Outputs
- `production/<topic_slug>/script/narration.txt`
- `production/<topic_slug>/script/storyboard.json`
- `production/<topic_slug>/script/scene_manifest.json`

### 30-Second Structure
| Segment | Duration | Purpose |
|---------|----------|---------|
| Hook | 3s | Visual + audio sync, pose central question |
| Mechanism | 22s | One clear explanation, 4-5 scenes |
| Summary/CTA | 5s | Recap + subscribe |

### Data Structures
```python
@dataclass
class Scene:
    scene_id: str  # e.g., "S01", "S02"
    order: int
    duration_seconds: float
    narration_text: str
    narration_start: float  # absolute timestamp
    narration_end: float
    visual_description: str
    camera_angle: str
    camera_movement: str
    transition_to_next: str
    sound_effects: list[SoundCue]
    reference_image_ids: list[str]  # links to Module D
    flow_prompt_id: str | None    # links to Module E

@dataclass
class SoundCue:
    cue_id: str
    description: str
    trigger: str  # "on_visual" | "at_timestamp"
    timestamp: float
    duration: float
    relative_loudness_db: float  # vs narration
    background_music: bool

@dataclass
class Storyboard:
    topic: str
    total_duration: float
    scenes: list[Scene]
    narration_full: str
    word_count: int
    estimated_wpm: float
```

### Constraints
- One central mechanism per video
- No cramming multiple unrelated concepts
- Narration ~150 wpm → ~75 words for 30s
- Scene durations sum to ~30s (±2s)

---

## Module D — Reference Image Prompt Generator

**Responsibility**: Create individual Markdown prompt files for every unique reference image needed.

### Inputs
- Storyboard (Module C)
- Technical report diagrams_needed

### Outputs
- `production/<topic_slug>/prompts/images/<ref_id>.md` (one per reference image)
- `production/<topic_slug>/prompts/images/inventory.json`

### Prompt File Schema (Markdown frontmatter + body)
```markdown
---
ref_id: "REF-001"
scene_ids: ["S01", "S02"]
purpose: "Establishing shot: windmill exterior in landscape"
subject: "Horizontal-axis wind turbine, 3-blade, modern utility scale"
geometry: "Tower: tapered steel, 80m height. Nacelle: streamlined housing. Blades: 45m length, airfoil profile."
mechanical_components_visible: ["blade_root", "hub", "nacelle_shape", "tower_flanges"]
environment: "Open field, golden hour, distant turbines blurred"
lighting: "Warm directional sunlight 30° elevation, long shadows"
camera_angle: "Low angle, looking up at 15°"
framing: "Vertical 9:16, tower centered lower third, sky upper 2/3"
perspective: "Slight wide-angle distortion for scale"
composition: "Rule of thirds, leading lines from blades to center"
style: "Photorealistic, 8k, sharp focus, Studio Ghibli inspired color palette"
consistency_requirements: "Tower color #555, blade white, nacelle dark gray. Same lighting for all exterior shots."
negative_prompt: "Cartoon, illustration, low poly, distorted blades, extra blades, people, vehicles, text, watermark"
fallback_svg: "assets/diagrams/windmill_exterior.svg"
---
```

### Inventory JSON
```json
{
  "topic": "wind_turbine_generator",
  "generated_at": "2026-12-10T...",
  "references": [
    {"ref_id": "REF-001", "scene_ids": ["S01"], "purpose": "..."},
    {"ref_id": "REF-002", "scene_ids": ["S02", "S03"], "purpose": "..."}
  ],
  "total_count": 8
}
```

### Key Rule
**One prompt file per unique reference image.** No generic reuse. Each scene maps to specific ref_ids.

### Fallback Strategy
If Google Flow cannot generate a technically accurate image → provide SVG/diagram fallback path.

---

## Module E — Google Flow Video Prompt Generator

**Responsibility**: Generate copy-paste prompts for manual Google Flow video generation per scene.

### Inputs
- Storyboard scenes (Module C)
- Reference image inventory (Module D)

### Outputs
- `production/<topic_slug>/prompts/google_flow/<scene_id>.md` (one per scene)
- `production/<topic_slug>/prompts/google_flow/manifest.json`

### Prompt File Schema
```markdown
---
scene_id: "S01"
duration_seconds: 3.0
reference_image_id: "REF-001"
reference_image_path: "production/wind_turbine_generator/references/REF-001.png"
---
# Google Flow Video Prompt — Scene S01

**Upload Reference Image**: `REF-001.png`

**Subject Movement**: Camera slowly pushes in toward windmill (dolly forward). Blades rotate slowly (15 RPM).

**Mechanical Actions**: Blade rotation only. No deformation.

**Camera**: 
- Start: Wide, low angle, 35mm equivalent
- Movement: Smooth dolly forward 40% over 3s
- End: Medium-wide, nacelle visible

**Environment**: Golden hour field, consistent with reference image.

**Lighting**: Maintain reference image lighting (warm 30° sun).

**Visual Continuity**: Tower/blade colors match REF-001. No flicker.

**Intended Clip Duration**: 3.0 seconds at 30fps = 90 frames.

**Transition**: Hard cut to S02 (nacelle interior).

**Restrictions**:
- NO: Blade stretching, nacelle morphing, tower bending
- NO: Extra blades appearing/disappearing
- NO: Lighting shifts
- NO: Camera shake
- MAINTAIN: Blade rotation continuity into next scene
```

### Manifest JSON
```json
{
  "topic": "wind_turbine_generator",
  "scenes": [
    {"scene_id": "S01", "ref_id": "REF-001", "duration": 3.0, "prompt_file": "S01.md"},
    {"scene_id": "S02", "ref_id": "REF-002", "duration": 4.0, "prompt_file": "S02.md"}
  ],
  "total_duration": 30.0,
  "flow_version_notes": "Generated for Google Flow UI as of 2026-12. Check current model options."
}
```

### Flow Model Variability Notes
- Document which Flow model was used (Veo 2, etc.)
- Note: duration limits, credit costs, reference image support vary by model
- User records actual generation parameters in `generation_log.json`

---

## Phase 3 — Manual Google Flow Handoff

### Directory Structure per Topic
```
production/<topic_slug>/
├── research/
│   ├── weekly_report.json
│   ├── sources.jsonl
│   ├── technical_report.md
│   └── claim_ledger.jsonl
├── script/
│   ├── narration.txt
│   ├── storyboard.json
│   └── scene_manifest.json
├── prompts/
│   ├── images/
│   │   ├── REF-001.md ... REF-XXX.md
│   │   └── inventory.json
│   └── google_flow/
│       ├── S01.md ... SXX.md
│       └── manifest.json
├── references/          # Downloaded Flow images
│   ├── REF-001.png
│   └── ...
├── clips/               # Downloaded Flow video clips
│   ├── S01.mp4
│   └── ...
├── audio/
│   ├── narration.wav
│   ├── narration_chunks/
│   │   ├── S01.wav ...
│   ├── sound_effects/   # User-supplied
│   └── music/           # User-supplied (optional)
├── subtitles/
│   └── subtitles.srt
├── flow/
│   └── generation_log.json
└── manifest.json        # Master manifest
```

### Master Manifest Schema
```json
{
  "topic": "wind_turbine_generator",
  "created_at": "2026-12-10T...",
  "status": "research_complete",
  "approved_topic": true,
  "script_approved": false,
  "images_generated": false,
  "clips_downloaded": false,
  "audio_generated": false,
  "assembled": false,
  "scenes": [
    {
      "scene_id": "S01",
      "ref_id": "REF-001",
      "ref_generated": false,
      "ref_path": "",
      "clip_generated": false,
      "clip_path": "",
      "clip_duration": 0,
      "clip_validated": false
    }
  ],
  "checklist": {
    "topic_approved": false,
    "script_approved": false,
    "all_refs_generated": false,
    "all_clips_downloaded": false,
    "narration_recorded": false,
    "sound_effects_placed": false,
    "final_rendered": false
  }
}
```

---

## Phase 4 — Local Narration (TTS)

### Engine Evaluation: Piper
- **Installation**: `pip install piper-tts` or download binary
- **Voices**: `en_US-lessac-medium` (male), `en_US-amy-medium` (female), `en_US-kristin-medium` (female)
- **License Check**: Each voice has `LICENSE.txt` — verify commercial use permission
- **Output**: 22050/44100 Hz WAV, single channel
- **Performance**: CPU-only, ~0.5x realtime on i3-1005G1

### Alternative Engines (if Piper fails)
- `coqui-tts` (XTTS v2, heavier)
- `espeak-ng` (robotic, last resort)
- System `say` (macOS only)

### Integration
```python
@dataclass
class TTSConfig:
    engine: Literal["piper", "coqui", "espeak"]
    voice: str
    sample_rate: int = 44100
    output_format: Literal["wav", "mp3"] = "wav"
    chunk_by_scene: bool = True
    silence_between_chunks_ms: int = 500
```

### Output
- `production/<topic>/audio/narration.wav` (full)
- `production/<topic>/audio/narration_chunks/S01.wav` (per scene)

---

## Phase 5 — Sound Design

### Cue Sheet Schema (JSON)
```json
{
  "topic": "wind_turbine_generator",
  "cues": [
    {
      "cue_id": "SFX-001",
      "scene_id": "S01",
      "description": "Wind rushing past microphone",
      "trigger": "on_visual",
      "visual_cue": "blades_spinning",
      "timestamp": 0.5,
      "duration": 2.5,
      "relative_loudness_db": -12,
      "file_suggestion": "assets/sfx/wind_ambience.wav",
      "background_music": false
    },
    {
      "cue_id": "BGM-001",
      "scene_id": "S01-S07",
      "description": "Subtle lo-fi ambient pad",
      "trigger": "at_timestamp",
      "timestamp": 0.0,
      "duration": 30.0,
      "relative_loudness_db": -24,
      "file_suggestion": "assets/music/lofi_ambient_30s.wav",
      "background_music": true
    }
  ]
}
```

**User supplies actual audio files**. Application only generates cue sheet.

---

## Phase 6 — FFmpeg Video Assembly

### Pipeline Steps
1. **Detect & Validate Clips**
   - Scan `clips/` for `S##.mp4`
   - Validate against `manifest.json` scene list
   - `ffprobe` each: duration, resolution, codec, fps
   - Fail fast if missing/invalid

2. **Normalize Streams**
   - Scale to target (720×1280 or 1080×1920) with `scale` + `pad` (no stretch)
   - Force 30fps: `fps=30`
   - Force H.264 + AAC: `-c:v libx264 -c:a aac`
   - Consistent pixel format: `yuv420p`

3. **Sequence Clips**
   - Concat in scene order (manifest)
   - Apply transitions (hard cut, crossfade per manifest)

4. **Mix Audio**
   - Narration (primary, normalized to -16 LUFS)
   - Sound effects (per cue sheet, timed)
   - Background music (ducked under narration)

5. **Generate Subtitles**
   - From approved narration text + timestamps
   - SRT format, vertical-safe positioning
   - Max 2 lines, 32 chars/line

6. **Final Encode**
   - `-movflags +faststart`
   - `-preset medium -crf 20`
   - Versioned output: `outputs/<topic>_v1.mp4`, `v2.mp4`...

7. **Validate Output**
   - `ffprobe` final file
   - Check: duration ≈30s, 9:16, valid MP4, audio sync

### Error Handling
- Missing clip → report scene_id, stop assembly
- Duration mismatch >0.5s → warn, offer re-render
- Aspect ratio wrong → auto-correct with letterbox/pillarbox (log warning)

---

## Configuration System

### config.yaml (root)
```yaml
project:
  name: "How Things Work"
  output_resolution: "720x1280"  # or "1080x1920"
  target_fps: 30
  target_duration_seconds: 30
  aspect_ratio: "9:16"

feeds:
  - name: "hacker_news"
    url: "https://hnrss.org/frontpage"
    type: "rss"
    enabled: true
    category: "tech"
    keywords: ["mechanism", "engine", "turbine", "generator", "how it works", "engineering"]
  - name: "ars_technica_science"
    url: "https://feeds.arstechnica.com/arstechnica/science"
    type: "rss"
    enabled: true
    category: "science"
    keywords: [...]

research:
  lookback_days: 7
  min_relevance_score: 0.3
  max_candidates_per_week: 20

tts:
  engine: "piper"
  voice: "en_US-lessac-medium"
  sample_rate: 44100
  chunk_by_scene: true
  silence_ms: 500

video:
  target_resolution: "720x1280"
  fps: 30
  codec: "libx264"
  audio_codec: "aac"
  crf: 20
  preset: "medium"
  pix_fmt: "yuv420p"

assembly:
  transition_type: "cut"  # "cut" | "crossfade"
  crossfade_duration: 0.3
  narration_lufs: -16
  music_duck_db: -24

paths:
  production_root: "production"
  outputs_root: "outputs"
  assets_root: "assets"
  reference_fallbacks: "assets/diagrams"
  sound_effects: "assets/sfx"
  music: "assets/music"
```

---

## Dependencies

| Package | Purpose | License |
|---------|---------|---------|
| `feedparser` | RSS/Atom parsing | BSD-2-Clause |
| `requests` | HTTP fetching | Apache-2.0 |
| `pyyaml` | Config parsing | MIT |
| `pydantic` | Data validation | MIT |
| `ffmpeg-python` | FFmpeg wrapper | LGPL-2.1 |
| `piper-tts` | Local TTS | MIT (check voice licenses) |
| `manim` | Diagram animation (optional) | MIT |
| `blender` | 3D reference generation (external) | GPL-3.0 |
| `pillow` | Image validation | HPND |
| `jsonschema` | Manifest validation | MIT |

---

## Testing Strategy

### Unit Tests (per module)
- `tests/test_research.py` — feed parsing, ranking, report generation
- `tests/test_factcheck.py` — claim ledger, source citation, confidence logic
- `tests/test_scripting.py` — 30s timing, scene durations, word count
- `tests/test_image_prompts.py` — prompt schema, inventory, fallback logic
- `tests/test_flow_prompts.py` — scene mapping, manifest generation
- `tests/test_tts.py` — voice availability, license check, chunk timing
- `tests/test_audio.py` — cue sheet schema, timing validation
- `tests/test_media.py` — FFmpeg pipeline, normalization, concat, validation

### Integration Tests
- `tests/test_e2e_synthetic.py` — full pipeline with synthetic assets

### Test Assets
- `tests/fixtures/sample_feeds/` — cached RSS XML
- `tests/fixtures/sample_clips/` — 9:16 test videos (1-5s each)
- `tests/fixtures/sample_audio/` — narration + sfx + music samples

---

## File Naming Conventions

| Type | Pattern |
|------|---------|
| Topic slug | `snake_case_lower` (e.g., `wind_turbine_generator`) |
| Scene ID | `S` + 2-digit (e.g., `S01`, `S02`...) |
| Reference ID | `REF-` + 3-digit (e.g., `REF-001`) |
| Flow Prompt | `<scene_id>.md` (e.g., `S01.md`) |
| Image Prompt | `<ref_id>.md` (e.g., `REF-001.md`) |
| Clip | `<scene_id>.mp4` (e.g., `S01.mp4`) |
| Audio Chunk | `<scene_id>.wav` (e.g., `S01.wav`) |
| Final Output | `<topic_slug>_v<version>.mp4` (e.g., `wind_turbine_generator_v1.mp4`) |

---

## Error Handling Principles

1. **Fail fast, fail loud** — missing critical input stops pipeline with clear message
2. **Never silently produce incomplete output** — validate before each phase
3. **Preserve originals** — never overwrite downloaded clips or generated audio
4. **Structured logging** — JSON lines to `logs/<topic>.log`, human-readable to console
5. **Recovery points** — manifest tracks completion per scene/module

---

## Security & Privacy

- No API keys in config (use environment variables if needed)
- No telemetry
- Local-only processing except RSS feed fetching (public URLs)
- User controls all external service interactions (Google Flow manual)

---

## Future Extensibility

- **Module F**: Auto-upload to YouTube (API, optional)
- **Module G**: Thumbnail generator (local ImageMagick/PIL)
- **Module H**: Multi-language narration (Piper multilingual voices)
- **Module I**: Analytics dashboard (local SQLite)