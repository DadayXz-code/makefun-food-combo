"""Defend Your Weirdest Food Combo in One Line.

Writes a single original line defending a strange food pairing to
``<output_dir>/entry.txt``. The output directory comes from the
``MAKEFUN_OUTPUT_DIR`` environment variable and falls back to ``/output``.
Standard library only; fully deterministic.
"""

import os

LINE = (
    "Peanut butter and pickles on toast works because the vinegar cuts "
    "the fat, the crunch answers the cream, and together they taste like "
    "a dare your mouth actually wins."
)


def main() -> int:
    # The gate requires 1 to 199 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert "\n" not in LINE, "line must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
