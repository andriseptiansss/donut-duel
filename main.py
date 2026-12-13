#!/usr/bin/env python3
"""Donut Duel entry. Writes the recipe to entry.txt."""
import os
from pathlib import Path

TEXT = (
    "Brown butter donuts, makes 10. Dough: 280g plain flour, 40g sugar, "
    "7g instant yeast, 1/2 tsp salt, 1 egg, 140ml milk warmed to about 35C, "
    "40g butter. Melt the butter in a small pan 3-4 min till it smells nutty "
    "and goes light brown, let it cool 5 min. Mix everything, knead 8 min "
    "till smooth and a bit sticky, don't add more flour. Cover, leave 1 hour "
    "till doubled. Roll 1.5cm thick, cut 10 rings with a 7cm cutter, poke the "
    "holes out. Rest 30 min, they should look puffy. Heat 1 litre neutral "
    "oil to 175C in a deep pan, a scrap of dough should sizzle straight away. "
    "Fry 3 at a time, 60-75 seconds each side, they should go deep golden, "
    "not pale. Drain on paper. Glaze: 120g icing sugar, 2 tbsp milk, 1 tsp "
    "vanilla, pinch of salt, whisk till it pours slow. Dip the tops while "
    "they're still warm, wait 10 min for it to set. Eat same day, they're "
    "sad by tomorrow."
)

MAX_CHARS = 1000


def main():
    if not 1 <= len(TEXT) <= MAX_CHARS:
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
