# Tiny Checkers Engine — 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nasnasz/tiny-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nasnasz/tiny-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A single-file checkers engine (OpenSpiel English draughts) for the
[make.fun](https://make.fun) bounty "The strongest checkers engine in
4 KB of Python" (`tiny-checkers-01-run-20261201`).

`main.py` is a packed entrypoint (see `makefun compress`): bitboard
move generation, PVS + transposition table + killers/history, LMR,
capture quiescence, aspiration windows, and a tapered material/PST/
mobility evaluation — all deterministic on fixed node budgets, stdlib
only, no model calls.

License: MIT (see LICENSE).
