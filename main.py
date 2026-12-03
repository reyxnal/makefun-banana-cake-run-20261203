"""Entry program for make.fun's banana cake bounty.

Writes one complete classic banana cake recipe (at most 1000
characters) to /output/entry.txt and fails loudly if the text would
break the sealed gate.
"""

import os
import sys

TITLE = "One-Pound Banana Loaf"
INGREDIENTS = (
    "454g (1 lb) each: flour, soft butter, caster sugar, beaten eggs, "
    "very ripe bananas (black-spotted, mashed). Plus 2 tsp baking powder, "
    "1 tsp cinnamon, 1 tsp vanilla, pinch of salt."
)
STEPS = [
    "Heat oven to 175C (350F). Line a 23x13cm pan.",
    "Beat butter and sugar 3 minutes until pale and fluffy.",
    "Beat in eggs one by one; stir in vanilla and banana mash.",
    "Fold in flour, baking powder, cinnamon, salt until just mixed.",
    "Bake 55-65 minutes until deep golden; a skewer should carry moist crumbs, not wet batter.",
    "Cool 15 minutes in pan, then on a rack. Slice thick: tender, honeyed crumb, banana perfume in every bite.",
]
VARIATIONS = (
    "Variations: (a) Brown butter + toasted walnuts folded in. "
    "(b) Marble: swirl 3 tbsp cocoa batter through the top."
)
TIPS = (
    "Tips: 1) Moist crumb - wet banana puree; never overmix after flour. "
    "2) Even rise - room-temperature eggs, fresh baking powder, no peeking "
    "before 45 minutes. 3) Banana flavour - bananas blacker than you would "
    "eat; vanilla and cinnamon lift them."
)


def build_recipe() -> str:
    lines = [TITLE, INGREDIENTS]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += [VARIATIONS, TIPS]
    return "\n".join(lines)


def validate(text: str) -> str | None:
    if not 1 <= len(text) <= 1000:
        return f"recipe length {len(text)} outside 1..1000"
    if not text.strip():
        return "recipe must not be blank"
    return None


def main() -> int:
    recipe = build_recipe()
    problem = validate(recipe)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(recipe + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
