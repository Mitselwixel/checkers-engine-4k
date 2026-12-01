# Build log

Rebuilt from scratch 1 Dec 2026 (post-opening) from BUILD_SPEC.md: bitboards,
negamax alpha-beta + TT + quiescence, PVS, PST eval, draw-awareness, king
value scales in thin endgames. Fixed 12,000-node cumulative budget per move.

Practice: trial 0 Elo 1143, trial 1 Elo 1186 (source); compressed main.py
trial 0 Elo 1114, think ~150 s of 360 s. main.py 3,418 bytes via kit compress.
