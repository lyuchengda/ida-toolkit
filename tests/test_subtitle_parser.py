"""Tests for WEBVTT subtitle parsing."""

from datetime import timedelta
from pathlib import Path

from src.subtitle_parser import parse_subtitle


def test_parse_subtitle_reads_segments_and_timestamps(sample_vtt_path: Path) -> None:
    subtitle = parse_subtitle(sample_vtt_path)

    assert len(subtitle.segments) == 2
    assert subtitle.segments[0].start == timedelta(seconds=1)
    assert subtitle.segments[0].end == timedelta(seconds=3)
    assert subtitle.segments[0].text == "Hello"
    assert subtitle.segments[1].start == timedelta(seconds=4)
    assert subtitle.segments[1].end == timedelta(seconds=6)
    assert subtitle.segments[1].text == "World"
