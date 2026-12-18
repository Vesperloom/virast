"""FFmpeg rendering: 9:16 crop + burned-in RTL captions."""
from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

from .captions import Word, build_ass


def render_clip(source: str | Path, words: list[Word], out: str | Path,
                *, start: float = 0.0, end: float | None = None,
                font: str = "Vazirmatn") -> Path:
    source, out = Path(source), Path(out)
    ass_text = build_ass(words, font=font, offset=start)
    with tempfile.TemporaryDirectory() as tmp:
        ass_path = Path(tmp) / "captions.ass"
        ass_path.write_text(ass_text, encoding="utf-8")
        # Escape the path for FFmpeg's filter parser.
        ass_escaped = str(ass_path).replace("\\", "/").replace(":", r"\:")
        vf = (
            "crop='min(iw,ih*9/16)':ih,"
            "scale=1080:1920:flags=lanczos,"
            f"subtitles='{ass_escaped}'"
        )
        cmd = ["ffmpeg", "-y", "-ss", str(start), "-i", str(source)]
        if end is not None:
            cmd += ["-t", str(end - start)]
        cmd += [
            "-vf", vf,
            "-c:v", "libx264", "-preset", "medium", "-crf", "19",
            "-c:a", "aac", "-b:a", "160k",
            "-movflags", "+faststart",
            str(out),
        ]
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    return out
