"""Write a precise iced matcha latte recipe (in grams) to entry.txt."""

import os
from pathlib import Path

RECIPE = """Iced Matcha Latte
4 g ceremonial matcha, sifted
50 g water at 75 C
12 g honey or syrup
180 g cold milk
100 g ice
1. Whisk matcha and 75 C water in a W motion 20 seconds, until glossy
with fine foam and no clumps.
2. Stir in sweetener while warm.
3. Fill glass with ice, add milk, then pour matcha slowly over a spoon
so it layers green on white.
4. Stir once, gently, before drinking.
Tip: boiling water makes matcha bitter and dull; 75 C keeps it sweet
and vivid. Ratio: 1 g matcha : 45 g milk.
"""


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
