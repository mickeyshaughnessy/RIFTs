# Corpus Taxonomy

## Top-level categories

| Category | Contents |
|----------|----------|
| `wiki` | High-level encyclopedic overviews |
| `lore` | History, timeline, metaphysics |
| `factions` | Powers, orders, empires |
| `locations` | Places & regions |
| `characters` | OCC catalogs, notable NPCs |
| `technology` | MDC warfare, gear themes |
| `magic` | PPE, TW, psionics |
| `scenarios` | Adventure modules (mostly original) |
| `sources` | Crawl manifests & fair-use snapshots |

## Document front-matter conventions

Markdown files should include:

- `# Title`
- `**Category:** ...`
- `**Sources:** ...` (manifest ids)
- `**Retrieved:** YYYY-MM-DD` when from web
- `**Canon status:**` `public_summary` | `original synthesis`

## Scenario generator contract

`generator.engine.generate()` returns a seed with region, tone, factions,
inciting incident, complication, climax, and corpus_refs for GM prep.
