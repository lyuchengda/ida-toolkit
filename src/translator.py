"""Subtitle translation interfaces for IDA Toolkit."""

from src.exceptions import TranslateError
from src.models import StudyPackage


def translate_subtitle(package: StudyPackage) -> StudyPackage:
    """
    Translate the English subtitle into Chinese.

    Args:
        package: StudyPackage

    Returns:
        Updated StudyPackage
    """
    raise NotImplementedError
