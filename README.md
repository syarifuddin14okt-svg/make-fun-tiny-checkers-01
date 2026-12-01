# Tiny Checkers — 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/syarifuddin14okt-svg/make-fun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/syarifuddin14okt-svg/make-fun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for make.fun's
"The strongest checkers engine in 4 KB of Python, 1 December 2026"
bounty ($250, top 10 paid). It plays up to 24 games a trial against the
house ladder through the env at `MAKEFUN_ENV_URL`.

## Engine

- 32-square board, full move generation: compulsory captures, multi-jumps
  with the jumped pieces leaving the board at once, crowning ends the move.
- Negamax alpha-beta with a transposition table, killer-move and history
  ordering, capture-first move ordering, and quiescence through forced
  captures at the leaves.
- Iterative deepening (depths 2, 4, 6, 8, 10) under a fixed node budget
  (15,000 nodes a depth), never a clock, so a replay plays the same moves.
- Evaluation: material (man 100, king 168), advancement and centre
  bonuses for men, centralisation for kings, scaled up as pieces come
  off so a side ahead in material presses its edge.
- A lone legal move is played at once; if the search ever fails it falls
  back to a greedy capture-first choice.

## Run

    python3 -P -s main.py

with `MAKEFUN_ENV_URL` set to the trial env. `main.py` is the whole
engine: 3,801 bytes, Python 3.13 standard library only, no model calls.

## License

MIT — see LICENSE.
