"""VIRAST command line interface.

Pipeline: transcribe -> highlights -> render. Each step also works alone.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
from pathlib import Path

from . import __version__
from .captions import Word
from .highlights import find_highlights
from .render import render_clip


def _load_words(path: str) -> list[Word]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return [Word(w["word"], float(w["start"]), float(w["end"])) for w in raw]


def _save_words(words: list[Word], path: str) -> None:
    data = [{"word": w.text, "start": round(w.start, 3),
             "end": round(w.end, 3)} for w in words]
    Path(path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="virast",
        description="Open-source AI clipper for RTL languages.")
    parser.add_argument("--version", action="version",
                        version=f"virast {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    tr = sub.add_parser("transcribe", help="Transcribe a video to timed words")
    tr.add_argument("source")
    tr.add_argument("--model", default="large-v3-turbo")
    tr.add_argument("--language", default=None,
                    help="fa, ar, ur, ku, he... (default: auto-detect)")
    tr.add_argument("--out", default="words.json")

    hl = sub.add_parser("highlights", help="Rank the best clip moments")
    hl.add_argument("--words", required=True)
    hl.add_argument("--count", type=int, default=5)
    hl.add_argument("--out", default="clips.json")

    rd = sub.add_parser("render", help="Render a 9:16 captioned clip")
    rd.add_argument("source")
    rd.add_argument("--words", required=True)
    rd.add_argument("--start", type=float, default=0.0)
    rd.add_argument("--end", type=float, default=None)
    rd.add_argument("--font", default="Vazirmatn")
    rd.add_argument("--out", default="clip.mp4")

    auto = sub.add_parser(
        "auto", help="Full pipeline: transcribe, find highlights, render")
    auto.add_argument("source")
    auto.add_argument("--model", default="large-v3-turbo")
    auto.add_argument("--language", default=None)
    auto.add_argument("--count", type=int, default=5)
    auto.add_argument("--out-dir", default="clips")

    args = parser.parse_args()

    if args.command == "transcribe":
        from .transcribe import transcribe
        words = transcribe(args.source, model=args.model,
                           language=args.language)
        _save_words(words, args.out)
        print(f"✅ {len(words)} words -> {args.out}")

    elif args.command == "highlights":
        clips = find_highlights(_load_words(args.words), count=args.count)
        Path(args.out).write_text(
            json.dumps([dataclasses.asdict(c) for c in clips],
                       ensure_ascii=False, indent=2), encoding="utf-8")
        for clip in clips:
            print(f"[{clip.score}] {clip.start:.1f}s-{clip.end:.1f}s "
                  f"{clip.title} ({clip.reason})")
        print(f"✅ {args.out}")

    elif args.command == "render":
        out = render_clip(args.source, _load_words(args.words), args.out,
                          start=args.start, end=args.end, font=args.font)
        print(f"✅ {out}")

    elif args.command == "auto":
        from .transcribe import transcribe
        words = transcribe(args.source, model=args.model,
                           language=args.language)
        clips = find_highlights(words, count=args.count)
        out_dir = Path(args.out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        _save_words(words, str(out_dir / "words.json"))
        for i, clip in enumerate(clips, 1):
            out = render_clip(args.source, words,
                              out_dir / f"clip-{i:02d}-score{clip.score}.mp4",
                              start=clip.start, end=clip.end)
            print(f"✅ [{clip.score}] {out}")
        print(f"🎬 {len(clips)} clips in {out_dir}/ — no watermark, free.")


if __name__ == "__main__":
    main()
