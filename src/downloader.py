"""Downloading utilities for IDA Toolkit."""

from pathlib import Path

from yt_dlp import YoutubeDL

from src.exceptions import DownloadError
from src.models import StudyPackage

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "output"
VIDEO_PATH = OUTPUT_DIR / "video.mp4"


def _get_output_path() -> Path:
    return PROJECT_ROOT / "output" / "video.mp4"


def download(url: str) -> StudyPackage:
    package = StudyPackage()
    package.url = url

    output_path = _get_output_path()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": False,
        "outtmpl": str(output_path),
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
        "noplaylist": True,
        "postprocessors": [],
        "writethumbnail": False,
        "writesubtitles": False,
        "writeautomaticsub": False,
    }

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
    except Exception as exc:  # pragma: no cover - defensive path
        raise DownloadError(str(exc)) from exc

    package.video_title = info.get("title", "") if isinstance(info, dict) else ""
    package.channel = info.get("uploader", "") if isinstance(info, dict) else ""
    package.url = info.get("webpage_url") or url if isinstance(info, dict) else url
    package.video = output_path

    return package
