# Architecture

IDA Toolkit is a small Python CLI that turns a YouTube learning video into a local study package. The workflow is orchestrated by the CLI; individual modules own downloading, subtitle processing, archiving, and note rendering.

## Overall architecture

```mermaid
flowchart TD
    URL["YouTube URL"] --> CLI["cli.py: create"]
    CLI --> Downloader["downloader.py"]
    Downloader --> Package["StudyPackage"]
    Package --> Parser["subtitle_parser.py"]
    Parser --> Subtitle["Subtitle"]
    Subtitle --> Translator["translator.py"]
    Translator --> Writer["subtitle_writer.py"]
    Writer --> Archiver["archiver.py"]
    Archiver --> Renderer["markdown_renderer.py"]
    Renderer --> Archive["IDA-### archive directory"]
```

The CLI coordinates the process and does not duplicate the implementation details of the modules it calls. Download and archive paths are stored on the `StudyPackage` as the workflow progresses.

## Domain models

### `StudyPackage`

`StudyPackage` is the aggregate model for one learning resource. It holds the source URL, extracted video metadata, archive identity and directory, and paths to the video, cover, English subtitle, and Chinese subtitle artifacts.

### `Subtitle`

`Subtitle` is an in-memory ordered collection of `SubtitleSegment` values. It is the hand-off object between subtitle parsing, translation, and writing.

### `SubtitleSegment`

`SubtitleSegment` represents one timed cue. It stores an index, start and end `timedelta` values, the original text, and an optional translated text value.

## Pipeline

The `ida create <url>` command executes the following sequence:

1. Create a `StudyPackage` with the supplied URL.
2. Download metadata and the video.
3. Download the English WEBVTT subtitle.
4. Parse the subtitle file into a `Subtitle`.
5. Translate the subtitle segments.
6. Write the translated WEBVTT file.
7. Create an `IDA-###` archive directory and copy the video and both subtitles into it.
8. Render the initial `{package.id}.md` Obsidian note inside the archive.

The translation interface is present, but its current implementation is a pass-through: it copies original text into `translated_text` rather than producing Chinese translations.

## Module responsibilities

| Module | Responsibility |
|---|---|
| `ida.py` | Application entry point; invokes the Typer CLI. |
| `cli.py` | Orchestrates the end-to-end study-package workflow and reports progress. |
| `models.py` | Defines the `StudyPackage` domain model. |
| `subtitle.py` | Defines `Subtitle` and `SubtitleSegment` domain models. |
| `downloader.py` | Uses `yt-dlp` to retrieve video metadata, video files, and subtitle files. |
| `subtitle_parser.py` | Parses WEBVTT files into in-memory subtitle models and validates timestamps and format. |
| `translator.py` | Applies subtitle translation through the subtitle translation interface. |
| `subtitle_writer.py` | Writes a `Subtitle` as a WEBVTT file, preferring translated text when available. |
| `archiver.py` | Creates archive directories, assigns `IDA-###` identifiers, and copies generated artifacts without renaming them. |
| `markdown_renderer.py` | Creates the initial static Obsidian note for an archived package. |
| `config.py` | Centralizes project and output paths plus subtitle-download options. |
| `exceptions.py` | Defines project-specific download, translation, and archive exceptions. |

## Output

An archive contains the copied video and subtitle artifacts under their existing filenames, plus the initial Obsidian note:

```text
output/
  IDA-001/
    <video filename>
    <English subtitle filename>
    <Chinese subtitle filename>
    IDA-001.md
```
