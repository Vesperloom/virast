#!/usr/bin/env bash
# VIRAST installer for Linux & macOS.
#   curl -fsSL https://raw.githubusercontent.com/Vesperloom/virast/main/install.sh | bash
set -euo pipefail

echo "🎬 Installing VIRAST — the open-source AI clipper for RTL languages"

if ! command -v python3 >/dev/null 2>&1; then
  echo "❌ Python 3.10+ is required: https://www.python.org/downloads/" >&2
  exit 1
fi
if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "⚠️  FFmpeg not found. Install it first:"
  echo "   Ubuntu/Debian: sudo apt install ffmpeg"
  echo "   macOS:         brew install ffmpeg"
  echo "   Arch:          sudo pacman -S ffmpeg"
fi

REPO="git+https://github.com/Vesperloom/virast.git"
if command -v pipx >/dev/null 2>&1; then
  pipx install --force --pip-args="--timeout 120 --retries 10" "virast[transcribe] @ $REPO"
else
  python3 -m pip install --timeout 120 --retries 10 --user --upgrade "virast[transcribe] @ $REPO"
fi

echo "✅ Done. Try it:"
echo "   virast auto your-long-video.mp4 --language fa"
