"""One-Line Recipe for the Perfect Pancakes.

Gate: /output/entry.txt, UTF-8, 1-200 characters.
"""

import os

ENTRY = 'Whisk 250g flour, 2 tsp baking powder, pinch of salt; fold in 300ml milk, 1 egg, 30g melted butter till just lumpy, rest 10 min, fry ladles on medium 2 min till bubbles pop, flip 1 min — never press.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Cookable as written: ratio, leavening, lumpy batter, rest, bubble flip cue, never-press trick.
