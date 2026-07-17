from pathlib import Path

import pytest

import src.downloader as downloader
from src.exceptions import DownloadError


class FakeYoutubeDL:
    def __init__(self, opts):
        self.opts = opts

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def extract_info(self, url, download=False):
        if download:
            output_path = Path(self.opts["outtmpl"] % {"ext": "mp4"})
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_bytes(b"fake-video")
        return {
            "title": "Test Title",
            "uploader": "Test Channel",
            "webpage_url": url,
        }


class FailingYoutubeDL(FakeYoutubeDL):
    def extract_info(self, url, download=False):
        raise RuntimeError("boom")


def test_download_sets_output_video_path(tmp_path, monkeypatch):
    monkeypatch.setattr(downloader, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(downloader, "YoutubeDL", FakeYoutubeDL)

    package = downloader.download("https://example.com/watch")

    assert package.video_title == "Test Title"
    assert package.channel == "Test Channel"
    assert package.video == tmp_path / "output" / "video.mp4"
    assert package.video.exists()


def test_download_raises_download_error_on_failure(tmp_path, monkeypatch):
    monkeypatch.setattr(downloader, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(downloader, "YoutubeDL", FailingYoutubeDL)

    with pytest.raises(DownloadError):
        downloader.download("https://example.com/watch")
