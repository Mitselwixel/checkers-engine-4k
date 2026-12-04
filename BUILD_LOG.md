# Build log — Tiny Checkers 4K v4, repack w3-2 (5 Dec 2026)

## Repack origin

v4 was first packaged with w2-1 (commit a5c7194d, 4077 B, +79.5 ± 110.5,
implied 1393). After packaging, gelombang-3 results landed: w3-1 −26.1
(1287), w3-2 +88.7 ± 111.2 (implied 1402, 4063 B, W12 D26 L2). This commit
repacks v4 with the new champion **w3-2** (builder w3-2, gelombang 3):
w2-1 hybrid search + 10-line opening book from w2-6, golfed to fit
4096 B with search/eval/ordering semantics identical to w2-1.

## Why w3-2 (repack rationale)

- Highest point estimate of the three measured candidates (+88.7 vs
  +79.5 w2-1, −26.1 w3-1), even though the +9.2 gap to w2-1 is inside
  noise (±111) and the seeds differ (6000 vs 5000).
- Extra reason beyond the point estimate: the book is **active 100% of
  the time from the start position** in server games (every server game
  starts from the initial position, and the book covers its first moves;
  sampled hit rate 11.5% of random openings, all book moves instant).
- Proven, not claimed: gencheck 200/200 vs ref, book replay 60/60
  legal, dict 46 prefix entries, `choose()` follows the book on 60/60
  prefixes, differential tests vs w2-1 0 mismatch (ev/apply/parse/search
  depth 3/5/7, order, choose outside book). Outside the book the engine
  IS w2-1.
- Known weakness (inherited from w2-6 line choice): L10 ends −113 for
  Black by static eval; it only fires if the opponent plays d6c5 after
  a3b4, and L9 (b6a5) is preferred on the shared prefix — small real risk.

## Local harness (verified, `harness.py`, seed 6000)

- Command: `python3 harness.py --cand w3-2/engine.py --ref v3c --pairs 20 --nodes 5000 --seed 6000`
- Result: W=12 D=26 L=2, score 0.625, Elo diff vs v3c **+88.7 ± 111.2** (95% CI)
- Implied absolute (v3c local 1313.5): **1402 [1291..1513]**
- By color: Black W7 D13 L0 (unbeaten); White W5 D13 L2.
- No crash / illegal move / timeout in 40 games; max move time 6.71 s
  (wall clock under extreme VM load, load up to 17.27 — not a clean
  server-speed measurement, but no timeout >30 s).
- Honest note: CI still covers 0 — the gain over v3c is not statistically
  proven; the book's own Elo effect is unproven (different seed from w2-1).

## Size

`main.py` = **4,063 bytes** (limit 4,096; slack 33 B). Single file, stdlib
only, deterministic (fixed node budget, no clock).

## Status

Committed 5 Dec 2026 as a repack of v4, NOT submitted to make.fun: local
1402 is still ~248 below the submit line (local ≥1650; server top-10
≈ 1610+, rank 1 = 1640). Quota live 2/5 used, 3 left — not spent
speculatively.
