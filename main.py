"""Entry for make.fun bounty: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one line (max 160 characters) to /output/entry.txt: the three
ingredients with amounts, and the one technique trick that elevates them.
Deterministic: byte-identical output on every run.
"""

import os

LINE = (
    "200g spaghetti, 2 tbsp white miso, 50g butter: brown butter till it "
    "smells of hazelnuts, whisk in miso and hot pasta water, toss till "
    "every strand shines."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
