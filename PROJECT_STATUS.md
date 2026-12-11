# Project Status

**Last Updated**: 2026-12-10 (E2E assembly verified)

## Overview
How Things Work — AI-assisted faceless YouTube Shorts production pipeline for explaining everyday technology mechanisms.

**✅ END-TO-END PIPELINE VERIFIED**: Full assembly from synthetic clips + audio → `outputs/wind_turbine_generator_v1.mp4` (720×1280, 30fps, H.264/AAC, vertical 9:16)

## Completed Tasks ✓

### Phase 0 — Workspace Discovery & Foundation
- [x] Project directory structure created (`How_Things_Work/`)
- [x] Python package structure (`src/` with modules)
- [x] Configuration system (Pydantic + YAML)
- [x] Logging & utilities (paths, validation, ffmpeg wrappers)
- [x] CLI entry point (Typer-based)

### Phase 1 — Configuration & Core Infrastructure
- [x] `config/config.yaml` with 9 RSS feeds, TTS, video, assembly settings
- [x] `ARCHITECTURE.md` — Complete module designs A-E + Phases 3-6
- [x] `IMPLEMENTATION_PLAN.md` — 11-phase breakdown with gates
- [x] `CONFIGURATION.md` — Full settings reference

### Phase 2 — Module A: Topic Research
- [x] Feed fetching (RSS/Atom/JSON) with caching, retries, rate limiting
- [x] Keyword taxonomy (mechanism, engine, turbine, generator, etc.)
- [x] Transparent scoring (keyword match + recency decay + feed authority)
- [x] Weekly report generation (JSON + JSONL sources)
- [x] CLI: `how-things-work research`

### Phase 3 — Module B: Technical Research & Fact Check
- [x] Source fetching with HTML/PDF parsing, metadata extraction
- [x] Claim ledger (JSONL) with confidence levels (high/medium/low/disputed)
- [x] Claim categories (mechanical_operation, specification, historical, physics_principle)
- [x] LLM-assisted extraction (optional, with heuristic fallback)
- [x] Technical report generation (Markdown + YAML)
- [x] CLI: `how-things-work factcheck <topic>`

### Phase 4 — Module C: Script & Storyboard
- [x] 30-second structure: Hook (3s) → Mechanism (22s) → Summary/CTA (5s)
- [x] Scene decomposition (5 scenes, ~6s each)
- [x] Camera angles, movements, transitions vocabularies
- [x] Narration-to-scene mapping with timestamps
- [x] CLI: `how-things-work script <topic>`

### Phase 5 — Module D: Image Prompt Generator
- [x] One Markdown prompt per unique reference image (REF-XXX.md)
- [x] Frontmatter schema: geometry, components, lighting, camera, composition, consistency
- [x] Template types: exterior, cutaway, closeup, process flow
- [x] Inventory JSON + SVG fallback references
- [x] CLI: `how-things-work prompts <topic>` (part 1)

### Phase 6 — Module E: Google Flow Video Prompt Generator
- [x] One prompt per scene (SXX.md) with reference image mapping
- [x] Subject movement, mechanical actions, camera, environment, restrictions
- [x] Manifest + generation log for manual handoff tracking
- [x] CLI: `how-things-work prompts <topic>` (part 2)

### Phase 7 — Phase 3 Handoff Utilities
- [x] Production manifest (topic status, scene tracking, checklist)
- [x] Scene clip validation, reference image management
- [x] CLI: `how-things-work status [topic]`

### Phase 8 — Phase 4: Local TTS (Piper)
- [x] Piper integration with binary/voice discovery
- [x] Voice license verification (commercial use check)
- [x] Scene-chunked generation with silence padding
- [x] Fallback: espeak-ng
- [x] CLI: `how-things-work tts <topic>`

### Phase 9 — Phase 5: Sound Design Cue Sheet
- [x] Cue sheet JSON (SFX + BGM) with timestamps, loudness, triggers
- [x] Heuristic SFX assignment based on visual content
- [x] CLI: `how-things-work cues <topic>`

### Phase 10 — Phase 6: FFmpeg Video Assembly
- [x] Clip validation (resolution, FPS, duration, codec)
- [x] Stream normalization (scale, pad, fps, pix_fmt)
- [x] Concatenation with transitions (cut/crossfade)
- [x] Audio mixing (narration LUFS, SFX, music ducking)
- [x] Subtitle generation (SRT, vertical positioning)
- [x] Final encode with versioning
- [x] CLI: `how-things-work assemble <topic>`

### Testing
- [x] 26 unit tests passing (config, research scorer, scripting, validation)
- [x] Test fixtures structure created

## In Progress 🔄

### Sample Test Project
- [x] Create synthetic assets (test clips, audio, images)
- [x] End-to-end integration test with mock data
- [x] **E2E ASSEMBLY SUCCESSFUL** — `outputs/wind_turbine_generator_v1.mp4` (720x1280, 30fps, ~20s)

## Completed 📋

### Documentation
- [ ] `README.md` — Quick start guide
- [ ] `TESTING.md` — Test running instructions
- [ ] `DEPENDENCIES.md` — License inventory
- [ ] `CHANGELOG.md` — Version history

### CI/CD
- [ ] GitHub Actions workflow (test, lint, typecheck)

### Production Hardening
- [ ] Error recovery/resume from manifest
- [ ] Feed health monitoring
- [ ] Performance profiling on target hardware (i3-1005G1, 5.7GB RAM)

## Known Issues ⚠️

1. **datetime.utcnow() deprecation** — Need to migrate to `datetime.now(timezone.utc)`
2. **Piper voice models not bundled** — User must download separately
3. **No PDF parsing by default** — `pymupdf` optional dependency
4. **LLM extraction disabled by default** — Requires API key configuration
5. **Google Flow UI changes** — Prompts may need updates per Flow version

## Next Milestone Gates

| Gate | Target | Status |
|------|--------|--------|
| G1: Architecture Approval | ✓ Complete | **Approved** |
| G2: Module A Working | ✓ Complete | **Approved** |
| G3: Module B Working | ✓ Complete | **Approved** |
| G4: Module C Working | ✓ Complete | **Approved** |
| G5: Modules D+E Working | ✓ Complete | **Approved** |
| G6: Phase 3 Handoff | ✓ Complete | **Approved** |
| G7: TTS Pipeline | ✓ Complete | **Approved** |
| G8: Sound Cue Sheet | ✓ Complete | **Approved** |
| G9: FFmpeg Assembly | ✓ Complete | **Approved** |
| G10: Full E2E | ✓ Complete | **Approved** |

## Commands Reference

```bash
# Setup
python -m venv venv && venv/bin/pip install -r requirements.txt

# Research
venv/bin/python run.py research --days 7 --min-score 0.3

# Fact-check (after topic approval)
venv/bin/python run.py factcheck wind_turbine_generator

# Script & Storyboard
venv/bin/python run.py script wind_turbine_generator

# Prompts (images + Flow)
venv/bin/python run.py prompts wind_turbine_generator

# TTS
venv/bin/python run.py tts wind_turbine_generator

# Sound cues
venv/bin/python run.py cues wind_turbine_generator

# Assembly (after manual Flow clip download)
venv/bin/python run.py assemble wind_turbine_generator --version 1

# Status
venv/bin/python run.py status
```