"""Kitchen Perfumery: an original inspired-by Libre recipe.

Writes one short recipe text to /output/entry.txt (or ./output locally).
Deterministic, no network.
"""

import os

RECIPE = (
    "Libre at the Kitchen Table: one 10 g bottle, original inspired-by "
    "blend (not the proprietary formula). Need a 0.01 g scale, spray "
    "bottle, pipettes.\n"
    "Top: lavender oil 0.45 g, mandarin oil 0.35 g, blackcurrant absolute "
    "0.08 g, petitgrain oil 0.18 g.\n"
    "Heart: lavender absolute 0.25 g, orange blossom absolute 0.22 g, "
    "jasmine absolute 0.18 g.\n"
    "Base: synthetic musk 0.35 g, vanilla absolute 0.28 g, cedarwood oil "
    "0.20 g, ambergris accord 0.06 g.\n"
    "Carrier: perfumer's alcohol 7.40 g (total 10.00 g).\n"
    "1) Weigh base into bottle, swirl. 2) Add heart, then top; swirl 30 "
    "seconds. 3) Add alcohol slowly, cap, shake gently 1 minute. "
    "4) Macerate dark and cool 14 days, shaking daily; rest 2 days.\n"
    "Patch test: dab a drop inside your elbow, wait 24 hours; skip if red "
    "or itchy."
)


def main():
    assert 1 <= len(RECIPE) + 1 <= 800, len(RECIPE) + 1
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
