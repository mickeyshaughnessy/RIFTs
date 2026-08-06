# RIFTs

**Canonical RPG scenario generator & public-lore text database** for the 1990s
sci-fi/fantasy kitchen-sink RPG **Rifts®** (Palladium Books) — post-apocalyptic
Earth after interdimensional rifts tear open, with a focus on **Northeastern /
North American** play.

> Unofficial. Not affiliated with Palladium Books. See [NOTICE.md](NOTICE.md).

## What's inside

| Path | Purpose |
|------|---------|
| `corpus/` | Indexed text: lore, factions, locations, tech, magic, characters |
| `data/` | Machine-readable catalogs (JSON) + full-text search index |
| `generator/` | Scenario generator (templates + Python CLI) |
| `scripts/` | Corpus ingest, index rebuild, crawl helpers |
| `docs/` | Design notes, category taxonomy, how to extend |

## Quick start

```bash
# Rebuild the search index from corpus/
python3 scripts/build_index.py

# Generate a random North-America scenario seed
python3 -m generator.cli random --region northeast

# Generate with constraints
python3 -m generator.cli generate \
  --region "Magic Zone" \
  --tone grim \
  --factions coalition,federation \
  --hooks 3

# Search the corpus
python3 scripts/search_corpus.py "ley line nexus Chi-Town"
```

## Design goals

1. **Crawl & store** publicly available setting text (summaries, wikis, promo).
2. **Index & categorize** into a stable taxonomy for GMs.
3. **Generate scenarios** that feel canonically Rifts: MDC firepower, D-Bees,
   Coalition skulls, ley lines, and moral gray zones.
4. **Fill gaps** with original Grok-authored adventure material clearly tagged
   as non-canon synthesis.

## Timeline anchors (public lore)

- **Great Cataclysm** ends the Golden Age of Man; ley lines surge; rifts open.
- **P.A.** calendar starts with the Coalition States (~2286 CE).
- Classic play era: roughly **~101 P.A.** onward (Tolkeen war ~109 P.A.).

## License

Code and original generator content: MIT (see `LICENSE`).
Setting names/concepts: Palladium Books trademarks — fair use only.
