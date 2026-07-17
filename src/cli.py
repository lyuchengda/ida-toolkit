"""Command-line interface entry points for IDA Toolkit."""

import typer

from src.downloader import download

app = typer.Typer()


@app.callback()
def main() -> None:
    """Main CLI entry point."""


@app.command("create")
def create(url: str) -> None:
    """Create a study package placeholder."""
    package = download(url)
    print("----------------------------------------")
    print("Creating study package...")
    print("")
    print("Downloading video...")
    print("✓ Video downloaded.")
    print("StudyPackage created.")
    print("----------------------------------------")
