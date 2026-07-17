"""Configuration handling for IDA Toolkit."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "output"
VIDEO_PATH = PROJECT_ROOT / "video.mp4"
SUBTITLE_DOWNLOAD_OPTIONS = {
    "quiet": True,
    "writesubtitles": True,
    "writeautomaticsub": True,
    "subtitleslangs": ["en"],
    "skip_download": True,
    "subtitlesformat": "vtt",
}
