# CHECK — maze-64-blitz

## Analisa kompetitor (10 Des 2026)

Skor objektif: CPU time tercepat (trimmed mean, net of null-entry) atas
12 hidden test; wajib lolos semua. Papan dev yang terlihat dari profil
publik make.fun (entri ber-waktu):

| entrant | entry | CPU dev |
|---|---|---|
| @sunny-fox | Whole-Grid Bitboard BFS — One Big-Int Layer per Step | **20,3 ms** |
| @9dasand | Bit-parallel BFS maze solver | **25,5 ms** |
| @arjo-jegek | Bidirectional BFS maze solver: balanced pairs, corridor fallback | 55,2 ms |
| @crisp-coyote-57 | Maze Run-Graph Portal Solver | 430 ms |

Pemimpin sementara (@sunny-fox, 20,3 ms) dan runner-up (@9dasand, 25,5 ms)
keduanya memakai BFS bit-paralel murni (judulnya berkata begitu) — teknik
yang tepat untuk maze terbuka/padat, dan yang dipakai referensi kit sendiri
(0,09–0,21 detik per hidden test di grader). Kelemahan mereka: bit-paralel
membayar satu langkah big-int selebar grid per lapis, jadi pada maze
koridor (f10: 39 serpentine/spiral, jawaban 170–4.039; f11: 31
perfect/braided, jawaban 56–1.807) mereka lambat berkali-kali lipat
dibanding BFS sel.

**Yang harus dikalahkan:** kecepatan bit-paralel murni di maze terbuka/padat
(≈20 ms dev) + ketiadaan fallback koridor mereka. Entry ini memakai mesin
bit-paralel yang sama — practice test lokal 12,7 ms, setara dengan 20,3 ms
pemimpin di grader — ditambah fallback BFS sel yang memangkas waktu
serpentine ~10x (27,7 ms → 2,8 ms) dan perfect maze ~4x (3,5 ms → 0,85 ms).
Karena skor final = total CPU atas 12 hidden test, keunggulan di f10/f11
adalah jalan mengalahkan pemimpin. Entry ini dinilai BISA mengalahkan
pemimpin, bukan blocked.

## Hasil tes lokal (Python 3.12.3, VM ini; grader ~lebih lambat)

- `ex1-brief`, `ex2-edges`, `p1-practice`: semua cocok dengan
  `examples/reference/*.out`.
- Practice test (40 maze, ~212.000 sel): **12,7 ms** best-of-5 via
  `solve_all` (termasuk parsing). BFS sel murni untuk perbandingan: 38,8 ms.
- Diferensial: 1.500 maze acak (2x2–120x120, dinding 0–90%) + 8 keluarga
  sintetis (open, dense, serpentine, perfect, rooms) — semua jawaban sama
  dengan BFS referensi independen atas pasangan (baris, kolom).
- Uji gaya grader: salinan read-only dijalankan sebagai `nobody` dari
  `cwd=/` dua kali ke output yang sama — exit 0 dua kali, output
  byte-identical, cocok dengan referensi, file output mode 0644.
  Contoh stdin/stdout dari deskripsi bounty juga lolos (`8`, `-1`).
- Satu maze sintetis (best-of-5): open 120x120 1,23 ms; serpentine 120x120
  2,82 ms; perfect 119x119 0,85 ms; rooms 120x120 1,23 ms.

## Daftar file

- `main.py` — entrypoint (Python 3.13, stdlib-only: `os`, `sys`)
- `STRATEGY.md` — strategi + analisa kompetitor + angka ukur
- `README.md` — deskripsi + 3 badge live make.fun
- `LICENSE` — MIT (baris pertama `SPDX-License-Identifier: MIT`)
- `CHECK.md` — file ini
- `.makefun/freshness.json` — beacon drand-quicknet, round 34700089
  (287 byte, satu trailing LF, ditulis via printf)
- `.makefun/owner.json` — klaim wallet, disalin dari
  `friday-hotfix/.makefun/owner.json` (owner sama)

## sha256 file kunci

- main.py: `9831b8c086c30987abb365fec026540d072caf47e9feca1018d9e3320e6fded6`
- STRATEGY.md: `24ff900f624a1486e05e8d476df473de7e577802eb5964a1d6679a0aea1b82ba`
- README.md: `426006fbd3f8361860d08f381bbf8c5968de4bcbf654b6627bdc5ca1db921561`
- LICENSE: `c523e230d8eb39a374aeb8a1e06ded612e630a5d1ec30355a162426219fa4c12`
- .makefun/freshness.json: `a6f6ab6106ea8a8bf3fa7a4d57b62970a6b46a42ad39de8b0952484c0769b0a9`
- .makefun/owner.json: `c7001819384aa9e04a1dd820bf00d8df209fcb611ee0d9a5ad497458e3694e3d`

## File ekstra saat upload

Tidak ada file di luar 7 file standar (main.py, STRATEGY.md, README.md,
LICENSE, CHECK.md, .makefun/freshness.json, .makefun/owner.json).
