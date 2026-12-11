#!/usr/bin/env python3
"""Three-ingredient home recipe that tastes expensive.

Writes one line to /output/entry.txt: the dish, its three ingredients
(butter, eggs, white miso), and the one elevating trick (brown the
butter, then scramble the eggs low and slow until they turn to glossy
ribbons — the miso does the work of a long-aged sauce).
"""

import os

LINE = (
    "Miso brown-butter eggs: foam butter nutty-amber, fold in eggs "
    "whisked with white miso, scramble low and slow to glossy "
    "ribbons — tasting-menu depth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
