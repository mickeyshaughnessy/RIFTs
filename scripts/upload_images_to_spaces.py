#!/usr/bin/env python3
"""Upload assets/images/*.jpg to DigitalOcean Spaces under RIFTs/images/.

Credentials (first match wins):
  1. Environment: DO_SPACES_KEY, DO_SPACES_SECRET, DO_SPACES_REGION,
     DO_SPACES_BUCKET, DO_SPACES_ENDPOINT
  2. Sibling project config import: ../GreenDial/config.py (local dev)

Never commit real keys.
"""

from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG_DIR = ROOT / "assets" / "images"
PREFIX = "RIFTs/images/"


def load_config():
    cfg = {
        "key": os.environ.get("DO_SPACES_KEY"),
        "secret": os.environ.get("DO_SPACES_SECRET"),
        "region": os.environ.get("DO_SPACES_REGION", "sfo3"),
        "bucket": os.environ.get("DO_SPACES_BUCKET", "mithril-media"),
        "endpoint": os.environ.get(
            "DO_SPACES_ENDPOINT", "https://sfo3.digitaloceanspaces.com"
        ),
    }
    if cfg["key"] and cfg["secret"]:
        return cfg
    for rel in ("../GreenDial", "../love-matcher", "../DungeonCrawl", "../Agreed"):
        p = (ROOT / rel).resolve()
        if str(p) not in sys.path:
            sys.path.insert(0, str(p))
        try:
            import importlib

            if "config" in sys.modules:
                del sys.modules["config"]
            c = importlib.import_module("config")
            return {
                "key": getattr(c, "DO_SPACES_KEY", None) or getattr(c, "SPACE_A", None),
                "secret": getattr(c, "DO_SPACES_SECRET", None)
                or getattr(c, "SPACE_B", None),
                "region": getattr(c, "DO_SPACES_REGION", None)
                or getattr(c, "SPACE_R", "sfo3"),
                "bucket": getattr(c, "DO_SPACES_BUCKET", None)
                or getattr(c, "SPACE_BKT", "mithril-media"),
                "endpoint": getattr(c, "DO_SPACES_ENDPOINT", None)
                or getattr(c, "SPACE_E", "https://sfo3.digitaloceanspaces.com"),
            }
        except Exception:
            continue
    raise SystemExit("No DO Spaces credentials found. Set DO_SPACES_* env vars.")


def main():
    try:
        import boto3
        from botocore.client import Config as BotoConfig
        from PIL import Image
    except ImportError as e:
        raise SystemExit(f"Missing dependency: {e} (pip install boto3 pillow)") from e

    cfg = load_config()
    if not cfg["key"] or not cfg["secret"]:
        raise SystemExit("Incomplete credentials")

    s3 = boto3.client(
        "s3",
        region_name=cfg["region"],
        endpoint_url=cfg["endpoint"],
        aws_access_key_id=cfg["key"],
        aws_secret_access_key=cfg["secret"],
        config=BotoConfig(s3={"addressing_style": "virtual"}),
    )
    public_base = f"https://{cfg['bucket']}.{cfg['region']}.digitaloceanspaces.com"
    uploaded = []
    existing = {}
    prev = ROOT / "assets" / "manifest" / "images.json"
    if prev.exists():
        for e in json.loads(prev.read_text()):
            existing[e.get("id")] = e

    for path in sorted(IMG_DIR.glob("*.jpg")):
        try:
            im = Image.open(path)
            w, h = im.size
            im.verify()
        except Exception as e:
            print("skip", path.name, e)
            continue
        key = PREFIX + path.name
        s3.put_object(
            Bucket=cfg["bucket"],
            Key=key,
            Body=path.read_bytes(),
            ACL="public-read",
            ContentType="image/jpeg",
            CacheControl="public, max-age=86400",
        )
        url = f"{public_base}/{key}"
        print("UP", path.name, "->", url)
        entry = {
            "id": path.stem,
            "filename": path.name,
            "spaces_key": key,
            "url": url,
            "bytes": path.stat().st_size,
            "width": w,
            "height": h,
            "uploaded_at": datetime.now(timezone.utc).isoformat(),
        }
        old = existing.get(path.stem, {})
        for k in ("license", "attribution", "source_url", "wiki_file", "use"):
            if old.get(k):
                entry[k] = old[k]
        uploaded.append(entry)

    man = ROOT / "assets" / "manifest"
    man.mkdir(parents=True, exist_ok=True)
    (man / "images.json").write_text(json.dumps(uploaded, indent=2))
    (ROOT / "data" / "images.json").write_text(json.dumps(uploaded, indent=2))
    print(f"Done: {len(uploaded)} files at {public_base}/{PREFIX}")


if __name__ == "__main__":
    main()
