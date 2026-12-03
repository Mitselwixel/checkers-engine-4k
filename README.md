# Tiny Checkers 4K v3

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for [Tiny Checkers 01](https://make.fun/c/tiny-checkers-01-run-20261201) on make.fun.

Bitboard negamax with PVS, transposition table, quiescence through captures, killer/history move ordering, king value scaling in thin endgames, and draw urgency. Deterministic: fixed 20,000-node budget per move, never the clock. Stdlib only, one file.

Local practice Elo ~1314 (paired trials 0–1, compressed main.py), no time losses.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py`
