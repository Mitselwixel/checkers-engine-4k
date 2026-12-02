# Build log — Tiny Checkers 4K v2

Bitboard negamax + PVS, transposition table, quiescence, killer/history ordering, king value scaling, draw urgency. Cumulative 20,000 nodes/move, deterministic, stdlib only.

Local practice (fresh kit, env server): compressed main.py trial 0 Elo 1296 (4-15-5, think 281s), trial 1 Elo 1273 (4-15-5, think 283s); readable source 1218/1306. No time losses; max 0.68s/move.

main.py is 3,522 B, kit lzma compression of dev-v2.py (kept uncommitted).
