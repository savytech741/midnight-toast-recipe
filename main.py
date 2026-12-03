#!/usr/bin/env python3
"""Midnight Hot-Honey Butter Toast.

One thick slice of bread, four ordinary pantry ingredients, five
minutes, no skill needed. The twist: hot honey over melting salted
butter, woken up with chilli flakes and finished with flaky salt —
sweet, salty, warm and just a little bit dangerous at midnight.

The four ingredients: 1 tbsp salted butter, 1 tsp honey, a pinch of
chilli flakes, a pinch of flaky sea salt — plus the one slice of bread.
No other ingredient, no special equipment, nothing to wash up but a knife.

Writes the recipe to entry.txt (MAKEFUN_OUTPUT_DIR when set) and
prints it. The sealed gate needs 1-600 UTF-8 characters.
"""

import os
import sys

RECIPE = """MIDNIGHT HOT-HONEY BUTTER TOAST
Toast 1 thick slice of white bread until deep golden and crisp at the edges. While it is still steaming, spread 1 tbsp salted butter edge to edge so it melts straight into the crumb. Drizzle 1 tsp honey in slow zigzags, then scatter a pinch of chilli flakes and a pinch of flaky sea salt. The honey turns silky, the chilli wakes it up, the salt makes it sing. Eat at once, over the plate, while the butter is still molten."""


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text) <= 600):
        print(f"FAIL: entry length {len(text)} chars, must be 1-600", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    paths = []
    if out_dir:
        paths.append(os.path.join(out_dir, "entry.txt"))
    paths.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    for path in paths:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(text, end="")
    print(f"[ok] entry.txt written, {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
