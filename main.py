#!/usr/bin/env python3
"""Writes the pitch for the 1 kg high-protein pizza to /output/entry.txt."""

from pathlib import Path

TEXT = (
    "This is a 1 kg high-protein pizza you can make at home. The dough uses "
    "flour and Greek yogurt. On top there is tomato sauce with cottage cheese, "
    "chicken breast, mozzarella cheese and turkey pepperoni with peppers. "
    "Together these ingredients give a lot of protein for a pizza. "
    "You stretch the dough, add sauce and cheese and toppings, and bake it "
    "in a hot home oven until the cheese bubbles. It tastes like real pizza "
    "and is practical with shop-bought ingredients."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
