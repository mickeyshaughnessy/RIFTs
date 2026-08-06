#!/usr/bin/env python3
"""Search the built corpus index."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "data" / "index.json"
TOKEN = re.compile(r"[a-z0-9']+")


def main():
    if len(sys.argv) < 2:
        print("Usage: search_corpus.py <query words>")
        return 1
    if not INDEX.exists():
        print("No index. Run: python3 scripts/build_index.py")
        return 1
    data = json.loads(INDEX.read_text())
    q = TOKEN.findall(" ".join(sys.argv[1:]).lower())
    if not q:
        return 1
    scores = {}
    inv = data["inverted"]
    for term in q:
        for doc_id in inv.get(term, []):
            scores[doc_id] = scores.get(doc_id, 0) + 1
    ranked = sorted(scores.items(), key=lambda x: (-x[1], x[0]))[:15]
    docs = data["documents"]
    for doc_id, score in ranked:
        d = docs[doc_id]
        print(f"[{score}] {d['category']:12} {d['path']}")
        print(f"     {d['title']}")
        print(f"     {d['preview'][:160]}...")
        print()
    if not ranked:
        print("No hits.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
