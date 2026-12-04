# Tiny Checkers 4K v4

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for [Tiny Checkers 01](https://make.fun/c/tiny-checkers-01-run-20261201) on make.fun.

Bitboard negamax with PVS, transposition table, quiescence through captures, two-slot killer + history move ordering, V3 advancement eval, king value scaling in thin endgames, and draw urgency. Deterministic: fixed 30,000-node budget per move (40,000 with 10 or fewer pieces), never the clock. Stdlib only, one file.

Local practice Elo ~1393 (paired trials vs v3c, 20 pairs @ 5000 nodes: +79.5 ± 110.5, W=11 D=27 L=2, no crash / illegal move / timeout; max move 4.67 s). No live score yet — NOT submitted.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py`

Size: `main.py` is 4,077 bytes (limit 4,096).
