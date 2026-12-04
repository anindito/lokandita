# Lembar tinjauan — DDP101 pertemuan 10

Sumber: `docs/soal/ddp101-pertemuan-10.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Matriks Berurutan (`matriks-berurutan`); Jumlah Semua Elemen (`jumlah-semua-elemen`); Jumlah Tiap Baris (`jumlah-tiap-baris`); Jumlah Tiap Kolom (`jumlah-tiap-kolom`); Elemen Terbesar (`elemen-terbesar-matriks`); Diagonal Utama (`diagonal-utama`); Hitung Kemunculan (`hitung-kemunculan`); Ambil Baris dan Kolom (`ambil-baris-kolom`)
- **Mudah:** Transpose (`transpose`); Jumlah Dua Matriks (`jumlah-dua-matriks`); Dua Diagonal (`dua-diagonal`); Posisi Elemen Terbesar (`posisi-terbesar`); Rata-rata Tiap Siswa (`rata-rata-siswa`); Cermin Mendatar (`cermin-mendatar`); Cari di Tabel (`cari-di-tabel`); Matriks Simetris (`matriks-simetris`)
- **Mudah-sedang:** Kali Dua Matriks (`kali-dua-matriks`); Putar 90 Derajat (`putar-90`); Jenis Matriks (`jenis-matriks`); Penjualan Toko (`penjualan-toko`); Denah Kursi (`denah-kursi`); Gedung Parkir (`gedung-parkir`)
- **Sedang:** Urutan Spiral (`urutan-spiral`); Titik Pelana (`titik-pelana`); Persegi Ajaib (`persegi-ajaib`); Tetangga Ranjau (`tetangga-ranjau`); Pemenang Tic-Tac-Toe (`pemenang-tic-tac-toe`); Satu Generasi (`satu-generasi`)
- **Sulit:** Hitung Pulau (`hitung-pulau`); Robot Penjelajah (`robot-penjelajah`); Periksa Sudoku (`periksa-sudoku`); Empat Sebaris (`empat-sebaris`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Matriks Berurutan (`matriks-berurutan`)

Array dua dimensi menyimpan data dalam **baris dan kolom**, seperti tabel. Deklarasi `int a[10][10];` menyediakan 10 baris × 10 kolom, dan `a[i][j]` adalah elemen di baris i, kolom j (keduanya dihitung dari 0).

Baca n dan m. Isi matriks n baris × m kolom dengan bilangan 1, 2, 3, … berurutan, **baris demi baris**, lalu cetak matriks itu: satu baris matriks per baris keluaran, antarbilangan dipisah satu spasi.

Contoh masukan:

```
2 3
```

Keluarannya:

```
1 2 3
4 5 6
```

**Masukan.** Satu baris berisi n dan m.

**Keluaran.** n baris, masing-masing m bilangan dipisah satu spasi.

**Batasan.** 1 ≤ n, m ≤ 10

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Ambil Baris dan Kolom (`ambil-baris-kolom`)

Baca sebuah matriks n × m, lalu dua bilangan b dan k. Di soal ini baris dan kolom **dinomori dari 1** (baris paling atas adalah baris 1), padahal indeks array mulai dari 0.

Cetak dua baris: seluruh elemen baris ke-b (dari kiri ke kanan), lalu seluruh elemen kolom ke-k (dari atas ke bawah). Antarbilangan dipisah satu spasi.

Contoh masukan:

```
2 3
1 2 3
4 5 6
2 3
```

Keluarannya:

```
4 5 6
3 6
```

**Masukan.** Baris pertama: n dan m. Lalu n baris, masing-masing berisi m bilangan bulat. Baris terakhir: b dan k.

**Keluaran.** Baris pertama: elemen baris ke-b. Baris kedua: elemen kolom ke-k.

**Batasan.** 1 ≤ n, m ≤ 10; tiap elemen antara −100 dan 100; 1 ≤ b ≤ n; 1 ≤ k ≤ m

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Transpose (`transpose`)

**Transpose** sebuah matriks diperoleh dengan menukar baris dan kolomnya: baris pertama menjadi kolom pertama, baris kedua menjadi kolom kedua, dan seterusnya. Elemen `a[i][j]` pindah ke `t[j][i]`. Transpose matriks n × m berukuran m × n.

Baca matriks n × m, simpan transposenya di array kedua, lalu cetak transpose itu.

Contoh masukan:

```
2 3
1 2 3
4 5 6
```

Keluarannya:

```
1 4
2 5
3 6
```

**Masukan.** Baris pertama: n dan m. Lalu n baris, masing-masing berisi m bilangan bulat.

**Keluaran.** m baris, masing-masing n bilangan dipisah satu spasi.

**Batasan.** 1 ≤ n, m ≤ 10; tiap elemen antara −100 dan 100

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Matriks Simetris (`matriks-simetris`)

Matriks persegi disebut **simetris** bila sama dengan transposenya: `a[i][j] == a[j][i]` untuk semua i dan j. Dengan kata lain, bagian di bawah diagonal utama adalah cerminan bagian di atasnya.

Baca matriks n × n dan cetak `simetris` atau `tidak simetris`.

Contoh masukan:

```
3
1 2 3
2 5 6
3 6 9
```

Keluarannya:

```
simetris
```

Matriks 2 × 2 dengan baris `1 2` dan `3 1` tidak simetris, karena 2 ≠ 3.

**Masukan.** Baris pertama: n. Lalu n baris, masing-masing berisi n bilangan bulat.

**Keluaran.** Satu baris: `simetris` atau `tidak simetris`.

**Batasan.** 1 ≤ n ≤ 10; tiap elemen antara 0 dan 15

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Kali Dua Matriks (`kali-dua-matriks`)

Matriks A berukuran n × m dapat dikalikan dengan matriks B berukuran m × p. Hasilnya matriks C berukuran n × p: elemen `c[i][j]` adalah jumlah hasil kali elemen **baris i dari A** dengan elemen **kolom j dari B**:

c[i][j] = a[i][0] × b[0][j] + a[i][1] × b[1][j] + … + a[i][m−1] × b[m−1][j]

Tulis fungsi `void kali(int a[][10], int b[][10], int c[][10], int n, int m, int p)` yang mengisi C. Pada parameter array dua dimensi, ukuran kolom (`[10]`) wajib ditulis; ukuran baris boleh dikosongkan.

Baca n, m, p, matriks A, lalu matriks B, dan cetak C.

Contoh masukan:

```
2 3 2
1 2 3
4 5 6
1 0
0 1
1 1
```

Keluarannya:

```
4 5
10 11
```

Misalnya c[0][0] = 1 × 1 + 2 × 0 + 3 × 1 = 4.

**Masukan.** Baris pertama: n, m, p. Lalu n baris berisi m bilangan (matriks A), disusul m baris berisi p bilangan (matriks B).

**Keluaran.** n baris, masing-masing p bilangan dipisah satu spasi: matriks A × B.

**Batasan.** 1 ≤ n, m, p ≤ 10; tiap elemen antara −9 dan 9

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Gedung Parkir (`gedung-parkir`)

Array boleh berdimensi lebih dari dua. Sebuah gedung parkir punya l lantai; tiap lantai adalah petak n baris × m kolom. Seluruhnya dapat disimpan di **array tiga dimensi** `int p[5][6][6];`, dengan `p[k][i][j]` = petak di lantai k, baris i, kolom j. Nilainya 1 bila petak itu terisi mobil dan 0 bila kosong.

Baca isi gedung lantai demi lantai (tiga perulangan bersarang). Cetak banyak mobil di tiap lantai dengan format `Lantai 1: 3`, lalu `Total: ` diikuti banyak mobil di seluruh gedung.

Contoh masukan:

```
2 2 3
1 0 1
0 0 1
1 1 1
0 1 0
```

Keluarannya:

```
Lantai 1: 3
Lantai 2: 4
Total: 7
```

**Masukan.** Baris pertama: l, n, m. Lalu untuk tiap lantai, n baris berisi m bilangan 0 atau 1.

**Keluaran.** l baris `Lantai k: banyak`, lalu satu baris `Total: banyak`.

**Batasan.** 1 ≤ l ≤ 5; 1 ≤ n, m ≤ 6

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Urutan Spiral (`urutan-spiral`)

Cetak semua elemen matriks n × m dalam **urutan spiral searah jarum jam**: mulai dari sudut kiri atas ke kanan sepanjang baris teratas, turun sepanjang kolom paling kanan, ke kiri sepanjang baris terbawah, naik sepanjang kolom paling kiri, lalu masuk ke lapisan berikutnya, sampai semua elemen tercetak tepat satu kali.

Petunjuk: simpan empat batas (atas, bawah, kiri, kanan) dan geser satu batas ke dalam setiap kali satu sisi selesai dicetak. Periksa matriks yang hanya punya satu baris atau satu kolom.

Contoh masukan:

```
3 4
1 2 3 4
5 6 7 8
9 10 11 12
```

Keluarannya:

```
1 2 3 4 8 12 11 10 9 5 6 7
```

**Masukan.** Baris pertama: n dan m. Lalu n baris, masing-masing berisi m bilangan bulat.

**Keluaran.** Satu baris: n × m bilangan dipisah satu spasi.

**Batasan.** 1 ≤ n, m ≤ 10; tiap elemen antara 0 dan 99

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Satu Generasi (`satu-generasi`)

*Game of Life* adalah simulasi di petak n × m. Tiap sel hidup (`#`) atau mati (`.`). Tetangga sebuah sel adalah sampai delapan sel di sekelilingnya (termasuk arah serong); sel di luar petak dianggap mati.

Dari satu generasi ke generasi berikutnya, **semua sel berubah serentak**:

- sel hidup dengan 2 atau 3 tetangga hidup tetap hidup;
- sel mati dengan tepat 3 tetangga hidup menjadi hidup;
- sel lainnya mati.

Baca satu generasi dan cetak generasi berikutnya. Karena perubahannya serentak, hasilnya harus ditulis ke **array kedua**; mengubah array asal sambil menghitung memberi jawaban yang salah.

Tulis fungsi `int tetangga(char p[][10], int n, int m, int b, int k)` yang menghitung tetangga hidup sel (b, k).

Contoh masukan:

```
3 3
.#.
.#.
.#.
```

Keluarannya:

```
...
###
...
```

**Masukan.** Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `#` atau `.` tanpa spasi.

**Keluaran.** n baris, masing-masing m karakter: generasi berikutnya.

**Batasan.** 1 ≤ n, m ≤ 10

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Hitung Pulau (`hitung-pulau`)

Sebuah peta berupa petak n × m: `#` adalah daratan dan `.` adalah laut. Dua petak daratan termasuk **pulau yang sama** bila bersebelahan atas, bawah, kiri, atau kanan (arah serong tidak dihitung), langsung atau lewat petak daratan lain.

Cetak banyak pulau, lalu di baris berikutnya luas pulau terluas (banyak petaknya); 0 bila tidak ada daratan.

Petunjuk: tulis fungsi rekursif `int luas(char p[][10], int n, int m, int b, int k)`. Bila (b, k) di luar peta atau bukan daratan, hasilnya 0. Bila daratan, **ubah petak itu menjadi laut** supaya tidak terhitung dua kali, lalu hasilnya 1 ditambah luas dari keempat tetangganya. Di `main`, setiap kali menemukan `#`, satu pulau baru ditemukan dan fungsi itu menenggelamkan seluruh pulaunya.

Contoh masukan:

```
4 5
##..#
#...#
..#..
.##.#
```

Keluarannya:

```
4
3
```

**Masukan.** Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `#` atau `.` tanpa spasi.

**Keluaran.** Baris pertama: banyak pulau. Baris kedua: luas pulau terluas.

**Batasan.** 1 ≤ n, m ≤ 10

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Empat Sebaris (`empat-sebaris`)

*Empat Sebaris* (Connect Four) dimainkan di papan tegak berukuran 6 baris × 7 kolom. Dua pemain bergantian menjatuhkan keping ke salah satu kolom; pemain 1 jalan lebih dulu. Keping **jatuh** sampai petak kosong paling bawah di kolom itu. Pemain yang lebih dulu punya **empat keping berurutan** — mendatar, tegak, atau serong — menang, dan permainan langsung berhenti.

Masukan berisi banyak langkah, lalu nomor kolom (1 sampai 7, dari kiri) tiap langkah. Jalankan langkah demi langkah. Begitu ada pemenang, langkah-langkah sesudahnya **tidak dijalankan**.

Cetak `Pemain 1 menang pada langkah 7` (nomor pemain dan nomor langkah yang membuatnya menang), atau `Belum ada pemenang` bila semua langkah habis tanpa pemenang. Lalu cetak papan pada saat itu: 6 baris × 7 karakter, baris teratas lebih dulu, `.` untuk petak kosong, `1` atau `2` untuk keping pemain.

Contoh masukan:

```
7
1 2 1 2 1 2 1
```

Keluarannya:

```
Pemain 1 menang pada langkah 7
.......
.......
1......
12.....
12.....
12.....
```

Untuk masukan `4` lalu `4 4 5 3`, keluarannya `Belum ada pemenang` diikuti papan yang dua baris terbawahnya `...2...` dan `..211..`.

**Masukan.** Baris pertama: banyak langkah. Baris kedua: nomor kolom tiap langkah.

**Keluaran.** Satu baris hasil, lalu 6 baris papan.

**Batasan.** Banyak langkah antara 1 dan 42; tidak pernah ada lebih dari 6 keping di satu kolom.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
