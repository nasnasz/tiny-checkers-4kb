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

## Local grade

Graded locally with the kit's `grade-local` (process driver, practice
trials). The packed entry scored Elo 1166 in a single trial, and its
replay reproduced the live run byte for byte, so the entry is
deterministic. The unpacked source averaged Elo 1140 over three trials
(90% CI 1027–1252). Against the house ladder it wins against depth-6
and loses against depth-8.
