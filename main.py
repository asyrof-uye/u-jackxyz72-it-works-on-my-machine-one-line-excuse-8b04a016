#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes a single original excuse line (<= 200 characters) to
/output/entry.txt. Deterministic: no input, no network, no clock,
no randomness -- the same bytes every run.
"""

LINE = (
    "It works on my machine because the undocumented env var lives "
    "only on my laptop, and prod died at 3:04 a.m. while the CEO watched."
)
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
