# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ImRevoltexee/Makefun-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ImRevoltexee/Makefun-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in a single `main.py` (4,029 bytes, Python 3.13 standard
library only). It plays the house ladder through the env at
`MAKEFUN_ENV_URL`: `POST /game {}` serves the game in play and
`POST /move {"game": n, "move": "c3d4"}` plays a move.

## How it plays

- Negamax alpha-beta search with iterative deepening to a fixed budget of
  20,000 nodes per move — never a clock, so replays play the same moves.
- Capture quiescence: at the horizon it searches on through every forced
  capture until the position is quiet.
- Capture and promotion moves do not consume depth, so tactical lines are
  searched to their end.
- Transposition table, killer moves, and history ordering, with captures
  ordered by the captured piece.
- Evaluation: material (man 100, king 160), piece-square terms for
  advancement, centre control, and king centralisation, mobility for both
  sides, and extra weight on a material lead in the endgame.
- Full move generation for English draughts: compulsory captures,
  multi-jumps that must continue, men capturing forward only, and
  promotion ending the move. The 40-ply no-capture draw is honoured in
  the search.

## Size

`main.py` is the whole engine: 4,029 of the 4,096 bytes allowed. The
whole repository is under the 8,192-byte cap. MIT licensed; see LICENSE.
