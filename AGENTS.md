# Project Overview

IDA Toolkit is an AI-assisted video learning toolkit for turning learning videos into organized study packages. It downloads video materials and metadata, processes subtitles, supports translation, and is intended to archive the resulting learning assets.

# Architecture

- `StudyPackage`: The central domain model representing one archived learning resource, its metadata, and its generated asset paths.
- `Subtitle`: An in-memory collection of ordered subtitle segments.
- `SubtitleSegment`: A timed subtitle cue containing source text and optional translated text.
- `downloader.py`: Retrieves video metadata, video files, and subtitle files from supported video URLs.
- `subtitle_parser.py`: Parses WEBVTT subtitle files into `Subtitle` and `SubtitleSegment` models.
- `translator.py`: Translates subtitle segments while preserving their timing and structure.
- `archiver.py`: Creates and organizes the final study-package output and related archive artifacts.

# Development Principles

- Interface First Development
- One feature per sprint
- Keep changes minimal
- Do not modify unrelated files
- Prefer small, focused commits

# Coding Style

- Target Python 3.10+.
- Type hints are required.
- Use dataclasses for domain models.
- Raise project-specific exceptions.
- Keep domain models anemic; place workflow logic in dedicated modules.

# Workflow

Design

↓

Review

↓

Interface

↓

Review

↓

Implementation

↓

Review

# AI Rules

- Always stop after completing the requested task.
- Do not continue to the next feature.
- Do not refactor unrelated code.
- Do not add new dependencies unless requested.
- Do not modify public APIs without approval.
