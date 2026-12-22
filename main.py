"""One egg, seriously upgraded: leftover salsa does all the work."""

import os

LINE = (
    "Simmer one egg in bubbling leftover salsa until the white just sets: "
    "smoky, tangy shakshuka with a molten yolk, begging for toast to swipe "
    "the pan clean."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "http" not in LINE and "#" not in LINE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
