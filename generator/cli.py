"""CLI: python -m generator.cli ..."""

from __future__ import annotations

import argparse
import json
import sys

from .engine import generate, generate_batch


def main(argv=None):
    p = argparse.ArgumentParser(prog="rifts-gen", description="RIFTs scenario generator")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add_common(sp):
        sp.add_argument("--region", default="northeast")
        sp.add_argument("--tone", default=None)
        sp.add_argument("--factions", default=None, help="comma-separated faction ids")
        sp.add_argument("--hooks", type=int, default=3)
        sp.add_argument("--era", default="classic_101")
        sp.add_argument("--seed", type=int, default=None)
        sp.add_argument("--json", action="store_true")

    pr = sub.add_parser("random", help="random scenario for a region")
    add_common(pr)

    pg = sub.add_parser("generate", help="generate with constraints")
    add_common(pg)

    pb = sub.add_parser("batch", help="generate N scenarios")
    add_common(pb)
    pb.add_argument("-n", type=int, default=5)

    args = p.parse_args(argv)
    factions = args.factions.split(",") if args.factions else None

    if args.cmd in ("random", "generate"):
        sc = generate(
            region=args.region,
            tone=args.tone,
            factions=factions,
            hooks=args.hooks,
            era=args.era,
            seed=args.seed,
        )
        if args.json:
            from dataclasses import asdict
            print(json.dumps(asdict(sc), indent=2))
        else:
            print(sc.to_markdown())
        return 0

    if args.cmd == "batch":
        from dataclasses import asdict
        seeds = generate_batch(
            n=args.n,
            region=args.region,
            tone=args.tone,
            factions=factions,
            hooks=args.hooks,
            era=args.era,
            seed=args.seed,
        )
        if args.json:
            print(json.dumps([asdict(s) for s in seeds], indent=2))
        else:
            for i, sc in enumerate(seeds, 1):
                print(sc.to_markdown())
                if i < len(seeds):
                    print("\n\n---\n")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
