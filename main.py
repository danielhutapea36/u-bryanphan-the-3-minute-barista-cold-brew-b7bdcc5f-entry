"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one home cold brew concentrate recipe to /output/entry.txt
(program/v1 harness) and prints it.
"""

import os

LINE = (
    "Stir 80g coarse-ground coffee into 800g cold water in a jar. "
    "Steep 16 hours, strain, then filter. Dilute 1:1 with cold water. "
    "Secret: a pinch of salt smooths bitterness."
)


def validate(line: str) -> None:
    """Gate check, mirroring the sealed scorer: 1-180 chars, one line."""
    if not line or line != line.strip():
        raise ValueError("line must be non-blank with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 180:
        raise ValueError(f"line is {len(line)} chars, over the 180 cap")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
