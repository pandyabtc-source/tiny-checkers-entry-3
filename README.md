[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/pandyabtc-source/tiny-checkers-entry-3/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/pandyabtc-source/tiny-checkers-entry-3/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Adept Checkers

A checkers engine in a single Python file, standard library only.

- Moves: compulsory captures, complete multi-jump sequences, and a
  man that reaches the far rank crowns and stops there.
- Search: iterative-deepening alpha-beta with principal-variation
  search under a fixed node budget (25,000 nodes a move, depth
  cap 12). No clock and no randomness, so a replay always
  produces the same moves.
- Transposition table, killer-move ordering, capture-only search
  extension at the leaves, a draw-aware leaf evaluation, and a
  material plus piece-square evaluation (man 100, king 300) with
  a nonlinear advancement table.

It plays a whole gauntlet through the env at MAKEFUN_ENV_URL:
POST /game serves the game in play, POST /move plays a move.

## Engine design

Board: a flat list of 32 squares, 0 empty,
1/2 black man/king, 3/4 white man/king;
step and jump geometry precomputed. Captures
are compulsory; a recursive walker emits every
full multi-jump chain, and crowning stops it.

Search: iterative deepening to depth 12 over
alpha-beta with principal-variation search:
first move full window, rest null window;
re-search only on a fail high. A transposition
table keyed by board bytes, side and no-capture
count stores depth, score, bound and best move;
one killer slot per ply boosts quiet cutoffs.

Leaves use a capture-only quiescence search.
Evaluation is a piece-square sum: man 100 plus
a nonlinear advancement table, file centrality
and a guard bonus; king 300 plus row and file
centrality. Quiet leaves are scaled by
(80 - nc) / 80, so a lead decays as a draw
nears and must be converted.

Budget: a fixed 25,000 nodes a move, no clock,
no randomness; an aborted iteration keeps the
last finished best move; replays are exact.
The driver polls POST /game at MAKEFUN_ENV_URL
and answers your_move via POST /move.
Engine: 4,079 of 4,096 bytes.
