"""One-line programmer horoscope entry for make.fun."""

from pathlib import Path

HOROSCOPE = "Your stars say the reviewer who never reads the diff will leave eleven comments this week, all about the file you didn't touch."

OUT = Path("/output/entry.txt")


def check(line: str) -> None:
    """The entry must be exactly one line of 1-158 characters."""
    assert 1 <= len(line) <= 158
    assert "\n" not in line


def main() -> None:
    line = HOROSCOPE
    check(line)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
