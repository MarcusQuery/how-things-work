import pytest
from src.config import Settings, FeedConfig, ResearchConfig, ScoringConfig, TTSConfig, VideoConfig


def test_settings_load():
    settings = Settings.from_yaml("config/config.yaml")
    assert settings.project.name == "How Things Work"
    assert settings.project.output_resolution == "720x1280"
    assert len(settings.feeds) == 9


def test_feed_config():
    feed = FeedConfig(
        name="test",
        url="https://example.com/feed.xml",
        type="rss",
        enabled=True,
    )
    assert feed.name == "test"
    assert feed.weight == 1.0


def test_scoring_config_weights():
    scoring = ScoringConfig(
        keyword_match_weight=0.5,
        recency_weight=0.3,
        feed_authority_weight=0.2,
    )
    # Should not raise
    assert scoring.keyword_match_weight == 0.5


def test_scoring_config_invalid_weights():
    with pytest.raises(ValueError):
        ScoringConfig(
            keyword_match_weight=0.5,
            recency_weight=0.3,
            feed_authority_weight=0.3,  # Sum = 1.1
        )


def test_tts_config():
    tts = TTSConfig(engine="piper", voice="en_US-lessac-medium")
    assert tts.engine == "piper"
    assert tts.piper.model_dir == "models/piper"


def test_video_config():
    video = VideoConfig(target_resolution="720x1280", fps=30)
    assert video.target_resolution == "720x1280"


def test_video_config_invalid_resolution():
    with pytest.raises(ValueError):
        VideoConfig(target_resolution="1920x1080")


def test_settings_validation():
    settings = Settings.from_yaml("config/config.yaml")
    errors = settings.validate_consistency()
    assert len(errors) == 0