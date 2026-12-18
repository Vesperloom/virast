# Changelog

## Unreleased

- `virast ui` — local web UI (stdlib only, no new dependencies): drag &
  drop upload, language/model/clip-count picker, live pipeline progress,
  ranked clip cards with 9:16 preview and download, honest error display

## 0.1.0 — 2026-12-18

First public release.

- RTL word-by-word karaoke caption renderer (ASS + FFmpeg), frame-verified
  Persian word order and highlighting
- Offline transcription with word timestamps (faster-whisper, optional)
- Highlight detection with transparent scoring and ranked clip candidates
- One-command pipeline: `virast auto video.mp4 --language fa`
- 9:16 rendering, no watermark, no credits, no subscription
- Desktop UI prototype, English/Persian README, MIT license
