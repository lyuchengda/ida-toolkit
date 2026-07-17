"""Markdown rendering utilities for IDA Toolkit."""

from pathlib import Path

from src.exceptions import ArchiveError
from src.models import StudyPackage


def render_markdown(
    package: StudyPackage,
) -> Path:
    """Create the initial Obsidian note for an archived study package."""
    if package.id is None or package.directory is None:
        raise ArchiveError("Study package must be archived before rendering markdown")

    note_path = package.directory / f"{package.id}.md"
    content = f"""# {package.id}

## Video

> [Cloud Link]

---

## Notes

-

---

## Related

-
"""

    try:
        note_path.write_text(content, encoding="utf-8")
    except OSError as exc:
        raise ArchiveError(f"Unable to write markdown note: {note_path}") from exc

    return note_path
