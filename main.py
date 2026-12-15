#!/usr/bin/env python3
"""Write a short kitchen-perfumery recipe inspired by La Vie Est Belle.

Original inspired-by blend built only from the fragrance's public notes;
not the proprietary formula.
"""

import os

ENTRY = """Kitchen Perfume Inspired by La Vie Est Belle (30 g)

Use fragrance oils for each note, on a 0.1 g kitchen scale.
Base: praline 0.8 g, vanilla 0.7 g, tonka bean 0.6 g, patchouli 0.4 g.
Heart: jasmine 0.9 g, iris 0.7 g, orange blossom 0.7 g.
Top: blackcurrant 0.6 g, pear 0.6 g.
Perfumer's alcohol: 24.0 g. (Oils 6.0 g + alcohol 24.0 g = 30.0 g.)
1. Tare a clean glass bottle on the scale, weigh in the base oils, swirl 30 seconds.
2. Add heart oils, swirl 30 seconds; add top oils, swirl again.
3. Pour in the alcohol, cap, shake gently 1 minute.
4. Macerate 14 days in a dark cupboard, shaking daily the first week. Rest 2 days, decant into a spray bottle, label with the date.
Patch test: dab a little on your inner wrist, wait 24 hours, and do not wear it if irritation appears.
"""


def main() -> None:
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
