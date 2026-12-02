#!/usr/bin/env python3
"""Copy check: find word n-grams that appear both in our skills and in source packs.

usage: skill_copycheck.py --ours skills/factory --source NAME=PATH [--source NAME=PATH ...] [--n 8]
Exit 1 when any n-gram (default 8 words, case-folded, punctuation stripped) is shared. Run it against
checkouts of every pack named in skills/factory/ATTRIBUTION.md, especially the CC BY-SA and MPL ones.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {".md", ".txt", ".mdx", ".yaml", ".yml", ".json"}


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", text.lower())


def grams(path: Path, n: int) -> set[tuple[str, ...]]:
    w = words(path.read_text(encoding="utf-8", errors="ignore"))
    return {tuple(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def files(root: Path):
    for p in sorted(Path(root).rglob("*")):
        if p.is_file() and p.suffix.lower() in TEXT_SUFFIXES and ".git" not in p.parts and "evals" not in p.parts:
            yield p


def check(ours: Path, sources: dict[str, Path], n: int = 8) -> dict[str, list[tuple[str, str, str]]]:
    ours_grams: dict[tuple[str, ...], str] = {}
    for p in files(ours):
        if p.name == "ATTRIBUTION.md":
            continue
        for g in grams(p, n):
            ours_grams.setdefault(g, str(p.relative_to(ours)))
    hits: dict[str, list[tuple[str, str, str]]] = {}
    for name, root in sources.items():
        for p in files(root):
            for g in grams(p, n) & ours_grams.keys():
                hits.setdefault(name, []).append((ours_grams[g], str(p.relative_to(root)), " ".join(g)))
    return hits


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ours", required=True)
    ap.add_argument("--source", action="append", default=[], help="NAME=PATH")
    ap.add_argument("--n", type=int, default=8)
    a = ap.parse_args(argv)
    sources = {s.split("=", 1)[0]: Path(s.split("=", 1)[1]) for s in a.source}
    hits = check(Path(a.ours), sources, a.n)
    for name, rows in hits.items():
        print(f"{name}: {len(rows)} shared {a.n}-grams")
        for ours, theirs, g in rows[:8]:
            print(f"  {ours} <- {theirs}: \"{g}\"")
    if not hits:
        print(f"no shared {a.n}-grams with {len(sources)} source(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
