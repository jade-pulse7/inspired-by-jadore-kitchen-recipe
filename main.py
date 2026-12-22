#!/usr/bin/env python3
"""Write the Kitchen Perfumery competition entry to /output/entry.txt."""

import os

RECIPE = """J'adore-inspired kitchen perfume (an original inspired-by blend, not the proprietary formula).

Makes one 10 ml roller bottle. A bright pear-citrus top over a creamy white-floral heart, settling into soft musk, vanilla and cedar with a hint of blackberry.

In drops:
Base: cedar 4, blackberry 2, vanilla 3, musk 4.
Heart: jasmine 4, tuberose 3, rose 3, lily-of-the-valley 2, freesia 2, orchid 2, plum 2, violet 1.
Top: bergamot 4, mandarin 3, pear 3, melon 2, peach 2, magnolia 2.
Carrier: jojoba oil 152 drops.

Add the base notes to the bottle first and swirl 10 seconds. Then add the heart notes and swirl again, then add the top notes and jojoba oil. Cap, roll gently, and macerate 2 weeks in a cool dark cupboard, shaking daily. Patch-test on inner forearm 24 hours before first wear; discontinue if redness or itching occurs."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
