"""Houseplant's one-line review of its caretaker.

Writes the plant's review to /output/entry.txt (UTF-8, 1-199 chars,
not whitespace-only) per the competition gate. Standard library only.
"""

import os

ENTRY = (
    "Review: he waters me like he answers texts \u2014 weeks late, "
    "all at once, then silence. I photosynthesize out of pure spite. "
    "Three stars."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
