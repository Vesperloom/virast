"""Highlight detection: rank the most clip-worthy moments in a transcript.

A transparent, offline heuristic scorer (no API key): sliding windows over
the word stream are scored on hook strength, questions, numbers, emotional
words, speech density and sentence completeness. An optional LLM ranker can
re-order these candidates later; the heuristic alone already surfaces the
moments a human editor would shortlist.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from .captions import Word

HOOK_WORDS = {
    # Persian
    "چرا", "چطور", "راز", "اشتباه", "هرگز", "همیشه", "مهم", "باور",
    "هیچ‌کس", "هیچکس", "اولین", "بهترین", "بدترین", "رایگان", "پول",
    # Arabic
    "لماذا", "كيف", "سر", "خطأ", "أبدا", "دائما", "مهم", "مجاني",
    # English
    "why", "how", "secret", "mistake", "never", "always", "free",
    "best", "worst", "money", "nobody", "stop",
}

SENTENCE_END = (".", "؟", "?", "!", "۔")


@dataclass
class Clip:
    start: float
    end: float
    score: int
    title: str
    reason: str

    @property
    def duration(self) -> float:
        return self.end - self.start


def _score_window(words: list[Word]) -> tuple[int, list[str]]:
    text = " ".join(w.text for w in words)
    lowered = [w.text.strip(".,؟?!").lower() for w in words]
    score, reasons = 40, []

    hooks = sum(1 for w in lowered if w in HOOK_WORDS)
    if hooks:
        score += min(20, hooks * 5)
        reasons.append("strong hook words")
    if "؟" in text or "?" in text:
        score += 10
        reasons.append("asks a question")
    if re.search(r"\d", text):
        score += 6
        reasons.append("contains numbers")
    if words and words[-1].text.endswith(SENTENCE_END):
        score += 8
        reasons.append("complete thought")

    duration = max(1.0, words[-1].end - words[0].start)
    density = len(words) / duration
    if density >= 2.2:
        score += 10
        reasons.append("energetic delivery")
    elif density < 1.2:
        score -= 8
        reasons.append("slow delivery")

    if 25 <= duration <= 60:
        score += 6
        reasons.append("ideal short length")
    return max(1, min(99, score)), reasons


def find_highlights(words: list[Word], *, count: int = 5,
                    min_seconds: float = 20.0,
                    max_seconds: float = 60.0) -> list[Clip]:
    """Return the top ``count`` non-overlapping clip candidates, best first."""
    if not words:
        return []
    candidates: list[Clip] = []
    for i, first in enumerate(words):
        window: list[Word] = []
        for word in words[i:]:
            if word.end - first.start > max_seconds:
                break
            window.append(word)
            if word.end - first.start >= min_seconds and \
                    word.text.endswith(SENTENCE_END):
                score, reasons = _score_window(window)
                title = " ".join(w.text for w in window[:8])
                candidates.append(Clip(
                    start=first.start, end=word.end, score=score,
                    title=title, reason=", ".join(reasons) or "solid segment",
                ))
                break

    candidates.sort(key=lambda c: c.score, reverse=True)
    picked: list[Clip] = []
    for clip in candidates:
        if any(clip.start < p.end and p.start < clip.end for p in picked):
            continue
        picked.append(clip)
        if len(picked) >= count:
            break
    return picked
