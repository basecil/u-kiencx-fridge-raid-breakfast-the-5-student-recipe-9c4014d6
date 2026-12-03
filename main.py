"""Crispy Fridge-Raid Egg & Oat Pancake: 10 min, ~36g protein, 1 pan.

Writes the fixed entry text to /output/entry.txt. Deterministic: fixed
string, standard library only, no network, clock or randomness.
Entry is 862 characters (gate: 1-1000).
"""

import os
from pathlib import Path

LINES = [
    "Crispy Fridge-Raid Egg & Oat Pancake (10 min, 1 pan)",
    "Serves 1. Protein: ~36g.",
    "",
    "Ingredients: 3 eggs; 40g rolled oats; 100g frozen mixed veg; 20g grated cheese; 100g Greek yogurt; 1 tsp oil; salt, pepper, chilli flakes; squeeze of lemon or vinegar if you have it.",
    "",
    "1. Whisk eggs, oats, salt, pepper and chilli in a mug. Rest 2 minutes so the oats soften.",
    "2. Heat oil in a non-stick pan on medium-high. Tip in frozen veg, fry 2 minutes until edges catch.",
    "3. Pour egg-oat mix over veg. Shake pan once, scatter cheese, cover with a plate or lid. Cook 3 minutes until just set on top.",
    "4. Meanwhile stir yogurt with a pinch of salt, pepper and lemon/vinegar.",
    "5. Slide pancake onto a plate, fold in half, spoon yogurt sauce over. Eat straight away.",
    "",
    "Crisp edges, soft cheesy middle, cool tangy sauce: a proper breakfast from scraps. No milk, no blender, one pan to wash.",
]

TEXT = "\n".join(LINES)


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
