<div align="center">

<img src="assets/logo.svg" width="110" alt="VIRAST logo">

# VIRAST

### The open-source AI clipper for RTL languages

**Turn one long Persian, Arabic, Urdu, Kurdish or Hebrew video into
ready-to-post 9:16 shorts — free, offline, no watermark.**

[![License: MIT](https://img.shields.io/badge/License-MIT-2ee6a8.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)
[![CI](https://github.com/Vesperloom/virast/actions/workflows/ci.yml/badge.svg)](https://github.com/Vesperloom/virast/actions/workflows/ci.yml)
[![Stars](https://img.shields.io/github/stars/Vesperloom/virast?style=social)](https://github.com/Vesperloom/virast)

**English** · [فارسی](README.fa.md)

<img src="docs/demo.png" width="420" alt="VIRAST — word-by-word RTL captions on a vertical clip">

</div>

> **VIRAST** = **V**ideo **I**ntelligence for **R**TL **A**utomatic **S**horts
> & **T**ranscription — from ویراست (*virāst*), Persian for "editing".
>
> Popular AI clippers charge $15–29/month and **still don't support
> right-to-left languages at all**. VIRAST is built RTL-first, not RTL as an
> afterthought — and it runs entirely on your own machine.

## ✨ Features

- 🎯 **AI highlight detection** — finds and ranks the most clip-worthy
  moments, with a score and the reason behind it
- 💬 **Word-by-word RTL karaoke captions** — correct Persian/Arabic shaping,
  joining and direction, highlighted as each word is spoken
- 📱 **Smart 9:16 rendering** — vertical 1080×1920 clips ready for Reels,
  Shorts and TikTok
- 🗣️ **Offline transcription** — Whisper with word-level timestamps, no
  uploads, no API key
- 🚫 **No watermark, no credits, no subscription** — free forever, MIT licensed
- 🔒 **Local-first** — your video never leaves your computer

## 🚀 Install

**Linux / macOS — one command:**

```bash
curl -fsSL https://raw.githubusercontent.com/Vesperloom/virast/main/install.sh | bash
```

**Windows — one command (PowerShell):**

```powershell
irm https://raw.githubusercontent.com/Vesperloom/virast/main/install.ps1 | iex
```

**Or with pipx / pip:**

```bash
pipx install "virast[transcribe] @ git+https://github.com/Vesperloom/virast.git"
```

Requirements: Python 3.10+ and [FFmpeg](https://ffmpeg.org/download.html).

## 🎬 Usage

**Web UI — drag, drop, download:**

```bash
virast ui
# 🎬 VIRAST UI running at http://127.0.0.1:8765/
```

Opens a local page in your browser: drop a long video, pick language and
model, watch the progress, then preview and download ranked 9:16 clip
cards. Everything stays on your machine. (`--port` / `--no-browser`
available.)

**Or one command, full pipeline** — transcribe, find highlights, render clips:

```bash
virast auto podcast.mp4 --language fa
# ✅ [96] clips/clip-01-score96.mp4
# ✅ [91] clips/clip-02-score91.mp4
# 🎬 5 clips in clips/ — no watermark, free.
```

Or run each step yourself:

```bash
virast transcribe podcast.mp4 --language fa --out words.json
virast highlights --words words.json --count 5
virast render podcast.mp4 --words words.json --start 125 --end 168 --out clip.mp4
```

Languages: `fa` Persian · `ar` Arabic · `ur` Urdu · `ku` Kurdish · `he`
Hebrew · or omit `--language` for auto-detection.

## 🆚 Why not the paid clippers?

| | Paid AI clippers | VIRAST |
|---|---|---|
| Price | $15–29 / month | **Free** |
| Persian / Arabic / RTL | ❌ Not supported | ✅ Built for it |
| Watermark | On free plans | **Never** |
| Credits / minute caps | Yes | **Unlimited** |
| Your video uploaded | Yes | **Stays local** |
| Open source | No | **MIT** |

## 🗺️ Roadmap

- [x] RTL karaoke caption renderer, frame-verified
- [x] Offline Whisper transcription with word timestamps
- [x] Highlight detection with ranked clip candidates
- [ ] Desktop app — upload, clip grid, editor, caption templates
      ([prototype](app/index.html))
- [ ] Face-tracking reframe and split-screen for two speakers
- [ ] Silence & filler-word removal
- [ ] Arabic / Urdu / Kurdish / Hebrew caption packs

Full plan: [docs/ROADMAP.md](docs/ROADMAP.md)

## 🤝 Contributing

RTL caption edge cases, fonts, language packs and templates are especially
welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

If VIRAST saves you a subscription, **a ⭐ star helps other RTL creators
find it** — that's how open source grows.

Community: [Telegram](https://t.me/logic_sec)

## 📄 License

[MIT](LICENSE) © Arian Pirehadi

*VIRAST is an independent open-source project, not affiliated with Opus Clip
or any other clipping service.*
