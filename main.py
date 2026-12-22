#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM begging for a refill."""
import os

TEXT = (
    "Dani, 3pm. Your mug here: empty 6 hours, 4 stain rings deep. "
    "The stapler just offered me water. Refill my coffee before I say yes to him."
)


def main() -> None:
    assert "\n" not in TEXT
    assert 1 <= len(TEXT) < 160, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(f"{len(TEXT)} chars -> {out}")
    print(TEXT)


if __name__ == "__main__":
    main()
