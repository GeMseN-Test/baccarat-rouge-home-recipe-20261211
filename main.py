"""Write the Baccarat Rouge 540 home-recipe entry for the make.fun bounty.

The recipe is an original inspired-by blend built from the public notes.
Batch math closes exactly: 6.00 ml of concentrate plus 24 ml of
perfumer's alcohol makes a 30 ml bottle at 20% strength.
"""

import os

PARTS = [
    "Rouge at Home, 30ml inspired-by (not the commercial formula). ",
    "Buy stocks from a perfumery supplier, neat unless a % is shown. ",
    "Concentrate, exactly 6.00ml: ambroxan 10% in DPG 1.80ml, ",
    "Iso E Super 1.20ml, Amber Xtreme 0.30ml, safraleine 10% 0.60ml, ",
    "jasmine absolute 10% 0.45ml, fir balsam absolute 25% 0.60ml, ",
    "Atlas cedar oil 0.30ml, ethyl maltol 10% (sugar-cane sweetness) ",
    "0.45ml, oakmoss absolute 10% 0.15ml, Ambrofix 0.15ml. ",
    "Mix base first (ambroxan, Iso E, Amber Xtreme, Ambrofix, oakmoss), ",
    "then fir, cedar and maltol, last safraleine and jasmine so the ",
    "saffron-amberwood-balsam spine stays bright over the sweet amber. ",
    "Add 24ml perfumer's alcohol: 30ml at 20%, wearable strength. ",
    "Shake, macerate dark 6 weeks, shake daily week one; if cloudy, ",
    "chill 24h, coffee-filter, rest 48h. Judge it settled when a ",
    "blotter at week 6 smells smooth-sweet, not sharp, versus week 3. ",
    "Patch-test, spray 2-3 times on pulse points, store cool and dark, ",
    "away from bathroom steam.",
]

ENTRY = "".join(PARTS)


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
