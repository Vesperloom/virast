# VIRAST Roadmap

The goal: the same fast workflow creators love in paid AI clippers —
upload → AI finds moments → ranked clip cards → editor → export —
built RTL-first and fully open source. Original name, logo, UI and code;
functional similarity, not copied assets.

## v0.1 — Core renderer ✅
- [x] Word-by-word RTL karaoke captions (ASS, libass shaping)
- [x] Center 9:16 crop + caption burn-in via FFmpeg
- [x] CLI: `python -m virast.cli render`

## v0.2 — Transcription
- [ ] faster-whisper pipeline, word timestamps
- [ ] Persian/Arabic model presets, CPU-friendly quantization
- [ ] Transcript editor (fix words, timings follow)

## v0.3 — Highlight detection
- [ ] Segment scoring: hook strength, emotion, speech density, completeness
- [ ] Optional LLM ranking (user's own key or local model)
- [ ] Ranked clip cards with score + reason

## v0.4 — Desktop app
- [ ] Upload / paste link, processing progress
- [ ] Clip grid, 9:16 preview, caption template picker
- [ ] Timeline trim, silence/filler removal
- [ ] Batch export, no watermark

## v0.5 — Smart reframe
- [ ] Face/speaker tracking crop with smoothing
- [ ] Split-screen for two speakers
- [ ] B-roll and hook title overlays

## Later
- Arabic / Urdu / Kurdish / Hebrew language packs
- Auto-posting, scheduling, team workspaces
