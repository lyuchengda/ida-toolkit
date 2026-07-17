"""Round-trip tests for WEBVTT subtitle processing."""

from pathlib import Path

from src.subtitle import Subtitle
from src.subtitle_parser import parse_subtitle
from src.subtitle_writer import write_subtitle


def test_writer_output_can_be_parsed_without_losing_cues(
    sample_subtitle: Subtitle,
    tmp_path: Path,
) -> None:
    output_path = tmp_path / "roundtrip.vtt"

    write_subtitle(sample_subtitle, output_path)
    result = parse_subtitle(output_path)

    assert len(result.segments) == len(sample_subtitle.segments)
    for expected, actual in zip(sample_subtitle.segments, result.segments):
        assert actual.start == expected.start
        assert actual.end == expected.end
        assert actual.text == expected.text
