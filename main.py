"""One egg, seriously upgraded: leftover salsa does all the work."""

import os

LINE = (
    "Simmer one egg in bubbling leftover salsa until the white just sets: "
    "smoky, tangy shakshuka with a molten yolk, begging for toast to swipe "
    "the pan clean."
)


def validate(line: str) -> None:
    """Hold the line to the brief: one plain-text sentence, no links."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line is {len(line)} characters, cap is 180")
    if "\n" in line or "http" in line or "#" in line:
        raise ValueError("line must be a single plain-text sentence")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
