# Tiny checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/iglurbae/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/iglurbae/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entered in [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun.

A checkers engine (8x8 English draughts, OpenSpiel dialect) in at most
4,096 bytes of Python 3.13, standard library only, for the make.fun
competition "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine. It plays through the env at
`MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and exits when the trial
is done.

How it plays (v3):

- Negamax alpha-beta search with PVS and iterative deepening to a
  fixed node budget per move, scaled only by piece count
  (deterministic: no clock, no randomness).
- Transposition table with mate-score adjustment, TT-move / capture /
  crowning / killer / history move ordering, late-move reductions,
  futility pruning, guarded null-move pruning, capture extensions,
  and capture quiescence that never stands pat when a capture is
  forced.
- Evaluation: material (man 100, king 150), piece-square terms for
  men (advancement, centre, back-rank guard, runaway men) and kings
  (centralisation), mobility, and material weighted more as pieces
  come off.
- The 40-plies-without-capture draw is scored inside the search.

MIT licensed (see LICENSE).
