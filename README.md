# Tiny Checkers 4K v5

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for [Tiny Checkers 01](https://make.fun/c/tiny-checkers-01-run-20261201) on make.fun.

Bitboard negamax with PVS, transposition table, quiescence through captures, two-slot killer + history move ordering, V3 advancement eval, king value scaling in thin endgames, draw urgency. Deterministic: fixed 20,000-node budget per move (30,000 with 10 or fewer pieces), never the clock. Stdlib only, one file.

Local practice Elo ~1384 (paired trials vs v3c, 80 games @ 5000 nodes across 3 seeds: +70.4 ± 77.7, W=23 D=50 L=7, no crash / illegal move / timeout). No live score yet — NOT submitted.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py`

Size: `main.py` is 4,077 bytes (limit 4,096).

## Compared candidates (same harness, 20 pairs @ 5000 nodes vs v3c, local 1313.5)

| Candidate | Content | W-D-L | Elo diff vs v3c | Implied |
|---|---|---|---|---|
| **w2-1 (this, 80 games)** | **Hybrid A, BASE 20000** | **23-50-7** | **+70.4 ± 77.7** | **1384** |
| w3-2 (v4 before) | Hybrid A + book 10 | 12-26-2 | +88.7 ± 111.2 | 1402 |
| w4-6 | Null-move pruning | 14-22-4 | +88.7 ± 111.2 | 1402 |
| w4-7 | Futility pruning | 13-21-6 | +61.4 ± 109.4 | 1375 |
| w4-4 | LMR | 10-25-5 | +43.7 ± 108.5 | 1357 |

Why v5 is w2-1, not w3-2: wave-4 confirmation (w4-1) showed w3-2's 1402 collapsing to +21.7 ± 76.3 on 80 fresh games (s7002 +43.7, s8002 0.0), while w2-1 is stable across 3 seeds (+79.5/+61.4/+79.5). Wave-4 book measurement (w4-2) proved the book adds 0 Elo (twin ablation: identical results, +0.0 ± 0.0). BASE lowered 30000 → 20000 (w4-3): the 30000 budget buys tail risk (max move 18.1 s under load) with no proven Elo benefit; 20000 is safer and the @5000 measurements are unaffected (harness overrides BASE).
