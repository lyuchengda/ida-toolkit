"""Archiving utilities for IDA Toolkit."""

import shutil
from pathlib import Path

from src.config import OUTPUT_DIR
from src.exceptions import ArchiveError
from src.models import StudyPackage


def _next_archive_id() -> str:
    """Return the next available IDA archive identifier."""
    archive_numbers = []
    if OUTPUT_DIR.exists():
        for path in OUTPUT_DIR.glob("IDA-*"):
            if path.is_dir():
                try:
                    archive_numbers.append(int(path.name.removeprefix("IDA-")))
                except ValueError:
                    continue

    return f"IDA-{max(archive_numbers, default=0) + 1:03d}"


def _copy_artifact(source: Path | None, directory: Path) -> Path:
    """Copy one required generated artifact into an archive directory."""
    if source is None:
        raise ArchiveError("Study package is missing a required artifact")

    try:
        return Path(shutil.copy2(source, directory / source.name))
    except OSError as exc:
        raise ArchiveError(f"Unable to archive artifact: {source}") from exc


def create_archive(
    package: StudyPackage,
) -> StudyPackage:
    """Create an archive directory containing the package artifacts."""
    package_id = package.id or _next_archive_id()
    directory = OUTPUT_DIR / package_id

    try:
        directory.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise ArchiveError(f"Unable to create archive directory: {directory}") from exc

    video = _copy_artifact(package.video, directory)
    subtitle_en = _copy_artifact(package.subtitle_en, directory)
    subtitle_zh = _copy_artifact(package.subtitle_zh, directory)

    package.id = package_id
    package.directory = directory
    package.video = video
    package.subtitle_en = subtitle_en
    package.subtitle_zh = subtitle_zh
    return package
