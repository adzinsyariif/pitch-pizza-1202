#!/usr/bin/env python3
"""Writes the pitch for the 1 kg high-protein pizza to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "Bake this 1 kg high-protein pizza tonight. Dough 350 g (200 g flour + "
    "150 g Greek yogurt) gives about 32 g protein. Sauce 150 g crushed "
    "tomato blended with 100 g cottage cheese adds about 14 g. Then 200 g "
    "grilled chicken breast adds about 62 g, 150 g low-fat mozzarella about "
    "36 g, and 100 g turkey pepperoni with peppers about 20 g. Total about "
    "164 g protein in the kilo. Stretch, sauce, cheese, top, and bake "
    "12 minutes at 250 C in a home oven. Real pizza, shop-bought ingredients."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
