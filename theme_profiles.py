"""Match installed Aerobird variants with existing Angujanú themes.
No guessed theme is ever applied: every value is checked against discovery.
"""
import re

# Specific rules first; avoid matching dark blue as generic blue.
RULES = [
    (("vista",), ("Vista",), ("WinOrb", "Win2-7Orb")),
    (("silver",), ("SilverXP", "XP"), ("XP",)),
    (("royale", "xp", "media center"), ("XP",), ("XP",)),
    (("classic",), ("Win2-7Classic",), ("Win2-7Classic",)),
    (("basic",), ("Win2-7Basic-Es", "Win2-7Basic"), ("Win2-7Orb", "WinOrb")),
    (("black", "dark", "slate", "twilight"), ("Win2-7Black", "Win2-7MurrineBlack"), ("Win2-7Orb", "WinOrb")),
    (("purple", "violet", "lavender", "lavendar", "fuchsia"), ("Win2-7Purple",), ("Win2-7Orb", "WinOrb")),
    (("turquoise", "teal", "cyan", "sea"), ("Win2-7Turquoise",), ("Win2-7Orb", "WinOrb")),
    (("green", "lime", "leaf"), ("Win2-7Green",), ("Win2-7Orb", "WinOrb")),
    (("pink", "blush"), ("Win2-7Pink",), ("Win2-7Orb", "WinOrb")),
    (("red", "ruby"), ("Win2-7Red",), ("Win2-7Orb", "WinOrb")),
    (("orange", "human", "amber", "brown", "chocolate", "pumpkin", "sun", "taupe"), ("Win2-7Human",), ("Win2-7Orb", "WinOrb")),
    (("blue", "sapphire", "sky"), ("Win2-7Blue",), ("Win2-7Orb", "WinOrb")),
    (("crystal", "white", "frost"), ("Win2-7Crystal",), ("Win2-7Orb", "WinOrb")),
]

def match_profile(name, opts):
    if name not in opts.get("gtk", []):
        return {}
    words = re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()
    if not words.startswith("aerobird"):
        return {}
    selection = {"gtk": name}
    if name in opts.get("wm", []):
        selection["wm"] = name
    def choose(key, candidates):
        for candidate in candidates:
            if candidate in opts.get(key, []):
                selection[key] = candidate
                break
    for aliases, menus, buttons in RULES:
        if any(re.search(r"\b" + re.escape(alias) + r"\b", words) for alias in aliases):
            choose("menu", menus)
            choose("button", buttons)
            return selection
    # Only assign Standard to recognizable base themes, not unknown colors.
    if re.fullmatch(r"aerobird(?: (?:standard|aero|original|default|classic aero|hidpi|2x|4 18|4 20|v[0-9]+))*", words):
        choose("menu", ("Win2-7Standard-Es", "Win2-7Standard"))
        choose("button", ("Win2-7Orb", "WinOrb"))
    return selection
