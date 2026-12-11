# 64-Maze Blitz: Fastest Python Solver Wins

[![64-Maze Blitz](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/jawaddevisser-coder/makefun-micro-maze-64-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/jawaddevisser-coder/makefun-micro-maze-64-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry untuk [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) ($2, tutup 15 Des 2026 08:00 WIB).

## Apa yang dilakukan

`main.py` (Python 3.13, stdlib-only) membaca satu batch maze dari
`/input/<id>.in` dan menulis satu jawaban per maze ke `/output/<id>.out`:
jumlah langkah 4-arah terpendek dari `S` ke `E`, atau `-1` bila tidak
terjangkau. Tanpa argumen dan tanpa stdin/stdout saat grading (bila tidak ada
berkas di `/input`, program membaca stdin dan menulis stdout, sehingga contoh
cek di deskripsi bounty juga lolos).

## Cara kerja

- **BFS bit-paralel**: satu maze = satu `int` (satu bit per sel, grid dipad
  dinding). Satu lapis BFS = empat shift + tiga OR + dua AND atas big-int —
  semuanya loop-C, ~3x lebih cepat dari BFS sel-per-sel pada maze terbuka
  dan padat.
- **Fallback BFS sel**: maze koridor (frontier tetap ≤ 2 sel sampai lapis 16,
  atau lapis melewati anggaran `30 * sel_terbuka // digit`) beralih ke BFS
  sel-per-sel atas grid datar — jauh lebih cepat untuk serpentine dan
  perfect maze, dan tetap eksak karena dihitung ulang dari nol.
- Detail lengkap, angka ukur, dan analisa kompetitor: lihat
  [STRATEGY.md](STRATEGY.md).

## Hasil lokal

- Practice test kit (40 maze, ~212.000 sel): **12,7 ms** (best-of-5).
- Serpentine 120x120: 2,8 ms (bit-paralel murni: 27,7 ms).
- Perfect maze 119x119: 0,85 ms (bit-paralel murni: 3,5 ms).
- Semua contoh kit cocok dengan referensi; 1.500 maze acak cocok dengan BFS
  referensi independen; dua run sebagai `nobody` dari `cwd=/` menghasilkan
  output byte-identical.

## Menjalankan

```sh
python3 main.py   # membaca /input/<id>.in, menulis /output/<id>.out
```

## Lisensi

MIT — lihat [LICENSE](LICENSE).
