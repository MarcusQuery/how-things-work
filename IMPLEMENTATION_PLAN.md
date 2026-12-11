# Implementation Plan

## Overview
Phased implementation of the How Things Work YouTube Shorts production pipeline.
Each phase delivers a working, testable component.

---

## Phase 0 — Foundation (Week 0) ✓ COMPLETE
- [x] Project directory structure
- [x] Python package skeleton
- [x] Architecture document
- [x] This implementation plan

---

## Phase 1 — Configuration & Core Infrastructure (Week 1)

### 1.1 Config System
- [ ] `src/config/__init__.py` — Pydantic settings model
- [ ] `config/config.yaml` — Default configuration
- [ ] `config/schema.json` — JSON schema for validation
- [ ] Environment variable overrides

### 1.2 Logging & Utilities
- [ ] `src/utils/logging.py` — Structured JSON + console logging
- [ ] `src/utils/paths.py` — Path resolution, production dir management
- [ ] `src/utils/validation.py` — Common validators (URL, date, slug)
- [ ] `src/utils/ffmpeg.py` — FFprobe wrapper, stream inspection

### 1.3 CLI Entry Point
- [ ] `src/cli.py` — Typer/Click command structure
- [ ] Commands: `research`, `factcheck`, `script`, `prompts`, `tts`, `assemble`, `status`

---

## Phase 2 — Module A: Topic Research (Week 1-2)

### 2.1 Feed Parser
- [ ] `src/research/feeds.py` — FeedSource model, RSS/Atom/JSON parsing via feedparser
- [ ] `src/research/fetch.py` — HTTP fetching with retries, caching, rate limiting
- [ ] `src/research/parser.py` — Entry normalization, date parsing, content extraction

### 2.2 Topic Discovery
- [ ] `src/research/keywords.py` — Keyword lists, mechanism taxonomy
- [ ] `src/research/scorer.py` — Transparent relevance scoring (keyword + recency + feed weight)
- [ ] `src/research/discovery.py` — Main discovery pipeline

### 2.3 Weekly Report
- [ ] `src/research/report.py` — WeeklyReport generation, JSON/Markdown output
- [ ] `src/research/cli.py` — `how-things-work research` command

### 2.4 Tests
- [ ] `tests/test_research_feeds.py` — Mock feed parsing
- [ ] `tests/test_research_scorer.py` — Scoring algorithm verification
- [ ] `tests/test_research_integration.py` — End-to-end with cached feeds

---

## Phase 3 — Module B: Technical Research & Fact Check (Week 2-3)

### 3.1 Source Management
- [ ] `src/factcheck/sources.py` — SourceRef model, citation formatting
- [ ] `src/factcheck/cache.py` — Document cache (HTML/PDF fetch, text extraction)

### 3.2 Claim Ledger
- [ ] `src/factcheck/claims.py` — TechnicalClaim model, confidence logic
- [ ] `src/factcheck/ledger.py` — JSONL ledger I/O, query/filter

### 3.3 Technical Report Generator
- [ ] `src/factcheck/report.py` — TechnicalReport assembly from claims
- [ ] `src/factcheck/extractor.py` — LLM-assisted claim extraction (using local/remote LLM via config)

### 3.4 Tests
- [ ] `tests/test_factcheck_claims.py` — Claim model, confidence transitions
- [ ] `tests/test_factcheck_ledger.py` — JSONL read/write, filtering
- [ ] `tests/test_factcheck_report.py` — Report structure validation

---

## Phase 4 — Module C: Script & Storyboard (Week 3)

### 4.1 Script Generator
- [ ] `src/scripting/generator.py` — 30s structure, hook/mechanism/summary templates
- [ ] `src/scripting/timing.py` — Word count → duration, WPM calibration

### 4.2 Storyboard Builder
- [ ] `src/storyboard/builder.py` — Scene decomposition, duration allocation
- [ ] `src/storyboard/visuals.py` — Camera, movement, transition vocabularies
- [ ] `src/storyboard/mapping.py` — Narration-to-scene alignment

### 4.3 Output Formats
- [ ] `src/scripting/output.py` — narration.txt, storyboard.json, scene_manifest.json

### 4.4 Tests
- [ ] `tests/test_scripting_timing.py` — Duration calculations
- [ ] `tests/test_storyboard_structure.py` — Scene ordering, constraints
- [ ] `tests/test_scripting_integration.py` — Full script from sample technical report

---

## Phase 5 — Module D: Image Prompt Generator (Week 3-4)

### 5.1 Prompt Templates
- [ ] `src/image_prompts/templates.py` — Jinja2 templates for prompt frontmatter + body
- [ ] `src/image_prompts/schema.py` — PromptFrontmatter Pydantic model

### 5.2 Reference Identification
- [ ] `src/image_prompts/identify.py` — Extract unique visual needs from storyboard + technical report
- [ ] `src/image_prompts/dedupe.py` — Merge similar references across scenes

### 5.3 Prompt Generation
- [ ] `src/image_prompts/generator.py` — One .md file per reference, inventory.json

### 5.4 Fallback Diagrams
- [ ] `src/image_prompts/fallback.py` — SVG template library, diagram spec → SVG

### 5.5 Tests
- [ ] `tests/test_image_prompts_schema.py` — Frontmatter validation
- [ ] `tests/test_image_prompts_dedupe.py` — Reference merging logic
- [ ] `tests/test_image_prompts_generation.py` — Output file structure

---

## Phase 6 — Module E: Google Flow Prompt Generator (Week 4)

### 6.1 Flow Prompt Templates
- [ ] `src/flow_prompts/templates.py` — Scene-to-Flow prompt templates
- [ ] `src/flow_prompts/schema.py` — FlowPromptFrontmatter model

### 6.2 Scene Mapping
- [ ] `src/flow_prompts/mapper.py` — Storyboard scene → Flow prompt + reference image mapping

### 6.3 Manifest & Log
- [ ] `src/flow_prompts/manifest.py` — Generation manifest, generation_log.json template

### 6.4 Tests
- [ ] `tests/test_flow_prompts_mapping.py` — Scene→prompt correctness
- [ ] `tests/test_flow_prompts_manifest.py` — Manifest structure

---

## Phase 7 — Phase 3 Handoff Utilities (Week 4-5)

### 7.1 Production Manager
- [ ] `src/production/manager.py` — Production directory lifecycle, manifest CRUD
- [ ] `src/production/checklist.py` — Interactive checklist CLI

### 7.2 Reference Image Manager
- [ ] `src/production/references.py` — Download organizer, filename validation

### 7.3 Clip Manager
- [ ] `src/production/clips.py` — Clip download organizer, ffprobe validation

### 7.4 Tests
- [ ] `tests/test_production_manager.py` — Manifest state transitions
- [ ] `tests/test_production_clips.py` — Clip validation logic

---

## Phase 8 — Phase 4: Local TTS (Week 5)

### 8.1 Piper Integration
- [ ] `src/tts/piper.py` — Piper binary management, voice discovery
- [ ] `src/tts/voice_registry.py` — Voice metadata, license verification

### 8.2 TTS Pipeline
- [ ] `src/tts/pipeline.py` — Scene-chunked generation, silence insertion
- [ ] `src/tts/quality.py` — Audio validation (duration, sample rate, clipping)

### 8.3 Fallback Engines
- [ ] `src/tts/coqui.py` — Coqui TTS wrapper (optional)
- [ ] `src/tts/espeak.py` — espeak-ng wrapper (last resort)

### 8.4 Tests
- [ ] `tests/test_tts_piper.py` — Voice availability, generation
- [ ] `tests/test_tts_licensing.py` — License check logic
- [ ] `tests/test_tts_chunking.py` — Scene-aligned chunk timing

---

## Phase 9 — Phase 5: Sound Design Cue Sheet (Week 5-6)

### 9.1 Cue Sheet Generator
- [ ] `src/audio/cues.py` — CueSheet model, JSON output
- [ ] `src/audio/generator.py` — Storyboard → cue sheet (heuristic + template)

### 9.2 Asset Registry
- [ ] `src/audio/assets.py` — SFX/music library index, search

### 9.3 Tests
- [ ] `tests/test_audio_cues.py` — Cue timing, loudness validation
- [ ] `tests/test_audio_integration.py` — Cue sheet from sample storyboard

---

## Phase 10 — Phase 6: FFmpeg Assembly Pipeline (Week 6-7)

### 10.1 Clip Validation
- [ ] `src/media/validate.py` — ffprobe inspection, manifest cross-check

### 10.2 Stream Normalization
- [ ] `src/media/normalize.py` — Scale, fps, codec, pix_fmt normalization

### 10.3 Concatenation & Transitions
- [ ] `src/media/concat.py` — Filter complex generation, transitions

### 10.4 Audio Mixing
- [ ] `src/media/mix.py` — Narration + SFX + music with ducking, LUFS normalization

### 10.5 Subtitle Generation
- [ ] `src/media/subtitles.py` — SRT from narration + timestamps, vertical positioning

### 10.6 Final Encode & Validation
- [ ] `src/media/encode.py` — Final MP4 output, versioning
- [ ] `src/media/finalize.py` — Output validation, manifest update

### 10.7 Tests
- [ ] `tests/test_media_validate.py` — Clip validation scenarios
- [ ] `tests/test_media_normalize.py` — Various input formats
- [ ] `tests/test_media_concat.py` — Ordering, transitions
- [ ] `tests/test_media_mix.py` — Audio levels, sync
- [ ] `tests/test_media_subtitles.py` — SRT format, timing
- [ ] `tests/test_media_e2e.py` — Full assembly with synthetic assets

---

## Phase 11 — Integration & Polish (Week 7-8)

### 11.1 End-to-End CLI
- [ ] `src/main.py` — Orchestrator, phase gates, resume capability

### 11.2 Documentation
- [ ] `README.md` — Quick start, architecture overview
- [ ] `CONFIGURATION.md` — Config reference
- [ ] `TESTING.md` — Test running, fixtures
- [ ] `DEPENDENCIES.md` — License inventory
- [ ] `CHANGELOG.md` — Version history

### 11.3 Sample Project
- [ ] `tests/fixtures/sample_topic/` — Complete synthetic production run

### 11.4 CI/CD
- [ ] `.github/workflows/test.yml` — Unit + integration tests
- [ ] `.github/workflows/lint.yml` — Ruff, mypy, black

---

## Milestone Gates (Require Explicit Approval)

| Gate | Deliverable | Approval Required |
|------|-------------|-------------------|
| G1 | Architecture.md + Implementation Plan | ✓ This review |
| G2 | Module A working (research CLI + tests) | Before Phase 3 |
| G3 | Module B working (fact-check + claim ledger) | Before Phase 4 |
| G4 | Module C working (script + storyboard) | Before Phase 5 |
| G5 | Module D + E working (prompts generated) | Before Phase 7 |
| G6 | Phase 3 handoff utilities | Before Phase 8 |
| G7 | TTS pipeline working (Piper + fallback) | Before Phase 9 |
| G8 | Sound cue sheet generator | Before Phase 10 |
| G9 | FFmpeg assembly pipeline (validated) | Before Phase 11 |
| G10 | Full E2E with synthetic assets | Project complete |

---

## Risk Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Google Flow UI changes | High | Medium | Version manifest, document model used |
| Piper voice license blocks commercial use | Medium | High | Check licenses early, have Coqui/espeak fallback |
| Intel UHD too slow for Blender/Manim | High | Medium | CPU-only render, low samples, pre-render refs |
| FFmpeg version differences | Low | Medium | Pin FFmpeg version in docs, test on target |
| RSS feed format changes | Medium | Low | Robust parsing, feed health monitoring |
| 30s constraint too tight for complex topics | Medium | High | Enforce 1-mechanism rule, split topics |

---

## Resource Estimates

| Phase | Dev Time | Test Time | Dependencies |
|-------|----------|-----------|--------------|
| 1 | 4h | 2h | pydantic, pyyaml |
| 2 | 8h | 4h | feedparser, requests |
| 3 | 8h | 4h | (LLM optional) |
| 4 | 6h | 3h | - |
| 5 | 6h | 3h | jinja2 |
| 6 | 4h | 2h | - |
| 7 | 6h | 3h | - |
| 8 | 8h | 4h | piper-tts |
| 9 | 4h | 2h | - |
| 10 | 12h | 6h | ffmpeg-python |
| 11 | 8h | 4h | - |
| **Total** | **~74h** | **~37h** | |

---

## Next Immediate Actions

1. **Approve Architecture & Implementation Plan** (Gate G1)
2. **Create config.yaml** with your feed selections
3. **Implement Phase 1** (Config, Logging, CLI skeleton)
4. **Implement Phase 2** (Module A - Topic Research)