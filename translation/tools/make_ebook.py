#!/usr/bin/env python3
"""Build hpmor.epub from hpmor.tex and the chapters, with hpmor.pdf page 1 as the cover.

Needs pandoc, and pdftoppm for the cover. The order of the chapters comes from hpmor.tex.
Exits with 1 if LaTeX is left in the text.
"""

import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path(__file__).resolve().parent
ROMAN = ("", "I", "II", "III", "IV", "V", "VI")

MACROS = r"""
\newcommand{\dial}{\par —~}
\newcommand{\abbrev}[1]{#1}
\newcommand{\shout}[1]{\textsc{#1}}
\newcommand{\prophesy}[1]{\textsc{#1}}
\newcommand{\scream}[1]{\MakeUppercase{#1}}
\newcommand{\spell}[1]{\emph{#1}}
\newcommand{\inlineheadline}[1]{\textcolor{headline}{#1}}
\newcommand{\headline}[1]{\begin{center}\textcolor{headline}{#1}\end{center}}
\newcommand{\newspaperHeader}[1]{#1}
\newcommand{\newspaperName}[1]{\emph{#1}}
\newcommand{\letterAddress}[1]{\par #1\par}
\newcommand{\McGonagallWhiteBoard}[1]{\begin{whiteboard}#1\end{whiteboard}}
"""

COLOPHON = r"""
\chapter*{O tym wydaniu}
Tekst polski jest przekładem maszynowym: wykonała go sztuczna inteligencja, modele Claude firmy Anthropic z~udziałem modelu GPT firmy OpenAI.
Powstał dla przyjemności, nie dla zysku, i nie jest na sprzedaż.
Nie jest to przekład oficjalny ani autoryzowany.

Polskie imiona, nazwy i zaklęcia, głosy bohaterów i styl opowieści wzorowano na siedmiu tomach
„Harry’ego Pottera” w przekładzie Andrzeja Polkowskiego (wydawnictwo Media Rodzina);
niektóre kwestie znane z tych książek przytoczono w jego brzmieniu.

Harry Potter należy do J.~K.~Rowling, a metody racjonalności nie należą do nikogo.

Tekst oryginalny: \url{https://hpmor.com}

Wydanie angielskie, na którym oparto tę książkę: \url{https://github.com/hpmor-book/hpmor/}
"""


def read(path: str) -> str:
    text = (ROOT / f"{path}.tex").read_text(encoding="utf-8")
    return re.sub(r"(?<!\\)%.*\n[ \t]*|(?<!\\)%.*", "", text)


def parselify(text: str) -> str:
    """Double every s, as \\parselify in layout/hp-markup.tex does."""
    return re.sub("s+", lambda m: "s" * (len(m[0]) + (len(m[0]) + 1) // 2), text)


def part(name: str) -> str:
    return "finał" if name == "Finał" else f"część~{name}"


def omake(match: re.Match) -> str:
    title = re.sub(r"\\fontspec\[[^]]*\]\{\w+\}|\\protect|\\raisebox\{[^}]*\}", "", match[1])
    return rf"\section{{{title.replace('{I}', 'i').strip()}}}" + "\n"


BRACES = r"((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)"
RULES = (
    # These notes are not translated, and the PDF leaves them out too.
    (r"(?s)\\begin\{chapterOpeningAuthorNote\}.*?\\end\{chapterOpeningAuthorNote\}", ""),
    (r"(?s)\\makeatletter.*?\\makeatother", ""),
    (r"(?s)\\newcommand\{\\OmakeIVsection\}.*?\n\n", ""),
    # An author's note has its text some lines after the mark; join them into one footnote.
    (
        rf"(?s)(?:\\protect)?\\authorsnotefootnotemark(?:\{{\}})?(.*?)\\authorsnotetext\{{{BRACES}\}}",
        r"\\footnote{\2 (Przyp.~autora)}\1",
    ),
    # A mark in a heading and its text after the heading become one footnote.
    (rf"\\protect\\footnotemark\}}\s*\\footnotetext\{{{BRACES}\}}", r"\\footnote{\1}}"),
    (rf"\\OmakeIV(?:special)?section(?:\[[^]]*\])?\{{{BRACES}\}}", omake),
    (r"\\lettrine(?:para)?(?:\[ante=([^]]*)\]|\[[^]]*\])?\{([^}]*)\}\{", lambda m: f"{m[1] or ''}{m[2]}{{"),
    (r"\\hplettrineextrapara\b", ""),
    (r"\\SPHEW\[(\w+)\]", r"\\abbrev{\1}"),
    (r"\\SPHEW\b", r"\\abbrev{HECA}"),
    (r"\\parsel\{([^{}]*)\}", lambda m: rf"\textcolor{{parsel}}{{{parselify(m[1])}}}"),
    (
        rf"\\namedpartchapter(?:\[{BRACES}\])?\{{{BRACES}\}}\{{[^}}]*\}}\{{([^}}]*)\}}\{{{BRACES}\}}",
        lambda m: rf"\chapter{{{m[2]}, {part(m[3])}: {m[4]}}}",
    ),
    (
        rf"\\partchapter(?:\[{BRACES}\])?\{{{BRACES}\}}\{{([^}}]*)\}}",
        lambda m: rf"\chapter{{{m[2]}, {part(m[3])}}}",
    ),
    (r"\\chapter\[[^]]*\]\{", r"\\chapter{"),
    (r"\\latersection\{", r"\\later\\section{"),
    (r"\\later\b", r"\n\n\\begin{break}* * *\\end{break}\n\n"),
    (r"\\censor\{[^}]*\}", "██████"),
    (r"\\vskip[^\n]*?\\baselineskip(?=\\settowidth)", ""),
    (r"\\settowidth\{\\versewidth\}\{[^}]*\}", ""),
    (r"\\begin\{verse\}\[\\versewidth\]", r"\\begin{verse}"),
    (r"\\setlength\{[^}]*\}\{[^}]*\}|\\firmlist|\\penalty-?\d+|\\clearpage|\\@|\\linebreak\\ ", " "),
    (r"\\vs(?:kip|pace)\*?(?:\{[^}]*\}|[^\n]*)", ""),
    (r"\$(\d+)(?:,|\{,\})(\d+)\$", r"\1,\2"),
    (r"\{\\emergencystretch=\w+ (.*)\\par\}", r"\1"),
    (r"images/(\w+)\.pdf", r"images/\1.png"),
)


def body() -> str:
    """The parts and chapters in the order of hpmor.tex, with their numbers in the titles."""
    main = read("hpmor")
    out = [read("layout/hp-warning")]
    parts = chapter = 0
    appendix = False
    for command, value in re.findall(r"\\(part|include|setcounter\{chapter\}|appendix)(?:\{([^}]*)\})?", main):
        if command == "part":
            parts += 1
            out.append(rf"\part{{Część {ROMAN[parts]}. {value}}}")
        elif command == "appendix":
            appendix = True
            out.append(r"\part{Bonusy}")
        elif command.startswith("setcounter"):
            chapter = int(value)
        elif value in ("layout/hp-od-autora", "layout/hp-polkowski"):
            page = re.sub(r"\\vspace\*\{[^}]*\}", "", read(value))
            out.append(page.replace(r"\clearpage", r"\begin{break}* * *\end{break}"))
        elif value.startswith("chapters/"):
            text = read(value)
            for pattern, new in RULES:
                text = re.sub(pattern, new, text)

            def number(match: re.Match) -> str:
                nonlocal chapter
                chapter += 1
                return match[0] if appendix else rf"\chapter{{{chapter}. "

            out.append(re.sub(r"\\chapter\{", number, text))
    return "\n\n".join([*out, COLOPHON])


def main() -> int:
    tmp = ROOT / "tmp"
    tmp.mkdir(exist_ok=True)
    source = tmp / "ebook.tex"
    source.write_text(rf"\documentclass{{book}}{MACROS}\begin{{document}}{body()}\end{{document}}", encoding="utf-8")
    subprocess.run(
        ["pdftoppm", "-f", "1", "-l", "1", "-singlefile", "-jpeg", "-scale-to", "1600", "hpmor.pdf", "tmp/cover"],
        cwd=ROOT,
        check=True,
    )
    target = ROOT / "hpmor.epub"
    subprocess.run(
        [
            "pandoc", "tmp/ebook.tex", "--from=latex", "--to=epub3", f"--output={target}",
            "--top-level-division=part", "--split-level=2", "--toc-depth=2", "--epub-title-page=false",
            "--epub-cover-image=tmp/cover.jpg", f"--css={TOOLS / 'ebook.css'}", f"--lua-filter={TOOLS / 'ebook.lua'}",
            "--metadata=title:Harry Potter i metody racjonalności", "--metadata=author:Eliezer Yudkowsky",
            "--metadata=lang:pl-PL", "--metadata=toc-title:Spis treści",
        ],
        cwd=ROOT,
        check=True,
    )  # fmt: skip

    problems = []
    with zipfile.ZipFile(target) as book:
        for name in sorted(book.namelist()):
            if name.endswith(".xhtml"):
                text = re.sub(r"<[^>]+>", "", book.read(name).decode("utf-8"))
                problems += [f"{name}: {m}" for m in re.findall(r".{0,30}(?:\\[a-zA-Z]|[{}]|\[ante).{0,30}", text)]
    print("\n".join(problems) or f"OK: {target.name}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
