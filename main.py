"""One-line review a houseplant would give its caretaker.

The program writes the review to /output/entry.txt as UTF-8 text
(1-199 characters, not whitespace-only).
"""

import os

OPENING = "Review: he waters me like he answers texts"
MIDDLE = "\u2014 weeks late, all at once, then silence."
PLANT_VOICE = "I photosynthesize out of pure spite."
CLOSING = "Three stars."

REVIEW = " ".join([OPENING, MIDDLE, PLANT_VOICE, CLOSING])


def main() -> None:
    if not 1 <= len(REVIEW) <= 199 or not REVIEW.strip():
        raise ValueError("review must be 1-199 non-blank characters")
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
