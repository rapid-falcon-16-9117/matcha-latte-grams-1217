"""Emit the iced matcha latte entry text."""

import os

RECIPE = """Perfect Iced Matcha Latte (334g)
4g ceremonial matcha
40g water, 75°C
10g honey
180g cold milk
100g ice

1. Sift matcha into a bowl, add water, whisk fast in a W motion 20 seconds until frothy, no clumps.
2. Whisk in honey until dissolved.
3. Add ice and milk to a tall glass.
4. Pour matcha slowly over a spoon onto the milk for clean layers. Stir before drinking.
Tip: 1:10 matcha-to-water at 75°C tastes sweet, not bitter; boiling water scorches ceremonial matcha.
"""


def main() -> None:
    # Competition cap is 500 characters; fail loudly rather than submit long.
    assert 1 <= len(RECIPE) <= 500, f"entry length {len(RECIPE)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
