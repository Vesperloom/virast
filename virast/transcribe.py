"""Offline transcription with word-level timestamps (faster-whisper).

Optional dependency: ``pip install "virast[transcribe]"``. The model runs
entirely on the user's machine — no uploads, no API key, no credits.
"""
from __future__ import annotations

from pathlib import Path

from .captions import Word


def transcribe(source: str | Path, *, model: str = "large-v3-turbo",
               language: str | None = None,
               device: str = "auto") -> list[Word]:
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise RuntimeError(
            'Transcription needs the optional dependency: '
            'pip install "virast[transcribe]"'
        ) from exc

    compute = "float16" if device == "cuda" else "int8"
    whisper = WhisperModel(model, device=device, compute_type=compute)
    segments, _info = whisper.transcribe(
        str(source), language=language, word_timestamps=True,
        vad_filter=True,
    )
    words: list[Word] = []
    for segment in segments:
        for word in segment.words or []:
            text = word.word.strip()
            if text:
                words.append(Word(text, float(word.start), float(word.end)))
    return words
