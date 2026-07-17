"""Shared fixtures for IDA Toolkit tests."""

from datetime import timedelta
from pathlib import Path

import pytest

from src.subtitle import Subtitle, SubtitleSegment


@pytest.fixture
def sample_vtt_path(tmp_path: Path) -> Path:
    """Create a small WEBVTT fixture."""
    path = tmp_path / "subtitle.en.vtt"
    path.write_text(
        """WEBVTT

00:00:01.000 --> 00:00:03.000
Hello

00:00:04.000 --> 00:00:06.000
World
""",
        encoding="utf-8",
    )
    return path


@pytest.fixture
def sample_subtitle() -> Subtitle:
    """Create a small in-memory subtitle fixture."""
    return Subtitle(
        segments=[
            SubtitleSegment(
                index=1,
                start=timedelta(seconds=1),
                end=timedelta(seconds=3),
                text="Hello",
            ),
            SubtitleSegment(
                index=2,
                start=timedelta(seconds=4),
                end=timedelta(seconds=6),
                text="World",
            ),
        ]
    )
