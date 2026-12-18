from virast.captions import Word
from virast.highlights import find_highlights


def _words(text, start=0.0, step=0.4):
    return [Word(w, start + i * step, start + (i + 1) * step)
            for i, w in enumerate(text.split())]


def test_finds_ranked_non_overlapping_clips():
    strong = _words(
        "چرا هیچ‌کس این راز مهم رو نمی‌گه؟ چون اشتباه بزرگیه و "
        "همیشه پولت رو از دست میدی اگه این نکته رو ندونی واقعاً مهمه.", 0)
    weak = _words("خب امروز هوا خوبه و رفتیم بیرون و برگشتیم خونه و "
                  "بعدش شام خوردیم و خوابیدیم و صبح بیدار شدیم دوباره.", 30)
    clips = find_highlights(strong + weak, count=3,
                            min_seconds=5, max_seconds=30)
    assert clips
    assert clips[0].score >= clips[-1].score
    assert clips[0].start < 30  # the hook segment wins
    for a, b in zip(clips, clips[1:]):
        assert a.end <= b.start or b.end <= a.start


def test_empty_input():
    assert find_highlights([]) == []
