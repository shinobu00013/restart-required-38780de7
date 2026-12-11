#!/usr/bin/env python3
"""Write the honest one-line restart popup to /output/entry.txt.

Stdlib only, no network, no randomness, no clock: the same line every run.
"""
import os

LINE = (
    "Restart required to install updates. "
    "Your 40 unsaved tabs will be closed forever. "
    "Relax - you were never going to read any of them anyway."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
