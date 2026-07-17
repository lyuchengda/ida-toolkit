"""Downloading utilities for IDA Toolkit."""

from pathlib import Path

from yt_dlp import YoutubeDL

from src.config import OUTPUT_DIR, SUBTITLE_DOWNLOAD_OPTIONS, VIDEO_PATH
from src.exceptions import DownloadError
from src.models import StudyPackage

YDL_OPTIONS = {
    "quiet": True,
    "no_warnings": True,
    "skip_download": False,
    "outtmpl": str(VIDEO_PATH),
    "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
    "noplaylist": True,
}


def _get_output_path() -> Path:
    return VIDEO_PATH


def download_metadata(package: StudyPackage) -> StudyPackage:
    metadata_options = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "noplaylist": True,
    }

    try:
        with YoutubeDL(metadata_options) as ydl:
            info = ydl.extract_info(package.url, download=False)
    except Exception as exc:  # pragma: no cover - defensive path
        raise DownloadError(str(exc)) from exc

    if isinstance(info, dict):
        package.video_title = info.get("title", "")
        package.channel = info.get("uploader", "")
        package.video_id = info.get("id")
        package.duration = info.get("duration")
        package.upload_date = info.get("upload_date")
        package.thumbnail_url = info.get("thumbnail")

    return package


def download_video(package: StudyPackage) -> StudyPackage:
    output_path = _get_output_path()

    try:
        with YoutubeDL(YDL_OPTIONS) as ydl:
            ydl.extract_info(package.url, download=True)
    except Exception as exc:  # pragma: no cover - defensive path
        raise DownloadError(str(exc)) from exc

    package.video = output_path
    return package


def download_subtitle(
    package: StudyPackage,
    language: str = "en",
) -> StudyPackage:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    subtitle_options = dict(SUBTITLE_DOWNLOAD_OPTIONS)
    subtitle_options["subtitleslangs"] = [language]
    subtitle_options["outtmpl"] = str(OUTPUT_DIR / f"%(title)s.%(ext)s")

    try:
        with YoutubeDL(subtitle_options) as ydl:
            ydl.extract_info(package.url, download=True)
    except Exception as exc:  # pragma: no cover - defensive path
        raise DownloadError(str(exc)) from exc

    subtitle_path = None
    for pattern in [f"*.{language}.vtt", f"*.{language}.srt"]:
        matches = sorted(OUTPUT_DIR.glob(pattern))
        if matches:
            subtitle_path = matches[0]
            break

    if subtitle_path is None:
        raise DownloadError("Subtitle download did not produce an output file")

    package.subtitle_en = subtitle_path
    return package


def download(url: str) -> StudyPackage:
    package = StudyPackage()
    package.url = url
    package = download_metadata(package)
    return download_video(package)
