"""Tests for initial study-note rendering."""

from pathlib import Path

from src.markdown_renderer import render_markdown
from src.models import StudyPackage


def test_render_markdown_creates_initial_note(tmp_path: Path) -> None:
    directory = tmp_path / "IDA-006"
    directory.mkdir()
    package = StudyPackage(id="IDA-006", directory=directory)

    note_path = render_markdown(package)

    assert note_path == directory / "IDA-006.md"
    assert note_path.read_text(encoding="utf-8") == """# IDA-006

## Video

> [Cloud Link]

---

## Notes

-

---

## Related

-
"""
