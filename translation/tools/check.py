"""Mechanical checks of Polish chapters against the English source.

check.py NNN...              check chapters/hpmor-chapter-NNN.tex (all if none given)
check.py --files EN PL       check one pair of files
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXACT = (
    "later latersection begin end chapter partchapter namedpartchapter section "
    "headline inlineheadline item OmakeIVsection OmakeIVspecialsection "
    "letterAddress letterClosing newspaperName McGonagallWhiteBoard"
).split()
LOOSE = {"emph": 0.10, "shout": 0.25, "scream": 0.25, "parsel": 0.25, "prophesy": 0.25}
ENGLISH = re.compile(r"\b(the|and|of|that|with|his|you|is|it|had|for|not|she|he|what|this)\b", re.I)


def visible(text: str) -> str:
    text = re.sub(r"\\begin\{chapterOpeningAuthorNote\}.*?\\end\{chapterOpeningAuthorNote\}", "", text, flags=re.S)
    text = re.sub(r"(?m)^[ \t]*%.*\n?", "", text)
    return re.sub(r"(?<!\\)%.*", "", text)


def paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n[ \t]*\n", text) if p.strip()]


def count(text: str, macro: str) -> int:
    return len(re.findall(r"\\" + macro + r"(?![A-Za-z])", text))


def check(src: str, pl: str, banned: list[tuple[str, str]] = []) -> list[str]:
    """Return one message per problem; an empty list means pass."""
    src, pl = visible(src), visible(pl)
    out = []
    if len(re.findall(r"(?<!\\)\{", pl)) != len(re.findall(r"(?<!\\)\}", pl)):
        out.append("unbalanced braces")
    for m in EXACT:
        a, b = count(src, m), count(pl, m)
        if a != b:
            out.append(f"\\{m}: source {a}, Polish {b}")
    for m, tol in LOOSE.items():
        a, b = count(src, m), count(pl, m)
        if abs(a - b) > max(2 if a > 10 else 0, tol * a):
            out.append(f"\\{m}: source {a}, Polish {b}")
    if count(src, "lettrine") + count(src, "lettrinepara") != count(pl, "lettrine") + count(pl, "lettrinepara"):
        out.append("lettrine count differs")
    if len(src) > 500 and not 0.75 <= len(pl) / len(src) <= 1.45:
        out.append(f"length ratio {len(pl) / len(src):.2f}")
    ps, pp = paragraphs(src), paragraphs(pl)
    same = len(ps) == len(pp)
    if not same:
        out.append(f"paragraph count: source {len(ps)}, Polish {len(pp)}")
    open_speech = False
    for i, p in enumerate(pp):
        where = f"paragraph {i + 1} [{p[:50]!r}]"
        if re.search(r"[“‘\"]", re.sub(r"\\(url|includegraphics|fontspec)\S*", "", p)):
            out.append(f"English or straight quote: {where}")
        if p.count("„") != p.count("”"):
            out.append(f"unbalanced „”: {where}")
        if re.search(r"(?m)^—(?!~)|ante=—(?!~)", p):
            out.append(f"opening dash needs a tie (—~): {where}")
        words = len(p.split())
        if len(ENGLISH.findall(p)) >= max(5, 0.15 * words):
            out.append(f"leftover English: {where}")
        if same:
            s = ps[i]
            r = len(p) / len(s)
            if len(s) > 250 and not 0.5 <= r <= 2.0:
                out.append(f"paragraph length ratio {r:.2f}: {where}")
            if s.startswith("“") and not open_speech and re.match(r"\w", p):
                out.append(f"dialogue not opened by a dash: {where}")
            open_speech = s.count("“") > s.count("”")
        for pattern, reason in banned:
            m = re.search(pattern, p)
            if m:
                out.append(f"banned {m[0]!r} ({reason}): {where}")
    return out


def load_banned() -> list[tuple[str, str]]:
    f = ROOT / "translation/banned.tsv"
    if not f.exists():
        return []
    rows = [line.split("\t") for line in f.read_text().splitlines() if line and not line.startswith("#")]
    return [(r[0], r[1]) for r in rows]


def source(name: str) -> str:
    return subprocess.run(
        ["git", "show", f"origin/main:chapters/{name}"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout


def main(argv: list[str]) -> int:
    banned = load_banned()
    if argv[:1] == ["--files"]:
        pairs = [(argv[2], Path(argv[1]).read_text(), Path(argv[2]).read_text())]
    else:
        names = [f"hpmor-chapter-{int(n):03d}.tex" for n in argv] or sorted(
            p.name for p in (ROOT / "chapters").glob("hpmor-chapter-???.tex")
        )
        pairs = [(n, source(n), (ROOT / "chapters" / n).read_text()) for n in names]
    bad = 0
    for name, src, pl in pairs:
        problems = check(src, pl, banned)
        bad += bool(problems)
        for msg in problems:
            print(f"{name}: {msg}")
    print(f"{len(pairs) - bad} of {len(pairs)} pass")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
