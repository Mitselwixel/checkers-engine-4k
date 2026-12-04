# Build log — Tiny Checkers 4K v4 (5 Dec 2026)

## Champion origin

v4 packages the w2-1 hybrid (gelombang 2 builder w2-1, `HIBRIDA A`): w1-1
search structure + eval V3 advancement table from w1-2 + full move ordering
(two killer slots + history, cap 300) + bounded transposition table
(cleared above 150,000 entries per move). `main()`/`parse()`/`post()` and
`gen()`/`apply()` unchanged from v3c; golf paid for the ordering bytes
(-112 B golf vs +102 B ordering/TT-cap).

No w3 hybrid report existed when packaging started (w3-1/w3-2 folders
absent), and a re-check right before commit found none either — w2-1
remains the strongest measured candidate, so it is packaged as-is.

## Local harness (verified, `harness.py`, seed 5000)

- Command: `python3 harness.py --cand w2-1/engine.py --ref v3c --pairs 20 --nodes 5000 --seed 5000`
- Result: W=11 D=27 L=2, score 0.613, Elo diff vs v3c **+79.5 ± 110.5** (95% CI)
- Implied absolute (v3c local 1313.5): **1393 [1283..1504]**
- Checks: `py_compile` OK, `--gencheck` 200/200, `apply()` 1572 random moves
  0 mismatch vs ref, `choose()` legal on 21 random positions.
- No crash / illegal move / timeout in 40 games; max move time 4.67 s.
- Honest note: CI still covers 0 — the gain over v3c is not statistically
  proven; the point estimate is the highest of the sprint so far
  (w1-1 T3 +70.4, w1-2 +34.9, w1-6 +26.1).

## Size

`main.py` = **4,077 bytes** (limit 4,096; slack 19 B). Single file, stdlib
only, deterministic (fixed node budget, no clock).

## Status

Committed 5 Dec 2026, NOT submitted to make.fun: local 1393 is far below
the submit line (local ≥1650; server top-10 ≈ 1610+, rank 1 = 1640).
Quota live 2/5 used, 3 left — not spent speculatively.
