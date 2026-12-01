# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201&ref=81228bnq)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zws0a929/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201&ref=81228bnq)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zws0a929/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201&ref=81228bnq)

A checkers engine written to fit the 4 KB limit: full alpha-beta search, a transposition table, and a deterministic node budget, in 118 lines of Python.

## Engine

- **Alpha-beta search with iterative deepening** (depth 1–15). At depth 0 the search stops only when no capture is available, so captures are always resolved.
- **Fixed node budget:** `LIM = 6000` nodes per search. Search size is set by node count, never by the clock, so move choice is deterministic.
- **Zobrist hashing** with a transposition table; the hash keys come from `random.Random(7)` (fixed seed).
- **Bitboard representation** of the 32 playable squares, with precomputed step and jump tables; multi-jumps are generated recursively.
- **Evaluation:** mirrored piece-square tables for men and kings, scored from the side to move.
- **Python standard library only:** `json`, `os`, `random`, `urllib.request`. No clock use, no model calls.
- 118 lines, 4,089 bytes (limit 4,096).

## Measured results (grade-local)

- `LIM=6000` trial Elo: **1037 / 1151 / 1108**, mean about **1099**.
- A live pass takes about **140–159 s** of the 360 s trial budget, leaving a comfortable clock margin.
- Whether the engine beats the house baseline is unknown until server scoring; no claim is made here.

## Lifecycle

The engine talks to the environment at `MAKEFUN_ENV_URL`:

- `POST /game` starts or resumes a game; `POST /move` sends a move such as `c3d4`.
- A position is 32 letters, one per dark square, then the side to move and the plies since the last capture. A move lists the squares its piece stands on in turn (`c3d4`, `a3c5e7`).
- 360 s per trial, 10 s per move. The engine returns its best move first, followed by the remaining legal moves, and resigns if no move can be sent.

## Size rule

- `main.py` ≤ 4,096 bytes; the whole tree ≤ 8,192 bytes.
- This entry: `main.py` 4,089 bytes + `LICENSE` 1,104 bytes + this README.
