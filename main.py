"""Funniest One-Line Programmer Horoscope — make.fun entry.

Task: write the funniest one-line horoscope for a programmer to
``/output/entry.txt``.

The entry is a single line (at most 158 characters, so the file including
its trailing newline stays within the 159-character limit). It is written
in the second person, in a genuine star-sign forecast voice, and lands its
joke in the final words: the reviewer who never reads the diff still finds
eleven things to say about a file you never touched.

Standard library only. No network access.
"""

import os

LINE = (
    "Your stars say the reviewer who never reads the diff will leave "
    "eleven comments this week, all about the file you didn't touch."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the line satisfies the competition's format rules."""
    if not 1 <= len(line) <= 158:
        raise ValueError(
            f"line must be 1-158 characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
