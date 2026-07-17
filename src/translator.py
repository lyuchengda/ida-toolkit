"""Subtitle translation interfaces for IDA Toolkit."""

from src.exceptions import TranslateError
from src.models import StudyPackage
from src.subtitle import Subtitle, SubtitleSegment


def _translate_segment(segment: SubtitleSegment) -> None:
    segment.translated_text = segment.text


def translate_subtitle(subtitle: Subtitle) -> Subtitle:
    """
    Translate the English subtitle into Chinese.

    Args:
        subtitle: Subtitle

    Returns:
        Subtitle
    """
    try:
        for segment in subtitle.segments:
            _translate_segment(segment)
    except Exception as exc:
        raise TranslateError(str(exc)) from exc

    return subtitle
