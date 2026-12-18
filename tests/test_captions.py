from virast.captions import Word, build_ass, group_words


def test_grouping():
    words = [Word(str(i), i, i + 0.5) for i in range(7)]
    assert [len(g) for g in group_words(words, 3)] == [3, 3, 1]


def test_ass_highlight_and_offset():
    words = [Word("سلام", 10.0, 10.5), Word("دنیا", 10.5, 11.0)]
    ass = build_ass(words, offset=10.0)
    assert "0:00:00.00" in ass
    assert "سلام" in ass and "دنیا" in ass
    assert ass.count("Dialogue:") == 2
