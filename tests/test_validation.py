import pytest
from src.utils.validation import (
    validate_url,
    validate_slug,
    create_slug,
    validate_iso_datetime,
    validate_resolution,
    validate_fps,
    validate_aspect_ratio,
    sanitize_filename,
    parse_duration,
)


def test_validate_url():
    assert validate_url("https://example.com") is True
    assert validate_url("http://example.com/path") is True
    assert validate_url("ftp://example.com") is False
    assert validate_url("not a url") is False
    assert validate_url("") is False


def test_validate_slug():
    assert validate_slug("valid_slug") is True
    assert validate_slug("valid-slug") is False  # hyphens not allowed
    assert validate_slug("Valid_Slug") is False  # uppercase not allowed
    assert validate_slug("") is False
    assert validate_slug("a" * 101) is False


def test_create_slug():
    assert create_slug("How Things Work") == "how_things_work"
    assert create_slug("Jet Engine Turbine") == "jet_engine_turbine"
    assert create_slug("A" * 150) == "a" * 100


def test_validate_iso_datetime():
    assert validate_iso_datetime("2024-01-15T10:30:00") is True
    assert validate_iso_datetime("2024-01-15T10:30:00Z") is True
    assert validate_iso_datetime("2024-01-15T10:30:00+00:00") is True
    assert validate_iso_datetime("not a date") is False


def test_validate_resolution():
    assert validate_resolution("720x1280") is True
    assert validate_resolution("1080x1920") is True
    assert validate_resolution("1920x1080") is False
    assert validate_resolution("720x1280x30") is False


def test_validate_fps():
    assert validate_fps(24) is True
    assert validate_fps(30) is True
    assert validate_fps(60) is True
    assert validate_fps(29) is False


def test_validate_aspect_ratio():
    assert validate_aspect_ratio("9:16") is True
    assert validate_aspect_ratio("16:9") is False


def test_sanitize_filename():
    assert sanitize_filename("normal_file.txt") == "normal_file.txt"
    assert sanitize_filename("file<>:\"/\\|?*.txt") == "file_________.txt"
    assert sanitize_filename("file with spaces.txt") == "file_with_spaces.txt"


def test_parse_duration():
    assert parse_duration("30") == 30.0
    assert parse_duration("1:30") == 90.0
    assert parse_duration("1:30:45") == 5445.0
    assert parse_duration("0:05") == 5.0