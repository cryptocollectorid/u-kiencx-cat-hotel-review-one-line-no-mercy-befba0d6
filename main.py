#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line (160 characters or fewer), the funniest one-line hotel
review a cat would leave for its human, to /output/entry.txt.
"""

import os

LINE = (
    "One star: the bed was mine until checkout, the minibar had no tuna, "
    "and the human snored through my 3 a.m. zoomies. Zero tuna. "
    "Would not return."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line is {len(line)} characters"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
