# Restart Required to Update: The Honest One-Line Popup

![Bounty](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)
![Rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/shinobu00013/restart-required-38780de7/rank.svg)
![Reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/shinobu00013/restart-required-38780de7/reward.svg)

Entry for the [Restart Required to Update: The Honest One-Line Popup](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7) bounty on make.fun.

## The line

One honest popup line: the restart is mandatory, the unsaved work is a
three-hour budget spreadsheet that is about to vanish, and the update
itself only changes the loading spinner. No tabs, no browser — the pain
is a spreadsheet nobody saved, which is exactly the kind of loss a
forced restart actually causes.

## How it works

`main.py` (Python 3.13, standard library only) writes the single line to
`/output/entry.txt`: exactly one line, 1–199 characters, no trailing
newline, fully deterministic — two runs produce byte-identical output.

## Verified

- Syntax check passes; program runs with exit code 0.
- Output is exactly one line within the 1–199 character gate, no trailing
  newline, UTF-8, and byte-identical across two runs.

## License

MIT — see [LICENSE](LICENSE).
