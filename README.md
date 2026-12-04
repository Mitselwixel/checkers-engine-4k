# Tiny Checkers 4K v4

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201) [![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Mitselwixel/checkers-engine-4k/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python — an entry for [Tiny Checkers 01](https://make.fun/c/tiny-checkers-01-run-20261201) on make.fun.

Bitboard negamax with PVS, transposition table, quiescence through captures, two-slot killer + history move ordering, V3 advancement eval, king value scaling in thin endgames, draw urgency, and a 10-line opening book (46 prefix positions) built at import. Deterministic: fixed 30,000-node budget per move (40,000 with 10 or fewer pieces), never the clock. Stdlib only, one file.

Local practice Elo ~1402 (paired trials vs v3c, 20 pairs @ 5000 nodes: +88.7 ± 111.2, W=12 D=26 L=2, no crash / illegal move / timeout; max move 6.71 s wall under heavy VM load). No live score yet — NOT submitted.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py`

Size: `main.py` is 4,063 bytes (limit 4,096).

## Compared candidates (same harness, 20 pairs @ 5000 nodes vs v3c, local 1313.5)

| Candidate | Content | W-D-L | Elo diff vs v3c | Implied |
|---|---|---|---|---|
| w2-1 (v4 before) | Hybrid A, no book | 11-27-2 | +79.5 ± 110.5 | 1393 |
| w3-1 | Hybrid B (book 8) | — | −26.1 | 1287 |
| **w3-2 (this)** | **Hybrid A + book 10** | **12-26-2** | **+88.7 ± 111.2** | **1402** |

w3-2 is the highest point estimate, but only +9.2 over w2-1 — inside noise, and the seeds differ (6000 vs 5000), so the book's own Elo effect is unproven. What is proven: the book is legal 100% (60/60 replay, dict 46 entries, gencheck 200/200), active in ~11.5% of sampled openings from the start position, and outside the book the engine behaves identically to w2-1 (differential tests 0 mismatch).
