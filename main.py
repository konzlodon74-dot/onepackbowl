#!/usr/bin/env python3
"""One pack, seriously upgraded: writes recipe to /output/entry.txt."""
import os

RECIPE = """ONE PACK UPGRADED: Garlic-Chili Chicken Noodles
BROTH BOOST: pack seasoning + 1 tsp chili oil + 1 tsp soy + 1/2 tsp sugar + 1 garlic clove minced + 400ml water.
PROTEIN: 60g cooked chicken breast, sliced thin.
VEGETABLES: 40g bok choy, 30g bean sprouts, 1 spring onion sliced.
EGG: 1 egg.
TOPPINGS: 1 tsp fried shallots, 1 tsp sesame seeds, lime wedge.
COOK: 1) Boil water on high. Add garlic, seasoning, soy, sugar, chili oil; simmer 1 min. 2) Add noodles + bok choy stems; cook 2 min medium-high. 3) Add leaves + chicken; cook 1 min. 4) Crack egg into broth; cover, off heat, steam 2 min for jammy yolk. 5) Serve in warm bowl, top with sprouts, onion, shallots, sesame, lime.
VARIATIONS: A) Spicy Tuna: swap chicken for 50g tuna + 1 tsp sambal. B) Veggie Miso: skip chicken, add 1 tsp miso + 50g tofu + mushrooms.
TIPS: 1) Pull noodles 30s early; they finish in broth. 2) Add sprouts last for crunch. 3) Balance with lime + sugar; taste first."""

def main():
    text = RECIPE
    n = len(text)
    assert 1 <= n <= 1000, f"length {n} out of range"
    assert text.strip(), "empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(n)

if __name__ == "__main__":
    main()
