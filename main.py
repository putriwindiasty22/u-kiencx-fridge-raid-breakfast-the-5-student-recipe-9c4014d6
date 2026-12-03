#!/usr/bin/env python3
"""Fridge Raid Breakfast: writes a 10-minute, high-protein student
breakfast recipe to /output/entry.txt (gate: 1-1000 UTF-8 chars)."""

import os

ENTRY = """The Dorm-Raid Cheesy Egg Scramble
Serves 1 | 10 minutes | 1 pan + 1 hob | ~$1.20 a plate | ~28 g protein

Ingredients
- 2 large eggs
- 30 g cheddar, grated
- 2 tbsp Greek yogurt
- 1 slice bread
- A handful of frozen peas or spinach
- 1 tsp butter or oil
- Salt, black pepper, chilli flakes

Steps
1. Melt the butter in a pan over medium heat; cook the frozen veg 1 minute.
2. Beat the eggs with the yogurt, salt and pepper until loose and creamy.
3. Pour into the pan and stir slowly; fold in the cheese as soft curds form.
4. Pull off the heat just before it looks done - the pan finishes it.
5. Toast the bread, pile the scramble on top, and shower with chilli flakes.

Protein per serving: ~28 g (eggs 12 g, yogurt 5 g, cheese 7 g, bread 4 g).
Fridge raid: swap the veg for anything left over - mushrooms, tomatoes, spring onions - the eggs carry it.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be whitespace only"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
