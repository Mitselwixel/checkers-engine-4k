# Build log — Tiny Checkers 4K v3

v2 eval (PST + king 130+(24-n)*2) with a faster search structure: tuple-sort ordering, no full move-gen at depth 0, combined PST/material tables. No futility pruning. Deterministic, 20,000 nodes/move, stdlib only.

Local practice (fixed-seed paired kit, compressed main.py): trial 0 Elo 1287 (3-19-2, think 242s), trial 1 Elo 1340 (6-13-5, think 218s); avg 1313.5 vs v2 paired avg 1277.5. Failed variants (sharp PST, king x3, futility): Elo ~1202-1220, not used.

main.py is 3,789 B, kit lzma compression of dev-v3c.py (kept uncommitted).
