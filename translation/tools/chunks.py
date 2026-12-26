"""Split chapters into chunks for translation and join them back."""

import re

_ENV = re.compile(r"\\(begin|end)\{")


def _depth(text: str) -> int:
    return sum(1 if m[1] == "begin" else -1 for m in _ENV.finditer(text))


def split(text: str, max_words: int = 6000) -> list[str]:
    """Cut at blank lines outside environments; `"".join(result) == text`."""
    paras = re.findall(r".+?(?:\n[ \t]*\n\s*|\Z)", text, flags=re.S)
    if not paras:
        return [text]
    total = len(text.split())
    # Even chunk sizes: a short tail loses context for no gain in speed.
    target = total / max(1, -(-total // max_words))
    chunks, cur, words, depth = [], [], 0, 0
    for p in paras:
        n = len(p.split())
        scene = p.lstrip().startswith(("\\later", "\\section"))
        full = words + n > max_words or words >= target
        if cur and depth == 0 and (full or (scene and words >= 0.8 * target)):
            chunks.append("".join(cur))
            cur, words = [], 0
        cur.append(p)
        words += n
        depth += _depth(p)
    chunks.append("".join(cur))
    return chunks


def join(source: list[str], translated: list[str]) -> str:
    """Join translated chunks, taking the whitespace between them from the source."""
    if len(source) != len(translated):
        raise ValueError(f"{len(source)} source chunks, {len(translated)} translated")
    return "".join(t.strip("\n") + s[len(s.rstrip()) :] for s, t in zip(source, translated))


if __name__ == "__main__":
    # chunks.py DIR: join work/DIR/NNN-KK.tex into chapters/
    import sys
    from collections import defaultdict
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    groups = defaultdict(list)
    for f in sorted((root / "translation/work/enc").glob("*.tex")):
        groups[f.stem.split("-")[0]].append(f)
    for key, files in groups.items():
        name = "hp-exam.tex" if key == "exam" else f"hpmor-chapter-{key}.tex"
        parts = [(root / "translation/work" / sys.argv[1] / f.name).read_text() for f in files]
        (root / "chapters" / name).write_text(join([f.read_text() for f in files], parts))
