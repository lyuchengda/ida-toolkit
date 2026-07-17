"""WEBVTT subtitle writing utilities for IDA Toolkit."""

from datetime import timedelta
from pathlib import Path

from .subtitle import Subtitle


class SubtitleWriteError(Exception):
    """Raised when a subtitle file cannot be written."""


def _format_timestamp(value: timedelta) -> str:
    """Format a timedelta as a WEBVTT timestamp."""
    total_milliseconds = value.days * 86_400_000
    total_milliseconds += value.seconds * 1_000
    total_milliseconds += value.microseconds // 1_000

    hours, remainder = divmod(total_milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    seconds, milliseconds = divmod(remainder, 1_000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}.{milliseconds:03d}"


def write_subtitle(
    subtitle: Subtitle,
    path: Path,
) -> None:
    """Write a Subtitle object as a WEBVTT file."""
    lines = ["WEBVTT", ""]

    for segment in subtitle.segments:
        text = (
            segment.translated_text
            if segment.translated_text is not None
            else segment.text
        )
        lines.extend(
            [
                (
                    f"{_format_timestamp(segment.start)} --> "
                    f"{_format_timestamp(segment.end)}"
                ),
                text,
                "",
            ]
        )

    try:
        path.write_text("\n".join(lines), encoding="utf-8")
    except OSError as exc:
        raise SubtitleWriteError("Unable to write subtitle file") from exc
