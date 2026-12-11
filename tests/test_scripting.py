import pytest
from src.scripting.generator import estimate_duration, split_into_chunks


def test_estimate_duration():
    text = "This is a test sentence with ten words exactly here."
    duration = estimate_duration(text, wpm=150.0)
    assert abs(duration - 4.0) < 0.1  # 10 words / 150 * 60 = 4s


def test_split_into_chunks():
    text = " ".join([f"word{i}" for i in range(100)])
    chunks = split_into_chunks(text, max_chunk_words=25)
    assert len(chunks) == 4
    for chunk in chunks:
        assert len(chunk.split()) <= 25


def test_split_into_chunks_exact():
    text = " ".join([f"word{i}" for i in range(25)])
    chunks = split_into_chunks(text, max_chunk_words=25)
    assert len(chunks) == 1
    assert len(chunks[0].split()) == 25