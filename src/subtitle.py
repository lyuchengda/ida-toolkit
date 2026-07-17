"""In-memory subtitle data models for IDA Toolkit."""

from dataclasses import dataclass, field
from datetime import timedelta
from typing import Optional


@dataclass
class SubtitleSegment:
    index: int
    start: timedelta
    end: timedelta
    text: str
    translated_text: Optional[str] = None


@dataclass
class Subtitle:
    segments: list[SubtitleSegment] = field(default_factory=list)
