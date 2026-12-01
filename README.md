# Tiny Checkers Engine (4 KB)

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — [tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201) on make.fun ($250).

`main.py` (3,418 bytes) is a bitboard negamax engine: alpha-beta + transposition
table + quiescence, PVS, PST evaluation with draw-awareness and king value
scaling in thin endgames. Fixed 12,000-node budget per move (cumulative over
iterative deepening), stdlib only, fully deterministic.

Practice trials (local env server + scorer): trial 0 Elo 1143, trial 1 Elo 1186
(source); compressed `main.py` trial 0 Elo 1114. Think time ~150 s of 360 s.
