#!/usr/bin/env python3
"""Donut Duel — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""
import os
from pathlib import Path

TEXT = (
    'Chocolate donuts with torched caramel glaze (makes 8). Dough: 250 g flour, 30 g cocoa, 50 g sugar, 7 g instant yeast, 1 egg, 120 ml warm milk, 30 g melted butter, a pinch of salt. Mix, knead 8 minutes, rise 60 minutes until doubled. Roll 1.5 cm thick, cut 8 rings, rise 30 minutes. Fry in neutral oil at 175 C, 90 seconds per side, drain on paper. Glaze: 100 g sugar plus 2 tbsp water, boil to amber at 170 C, stir in 60 ml warm cream and 20 g butter, dip the tops. Finish: a pinch of flaky salt, then torch each glaze 5 seconds until it bubbles and sets exactly one degree past amber. Cool 10 minutes.'
)

MAX_CHARS = 1000


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
