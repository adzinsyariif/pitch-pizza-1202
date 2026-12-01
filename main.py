#!/usr/bin/env python3
"""Writes the pitch for the 1 kg high-protein pizza to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "Bake this 1 kg high-protein pizza tonight: chewy Greek-yogurt crust, "
    "garlicky tomato sauce, bubbling mozzarella, smoky chicken. Dough 350 g "
    "(200 g flour + 150 g Greek yogurt) ~32 g protein; sauce 150 g crushed "
    "tomato blended with 100 g cottage cheese ~14 g; 200 g grilled chicken "
    "breast ~62 g; 150 g low-fat mozzarella ~36 g; 100 g turkey pepperoni "
    "and peppers ~20 g. Total ~164 g protein in the kilo, ~20 g a slice. "
    "Stretch, sauce, cheese, top, bake 12 min at 250 C on a hot tray. "
    "Crispy edges, juicy centre, zero cardboard gym-food taste."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
