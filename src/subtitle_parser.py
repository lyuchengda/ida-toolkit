"""Subtitle parser interfaces for IDA Toolkit."""

from datetime import timedelta
from pathlib import Path

from src.exceptions import DownloadError
from src.subtitle import Subtitle, SubtitleSegment


class SubtitleParseError(DownloadError):
    """Raised when subtitle parsing fails."""


def _parse_timestamp(value: str) -> timedelta:
    parts = value.split(":")
    if len(parts) != 3:
        raise SubtitleParseError("Invalid timestamp format")

    try:
        hours, minutes, seconds = parts
        seconds, milliseconds = seconds.split(".")
    except ValueError as exc:
        raise SubtitleParseError("Invalid timestamp format") from exc

    try:
        return timedelta(
            hours=int(hours),
            minutes=int(minutes),
            seconds=int(seconds),
            milliseconds=int(milliseconds.ljust(3, "0")),
        )
    except ValueError as exc:
        raise SubtitleParseError("Invalid timestamp format") from exc


def parse_subtitle(path: Path) -> Subtitle:
    """
    Parse a subtitle file into a Subtitle object.

    Args:
        path: Path to a subtitle file.

    Returns:
        Subtitle
    """
    if not path.exists():
        raise SubtitleParseError("Subtitle file does not exist")

    if path.suffix.lower() != ".vtt":
        raise SubtitleParseError("Only WEBVTT files are supported")

    try:
        content = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise SubtitleParseError("Unable to read subtitle file") from exc

    lines = [line.rstrip("\n") for line in content.splitlines()]
    segments = []
    current_text = []
    current_start = None
    current_end = None
    index = 1

    for line in lines:
        if not line.strip():
            if current_start is not None and current_end is not None and current_text:
                segments.append(
                    SubtitleSegment(
                        index=index,
                        start=current_start,
                        end=current_end,
                        text="\n".join(current_text),
                        translated_text=None,
                    )
                )
                index += 1
                current_text = []
                current_start = None
                current_end = None
            continue

        if line.startswith("NOTE") or line.startswith("STYLE") or line.startswith("REGION"):
            continue

        if line.startswith("WEBVTT"):
            continue

        if "-->" in line and current_start is None and current_end is None:
            try:
                start_text, end_text = [part.strip() for part in line.split("-->")]
                current_start = _parse_timestamp(start_text.split()[0])
                current_end = _parse_timestamp(end_text.split()[0])
            except Exception as exc:
                raise SubtitleParseError("Invalid timestamp format") from exc
            continue

        if current_start is not None and current_end is not None:
            current_text.append(line)
            continue

        raise SubtitleParseError("Invalid WEBVTT format")

    if current_start is not None and current_end is not None and current_text:
        segments.append(
            SubtitleSegment(
                index=index,
                start=current_start,
                end=current_end,
                text="\n".join(current_text),
                translated_text=None,
            )
        )

    if not segments:
        raise SubtitleParseError("No subtitle segments found")

    return Subtitle(segments=segments)
