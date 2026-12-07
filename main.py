#!/usr/bin/env python3
"""Three Stars — my cat's honest review of me, in one line.

Writes the single-sentence entry to /output/entry.txt. Stdlib only.
"""
import os

LINE = (
    "Warm lap, slow can-opener, doors inexplicably closed, laptop bed "
    "confiscated nightly: three stars, would nap on again."
)


def main():
    # Gate: one line, at most 120 characters.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
