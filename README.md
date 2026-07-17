# IDA Toolkit

IDA Toolkit is an AI-assisted video learning toolkit for converting a YouTube learning video into a local study package. It downloads the source material, processes subtitles, and creates an archive folder with an Obsidian-ready note.

## Motivation

Learning videos often leave their supporting materials scattered across platforms and files. IDA Toolkit provides a small, local workflow for keeping a video, its subtitles, and a study-note template together.

## Features

- Download YouTube video metadata and an MP4 video.
- Download English subtitles in WEBVTT format.
- Parse and write WEBVTT subtitles while preserving cue timing.
- Run the subtitle translation interface and write a translated subtitle file.
- Create an `IDA-###` archive directory containing the video and both subtitle files.
- Generate an initial Obsidian Markdown note for the archive.

> Translation is still under development. The current translation implementation preserves the source text rather than producing Chinese output.

## Installation

IDA Toolkit requires Python 3.12 or later.

```bash
git clone <repository-url>
cd ida-toolkit
python3 -m venv .venv
source .venv/bin/activate
pip install typer yt-dlp
```

## Usage

Create a study package from a YouTube URL:

```bash
python ida.py create "https://www.youtube.com/watch?v=<video-id>"
```

The command reports progress while it downloads, processes, archives, and renders the package.

## Example workflow

```text
YouTube URL
  ↓
Download metadata, video, and English subtitles
  ↓
Parse WEBVTT subtitles
  ↓
Translate subtitles (currently pass-through)
  ↓
Write translated WEBVTT subtitles
  ↓
Create IDA-001/ archive
  ↓
Create IDA-001.md Obsidian note
```

## Project structure

```text
ida.py                  CLI entry point
src/
  cli.py                End-to-end study-package workflow
  downloader.py         YouTube metadata, video, and subtitle downloads
  subtitle.py           Subtitle domain models
  subtitle_parser.py    WEBVTT parser
  subtitle_writer.py    WEBVTT writer
  translator.py         Subtitle translation interface
  archiver.py           Archive directory creation and artifact copying
  markdown_renderer.py  Initial Obsidian note renderer
  models.py             StudyPackage domain model
output/                 Downloaded and archived artifacts
```

## Current roadmap

- Implement a real Chinese subtitle translation provider.
- Add packaging metadata and declared runtime dependencies.
- Add tests for subtitle writing, archiving, Markdown rendering, and the CLI workflow.
- Add configuration and CLI options for output paths, subtitle languages, and download formats.
- Improve download, translation, and archive error reporting.
