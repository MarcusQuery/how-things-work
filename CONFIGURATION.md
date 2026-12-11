# Configuration Reference

## Overview
All configuration is driven by `config/config.yaml` with environment variable overrides.
Settings are validated via Pydantic models in `src/config/__init__.py`.

---

## Configuration Schema

### Project Settings
```yaml
project:
  name: "How Things Work"           # Channel/project name
  output_resolution: "720x1280"     # Target: "720x1280" or "1080x1920"
  target_fps: 30                    # Output frame rate
  target_duration_seconds: 30       # Target video length
  aspect_ratio: "9:16"              # Fixed for Shorts
```

### Feed Configuration
```yaml
feeds:
  - name: "hacker_news"                    # Unique identifier
    url: "https://hnrss.org/frontpage"     # RSS/Atom/JSON endpoint
    type: "rss"                            # "rss" | "atom" | "json"
    enabled: true                          # Toggle feed
    category: "tech"                       # For grouping/filtering
    keywords:                              # Mechanism-related keywords
      - "mechanism"
      - "engine"
      - "turbine"
      - "generator"
      - "how it works"
      - "engineering"
      - "compressor"
      - "pump"
      - "valve"
      - "gearbox"
      - "rotor"
      - "stator"
      - "induction"
      - "faraday"
    weight: 1.0                            # Authority weight for scoring
    max_items: 50                          # Max entries per fetch
```

**Supported Feed Types:**
- RSS 2.0
- Atom 1.0
- JSON Feed (via `type: "json"`)

**Recommended Feeds:**
```yaml
  - name: "ars_technica_science"
    url: "https://feeds.arstechnica.com/arstechnica/science"
    type: "rss"
    enabled: true
    category: "science"
    keywords: [...]
    weight: 1.2

  - name: "ieee_spectrum"
    url: "https://spectrum.ieee.org/rss/fulltext"
    type: "rss"
    enabled: true
    category: "engineering"
    keywords: [...]
    weight: 1.5

  - name: "nasa_news"
    url: "https://www.nasa.gov/rss/dyn/breaking_news.rss"
    type: "rss"
    enabled: true
    category: "space"
    keywords: [...]
    weight: 1.3

  - name: "mit_news"
    url: "https://news.mit.edu/rss/feed"
    type: "rss"
    enabled: true
    category: "research"
    keywords: [...]
    weight: 1.2

  - name: "hackaday"
    url: "https://hackaday.com/blog/feed/"
    type: "rss"
    enabled: true
    category: "hardware"
    keywords: [...]
    weight: 1.1

  - name: "engineering_com"
    url: "https://www.engineering.com/rss/feeds/all"
    type: "rss"
    enabled: true
    category: "engineering"
    keywords: [...]
    weight: 1.0

  - name: "popular_mechanics"
    url: "https://www.popularmechanics.com/rss/"
    type: "rss"
    enabled: true
    category: "mechanics"
    keywords: [...]
    weight: 1.0

  - name: "smithsonian"
    url: "https://www.smithsonianmag.com/rss/"
    type: "rss"
    enabled: true
    category: "science"
    keywords: [...]
    weight: 0.9
```

### Research Settings
```yaml
research:
  lookback_days: 7                    # How far back to fetch
  min_relevance_score: 0.3            # Minimum score to include
  max_candidates_per_week: 20         # Cap for weekly report
  cache_dir: "cache/feeds"            # Feed cache location
  cache_ttl_hours: 24                 # Cache expiration
  request_timeout_seconds: 30         # HTTP timeout
  max_retries: 3                      # Retry failed fetches
  retry_backoff_seconds: 5            # Exponential backoff base
  user_agent: "HowThingsWork/1.0 (+https://github.com/...)"  # Polite UA
```

### Scoring Weights (Transparent Algorithm)
```yaml
scoring:
  keyword_match_weight: 0.5           # Keyword frequency in title/summary
  recency_weight: 0.3                 # Exponential decay (half-life = 3 days)
  feed_authority_weight: 0.2          # Feed weight * category relevance
  # Formula: score = (kw_score * 0.5) + (recency_score * 0.3) + (authority_score * 0.2)
  recency_half_life_days: 3           # Decay half-life
  max_keyword_matches: 10             # Cap for keyword component
```

### TTS Configuration
```yaml
tts:
  engine: "piper"                     # "piper" | "coqui" | "espeak"
  voice: "en_US-lessac-medium"        # Voice identifier
  sample_rate: 44100                  # Output sample rate
  output_format: "wav"                # "wav" | "mp3"
  chunk_by_scene: true                # Generate per-scene chunks
  silence_between_chunks_ms: 500      # Padding for editing
  piper:
    binary_path: "piper"              # PATH or absolute path
    model_dir: "models/piper"         # Voice model directory
    length_scale: 1.0                 # Speech rate (1.0 = normal)
    noise_scale: 0.667                # Variation
    noise_w_scale: 0.8                # Phoneme variation
  coqui:
    model_name: "tts_models/multilingual/multi-dataset/xtts_v2"
    speaker_wav: ""                   # Reference speaker for cloning
    language: "en"
  espeak:
    voice: "en-us"
    speed: 175                        # Words per minute
    pitch: 50
    gap: 10                           # Pause between words
```

**Piper Voice Licenses:**
- `en_US-lessac-medium` — MIT (commercial OK)
- `en_US-amy-medium` — MIT (commercial OK)
- `en_US-kristin-medium` — MIT (commercial OK)
- `en_US-libritts-r-medium` — CC-BY-4.0 (attribution required)
- Always verify `LICENSE.txt` in voice model directory

### Video Output Settings
```yaml
video:
  target_resolution: "720x1280"       # Must match project.output_resolution
  fps: 30                             # Must match project.target_fps
  codec: "libx264"                    # Video codec
  audio_codec: "aac"                  # Audio codec
  crf: 20                             # Quality (18-24 typical)
  preset: "medium"                    # Encoding speed/quality tradeoff
  pix_fmt: "yuv420p"                  # Pixel format for compatibility
  movflags: "+faststart"              # Web optimization
  profile: "high"                     # H.264 profile
  level: "4.1"                        # H.264 level
```

### Assembly Settings
```yaml
assembly:
  transition_type: "cut"              # "cut" | "crossfade"
  crossfade_duration: 0.3             # Seconds (if crossfade)
  narration_lufs: -16                 # Target loudness (EBU R128)
  music_duck_db: -24                  # Music level relative to narration
  sfx_loudness_db: -12                # SFX level relative to narration
  normalize_audio: true               # Apply loudnorm filter
  subtitle:
    enabled: true
    font_size: 48                     # Points at 720px width
    font_color: "white"
    outline_color: "black"
    outline_width: 2
    position: "bottom"                # "bottom" | "center"
    margin_v: 100                     # Vertical margin from bottom
    max_chars_per_line: 32
    max_lines: 2
```

### Paths
```yaml
paths:
  production_root: "production"       # Per-topic production directories
  outputs_root: "outputs"             # Final renders
  assets_root: "assets"               # Shared assets
  reference_fallbacks: "assets/diagrams"  # SVG fallbacks
  sound_effects: "assets/sfx"         # User-supplied SFX
  music: "assets/music"               # User-supplied music
  cache_root: "cache"                 # Feed cache, model cache
  logs_root: "logs"                   # Structured logs
  temp_root: "tmp"                    # Temporary files
```

### LLM Settings (Optional - for fact-check assistance)
```yaml
llm:
  enabled: false                      # Enable LLM-assisted extraction
  provider: "kilo"                    # "kilo" | "openai" | "anthropic" | "local"
  model: "kilo-auto/free"             # Model identifier
  temperature: 0.1                    # Low for factual tasks
  max_tokens: 4096
  timeout_seconds: 60
  # API key via environment: KILO_API_KEY, OPENAI_API_KEY, etc.
```

### Logging
```yaml
logging:
  level: "INFO"                       # DEBUG | INFO | WARNING | ERROR
  format: "json"                      # "json" | "console"
  file_enabled: true
  file_path: "logs/how_things_work.log"
  file_max_bytes: 10485760            # 10MB
  file_backup_count: 5
  console_enabled: true
  console_format: "colored"           # "colored" | "plain"
```

---

## Environment Variable Overrides

Any config value can be overridden via environment variable:
```
HTW_<SECTION>_<KEY>=<value>
```

Examples:
```bash
export HTW_PROJECT_OUTPUT_RESOLUTION="1080x1920"
export HTW_TTS_ENGINE="coqui"
export HTW_FEEDS_0_ENABLED="false"
export HTW_LLM_ENABLED="true"
export HTW_LLM_PROVIDER="openai"
export OPENAI_API_KEY="sk-..."
```

Nested arrays use index: `HTW_FEEDS_0_URL="..."`

---

## Validation

Run validation:
```bash
python -m src.config validate --config config/config.yaml
```

Or in code:
```python
from src.config import Settings
settings = Settings.from_yaml("config/config.yaml")
```

---

## Example: Minimal Config

```yaml
project:
  name: "How Things Work"
  output_resolution: "720x1280"
  target_fps: 30
  target_duration_seconds: 30
  aspect_ratio: "9:16"

feeds:
  - name: "hacker_news"
    url: "https://hnrss.org/frontpage"
    type: "rss"
    enabled: true
    category: "tech"
    keywords: ["mechanism", "engine", "turbine", "generator", "how it works"]
    weight: 1.0

research:
  lookback_days: 7
  min_relevance_score: 0.3
  max_candidates_per_week: 20

tts:
  engine: "piper"
  voice: "en_US-lessac-medium"
  sample_rate: 44100

video:
  target_resolution: "720x1280"
  fps: 30
  codec: "libx264"
  audio_codec: "aac"
  crf: 20
  preset: "medium"

assembly:
  transition_type: "cut"
  narration_lufs: -16

paths:
  production_root: "production"
  outputs_root: "outputs"
  assets_root: "assets"
```

---

## Per-Topic Overrides (manifest.json)

Individual productions can override settings in their `manifest.json`:
```json
{
  "topic": "wind_turbine_generator",
  "config_overrides": {
    "video": { "target_resolution": "1080x1920" },
    "tts": { "voice": "en_US-amy-medium" }
  }
}
```