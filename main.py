"""One Pack, One Seriously Upgraded Bowl.

Writes the complete recipe text to /output/entry.txt.
The recipe upgrades a single pack of instant noodles with a
peanut-sesame dan dan style broth boost, exact amounts throughout.
"""

import os

RECIPE = """Dan Dan-Style Peanut-Sesame Noodles

Base: 1 pack (85 g) chicken instant noodles, sachet kept.
Broth boost: 15 g peanut butter, 5 ml sesame oil, 5 ml rice
vinegar, 5 ml chilli crisp, 3 g grated garlic, 4 g sugar.
Protein: 1 large egg; 60 g firm tofu, cubed.
Vegetables: 40 g baby spinach; 30 g spring onion, sliced.
Toppings: 10 g sesame seeds; extra chilli crisp.

1. Boil 500 ml water; cook egg 6 min 30 sec, cool, peel, halve.
2. Whisk the boost and sachet into 400 ml hot water; boil.
3. Add noodles; cook 2 min 30 sec. Add tofu, spinach for last 30 sec.
4. Bowl it; top with egg, spring onion, sesame, chilli crisp.
The broth turns creamy, nutty and tangy.

Variations: (1) Sichuan: 15 g tahini instead of peanut butter
+ 1 g Sichuan pepper. (2) Breakfast: 50 g sweetcorn instead of
tofu + 10 g Parmesan.

Tips: (1) Whisk paste smooth before noodles go in. (2) Never
pass 2 min 30 sec - noodles finish in hot broth. (3) Eat at
once; add 30 ml hot water if it thickens."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
