"""Tests for WEBVTT subtitle writing."""

from pathlib import Path

from src.subtitle import Subtitle
from src.subtitle_writer import write_subtitle


def test_write_subtitle_uses_translated_text_when_available(
    sample_subtitle: Subtitle,
    tmp_path: Path,
) -> None:
    sample_subtitle.segments[0].translated_text = "你好"
    output_path = tmp_path / "subtitle.zh.vtt"

    write_subtitle(sample_subtitle, output_path)

    assert output_path.read_text(encoding="utf-8") == """WEBVTT

00:00:01.000 --> 00:00:03.000
你好

00:00:04.000 --> 00:00:06.000
World
"""
