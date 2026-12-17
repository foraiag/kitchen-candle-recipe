#!/usr/bin/env python3
"""Emit the Kitchen Candle recipe for the make.fun harness.

An original inspired-by blend built only from the public notes
(rich mahogany, black teakwood, dark oak, frosted lavender), with
weighable amounts that add up to one pourable jar candle.
Checked against the 1000-character gate before writing.
"""

import os
import sys

TEXT = """Mahogany Teakwood, inspired-by (original blend from the public notes only)
Makes one 240 ml jar candle, 196 g total.
You need: 180 g soy-coconut container wax; 16 g fragrance (8% load): 6 g rich mahogany fragrance oil, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender; one 15 cm CD-10 cotton wick (about 1 g), stuck centred to the jar base.
1. Melt the wax in a heatproof jug set in simmering water to 75°C (167°F). Never melt wax over direct heat.
2. Off the heat, cool to 65°C (149°F), add all 16 g fragrance, and stir slowly for 2 minutes, so the lavender lifts the woods without taking over.
3. At about 57°C (135°F), pour slowly down the side of the jar. Tap gently to release bubbles, keep the wick centred, and leave undisturbed 24 hours.
4. Trim the wick to 5 mm and cure 7 days before the first burn; the woods deepen as it rests.
Safety: burn on a heatproof surface away from drafts, never unattended, and no more than 4 hours at a time."""
LIMIT = 1000
# The fragrance split must sum to the stated 16 g load, and wax plus
# fragrance to the stated 196 g finished candle.
FRAGRANCE_PARTS_G = (6, 5, 3, 2)
WAX_G = 180
REQUIRED = (
    "rich mahogany", "black teakwood", "dark oak", "frosted lavender",
    "180 g", "16 g", "CD-10", "cure 7 days", "Safety:",
)


def validate(text):
    """Return every way the recipe could fail the gate or the brief."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    if "\t" in text or "  " in text:
        problems.append("tab or double space inside the recipe")
    for phrase in REQUIRED:
        if phrase not in text:
            problems.append(f"missing required detail: {phrase}")
    if sum(FRAGRANCE_PARTS_G) != 16:
        problems.append("fragrance parts do not sum to 16 g")
    if WAX_G + sum(FRAGRANCE_PARTS_G) != 196:
        problems.append("wax plus fragrance does not total 196 g")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
