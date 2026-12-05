# Build log — Tiny Checkers 4K v5 (5 Dec 2026)

## Repack origin

v4 was w3-2 (commit 34a1584, 4063 B, +88.7 ± 111.2, implied 1402).
Gelombang 4 (10 builder, 5 Des 06:20–08:53 WIB) membatalkannya: w4-1
mengonfirmasi w3-2 80 game segar dan mendapat +21.7 ± 76.3 (s7002 +43.7,
s8002 0.0) — 1402 adalah keberuntungan seed; w4-2 membuktikan opening
book menambah 0 Elo (ablasi twin: w2-6 vs kembarannya sendiri tanpa book,
hasil 40 game IDENTIK, +0.0 ± 0.0). Commit ini mengemas ulang v5 dengan
**w2-1** (builder w2-1, gelombang 2): engine yang terkonfirmasi paling
solid di seluruh sprint.

## Why w2-1 (repack rationale)

- Konfirmasi paling solid: +70.4 ± 77.7 selama 80 game @5000 di 3 seed
  independen (+79.5/+61.4/+79.5) — CI tersempit di sprint; stabil, tidak
  pernah runtuh seperti w1-6 (+26.1 → +8.7) atau w3-2 (+88.7 → +21.7).
- BASE diturunkan 30000 → 20000 (verdict waktu w4-3): saat terbebani,
  BASE 30000 max move 18.10 dtk (35% langkah >5 dtk) vs 10.38 dtk di
  20000; saat sepi keduanya ~1 dtk. Budget 30000 membeli risiko ekor
  tanpa imbalan Elo terukur (w3-7: keunggulan @5000 hilang di budget
  penuh). Perubahan satu karakter (3e4 → 2e4); ukuran tetap 4077 B;
  semua pengukuran harness @5000 tidak terpengaruh (harness meng-override
  BASE via --nodes).
- Null-move pruning w4-6 (+88.7 ± 111.2, gabungan 60 game +82.6 ± 90.4)
  adalah sinyal baru terbaik gelombang 4, tapi TIDAK dilipat ke v5 —
  kombinasi tanpa ukur sudah gagal sebelumnya (w3-1 Hibrida D: −26.1).
  Ia memimpin daftar gelombang 5: gabung dengan w2-1 lalu konfirmasi
  80 game.

## Local harness (verified, `harness.py`)

- w2-1 vs v3c, 20 pasang @5000, seed 7001/8001 (w3-9): W=23 D=50 L=7,
  skor 0.600, Elo diff vs v3c **+70.4 ± 77.7** (95% CI), implied
  **1384 [1306–1462]**.
- No crash / illegal move / timeout dalam 80 game.
- Honest note: CI masih mencakup 0 — gain atas v3c belum terbukti
  secara statistik bahkan pada 80 game.

## Wave 4 summary (10/10, 5 Des 2026)

- w4-1 konfirmasi w3-2 80 game: +21.7 ± 76.3 → 1335 (1402 runtuh).
- w4-2 ukur ulang book: 0 Elo (ablasi twin +0.0 ± 0.0; rotasi −35.1,
  noise). Premis "w2-1 = search sama" ternyata salah (implementasi
  berbeda) — selisih A−B −95.7 adalah engine-vs-engine, bukan nilai book.
- w4-3 timing BASE: turunkan ke 20000 (lihat atas). Kontensi mengalikan
  waktu ~10×; angka max move 7–12 dtk gelombang lama sebagian besar
  artefak kontensi (di VM sepi max move cuma 0.37 dtk @5000).
- w4-4 LMR +43.7 (noise; mekanisme nyata, +0.42 ply); w4-5 aspiration
  −26.1 (noise); w4-6 null-move +88.7 (sinyal baru terbaik, belum
  terbukti); w4-7 futility +61.4 (tak terbedakan dari basis w2-4);
  w4-8 IID +34.9 (terpicu 0× — mati); w4-9 counter-move +8.7 (noise);
  w4-10 ekstensi qsearch −17.4 (noise, biaya ~1 ply).
- Tidak ada kandidat terbukti di atas v3c di luar noise; tidak ada submit.

## Size

`main.py` = **4,077 bytes** (limit 4,096; slack 19 B). Single file, stdlib
only, deterministic (fixed node budget, no clock).

## Status

Committed 5 Dec 2026 as v5 (repack dari v4 w3-2 ke w2-1 + BASE 20000),
NOT submitted to make.fun: local 1384 masih ~266 di bawah garis submit
(local ≥1650; server top-10 ≈ 1610+, rank 1 = 1640). Quota live 2/5
terpakai, 3 tersisa — tidak dipakai spekulatif.
