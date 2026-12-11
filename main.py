#!/usr/bin/env python3
"""Write the honest one-line restart popup to /output/entry.txt.

Stdlib only, no network, no randomness, no clock: the same line every run.
"""
import os

LINE = (
    "Restart required to install updates. "
    "Your 40 unsaved tabs are closing for good. "
    "Don't panic - you haven't looked at 39 of them since last month."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
