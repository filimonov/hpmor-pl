"""Merge translation/glossary/*.tsv; print agreed rows or conflicts as TSV."""

import sys
from collections import defaultdict
from pathlib import Path

COLUMNS = ("english", "polish", "kind", "note")
DIR = Path(__file__).resolve().parents[1] / "glossary"


def merge(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """Group by English term, case-insensitively: (agreed, conflicting) rows."""
    groups = defaultdict(list)
    for r in rows:
        groups[r["english"].strip().lower()].append(r)
    agreed, conflicts = [], []
    for g in groups.values():
        if len({r["polish"].strip().lower() for r in g}) == 1:
            agreed.append(g[0])
        else:
            conflicts.extend(g)
    return agreed, conflicts


def load(directory: Path = DIR) -> list[dict]:
    rows = []
    for f in sorted(directory.glob("*.tsv")):
        for line in f.read_text().splitlines():
            cells = [c.strip() for c in line.split("\t")]
            if len(cells) < 2 or cells[0].lower() == "english" or not cells[0]:
                continue
            cells += [""] * (4 - len(cells))
            rows.append({**dict(zip(COLUMNS, cells)), "file": f.stem})
    return rows


if __name__ == "__main__":
    agreed, conflicts = merge(load())
    for r in conflicts if "--conflicts" in sys.argv else agreed:
        print("\t".join([*(r[c] for c in COLUMNS), r["file"]]))
