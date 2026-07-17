"""Tests for study-package archiving."""

from pathlib import Path

import pytest

import src.archiver as archiver
from src.models import StudyPackage


def test_create_archive_copies_generated_artifacts(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    generated = tmp_path / "generated"
    generated.mkdir()
    video = generated / "video.mp4"
    subtitle_en = generated / "subtitle.en.vtt"
    subtitle_zh = generated / "subtitle.zh.vtt"
    video.write_bytes(b"video")
    subtitle_en.write_text("English", encoding="utf-8")
    subtitle_zh.write_text("Chinese", encoding="utf-8")
    monkeypatch.setattr(archiver, "OUTPUT_DIR", tmp_path / "output")

    package = StudyPackage(
        video=video,
        subtitle_en=subtitle_en,
        subtitle_zh=subtitle_zh,
    )
    archived = archiver.create_archive(package)

    assert archived.id == "IDA-001"
    assert archived.directory == tmp_path / "output" / "IDA-001"
    assert archived.video == archived.directory / "video.mp4"
    assert archived.subtitle_en == archived.directory / "subtitle.en.vtt"
    assert archived.subtitle_zh == archived.directory / "subtitle.zh.vtt"
    assert archived.video.read_bytes() == b"video"
    assert archived.subtitle_en.read_text(encoding="utf-8") == "English"
    assert archived.subtitle_zh.read_text(encoding="utf-8") == "Chinese"
