#!/usr/bin/env python3
"""Build a simple inverted index over corpus/**/*.md"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORPUS = ROOT / "corpus"
OUT = ROOT / "data" / "index.json"
CATALOG = ROOT / "data" / "corpus_catalog.json"

TOKEN = re.compile(r"[a-z0-9']+")


def tokenize(text: str):
    return TOKEN.findall(text.lower())


def main():
    docs = []
    inv = defaultdict(list)
    for path in sorted(CORPUS.rglob("*.md")):
        rel = str(path.relative_to(ROOT))
        text = path.read_text(encoding="utf-8", errors="replace")
        parts = rel.split("/")
        category = parts[1] if len(parts) > 1 else "unknown"
        title = path.stem.replace("_", " ")
        for line in text.splitlines():
            if line.startswith("# "):
                title = line[2:].strip()
                break
        doc_id = len(docs)
        docs.append({
            "id": doc_id,
            "path": rel,
            "title": title,
            "category": category,
            "chars": len(text),
            "preview": text[:280].replace("\n", " "),
        })
        seen = set()
        for tok in tokenize(text):
            if len(tok) < 3 or tok in seen:
                continue
            seen.add(tok)
            inv[tok].append(doc_id)

    OUT.write_text(json.dumps({
        "documents": docs,
        "inverted": {k: v for k, v in sorted(inv.items()) if len(v) < 500},
        "stats": {
            "documents": len(docs),
            "terms": len(inv),
            "total_chars": sum(d["chars"] for d in docs),
        },
    }, indent=2))
    CATALOG.write_text(json.dumps(docs, indent=2))
    print(f"Indexed {len(docs)} documents, {len(inv)} terms → {OUT}")


if __name__ == "__main__":
    main()
