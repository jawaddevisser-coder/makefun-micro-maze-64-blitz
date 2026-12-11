# Strategi: 64-Maze Blitz — solver maze tercepat (Python, stdlib-only)

## Tugas

`main.py` membaca satu batch maze dari `/input/<id>.in` dan menulis satu
jawaban per maze ke `/output/<id>.out`: jumlah langkah 4-arah terpendek dari
`S` ke `E`, atau `-1` bila tidak terjangkau. Batas: 1..64 maze per tes,
2..120 baris/kolom per maze, total sel per tes ≤ 250.000, tiap tes ≤ 0,75 detik
(wall, termasuk start Python). Skor: CPU time tercepat di antara yang lolos
semua hidden test.

## Jebakan spek yang dihindari

- Deskripsi bounty memberi contoh cek via stdin/stdout
  (`python3 main.py < sample.txt`), TAPI rules menegaskan grading memakai
  file: stdin ditutup, stdout tidak dibaca. Program yang hanya print jawaban
  mendapat nilai nol. `main.py` di sini memakai mode file bila ada berkas
  `.in` di `/input`, dan hanya memakai stdin/stdout sebagai fallback bila
  `/input` kosong — jadi kedua cara cek lolos.
- Grid dipad dengan satu lapis dinding di semua sisi, sehingga shift bit
  tidak pernah "membungkus" baris dan tidak perlu cek batas per sel.
- Jawaban adalah jumlah langkah (bukan jumlah sel di jalur): BFS level ke-d
  berarti jarak d; `S` yang bersebelahan dengan `E` dijawab 1 (dicek langsung
  via jarak Manhattan).
- Tidak ada jalan diagonal, tidak ada wrap, tidak ada batas 1.000 langkah.

## Metode utama: BFS bit-paralel

Satu maze = satu `int` Python (satu bit per sel, grid dipad, `W = C+2`):

- `open_mask`: bit 1 = sel terbuka (`.`, `S`, `E`), dibangun sekali per maze
  dari `int(bytes_ascii_01, 2)` — satu pemanggilan C untuk seluruh grid.
- Satu lapis BFS:
  `nxt = ((f<<1)|(f>>1)|(f<<W)|(f>>W)) & open_mask & ~vis`
  lalu `vis |= nxt; f = nxt`. Empat shift + tiga OR + dua AND, semuanya
  loop-C atas ~500 digit (grid 120x120). Bertemu bit `E` di lapis d berarti
  jawaban d. Frontier kosong berarti tidak terjangkau (-1).
- Ini eksak (BFS level-by-level biasa, hanya direpresentasikan sebagai bit),
  dan ~3x lebih cepat dari BFS sel-per-sel pada maze terbuka/padat:
  practice test 12,7 ms vs 38,8 ms (lokal, best-of-5, sudah termasuk parsing).

## Fallback: BFS sel-per-sel untuk maze koridor

Bit-paralel membayar satu langkah big-int selebar grid per lapis, sedangkan
BFS sel membayar per sel. Pada koridor 1-sel (serpentine, jawaban sampai
4.039) bit-paralel kalah telak: maze serpentine 120x120 butuh 27,7 ms secara
bit vs 2,7 ms secara sel. Karena itu ada dua pemicu peralihan, keduanya
menghitung ulang dari nol dengan BFS sel (grid datar `bytearray`, antrian
list + indeks head), jadi jawaban tetap eksak:

1. **Probe lapis 16**: bila frontier di lapis 16 hanya berisi ≤ 2 sel,
   maze itu koridor — langsung beralih ke BFS sel. Maze terbuka/padat
   punya frontier puluhan sel di lapis 16, jadi tidak tersentuh.
2. **Backstop anggaran lapis**: bila lapis ke-d melewati
   `limit = 30 * open_cells // digits`, beralih ke BFS sel. Anggaran ini
   adalah titik impas terukur antara biaya per lapis bit dan biaya per sel.

Hasil terukur (lokal, best-of-5, satu maze):

| maze | bit saja | hibrida (dipakai) | sel saja |
|---|---|---|---|
| open 120x120 (jawaban 238) | 1,28 ms | 1,23 ms | 5,90 ms |
| serpentine 120x120 (jawaban 7.140) | 27,68 ms | 2,82 ms | 2,66 ms |
| perfect maze 119x119 (jawaban 808) | 3,48 ms | 0,85 ms | 0,72 ms |
| rooms 120x120 (jawaban 234) | 1,28 ms | 1,23 ms | 5,01 ms |
| dense 120x120 p=0,45 (tak terjangkau) | 0,25 ms | 0,28 ms | 0,11 ms |

## Kenapa ini bisa mengalahkan pemimpin

Papan dev yang terlihat (10 Des 2026, dari profil publik make.fun):

- @sunny-fox, "Whole-Grid Bitboard BFS — One Big-Int Layer per Step": **20,3 ms**
- @9dasand, "Bit-parallel BFS maze solver": **25,5 ms**
- @arjo-jegek, "Bidirectional BFS maze solver": **55,2 ms**
- @crisp-coyote-57, "Maze Run-Graph Portal Solver": **430 ms**

Keduanya di depan memakai BFS bit-paralel murni (judulnya berkata begitu).
Entry ini memakai mesin yang sama untuk maze terbuka/padat — practice test
lokal 12,7 ms, setara dengan 20,3 ms mereka di grader — DITAMBAH fallback
koridor yang mereka tidak punya. Hidden test yang paling memberatkan
bit-paralel murni adalah f10 (39 maze serpentine/spiral, jawaban 170–4.039)
dan f11 (31 perfect/braided maze, jawaban 56–1.807): di situlah fallback
ini memangkas waktu beberapa kali lipat, sementara di tes terbuka/padat
entry ini seri dengan mereka. Skor final dihitung dari total CPU atas 12
hidden test, jadi keunggulan di f10/f11-lah yang menentukan tempat.

## Validasi

- 1.500 maze acak (2x2–120x120, densitas dinding 0–0,9) + 8 keluarga
  sintetis (open, dense, serpentine, perfect, rooms): semua jawaban sama
  dengan BFS referensi independen atas pasangan (baris, kolom).
- 3 contoh kit (`ex1-brief`, `ex2-edges`, `p1-practice`): semua cocok dengan
  `examples/reference/*.out`.
- Uji gaya grader: salinan entry read-only dijalankan sebagai `nobody` dari
  `cwd=/` dua kali ke output yang sama — keduanya exit 0, output
  byte-identical, cocok dengan referensi, file output mode 0644.
- Deterministik: tanpa acak, tanpa waktu, tanpa I/O selain input/output.
  Dua run selalu menulis byte yang sama.
