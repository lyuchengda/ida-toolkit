"""Command-line interface entry points for IDA Toolkit."""

import typer

from src.archiver import create_archive
from src.downloader import download_metadata, download_subtitle, download_video
from src.markdown_renderer import render_markdown
from src.models import StudyPackage
from src.subtitle_parser import parse_subtitle
from src.subtitle_writer import write_subtitle
from src.translator import translate_subtitle

app = typer.Typer()


@app.callback()
def main() -> None:
    """Main CLI entry point."""


@app.command("create")
def create(url: str) -> None:
    """Create a complete study package for a video URL."""
    package = StudyPackage(url=url)

    print("Downloading metadata...")
    package = download_metadata(package)

    print("Downloading video...")
    package = download_video(package)

    print("Downloading subtitles...")
    package = download_subtitle(package)

    if package.subtitle_en is None:
        raise RuntimeError("Subtitle download did not produce an output path")

    print("Parsing subtitles...")
    subtitle = parse_subtitle(package.subtitle_en)

    print("Translating subtitles...")
    translated_subtitle = translate_subtitle(subtitle)

    print("Writing translated subtitles...")
    translated_path = package.subtitle_en.with_name(
        f"{package.subtitle_en.stem}.zh.vtt"
    )
    write_subtitle(translated_subtitle, translated_path)
    package.subtitle_zh = translated_path

    print("Creating archive...")
    package = create_archive(package)

    print("Rendering markdown...")
    render_markdown(package)

    print("Done.")
