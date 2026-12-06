[![Competition](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/duyplus2022/hot-take-claude-md-linter/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/duyplus2022/hot-take-claude-md-linter/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

# Hot Take

A Make.fun program/v1 entry. `main.py` (Python 3.13, standard library only)
writes one fixed line to `/output/entry.txt`:

> Every rule you put in CLAUDE.md instead of a linter is a build check you
> downgraded into polite English so an AI coding agent can forget it by turn
> twelve.

The program self-checks that the line is a single line of 1–199 characters,
creates `/output` if needed, and falls back to a local `./output` directory
when `/output` is not writable. Running it twice produces byte-identical
output.
