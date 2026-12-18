"""RTL word-by-word (karaoke) caption generation in ASS format.

Words are kept in logical order; libass performs bidi reordering and
Arabic-script shaping at render time. The currently spoken word is
highlighted with a colour override, Opus/CapCut style.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Word:
    text: str
    start: float
    end: float


HEADER = """[Script Info]
Title: VIRAST captions
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Virast,{font},{size},&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,60,60,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

HIGHLIGHT = "&H0000E5FF"  # amber-yellow in ASS BGR order
NORMAL = "&H00FFFFFF"


def _ts(seconds: float) -> str:
    seconds = max(0.0, seconds)
    h = int(seconds // 3600)
    m = int(seconds % 3600 // 60)
    s = seconds % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def group_words(words: list[Word], per_line: int = 3) -> list[list[Word]]:
    """Group consecutive words into short caption lines."""
    return [words[i:i + per_line] for i in range(0, len(words), per_line)]


def build_ass(words: list[Word], *, font: str = "Vazirmatn", size: int = 92,
              per_line: int = 3, offset: float = 0.0) -> str:
    """Build an ASS document highlighting each word as it is spoken.

    ``offset`` is subtracted from every timestamp (clip start in the
    source video), so word times can be absolute.
    """
    lines = [HEADER.format(font=font, size=size)]
    for group in group_words(words, per_line):
        for i, word in enumerate(group):
            parts = []
            for j, w in enumerate(group):
                colour = HIGHLIGHT if j == i else NORMAL
                parts.append(rf"{{\c{colour}}}{w.text}")
            # Colour override tags split the line into separate bidi runs
            # and libass lays those runs out left-to-right, so RTL lines
            # must be emitted in reverse word order to read correctly.
            # Verified by rendering frames, not assumed.
            text = " ".join(reversed(parts))
            start = _ts(word.start - offset)
            end = _ts(word.end - offset)
            lines.append(
                f"Dialogue: 0,{start},{end},Virast,,0,0,0,,{text}"
            )
    return "\n".join(lines) + "\n"
