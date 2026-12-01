# Tiny Checkers Engine — 4 KB of Python

A single-file checkers engine (OpenSpiel English draughts) for the
[make.fun](https://make.fun) bounty "The strongest checkers engine in
4 KB of Python" (`tiny-checkers-01-run-20261201`).

`main.py` is a packed entrypoint (see `makefun compress`): bitboard
move generation, PVS + transposition table + killers/history, LMR,
capture quiescence, aspiration windows, and a tapered material/PST/
mobility evaluation — all deterministic on fixed node budgets, stdlib
only, no model calls.

License: MIT (see LICENSE).
