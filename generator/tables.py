"""Weighted tables for scenario generation (original content)."""

from __future__ import annotations

REGIONS = {
    "northeast": {
        "locations": ["madhaven", "lazlo_city", "northern_frontier_ne", "chi_town_burbs"],
        "factions": ["coalition_states", "free_quebec", "lazlo", "northern_gun", "black_market", "archies_three", "cyber_knights"],
        "flavors": [
            "Great Lakes ice and freighter fortresses",
            "Appalachian ley-line ridges glowing blue at dusk",
            "Coastal Splugorth slave-barge rumors",
            "CS propaganda blimps over ruined interstates",
            "D-Bee freeholds flying pirate flags of old states",
        ],
    },
    "midwest": {
        "locations": ["chi_town_burbs", "st_louis_gateway", "magic_zone"],
        "factions": ["coalition_states", "federation_of_magic", "black_market", "tolkeen", "cyber_knights"],
        "flavors": [
            "Skull-marked patrols on the corn-ruin highways",
            "Permanent rift light on the western horizon",
            "Refugee columns with TW carts",
        ],
    },
    "magic_zone": {
        "locations": ["magic_zone", "st_louis_gateway"],
        "factions": ["federation_of_magic", "coalition_states", "cyber_knights", "black_market"],
        "flavors": [
            "Trees that grow in geometric spell-circles",
            "Stormspire salesmen with smiling teeth and demon debt",
            "Nexus hum you feel in your fillings",
        ],
    },
    "great_lakes": {
        "locations": ["northern_frontier_ne", "lazlo_city"],
        "factions": ["northern_gun", "free_quebec", "lazlo", "coalition_states"],
        "flavors": [
            "Ishpeming robot-works silhouettes",
            "Ice-road caravans",
            "Lake monsters mistaken for submarines",
        ],
    },
}

INCITING = [
    "A rift opens inside {place}, dumping {payload}.",
    "The Coalition issues a kill-order on {target}; the 'Burbs whisper a different story.",
    "A Northern Gun convoy carrying {macguffin} vanishes near {place}.",
    "Cyber-Knights request aid escorting {target} through hostile territory.",
    "A solstice surge supercharges every ley line within 50 miles of {place}.",
    "Black Market brokers auction {macguffin} — three factions already bidding in blood.",
    "Someone is wearing your face and spending your reputation in {place}.",
    "A Dog Boy pack refuses an order and goes to ground near {place}.",
    "Pre-Rifts AI wakes under {place} and starts rewriting local radio into prophecy.",
    "Splugorth raiders tag {place} for a harvest run in 48 hours.",
]

PAYLOADS = [
    "confused Golden Age civilians who think it's still 2098",
    "a wounded dragon hatchling bonded to a street kid",
    "Mechanoid scout drones broadcasting extinction hymns",
    "a peaceful plant-people caravan fleeing desert hunters",
    "CS deserters with a stolen SAMAS and a conscience",
    "a mirror-Earth tourist drone filming 'the wasteland experience'",
    "demons arguing over a parking space in the Astral",
    "a crate of rune shards that sing when liars approach",
]

MACGUFFINS = [
    "a TW cold-fusion heart",
    "Erin Tarn's unpublished manuscript",
    "a map of Republican cryo-vaults",
    "Glitter Boy family-key codes",
    "a bottled nexus spark",
    "Dog Boy genetic master templates",
    "a Splugorth slave brand that can be inverted",
    "Phase World coordinates etched on bone",
]

TARGETS = [
    "a D'Norr schoolteacher",
    "a Free Quebec diplomat",
    "a Juicer with three days to live and a secret",
    "a Lazlo cartographer",
    "a CS scientist who wants out",
    "a Simvan child who speaks only in animal minds",
    "a City Rat who saw Archie 3's real body",
]

COMPLICATIONS = [
    "MDC firefight would level the only hospital for 100 miles.",
    "One PC's ally is a deep-cover ISS agent.",
    "The weather is a PPE storm: magic wild, tech glitching.",
    "A second rift opens mid-climax to somewhere worse.",
    "Local law is a Pecos-style warlord with a Titan robot.",
    "The macguffin is sentient and refuses the 'winning' side.",
    "Vampire scouts are using the chaos to cross a frozen river.",
    "Media drones from Chi-Town will spin whatever the PCs do.",
]

CLIMAXES = [
    "Hold the line for 10 minutes until a ley-line walker seals the rift.",
    "Choose which faction gets the macguffin — both are partly right.",
    "Duel in power armor on a collapsing bridge-nexus.",
    "Negotiate a ceasefire while a third party assassinates the negotiators.",
    "Evacuate civilians through a one-way rift with unknown exit.",
    "Expose the conspiracy on live CS propaganda channels.",
]

TONES = {
    "grim": "Lean into oppression, scarcity, and costly victories.",
    "hopeful": "Show lights in the dark: Lazlo ideals, Cyber-Knight oaths, kids learning to read.",
    "horror": "Madness, body horror, alien intelligence attention, Madhaven vibes.",
    "weird": "Dimensional nonsense, time echoes, kitchen-sink collisions.",
    "action": "Big robots, Boom Guns, chase scenes, explosive set pieces.",
    "political": "Councils, betrayals, treaties, propaganda.",
    "tragic": "No clean wins; survivors carry the bill.",
    "adventure": "Travelogue wonder, ruins, treasure, camaraderie.",
    "mystery": "Clues, false flags, investigation before firepower.",
}
