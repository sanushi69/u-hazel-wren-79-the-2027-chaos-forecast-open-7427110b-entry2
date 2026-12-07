#!/usr/bin/env python3
"""Entry for The 2027 Chaos Forecast Open (entry 2).

Writes a single forecast line of at most 140 characters to
/output/entry.txt: the 2027 economic crisis told through one
photographable scene -- the dawn eviction, furniture on the kerb.
"""

import os

FORECAST = (
    "In 2027 the eviction text lands at 3 a.m., and by dawn "
    "the whole street's sofas are on the kerb."
)


def main() -> None:
    line = FORECAST.strip()
    if not line or len(line) > 140:
        raise ValueError(f"forecast must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
