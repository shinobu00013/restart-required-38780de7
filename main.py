"""Restart Required to Update: the honest one-line popup.

Writes one fixed line to /output/entry.txt. Pure stdlib, no network,
no clock, no randomness: every run produces the identical byte.
"""

LINE = "Restart required to install updates \u2014 your unsaved 3-hour budget spreadsheet is about to vanish, and all this update does is change the loading spinner."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
