# How Things Work — User Manual

**AI-assisted faceless YouTube Shorts production pipeline**  
Explains everyday technology mechanisms in 30-second vertical videos.

---

## Quick Start

```bash
cd /home/shiva/How_Things_Work
python -m venv venv
venv/bin/pip install -r requirements.txt
venv/bin/python run.py --help
```

---

## Prerequisites

| Tool | Install | Verify |
|------|---------|--------|
| **FFmpeg** | `sudo apt install ffmpeg` | `ffmpeg -version` |
| **Python 3.10+** | System / pyenv | `python3 --version` |
| **Piper TTS** (optional) | See below | `piper --help` |
| **Blender** (for reference renders) | `sudo apt install blender` | `blender --version` |
| **Manim** (for diagrams) | `pip install manim` | `manim --version` |

### Piper TTS Setup (Recommended)
```bash
# Download a voice model (one-time)
mkdir -p models/piper
cd models/piper
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json

# Verify
piper --model en_US-lessac-medium.onnx --config en_US-lessac-medium.onnx.json --output_file test.wav <<< "Hello world"
```

---

## Pipeline Overview

```
┌─────────────┐   ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
│  RESEARCH   │──▶│  FACTCHECK  │──▶│   SCRIPT    │──▶│  PROMPTS    │
│  (Weekly)   │   │  (Per topic)│   │  (30s)      │   │ (Images+Flow)│
└─────────────┘   └─────────────┘   └─────────────┘   └──────┬──────┘
                                                              │
                         ┌─────────────┐   ┌─────────────┐    │
                         │  ASSEMBLE   │◀──│  MANUAL     │────┘
                         │  (Final MP4)│   │  GOOGLE FLOW│
                         └─────────────┘   └─────────────┘
                              ▲                  ▲
                              │                  │
                        ┌─────┴─────┐    ┌───────┴───────┐
                        │   TTS     │    │  SOUND CUES   │
                        │  (Piper)  │    │  (Cue Sheet)  │
                        └───────────┘    └───────────────┘
```

---

## Step-by-Step Workflow

### 1. Weekly Topic Research

```bash
# Run research (fetches from 9 RSS feeds, scores candidates)
venv/bin/python run.py research --days 7 --min-score 0.3

# Output: production/<topic_slug>/research/
#   - weekly_report.json    (ranked candidates)
#   - sources.jsonl         (raw feed entries)
```

**Output example:**
```
Rank | Title                                    | Feed           | Score | Type
1    | How to Future-Proof Careers in the Age of AI | IEEE Spectrum  | 0.887 | recent
2    | New Data Center Demos an Energy-Saving Mode | IEEE Spectrum  | 0.826 | recent
3    | Meet the Winners of the IEEE GenAI for Good Challenge | IEEE Spectrum  | 0.699 | recent
...
```

**Action:** Pick a topic → note its slug (e.g., `submarine_internet_cables`, `new_data_center_demos_an_energy_saving_mode`)

---

### 2. Approve Topic & Create Production

```bash
# Create production workspace (or use status to see existing)
venv/bin/python run.py status

# If new topic, it will be created during factcheck
```

---

### 3. Technical Research & Fact-Checking

```bash
# Deep-dive on approved topic
venv/bin/python run.py factcheck <topic_slug>

# Output: production/<topic_slug>/research/
#   - technical_report.md     (mechanism summary, claims, diagrams needed)
#   - claim_ledger.jsonl      (each claim with sources + confidence)
#   - source_documents/       (cached HTML/PDF)
```

**Review:** Check `technical_report.md` — verify claims are accurate before proceeding.

---

### 4. Script & Storyboard Generation

```bash
# Generates 30-second narration + 5-scene storyboard
venv/bin/python run.py script <topic_slug>

# Output: production/<topic_slug>/script/
#   - narration.txt           (full narration text, ~75 words)
#   - storyboard.json         (scenes with timing, camera, transitions)
#   - scene_manifest.json     (scene list for assembly)
```

**Structure (30s):**
| Segment | Duration | Purpose |
|---------|----------|---------|
| Hook | 3s | Visual + audio sync, central question |
| Mechanism | 22s | One clear explanation, 4-5 scenes |
| Summary + CTA | 5s | Recap + subscribe |

---

### 5. Generate Prompts (Image + Google Flow)

```bash
# Creates both image prompts and Flow video prompts
venv/bin/python run.py prompts <topic_slug>

# Output: production/<topic_slug>/prompts/
#   images/
#     REF-001.md ... REF-XXX.md    (one per unique reference image)
#     inventory.json               (maps scenes to refs)
#   google_flow/
#     S01.md ... SXX.md            (one per scene)
#     manifest.json                (scene→ref mapping)
```

---

### 6. Manual Google Flow Handoff — **Exact Steps & Paths**

**This is the only manual step.** For each scene (S01–S05):

#### A. Generate Reference Images (Google Flow → Image Gen)

**Prompt files location:**
```
/home/shiva/How_Things_Work/production/<topic_slug>/prompts/images/
  REF-001.md    # Scene S01 reference
  REF-002.md    # Scene S02 reference
  REF-003.md    # Scene S03 reference
  REF-004.md    # Scene S04 reference
  REF-005.md    # Scene S05 reference
  inventory.json  # Maps scenes → refs
```

**For each REF-XXX.md:**
```bash
# Example: View the prompt
cat /home/shiva/How_Things_Work/production/submarine_internet_cables/prompts/images/REF-001.md
```

1. **Open** the `.md` file → copy the **entire prompt** (frontmatter + body)
2. **Go to Google Flow** → Image Generation tab
3. **Paste** prompt → Generate
4. **Download** the best result as PNG
5. **Save** to:
   ```
   /home/shiva/How_Things_Work/production/<topic_slug>/references/
     REF-001.png
     REF-002.png
     REF-003.png
     REF-004.png
     REF-005.png
   ```

#### B. Generate Video Clips (Google Flow → Video Gen)

**Prompt files location:**
```
/home/shiva/How_Things_Work/production/<topic_slug>/prompts/google_flow/
  S01.md    # Scene 1 video prompt
  S02.md    # Scene 2 video prompt
  S03.md    # Scene 3 video prompt
  S04.md    # Scene 4 video prompt
  S05.md    # Scene 5 video prompt
  manifest.json  # Scene → ref mapping
```

**For each SXX.md:**
```bash
# Example: View the prompt
cat /home/shiva/How_Things_Work/production/submarine_internet_cables/prompts/google_flow/S01.md
```

1. **Open** the `.md` file → copy the **entire prompt**
2. **Go to Google Flow** → Video Generation tab
3. **Upload** the matching reference image: `references/REF-XXX.png`
4. **Paste** video prompt → Generate
5. **Download** the best clip as MP4
6. **Save** to:
   ```
   /home/shiva/How_Things_Work/production/<topic_slug>/clips/
     S01.mp4
     S02.mp4
     S03.mp4
     S04.mp4
     S05.mp4
   ```

**Clip requirements:** 720×1280 (9:16), 30fps, H.264, ~5-6s each

#### C. Track Progress
```bash
venv/bin/python run.py status <topic_slug>
# Shows checklist: refs generated, clips downloaded, etc.
```

---

### 7. Local Narration (TTS)

```bash
# Generates scene-chunked WAV files + full narration
venv/bin/python run.py tts <topic_slug> --voice en_US-lessac-medium

# Output: production/<topic_slug>/audio/
#   narration.wav                 (full)
#   narration_chunks/
#     S01.wav ... SXX.wav         (per-scene, with 500ms silence padding)
```

**Voice options (check license first):**
- `en_US-lessac-medium` (male, authoritative, MIT license)
- `en_US-amy-medium` (female, warm, MIT license)
- `en_US-kristin-medium` (female, clear, MIT license)

---

### 8. Sound Design Cue Sheet

```bash
# Generates JSON cue sheet for SFX + BGM
venv/bin/python run.py cues <topic_slug>

# Output: production/<topic_slug>/audio/cue_sheet.json
```

**You supply the actual audio files** to `assets/sfx/` and `assets/music/`:
```
assets/sfx/
  wind_ambience.wav
  gear_whir.wav
  electrical_hum.wav
  metal_clank.wav
assets/music/
  lofi_ambient_30s.wav
```

---

### 9. Final Assembly

```bash
# Assembles everything into final MP4
venv/bin/python run.py assemble <topic_slug> --version 1

# Output: outputs/<topic_slug>_v1.mp4
```

**Assembly does:**
1. Validates all clips (resolution, FPS, duration)
2. Normalizes streams (scale→720×1280, pad, 30fps, yuv420p)
3. Concatenates in scene order (hard cut or crossfade)
4. Mixes audio (narration @ -16 LUFS, SFX @ -12dB, music @ -24dB)
5. Burns subtitles (SRT, vertical-safe positioning)
6. Final encode (H.264 High, CRF 20, +faststart)

---

## Using Kilo (Me) on This Project

### I Can Help With:

| Task | How to Ask |
|------|------------|
| **Add new RSS feed** | "Add a feed for [site] to config.yaml" |
| **Modify scoring algorithm** | "Change keyword weight to 0.6, recency to 0.2" |
| **Fix a bug** | "The assembly fails when clip duration differs by >1s" |
| **Add new prompt template** | "Add a 'schematic' template for electrical diagrams" |
| **Extend CLI** | "Add a command to upload to YouTube" |
| **Write tests** | "Add integration test for full pipeline with fixtures" |
| **Debug FFmpeg** | "Why is the output 19s instead of 30s?" |
| **Update docs** | "Update ARCHITECTURE.md for new Module F" |

### Example Interactions

```bash
# Me fixing something:
# You: "The clip validation is too strict on FPS"
# Me: Edits src/utils/ffmpeg.py validate_video_for_assembly()

# Me adding a feature:
# You: "Add support for crossfade transitions between scenes"
# Me: Updates assembly.py concat_videos() + config.yaml

# Me explaining code:
# You: "How does the scoring work?"
# Me: Points to src/research/scorer.py with explanation

# Me writing tests:
# You: "Test the case where a feed returns 304 Not Modified"
# Me: Adds test to tests/test_research_feeds.py
```

### Working with Me Effectively

1. **Be specific**: "Fix X" → "Fix X in file Y at line Z"
2. **Reference files**: Use paths like `src/media/assembly.py:170`
3. **Run tests after changes**: `venv/bin/python -m pytest tests/ -v`
4. **Check PROJECT_STATUS.md** for current state before asking

---

## Configuration Reference

### Key Settings (`config/config.yaml`)

```yaml
project:
  output_resolution: "720x1280"   # or "1080x1920"
  target_duration_seconds: 30

feeds:                          # Add/remove feeds here
  - name: "your_feed"
    url: "https://example.com/rss"
    type: "rss"
    keywords: ["your", "keywords"]
    weight: 1.0

tts:
  engine: "piper"               # "piper" | "espeak"
  voice: "en_US-lessac-medium"

assembly:
  transition_type: "cut"        # "cut" | "crossfade"
  narration_lufs: -16
```

### Environment Overrides
```bash
export HTW_PROJECT_OUTPUT_RESOLUTION="1080x1920"
export HTW_TTS_ENGINE="espeak"
```

---

## Directory Structure

```
/home/shiva/How_Things_Work/
├── config/config.yaml           # Main configuration
├── run.py                       # CLI entry point
├── requirements.txt             # Python deps
├── ARCHITECTURE.md              # System design
├── IMPLEMENTATION_PLAN.md       # Phase breakdown
├── CONFIGURATION.md             # Config reference
├── PROJECT_STATUS.md            # Live status
├── src/                         # Source code
│   ├── cli.py                   # Command definitions
│   ├── config/                  # Pydantic settings
│   ├── utils/                   # Logging, paths, FFmpeg
│   ├── research/                # Module A
│   ├── factcheck/               # Module B
│   ├── scripting/ + storyboard/ # Module C
│   ├── image_prompts/           # Module D
│   ├── flow_prompts/            # Module E
│   ├── tts/                     # Phase 4
│   ├── audio/                   # Phase 5
│   ├── media/                   # Phase 6
│   └── production/              # Handoff utilities
├── tests/                       # Unit tests
├── production/                  # Per-topic workspaces
│   └── <topic_slug>/
│       ├── research/
│       ├── script/
│       ├── prompts/
│       ├── references/          # Downloaded Flow images
│       ├── clips/               # Downloaded Flow clips
│       ├── audio/
│       ├── subtitles/
│       ├── flow/
│       └── manifest.json        # Production tracking
├── outputs/                     # Final MP4s
├── assets/                      # Shared assets
│   ├── diagrams/                # SVG fallbacks
│   ├── sfx/                     # Sound effects
│   └── music/                   # Background music
└── cache/                       # Feed cache
```

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `externally-managed-environment` | Use `venv/bin/pip` not system pip |
| Piper voice not found | Download `.onnx` + `.onnx.json` to `models/piper/` |
| "No scene manifest" | Run `script <topic>` first |
| Clip validation fails | Ensure clips are 720×1280, 30fps, H.264 |
| TTS fails | Install Piper + voice models, or use `--voice espeak` |
| Missing SFX | Add files to `assets/sfx/` matching cue_sheet.json |

---

## License & Credits

- **Code**: MIT (your project)
- **Piper voices**: Check each voice's license (MIT/CC-BY/Apache)
- **FFmpeg**: LGPL/GPL (system dependency)
- **Feed content**: Respective publishers' terms

---

## Next Steps for You

1. **Test the full pipeline** with the sample topic:
   ```bash
   venv/bin/python run.py assemble wind_turbine_generator --version 1
   ```

2. **Run weekly research** to find real topics:
   ```bash
   venv/bin/python run.py research
   ```

3. **Customize feeds/keywords** in `config/config.yaml` for your niche

4. **Add your own SFX/music** to `assets/sfx/` and `assets/music/`

5. **Iterate** — the pipeline is modular, each piece can be improved independently

---

**Happy creating!** 🎬