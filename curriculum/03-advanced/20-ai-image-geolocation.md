# Project 20: AI-Powered Image Geolocation

## Objective

Build a tool that takes an image and attempts to determine where it was taken using visual cues, reverse image search, and ML models.

## What You'll Learn

- Computer vision fundamentals
- ML model integration for classification
- Geolocation heuristics (landmarks, vegetation, signs, architecture)
- Reverse image search APIs
- OpenStreetMap / Overpass API for location verification

## Tech Stack

- Python 3.10+
- `OpenCV` — image processing
- `PyTorch` or `TensorFlow` — ML models
- `requests` — API calls
- `Pillow` — image handling
- Overpass API — OpenStreetMap queries
- `gradio` or `streamlit` — web UI

## How It Works

1. Accept an image file or URL
2. Analysis pipeline:
   - **EXIF extraction:** GPS coordinates if available (easy win)
   - **Reverse image search:** Find matching images online with known locations
   - **ML geolocation:** Use pre-trained models (e.g., GeoEstimation, ISNs) to predict location from visual features
   - **Text detection:** OCR on signs, license plates, storefronts → language/country clues
   - **Visual cues analysis:** Road markings, driving side, vegetation, architecture style
3. Combine signals and output:
   - Predicted location(s) with confidence scores
   - Map visualization with pin
   - Evidence breakdown (which signals contributed)
4. Optional: Cross-reference with OpenStreetMap data

## Acceptance Criteria

- [ ] Extracts EXIF geolocation when available
- [ ] Reverse image search integration
- [ ] ML model for visual geolocation
- [ ] OCR for text/sign detection
- [ ] Outputs predicted location on a map
- [ ] Shows confidence scores and evidence
- [ ] Web UI for image upload and results
- [ ] Handles images with no useful signals gracefully

## Reference Tools to Study

- [TIBHannover/GeoEstimation](https://github.com/TIBHannover/GeoEstimation) — ML-based photo geolocation
- [Grover-c13/StreetCLIP](https://github.com/Grover-c13/StreetCLIP) — CLIP-based geolocation
- [GeoSpy](https://geospy.ai/) — AI geolocation service (commercial)
