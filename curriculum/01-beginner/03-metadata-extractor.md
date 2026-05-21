# Project 3: Metadata Extractor

## Objective

Build a CLI tool that extracts metadata from images (GPS, camera, timestamps) and documents (author, software, creation date).

## What You'll Learn

- EXIF data structures and how metadata is embedded in files
- GPS coordinate extraction and conversion to map links
- PDF and document metadata fields
- Privacy implications — how much metadata leaks about you
- File format internals (JPEG, PNG, PDF)

## Tech Stack

- Python 3.10+
- `Pillow` / `PIL` — image EXIF extraction
- `PyPDF2` or `pypdf` — PDF metadata
- `python-docx` — Word document metadata
- `rich` — formatted output

## How It Works

1. Accept a file path (or directory for batch processing)
2. Detect file type
3. For images: extract EXIF data (camera model, GPS, timestamps, software)
4. For PDFs: extract author, creator, creation/modification dates, producer
5. For DOCX: extract author, last modified by, revision count
6. If GPS coordinates found, generate Google Maps link
7. Display all metadata in a structured format

## Acceptance Criteria

- [ ] Extracts EXIF from JPEG/PNG images
- [ ] Extracts GPS coordinates and converts to Google Maps URL
- [ ] Extracts PDF metadata (author, dates, producer)
- [ ] Handles files with no metadata gracefully
- [ ] Supports batch processing (directory of files)
- [ ] Supports `--output json` flag
- [ ] Shows a "privacy risk" summary (what info is exposed)

## Reference Tools to Study

- [exiftool](https://exiftool.org/) — the gold standard for metadata extraction
- [ianare/exif-py](https://github.com/ianare/exif-py) — pure Python EXIF parser
