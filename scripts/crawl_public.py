#!/usr/bin/env python3
"""
Fetch *metadata* and short fair-use excerpts from public URLs listed in
corpus/sources/manifest.json. Does NOT scrape commercial book PDFs.

Usage:
  python3 scripts/crawl_public.py
"""

from __future__ import annotations

import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "corpus" / "sources" / "manifest.json"
OUT_DIR = ROOT / "corpus" / "sources" / "snapshots"


def strip_html(html: str) -> str:
    html = re.sub(r"(?is)<script.*?>.*?</script>", " ", html)
    html = re.sub(r"(?is)<style.*?>.*?</style>", " ", html)
    text = re.sub(r"(?s)<[^>]+>", " ", html)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sources = json.loads(MANIFEST.read_text())
    report = []
    for src in sources:
        url = src.get("url")
        sid = src["id"]
        if not url:
            report.append({"id": sid, "status": "skipped_no_url"})
            continue
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "RIFTsCorpusBot/0.1 (educational; fair-use summaries)"},
            )
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
                # cap download
                raw = raw[:500_000]
            text = strip_html(raw.decode("utf-8", errors="replace"))
            excerpt = text[:4000]
            snap = {
                "id": sid,
                "url": url,
                "retrieved": datetime.now(timezone.utc).isoformat(),
                "excerpt_chars": len(excerpt),
                "excerpt": excerpt,
                "note": "Fair-use snippet for indexing only; see original URL for full text.",
            }
            out = OUT_DIR / f"{sid}.json"
            out.write_text(json.dumps(snap, indent=2))
            report.append({"id": sid, "status": "ok", "path": str(out.relative_to(ROOT))})
            print(f"OK  {sid} ({len(excerpt)} chars excerpt)")
        except Exception as e:
            report.append({"id": sid, "status": "error", "error": str(e)})
            print(f"ERR {sid}: {e}")
    (OUT_DIR / "_crawl_report.json").write_text(json.dumps(report, indent=2))
    print("Done.")


if __name__ == "__main__":
    main()
