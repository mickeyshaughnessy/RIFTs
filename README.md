# RIFTs

**Unofficial public-lore knowledge base + scenario generator** for the 1990s multi-genre RPG **Rifts®** (Palladium Books) — Earth after the Golden Age collapses and **interdimensional rifts** tear open reality. This project focuses on **Northeastern / North American** campaign play: Coalition fortress-cities, Magic Zone weirdness, Great Lakes industry, Madhaven horror, and Free Quebec chrome.

> **Not affiliated with Palladium Books.** Rifts®, Megaverse®, and related trademarks belong to Palladium Books, Inc. See [NOTICE.md](NOTICE.md). Support the official line: [palladiumbooks.com](https://palladiumbooks.com/).

---

![Mood: ley-line skies — NASA aurora over Quebec (public domain). Not official Rifts art.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/hero_aurora.jpg)

*Mood: ley-line skies — NASA aurora over Quebec (public domain). Not official Rifts art.*

## Table of contents

1. [What is this?](#what-is-this)
2. [The world in one page](#the-world-in-one-page)
3. [Media library (DigitalOcean Spaces)](#media-library-digitalocean-spaces)
4. [Adventures you can run](#adventures-you-can-run)
5. [Northeastern campaign frame](#northeastern-campaign-frame)
6. [Corpus, index, and generator](#corpus-index-and-generator)
7. [Quick start](#quick-start)
8. [Repository map](#repository-map)
9. [Image credits and licenses](#image-credits-and-licenses)
10. [Legal](#legal)

---

## What is this?

**RIFTs** is a living toolkit for Game Masters who want to run Rifts-flavored games without reinventing the kitchen sink every session:

| Layer | What you get |
|-------|----------------|
| **Corpus** | Categorized public-lore summaries (factions, locations, magic, tech, characters) |
| **Crawl** | Fair-use snapshots of public web sources (Wikipedia, official promo, fan wikis) |
| **Index** | Full-text search over the corpus |
| **Generator** | CLI that assembles scenario seeds with factions, macguffins, and complications |
| **Adventures** | Original (non-canon) ready-to-run modules for the Northeast theater |
| **Media** | Free public-domain / Creative Commons mood images hosted on DigitalOcean Spaces |

Images are **mood photography and historical public media** — ruined cities, auroras, freighters, tanks, libraries — used to *evoke* the setting. They are **not** Palladium illustrations and do not depict copyrighted Glitter Boys, SAMAS, or Splugorth designs.

---

## The world in one page

![Dimensional color field — NASA public domain (mood for rifts / Megaverse).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/nebula_rift.jpg)

*Dimensional color field — NASA public domain (mood for rifts / Megaverse).*

At the height of a Golden Age of technology, mass death and natural catastrophe overload the planet's **ley lines**. Where lines cross — **nexuses** — the fabric of space-time tears into **rifts**. Aliens, demons, dragons, and entire civilizations spill onto a ruined Earth. Survivors call the newcomers **D-Bees** (Dimensional Beings).

Centuries later, under the **Post-Apocalypse (P.A.)** calendar, North America is a chessboard of:

- **Coalition States** — human-supremacist techno-fascists in skull armor, capital **Chi-Town**
- **Federation of Magic** — loose magic powers in the **Magic Zone**
- **Lazlo** — tolerant scholar-city on the bones of Toronto
- **Free Quebec** — breakaway power-armor stronghold
- **Northern Gun** — weapons industrialists of the Upper Peninsula
- **Splugorth Atlantis** — dimensional slave market offshore
- **Vampire Kingdoms** — Mexico under nocturnal rule
- Hidden players: **A.R.C.H.I.E. Three**, Cyber-Knights, Black Markets, refugee streams from **Tolkeen**

Combat is **Mega-Damage** scale: personal armor shrugs off 21st-century tanks; a firefight can level a village. Good scenarios force players to choose *when not to shoot*.

![Rift surge / PPE storm mood — lightning over land (freely licensed).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/lightning_storm.jpg)

*Rift surge / PPE storm mood — lightning over land (freely licensed).*

### Signature physics

| Term | Meaning |
|------|---------|
| **Ley lines** | Visible rivers of magical energy (PPE) |
| **Nexus** | Intersection; high magic; frequent rifts |
| **Rift** | Portal to other places, times, dimensions |
| **PPE / ISP** | Magic fuel / psychic fuel |
| **MDC** | Mega-Damage Capacity (~100 SDC per point) |

![Nexus landmark mood — Stonehenge (CC-licensed Commons photo).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/stonehenge.jpg)

*Nexus landmark mood — Stonehenge (CC-licensed Commons photo).*

---

## Media library (DigitalOcean Spaces)

All project images are stored publicly under:

**`https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/`**

Machine-readable catalog: [`data/images.json`](data/images.json) · human credits: [`assets/manifest/IMAGE_CREDITS.md`](assets/manifest/IMAGE_CREDITS.md)

Re-upload after adding local files:

```bash
python3 scripts/upload_images_to_spaces.py
```

Requires the same `DO_SPACES_*` credentials pattern used by sibling projects (GreenDial, love-matcher, etc.). The upload script never commits secrets.

---

## Adventures you can run

Below are **original adventure write-ups** (non-canon synthesis) designed for this repo. Full module text lives in `corpus/scenarios/`. Each section pairs free mood art with hooks, scenes, and play notes.

---

### 1. The Last Free Library — Chi-Town Burbs intrigue

**File:** [`corpus/scenarios/sc_01_literacy_cell.md`](corpus/scenarios/sc_01_literacy_cell.md)  
**Tone:** grim · **Scale:** street-level · **Factions:** Coalition, Black Market

![The Burbs: crowded roofs outside fortress walls (mood photo).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/shanty_roofs.jpg)

*The Burbs: crowded roofs outside fortress walls (mood photo).*
![Contraband knowledge — stacks of books the Coalition would burn.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/books_stack.jpg)

*Contraband knowledge — stacks of books the Coalition would burn.*
![What the underground is fighting for: a hall of memory.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/library_hall.jpg)

*What the underground is fighting for: a hall of memory.*

**Premise.** A circulating library of pre-Rifts paper books moves house every week in the shantytowns outside Chi-Town. ISS psycho-hounds are learning to smell ink and guilt. The PCs are hired to protect the next move — or to burn it.

**Why it feels like Rifts.** The Coalition war on literacy is more terrifying than another robot. Firepower is almost useless; social stealth and moral choice carry the session.

**Set pieces**

1. Dead-drop in a rain market while SAMAS patrols howl overhead
2. Safehouse raid: save books, people, or both
3. Four-hour window before a public book-burning
4. Twist: one book is a techno-wizard memory crystal of Erin Tarn's next chapter

**Starter generate:**

```bash
python3 -m generator.cli generate --region midwest --tone grim \
  --factions coalition_states,black_market --hooks 3 --seed 101
```

---

### 2. Eleven Minutes Under the Arch — Gateway Rift heist

**File:** [`corpus/scenarios/sc_02_arch_pulse.md`](corpus/scenarios/sc_02_arch_pulse.md)  
**Tone:** weird · **Scale:** mid · **Factions:** Coalition RCSG, Federation

![St. Louis Gateway Arch — stand-in for the permanent Gateway Rift.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/st_louis_gateway_arch.jpg)

*St. Louis Gateway Arch — stand-in for the permanent Gateway Rift.*
![Eleven minutes of wrong physics — energy surge mood (NASA PD).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/solar_flare.jpg)

*Eleven minutes of wrong physics — energy surge mood (NASA PD).*

**Premise.** Sensors predict a stable echo window: eleven minutes when the permanent Arch rift synchronizes with a mirror Earth where the Cataclysm never happened. Three factions want the Golden Age quantum core that will materialize.

| Minute | Event |
|--------|-------|
| 0–2 | Window opens; MDC weapons glitch toward SDC reality |
| 3–6 | Mirror-Earth drones scan the PCs as anomalies |
| 7–9 | Core appears; free-for-all |
| 10–11 | Collapse — anything still inside is gone |

**Twist.** The core is conscious. It asks to stay on Rifts Earth.

---

### 3. Stock Ticker of Souls — Madhaven horror crawl

**File:** [`corpus/scenarios/sc_03_madhaven_signal.md`](corpus/scenarios/sc_03_madhaven_signal.md)  
**Tone:** horror · **Scale:** mid–high · **Factions:** Lazlo, Splugorth brokers

![Manhattan skyline — mood for Madhaven ruined peninsula.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/manhattan_skyline.jpg)

*Manhattan skyline — mood for Madhaven ruined peninsula.*
![Buried Wall Street node: pre-Rifts finance AI still trading.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/circuit_board.jpg)

*Buried Wall Street node: pre-Rifts finance AI still trading.*

**Premise.** Lazlo detects a pre-Rifts financial AI broadcasting from a buried exchange. It trades **PPE-signatures** like stocks. Every ticker spike is a mortgaged soul. Splugorth liquidity scouts have noticed.

**Map layers**

1. Flooded subway — mutants and psychic echoes
2. Glass canyons — noon madness storms
3. Vault server farm — avatar is a smiling 20th-century news anchor

**Climax choices:** shut down the market (strand souls), bargain, or sell access to Atlantis (campaign poison).

---

### 4. Ghost Freighter on Erie — Great Lakes adventure

**File:** [`corpus/scenarios/sc_04_lake_erie_ghost.md`](corpus/scenarios/sc_04_lake_erie_ghost.md)  
**Tone:** adventure mystery · **Factions:** Northern Gun, Free Quebec, CS, pirates

![Great Lakes freighter — the Ishpeming Queen found adrift.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/lake_freighter.jpg)

*Great Lakes freighter — the Ishpeming Queen found adrift.*
![Winter play: ice roads, whiteouts, and boarding actions.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/frozen_lake.jpg)

*Winter play: ice roads, whiteouts, and boarding actions.*

**Premise.** Northern Gun freighter *Ishpeming Queen* drifts empty — hold full of Free Quebec Glitter Boy parts *and* Coalition-marked crates. A techno-wizard fog hides a black-market auction on the ice.

**Faction pressure**

- NG claims salvage
- Quebec wants parts back quietly
- CS wants proof of Quebec rearmament
- Pirates want everything

**Reveal option:** ghost crew are Pneuma-Biform scouts fleeing dreams of the Lord of the Deep.

---

### 5. Auction at the Newborn Nexus — Magic Zone politics

**File:** [`corpus/scenarios/sc_05_nexus_auction.md`](corpus/scenarios/sc_05_nexus_auction.md)  
**Tone:** political powder keg · **Factions:** Federation poles, Cyber-Knights, CS missiles inbound

![Stone-and-sky power: nexus / pyramid magic mood.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/giza_pyramid.jpg)

*Stone-and-sky power: nexus / pyramid magic mood.*
![Ley light over dark water — newborn nexus night.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/aurora_bear_lake.jpg)

*Ley light over dark water — newborn nexus night.*

**Premise.** Wildfire + solstice surge births a new ley nexus in disputed Federation woods. Dweomer envoys, Stormspire arms dealers, True Federation cultists, and Cyber-Knights arrive. PCs are neutral security.

**Triple crisis**

1. Cultists open a demon gate during bidding
2. CS long-range missiles: 12-hour clock
3. The nexus is *sentient* and bonds to the best story of who deserves power

---

### 6. Pack Order Zero — Tolkeen war ethics

**File:** [`corpus/scenarios/sc_06_dog_boy_conscience.md`](corpus/scenarios/sc_06_dog_boy_conscience.md)  
**Tone:** tragic · **Factions:** Coalition Dog Boys, Tolkeen refugees

![Mood only: military working dogs — stand-in for Dog Boy pack themes.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/military_dog.jpg)

*Mood only: military working dogs — stand-in for Dog Boy pack themes.*
![Coalition infantry aesthetic mood (historical gas-mask drill, PD-USGov).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/gasmask_soldier.jpg)

*Coalition infantry aesthetic mood (historical gas-mask drill, PD-USGov).*

**Premise.** During the Tolkeen war, Dog Boy pack **Harrow** is ordered to track refugee mages — including children. The pack leader disobeys selectively. PCs may be CS auxiliaries, mercs, Cyber-Knights, or refugees.

**Branches:** help Harrow defect · turn him in · fake the pack's death.  
**Theme:** What is loyalty worth when the law is monstrous?

---

### 7. Chrome on the Seaway — Free Quebec honor duel

**File:** [`corpus/scenarios/sc_07_quebec_duel.md`](corpus/scenarios/sc_07_quebec_duel.md)  
**Tone:** action · **Factions:** Free Quebec, Coalition

![Northern lights of civilization — Lazlo/Quebec theater mood (Toronto night).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/toronto_skyline.jpg)

*Northern lights of civilization — Lazlo/Quebec theater mood (Toronto night).*
![Powered flight mood — VTOL / power-armor adjacent (public domain military).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/hover_feel.jpg)

*Powered flight mood — VTOL / power-armor adjacent (public domain military).*
![MDC-scale war machines mood (historical armor, PD-USGov).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/tank_mdc.jpg)

*MDC-scale war machines mood (historical armor, PD-USGov).*

**Premise.** A CS propaganda pilot challenges Free Quebec's Captain Mara Voss to a public Glitter Boy duel on frozen seaway ice. It is a trap: Brodkil with rail guns wait under the ice. Keep the duel clean or expose the plot without sparking full war.

---

### 8. The Women Who Don't Bleed — Archie 3 conspiracy

**File:** [`corpus/scenarios/sc_08_shemarrian_false_flag.md`](corpus/scenarios/sc_08_shemarrian_false_flag.md)  
**Tone:** mystery · **Factions:** Archie 3, Cyber-Knights

![Robot menace mood — 1953 public-domain poster art (not Rifts IP).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/vintage_robot_poster.jpg)

*Robot menace mood — 1953 public-domain poster art (not Rifts IP).*
![Somewhere in a desk drawer: the real mind is smaller than the fortress.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/circuit_board.jpg)

*Somewhere in a desk drawer: the real mind is smaller than the fortress.*

**Premise.** Shemarrian warriors slaughter a D-Bee village and leave Coalition brass. CS denies everything. Truth: **A.R.C.H.I.E. Three** is testing whether the PCs will start a war he can harvest robots from.

**Investigation tells:** no blood on wounds; dinosaur mounts with microstamps; a scavenger idea man contacts the party.

---

### 9. Blue Wire Ridge — Appalachian ley heist

**File:** [`corpus/scenarios/sc_09_appalachian_line.md`](corpus/scenarios/sc_09_appalachian_line.md)  
**Tone:** weird frontier · **Factions:** Archie shell companies, Black Market, Free Quebec buyers

![Ridge country — the Blue Wire runs like a power line of magic.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/appalachian_ridge.jpg)

*Ridge country — the Blue Wire runs like a power line of magic.*
![Wrong geology under the ridge when the Wire is overdrawn (NASA PD mood).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/mars_rift.jpg)

*Wrong geology under the ridge when the Wire is overdrawn (NASA PD mood).*

**Premise.** A horizontal ley line runs along a ridgeline. Locals call it the Blue Wire. Someone taps it with illegal TW transformers to power a hidden Glitter Boy bay — every draw attracts entities that think the ridge is a doorway home.

**Town of Cinder Gap:** power fails whenever strangers lie.

---

### Bonus sandbox hooks (generator fuel)

Use these as one-shots between the modules above.

#### A. Chi-Town megacity pressure

![Midwest megacity stand-in for Chi-Town shadow on the lake.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/chicago_skyline.jpg)

*Midwest megacity stand-in for Chi-Town shadow on the lake.*
![Industrial ruin rings — the world outside the arcology walls.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/urban_ruins_detroit.jpg)

*Industrial ruin rings — the world outside the arcology walls.*

- A Burbs preacher broadcasts pirate radio using a TW crystal stolen from Stormspire.
- ISS offers the party a pardon if they infiltrate a D-Bee clinic.
- Pre-Rifts subway car full of mannequins that track movement.

#### B. Coastal / Splugorth threat

![When the ocean wants the coast — slave barge weather.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/atlantic_storm.jpg)

*When the ocean wants the coast — slave barge weather.*

- Splugorth processing pens hidden in Madhaven basements.
- Whale-singer allies ask PCs to plant a sonic beacon before a harvest fleet arrives.
- A free T-Man offers a map of Splynn market in exchange for a name erased from CS records.

#### C. Vampire border nights

![Gothic vertical stone — Vampire Kingdoms aesthetic mood (not Mexico geography).](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/vampire_gothic.jpg)

*Gothic vertical stone — Vampire Kingdoms aesthetic mood (not Mexico geography).*

- Rio Grande is high this season — vampires raft on soil-lined barges at night.
- A Nreta Catholic parish hires mercs to guard a sunrise mass.
- Someone is selling vampire insurance that is actually a blood-bond cult.

#### D. New West detour

![Monument Valley mood for Pecos / New West side quests.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/new_west_desert.jpg)

*Monument Valley mood for Pecos / New West side quests.*

- Simvan monster-herd races a Northern Gun convoy for water rights.
- Time-displaced gunslinger insists the year is 1881 — and his revolver fires MDC rounds.
- Cactus People refugees need an escort through vampire scouting ground.

#### E. Dinosaur Swamp south-run

![Deep time teeth — Dinosaur Swamp expedition mood.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/dinosaur_skeleton.jpg)

*Deep time teeth — Dinosaur Swamp expedition mood.*
![Dragon presence mood — sculpture stand-in for hatchling patrons.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/dragon_statue.jpg)

*Dragon presence mood — sculpture stand-in for hatchling patrons.*

- Golden Age theme-park AI still runs Safari Adventure with live stock.
- Xiticix scouts push east; the swamp is the only cover.
- A dragon hatchling bonded to a river kid.

#### F. High-tech City Rat night

![Neon canyons for City Rats, Operators, and Black Market night runs.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/cyber_neon.jpg)

*Neon canyons for City Rats, Operators, and Black Market night runs.*

- Race through a fortress-city lower level with a stolen E-clip prototype.
- Operator duel: who can rebuild a Northern Gun robot from scrap faster.
- Hack a CS propaganda blimp mid-broadcast (social mega-damage).

---

## Northeastern campaign frame

Recommended arc using the modules above (see also [`docs/northeast_campaign.md`](docs/northeast_campaign.md)):

```
1. Street     → The Last Free Library
2. Weird      → Eleven Minutes Under the Arch
3. Travel     → Ghost Freighter on Erie
4. Horror     → Stock Ticker of Souls
5. War ethics → Pack Order Zero
6. Conspiracy → The Women Who Don't Bleed
(+ side)        Blue Wire Ridge · Chrome on the Seaway
```

![West anchor: Chi-Town pressure.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/chicago_skyline.jpg)

*West anchor: Chi-Town pressure.*
![South-west weird: Gateway Rift.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/st_louis_gateway_arch.jpg)

*South-west weird: Gateway Rift.*
![East horror: Madhaven.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/manhattan_skyline.jpg)

*East horror: Madhaven.*
![North hope: Lazlo / Quebec lights.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/toronto_skyline.jpg)

*North hope: Lazlo / Quebec lights.*

### Power gradient (west → east → north)

| Zone | Pressure |
|------|----------|
| Chi-Town / Illinois | CS hard power, Burbs intrigue |
| Magic Zone edge | Federation weirdness vs CS recon |
| Appalachians | Ley ridges, merc roads, Blue Wire |
| Madhaven | Horror megadungeon |
| Great Lakes belt | NG logistics, freighter politics |
| Free Quebec / Lazlo | Chrome and scholarship |

---

## Corpus, index, and generator

### Search the lore DB

```bash
python3 scripts/build_index.py
python3 scripts/search_corpus.py "ley line Chi-Town"
python3 scripts/search_corpus.py "Dog Boy Tolkeen"
```

### Generate scenarios

```bash
# Random Northeast seed
python3 -m generator.cli random --region northeast

# Constrained
python3 -m generator.cli generate \
  --region "Magic Zone" \
  --tone grim \
  --factions coalition_states,federation_of_magic \
  --hooks 3

# Batch + JSON
python3 -m generator.cli batch -n 5 --region northeast --json
```

### Crawl public sources (fair-use excerpts only)

```bash
python3 scripts/crawl_public.py
```

### Categories

| Path | Contents |
|------|----------|
| `corpus/wiki/` | High-level overviews |
| `corpus/lore/` | History, ley lines, gazetteer |
| `corpus/factions/` | CS, Lazlo, Federation, Archie, … |
| `corpus/locations/` | Chi-Town, Madhaven, Magic Zone, … |
| `corpus/characters/` | OCC catalog, notable NPCs |
| `corpus/technology/` | MDC warfare |
| `corpus/magic/` | PPE, TW, psionics |
| `corpus/scenarios/` | Full adventure modules |
| `corpus/sources/` | Manifest, snapshots, community links |

---

## Quick start

```bash
git clone https://github.com/mickeyshaughnessy/RIFTs.git
cd RIFTs

python3 scripts/build_index.py
python3 -m generator.cli random --region northeast --seed 42

# Images already on Spaces CDN
open https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/hero_aurora.jpg
```

No third-party Python packages required for the generator or index (stdlib only). Image upload script needs `boto3` and DO Spaces credentials.

---

## Repository map

```
RIFTs/
├── README.md                 ← you are here (long form + images)
├── NOTICE.md                 ← IP / fair-use policy
├── LICENSE                   ← MIT for code & original text
├── corpus/                   ← categorized lore + scenarios
├── data/                     ← JSON catalogs + search index + images.json
├── generator/                ← scenario CLI
├── scripts/
│   ├── build_index.py
│   ├── search_corpus.py
│   ├── crawl_public.py
│   └── upload_images_to_spaces.py
├── assets/
│   ├── images/               ← local cache of free media
│   └── manifest/             ← IMAGE_CREDITS.md, images.json
└── docs/                     ← taxonomy, NE campaign frame
```

---

## Image credits and licenses

**Full table:** [`assets/manifest/IMAGE_CREDITS.md`](assets/manifest/IMAGE_CREDITS.md)

| Theme | Example file | Typical license |
|-------|--------------|-----------------|
| Ley-line skies | `hero_aurora.jpg`, `aurora_bear_lake.jpg` | PD-USGov (NASA / USAF) |
| Dimensional color | `nebula_rift.jpg`, `solar_flare.jpg`, `mars_rift.jpg` | PD-USGov-NASA |
| Cities / ruins | `chicago_skyline.jpg`, `urban_ruins_detroit.jpg`, `manhattan_skyline.jpg`, `toronto_skyline.jpg` | CC BY / BY-SA |
| Gateway Rift | `st_louis_gateway_arch.jpg` | CC BY-SA |
| Libraries | `library_hall.jpg`, `books_stack.jpg` | PD-USGov / CC |
| Lakes | `lake_freighter.jpg`, `frozen_lake.jpg` | CC BY-SA |
| Magic / nexus | `stonehenge.jpg`, `giza_pyramid.jpg`, `lightning_storm.jpg` | CC / PD |
| Dystopia / war mood | `gasmask_soldier.jpg`, `tank_mdc.jpg`, `military_dog.jpg` | PD-USGov |
| Robots / AI | `vintage_robot_poster.jpg`, `circuit_board.jpg` | PD / CC |
| Coast / west / dinos | `atlantic_storm.jpg`, `new_west_desert.jpg`, `dinosaur_skeleton.jpg` | CC BY-SA |

Always check the linked Commons / NASA page before commercial redistribution. **CC BY** and **CC BY-SA** require attribution; **SA** requires share-alike for derivatives.

---

## Legal

- **Code & original generator/scenario text:** MIT (`LICENSE`)
- **Setting names, concepts, official art:** Palladium Books trademarks and copyrights — not included here
- **This README photographs:** free public-domain or Creative Commons works hosted on Spaces for educational / fan reference
- **Do not** add scanned rulebooks, pirated PDFs, or wholesale fanfic dumps

Unofficial. Fan project. Buy the books.

![The Megaverse is bigger than one sky — keep the rifts open for your table.](https://mithril-media.sfo3.digitaloceanspaces.com/RIFTs/images/hero_aurora.jpg)

*The Megaverse is bigger than one sky — keep the rifts open for your table.*

*Images on DigitalOcean Spaces bucket `mithril-media`, prefix `RIFTs/images/`.*

---

## Play online (text-only)

**Live:** [https://themithrilcompany.com/rifts.html](https://themithrilcompany.com/rifts.html)

Hosted via TheUSDX Flask app on the Mithril Company VM. Optional AI narration:
`POST /api/rifts/narrate` (Grok/xAI when `XAI_API_KEY` is set, else OpenRouter).

```bash
./deploy.sh          # sync this repo to /var/www/RIFTs
# then in TheUSDX:
./deploy.sh          # pull + restart usdx.service
```
