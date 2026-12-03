#!/usr/bin/env python3
"""Fridge Raid Breakfast entry program.

Writes the recipe text to /output/entry.txt (the sealed scorer reads
only that file) and asserts the 1-1000 character gate.
"""

import os

ENTRY = """THE GOLDEN PAN: CRISPY-EDGE EGG & OAT CAKE
The breakfast that carried me through exam week: one pan, ten minutes, and a plate worth waking up for.

Serves 1 · 10 minutes · ~28 g protein

YOU NEED
2 eggs · 40 g oats (a small handful) · 100 g Greek yogurt (4 tbsp) · 50 g frozen spinach (a handful) · 1 tsp butter or oil · ¼ tsp salt · ¼ tsp smoked paprika · a twist of black pepper

1. Melt the butter in a pan over medium heat. Tip in the frozen spinach and cook 2–3 minutes until wilted and the pan is dry.
2. Beat the eggs with the oats, the salt and the paprika, then pour over the spinach.
3. Cook 3 minutes until the edges turn golden and crisp, then fold the cake in half.
4. Slide onto a plate, spoon the yogurt on top and crack over black pepper.

Tip: if the top is still glossy, lid the pan for 30 seconds — it sets without drying out.

Crisp golden edges, a soft eggy middle, cool yogurt on the first hot bite. ~28 g protein per serving.
"""


def main():
    text = ENTRY
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, cap is 1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
