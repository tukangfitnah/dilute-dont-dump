# SPDX-License-Identifier: 0BSD
"""Save the Oversalted Soup: write the rescue plan to entry.txt.

Standard library only, no network, no randomness: every run writes the
exact same text, byte for byte.
"""

import os

# Dilute, don't dump: the frozen third is tomorrow's base, not waste.
TEXT = """1. Kettle on. Ladle 1 litre from the 3-litre pot into a container; freeze it as tomorrow's concentrated soup base, so nothing is thrown away.
2. Replace it with 400ml boiling water, 150g rinsed red lentils, 300g potatoes in 1cm dice, and 2 grated carrots. Simmer covered 12 minutes, stirring twice.
3. Taste, stir in 2 teaspoons lemon juice or vinegar, 1 teaspoon sugar, and 1 tablespoon butter or olive oil. Taste again before adding more.
4. Rest 2 minutes; serve with unsalted bread, or swirl 1 tablespoon yogurt through each bowl.
Why it works: dilution with unsalted ingredients lowers salt concentration by nearly a third, while acidity, sweetness, and fat restore balance instead of merely masking saltiness."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        dst = os.path.join(out_dir, "entry.txt")
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEXT)
    except OSError:
        dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(TEXT)
    print(dst)


if __name__ == "__main__":
    main()
