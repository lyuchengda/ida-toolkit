"""Data models for IDA Toolkit."""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class StudyPackage:
    id: Optional[str] = None
    title: str = ""
    video_title: str = ""
    channel: str = ""
    url: str = ""
    video_id: Optional[str] = None
    duration: Optional[int] = None
    upload_date: Optional[str] = None
    thumbnail_url: Optional[str] = None
    directory: Optional[Path] = None
    video: Optional[Path] = None
    cover: Optional[Path] = None
    subtitle_en: Optional[Path] = None
    subtitle_zh: Optional[Path] = None
