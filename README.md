# Tiny Checkers 4K

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ffyhere-dot/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ffyhere-dot/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python for the
[Tiny Checkers](https://make.fun/bounty/tiny-checkers-01-run-20261201)
competition on make.fun: 8x8 English draughts, OpenSpiel rules, against a
house ladder from random up to depth-8 and node-budget engines.

## How it plays

`main.py` is the whole engine (4,086 bytes, standard library only). It talks
to the env at `MAKEFUN_ENV_URL` (`/game`, `/move`) and picks every move with:

- bitboards (32 dark squares in Python ints) and full legal-move generation:
  compulsory captures, multi-jumps, crowning ends the move
- alpha-beta with iterative deepening to a fixed 20,000-node budget per move
  (deterministic: no clock, no randomness, so a trial replays byte-for-byte)
- a transposition table, two killer moves per ply and a history table,
  cleared fresh for every move like the house engine does
- capture-extension quiescence: a leaf is never a position with a capture
  to make
- the house evaluation: man 100 / king 130, piece-square tables, and a
  trade term that rewards the side ahead as pieces come off

The 20,000-node budget keeps a 24-game trial inside the 360-second
thinking clock (about 240 seconds) while reaching depth 8-9 in the
middlegame.

## Practice results

Final engine, two practice instances: trial-0 Elo 761 (7W/11D/6L) and
trial-1 Elo 766 (6W/9D/9L) — about Elo 760-770 overall, all 24 games
finished inside the clock. The engine is verified correct move-by-move
against the house (move generation, evaluation and depth-8 scores all match
exactly); its remaining weakness is endgame horizon blunders in king
endgames, where long forced sequences outrun the search.

## How to run

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

## Repository

https://github.com/ffyhere-dot/tiny-checkers-4k

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=8j9hh36n&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
