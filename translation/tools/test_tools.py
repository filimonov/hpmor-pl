import subprocess
from pathlib import Path

import pytest
from check import ROOT, check, paragraphs
from chunks import split
from glossary import merge

CHAPTERS = sorted((ROOT / "chapters").glob("hpmor-chapter-*.tex"))
LONG = "Harry spojrzał na profesor McGonagall i westchnął ciężko, bo nic nie rozumiał. " * 8


def has(problems, text):
    return any(text in p for p in problems)


@pytest.mark.parametrize("size", [1000, 4000, 6000])
def test_split_join_identity(size):
    assert CHAPTERS
    for f in CHAPTERS:
        t = f.read_text()
        parts = split(t, size)
        assert "".join(parts) == t, f.name
        for c in parts:
            assert c.count("\\begin{") == c.count("\\end{"), f.name
            assert len(c.split()) <= size or size < 4000, f.name


def test_missing_last_paragraph():
    src = "A b.\n\nC d.\n\nE f."
    assert has(check(src, "A b.\n\nC d."), "paragraph count")


@pytest.mark.parametrize(
    ("src", "pl", "msg"),
    [
        ("“Hi.”", "“Hej.”", "English or straight quote"),
        ("An \\emph{odd} cat", "Dziwny kot", "\\emph"),
        ("A\n\n\\later\n\nB", "A\n\nX\n\nB", "\\later"),
        ("\\emph{a}", "\\emph{a", "unbalanced braces"),
        ("x", "The cat and the dog that he had with his hat", "leftover English"),
        (LONG, LONG[: len(LONG) // 2], "length ratio"),
        ("“Yes.”", "Tak.", "dialogue not opened"),
        ("“Yes.”", "— Tak.", "needs a tie"),
        ("x", "„Tak", "unbalanced „”"),
    ],
)
def test_reports(src, pl, msg):
    assert has(check(src, pl), msg)


def test_banned():
    assert has(check("Minerva", "Minerva", [(r"\bMinerva\b", "Minerwa")]), "banned")


@pytest.mark.parametrize(
    ("src", "pl"),
    [
        ("“Yes.”", "—~Tak."),
        ("\\lettrinepara[ante=“]{Y}{es}.”", "\\lettrinepara[ante=—~]{T}{ak}."),
        ("“One.\n\n“Two.”", "—~Raz.\n\nDwa."),
        ("He sighed. “Fine.”", "Westchnął.\n\\dial Dobrze."),
        ("% “note”\nCat", "% “note”\nKot"),
    ],
)
def test_passes(src, pl):
    assert check(src, pl) == []


def test_paragraphs():
    assert paragraphs("a\n\n\n b\n") == ["a", "b"]


def test_merge():
    rows = [
        {"english": "Dark Lord", "polish": "Czarny Pan"},
        {"english": "dark lord", "polish": "Mroczny Pan"},
        {"english": "Wand", "polish": "różdżka"},
        {"english": "Wand", "polish": "różdżka"},
    ]
    agreed, conflicts = merge(rows)
    assert [r["polish"] for r in agreed] == ["różdżka"]
    assert len(conflicts) == 2


def test_join_keeps_source_spacing():
    from chunks import join

    assert join(["A\n\n", "B\n"], ["X", "Y\n\n"]) == "X\n\nY\n"
    with pytest.raises(ValueError):
        join(["A"], [])
