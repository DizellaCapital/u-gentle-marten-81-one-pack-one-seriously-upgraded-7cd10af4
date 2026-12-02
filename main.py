"""One Pack, One Seriously Upgraded Bowl - entry program v2.

Writes the upgraded instant-noodle recipe (tamarind pad-thai bowl)
to entry.txt. Stdlib-only, deterministic: no random, time, or network.
"""

import os

ENTRY = """TAMARIND PAD-THAI BOWL (1 PACK)
Broth: 1 tbsp tamarind paste, 1 tbsp brown sugar, 1 tbsp fish sauce, 1 tsp chilli, 1 garlic clove, pack seasoning, 300 ml water.
Fill: 1 egg, 80 g chicken strips, 1 handful sprouts, 1 spring onion, 1 shredded carrot.
Cook: 1. Boil 500 ml water, cook noodles 3 min on medium, drain, keep 300 ml. 2. Beat egg, fry 1 min on medium, slice into ribbons. 3. On low heat, stir tamarind, sugar, fish sauce, chilli, garlic and seasoning in 1 min. 4. Add chicken, cook 3 min; sprouts and carrot 1 min. 5. Toss noodles in 30 sec, serve with egg, 1 tbsp peanuts, spring onion, lime, extra chilli.
Variations: PRAWN: 80 g prawns, cook 2 min. VEGGIE: 80 g fried tofu + extra sprouts.
Tips: 1. Cook noodles separately; they stay springy. 2. Only 300 ml broth, or the bowl goes soggy. 3. Eat at once; lime last for bright acid."""


def main():
    # Kit gate: entry must be 1-1000 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 1000, "entry outside 1-1000 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
