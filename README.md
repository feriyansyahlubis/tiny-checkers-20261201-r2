# Tiny Checkers — Bitboard PVS Engine (4 KB)

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/feriyansyahlubis/tiny-checkers-20261201-r2/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/feriyansyahlubis/tiny-checkers-20261201-r2/reward.svg)](https://make.fun)

A checkers engine (English draughts, OpenSpiel dialect) in one `main.py`
under 4,096 bytes, Python 3.13 standard library only. No clock, no
randomness: a fixed node budget per move, so replays are identical.

Design: 32-square bitboards, negamax with alpha-beta + PVS, transposition
table, history move ordering, quiescence through forced captures, eval
material (man 100, king 130) + piece-square + trade term. Iterative
deepening to depth 16 under a fixed per-move node budget.

Protocol: reads the position from the env at `MAKEFUN_ENV_URL`
(`POST /game`, `/move`, `/resign`), plays the whole gauntlet trial.

Local practice (kit env + official scorer): trial-3 Elo 1137, trial-4
Elo 1123 (v2; v1 measured Elo 999 on trial-3). Move generator verified
against the env's `legal_moves`: 102 positions, 0 mismatches.

License: MIT, see LICENSE.
