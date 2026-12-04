# Lembar tinjauan — DDP101 pertemuan 9

Sumber: `docs/soal/ddp101-pertemuan-9.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Cetak Terbalik (`larik-terbalik`); Jumlah Semua Elemen (`jumlah-elemen`); Elemen ke-k (`elemen-ke-k`); Terkecil dan Posisinya (`terkecil-dan-posisinya`); Hitung Kemunculan (`hitung-kemunculan`); Kalikan Dua Semua Elemen (`kali-dua-elemen`); Panjang Kata, Dihitung Sendiri (`panjang-kata-manual`); Banyak Hari dari Bulan ke Bulan (`hari-antar-bulan`)
- **Mudah:** Di Atas Rata-Rata (`di-atas-rata-rata`); Terbesar Kedua (`terbesar-kedua`); Pencarian Berurutan (`cari-berurutan`); Rata-Rata Nilai (`rata-rata-larik`); Geser ke Kiri (`geser-kiri`); Dua Array yang Sama? (`larik-sama`); Frekuensi Mata Dadu (`frekuensi-dadu`); Fungsi Penjumlah Array (`fungsi-jumlah-larik`)
- **Mudah-sedang:** Balik Sebagian (`balik-sebagian`); Semua Posisi (`semua-posisi`); Sisipkan Elemen (`sisip-elemen`); Hapus Elemen (`hapus-elemen`); Bubble Sort (`urut-gelembung`); Runtun Terpanjang (`runtun-terpanjang`)
- **Sedang:** Selection Sort (`urut-seleksi`); Putar ke Kanan (`putar-kanan`); Gabung Dua Array Terurut (`gabung-terurut`); Jumlah Rentang (`jumlah-rentang`); Buang yang Kembar (`hapus-kembar`); Frekuensi Huruf (`frekuensi-huruf`)
- **Sulit:** Saringan Eratosthenes (`saringan-prima`); Elemen Mayoritas (`elemen-mayoritas`); Penjumlahan Bilangan Besar (`jumlah-bilangan-besar`); Median, Modus, dan Jangkauan (`median-dan-modus`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Cetak Terbalik (`larik-terbalik`)

Sebuah **array** menyimpan banyak nilai bertipe sama di bawah satu nama. `int a[100];` menyediakan 100 tempat bernomor `a[0]` sampai `a[99]`.

Baca n bilangan ke dalam array, lalu cetak semuanya **dari yang terakhir ke yang pertama**, dalam satu baris, dipisah satu spasi.

Untuk masukan `4` lalu `7 2 9 5`, keluarannya `5 9 2 7`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Satu baris: n bilangan itu dalam urutan terbalik.

**Batasan.** 1 ≤ n ≤ 100; tiap bilangan antara −1000 dan 1000.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Banyak Hari dari Bulan ke Bulan (`hari-antar-bulan`)

Array bisa langsung diisi saat dideklarasikan:

`int hari[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};`

Array itu berisi banyak hari tiap bulan pada tahun biasa (bukan kabisat): `hari[0]` untuk Januari, `hari[11]` untuk Desember.

Baca dua nomor bulan x dan y. Cetak banyak hari dari awal bulan x sampai akhir bulan y.

Contoh: `1 3` → 31 + 28 + 31 = 90; `2 2` → 28.

**Masukan.** Satu baris berisi x dan y.

**Keluaran.** Satu bilangan bulat: banyak hari dari bulan x sampai bulan y.

**Batasan.** 1 ≤ x ≤ y ≤ 12

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Di Atas Rata-Rata (`di-atas-rata-rata`)

Ada n nilai ujian. Berapa orang yang nilainya **lebih tinggi daripada rata-rata** kelas?

Rata-rata baru diketahui setelah semua nilai dibaca, jadi array ditelusuri dua kali: sekali untuk menjumlahkan, sekali lagi untuk membandingkan.

Agar tidak berurusan dengan pecahan, pakai perbandingan bilangan bulat: nilai x lebih tinggi daripada rata-rata bila x × n > jumlah semua nilai.

Untuk masukan `4` lalu `60 70 80 90`, rata-ratanya 75 dan keluarannya `2`.

**Masukan.** Baris pertama: n. Baris kedua: n nilai.

**Keluaran.** Satu bilangan bulat: banyak nilai yang lebih tinggi daripada rata-rata.

**Batasan.** 1 ≤ n ≤ 100; tiap nilai antara 0 dan 100.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Fungsi Penjumlah Array (`fungsi-jumlah-larik`)

Array bisa dikirim ke fungsi. Parameternya ditulis `int a[]`, dan karena fungsi tidak tahu panjang array, banyak elemennya dikirim sebagai parameter tersendiri. Kata `const` menandai bahwa fungsi tidak mengubah isi array.

Tulis fungsi `int jumlah(const int a[], int n)` yang mengembalikan jumlah n elemen pertama array.

Regu A dan regu B masing-masing mengumpulkan poin; banyak anggotanya boleh berbeda. Baca poin kedua regu, lalu panggil fungsi itu dua kali. Cetak jumlah poin regu A, jumlah poin regu B, lalu regu yang jumlahnya lebih besar: `A`, `B`, atau `Seri` bila sama.

Untuk masukan `3`, `10 20 30`, `2`, `25 40`, keluarannya:

```
60
65
B
```

**Masukan.** Baris pertama: n. Baris kedua: n poin regu A. Baris ketiga: m. Baris keempat: m poin regu B.

**Keluaran.** Tiga baris: jumlah poin A, jumlah poin B, lalu `A`, `B`, atau `Seri`.

**Batasan.** 1 ≤ n, m ≤ 100; tiap poin antara 0 dan 100.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Balik Sebagian (`balik-sebagian`)

Array yang dikirim ke fungsi **tidak disalin**: perubahan yang dibuat fungsi pada `a[i]` terlihat oleh pemanggilnya.

Tulis fungsi `void balik(int a[], int kiri, int kanan)` yang membalik urutan elemen dari indeks `kiri` sampai indeks `kanan`, di tempat: tukar elemen paling kiri dengan paling kanan, lalu maju ke tengah. Jangan memakai array kedua.

Baca array, lalu dua posisi x dan y (dihitung dari 1). Balik bagian dari posisi x sampai posisi y, lalu cetak seluruh array.

Untuk masukan `6`, `1 2 3 4 5 6`, `2 5`, keluarannya `1 5 4 3 2 6`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: x dan y.

**Keluaran.** Satu baris: isi array setelah bagian itu dibalik.

**Batasan.** 1 ≤ x ≤ y ≤ n ≤ 100; tiap bilangan antara 1 dan 99.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Runtun Terpanjang (`runtun-terpanjang`)

Sebuah **runtun** adalah deretan elemen bersebelahan yang nilainya sama. Pada `1 1 2 2 2 3 3` ada tiga runtun: dua buah 1, tiga buah 2, dan dua buah 3.

Baca n bilangan ke dalam array dan cari runtun yang paling panjang. Cetak tiga bilangan: nilai runtun itu, panjangnya, dan posisi elemen pertamanya (dihitung dari 1). Kalau ada beberapa runtun terpanjang, pilih yang paling kiri.

Contoh: `7` lalu `1 1 2 2 2 3 3` → `2 3 3`; `4` lalu `3 1 2 1` → `3 1 1`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Satu baris: nilai, panjang, dan posisi awal runtun terpanjang.

**Batasan.** 1 ≤ n ≤ 100; tiap bilangan antara 1 dan 3.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Selection Sort (`urut-seleksi`)

**Selection sort** mengurutkan array dengan cara memilih. Pada langkah pertama, cari bilangan terkecil di seluruh array dan tukar dengan elemen pertama. Pada langkah kedua, cari yang terkecil mulai dari elemen kedua dan tukar dengan elemen kedua. Begitu seterusnya; seluruhnya ada n − 1 langkah.

Kalau bilangan terkecil muncul lebih dari sekali, ambil yang paling kiri. Kalau bilangan terkecil sudah berada di tempatnya, tidak ada pertukaran pada langkah itu.

Urutkan array dari kecil ke besar dengan cara itu. **Cetak isi array setiap selesai satu langkah** (n − 1 baris), lalu satu baris `Pertukaran: k`, dengan k banyak pertukaran yang benar-benar dilakukan.

Tulis fungsi `int indeksTerkecil(const int a[], int dari, int n)` yang mengembalikan indeks bilangan terkecil di antara `a[dari]` sampai `a[n-1]`, dan fungsi `void cetak(const int a[], int n)`.

Untuk masukan `4` lalu `5 1 4 2`, keluarannya:

```
1 5 4 2
1 2 4 5
1 2 4 5
Pertukaran: 2
```

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** n − 1 baris isi array setelah tiap langkah, lalu satu baris `Pertukaran: k`.

**Batasan.** 2 ≤ n ≤ 20; tiap bilangan antara 1 dan 30.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Frekuensi Huruf (`frekuensi-huruf`)

Baca satu kata dari huruf kecil ke dalam array karakter `char kata[101];`. Hitung berapa kali tiap huruf muncul.

Pakai array penghitung `int hitung[26] = {0};`. Huruf `'a'` dihitung di `hitung[0]`, `'b'` di `hitung[1]`, dan seterusnya: indeks sebuah huruf adalah `huruf - 'a'`.

Untuk setiap huruf **yang muncul**, menurut urutan abjad, cetak satu baris `huruf: banyak`. Sesudah itu cetak `Terbanyak: h`, dengan h huruf yang paling sering muncul; kalau ada beberapa, pilih yang paling awal menurut abjad.

Untuk masukan `banana`, keluarannya:

```
a: 3
b: 1
n: 2
Terbanyak: a
```

**Masukan.** Satu kata dari huruf kecil.

**Keluaran.** Satu baris `huruf: banyak` untuk tiap huruf yang muncul, lalu satu baris `Terbanyak: h`.

**Batasan.** Panjang kata 1 sampai 100 huruf.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Saringan Eratosthenes (`saringan-prima`)

**Saringan Eratosthenes** adalah cara kuno untuk menemukan semua bilangan prima sampai n tanpa satu pun pembagian.

Tulis semua bilangan dari 2 sampai n. Mulai dari 2: bilangan itu prima, maka coret semua kelipatannya yang lebih besar (4, 6, 8, …). Pindah ke bilangan berikutnya yang belum dicoret, yaitu 3: ia prima, coret kelipatannya (6, 9, 12, …). Ulangi terus. Bilangan yang tidak pernah dicoret adalah bilangan prima.

Di program, "daftar bilangan" itu adalah sebuah array penanda, misalnya `bool dicoret[1001];`, dan indeksnya adalah bilangan itu sendiri.

Baca n. Cetak banyak bilangan prima yang tidak lebih dari n, lalu bilangan-bilangan prima itu dari kecil ke besar dalam satu baris, dipisah satu spasi.

Untuk masukan `20`, keluarannya:

```
8
2 3 5 7 11 13 17 19
```

**Masukan.** Satu bilangan bulat n.

**Keluaran.** Baris pertama: banyak bilangan prima ≤ n. Baris kedua: bilangan-bilangan prima itu.

**Batasan.** 2 ≤ n ≤ 1000

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Median, Modus, dan Jangkauan (`median-dan-modus`)

Tiga ukuran statistik menjadi mudah dihitung setelah data **diurutkan**:

- **Median**: nilai tengah. Kalau banyak data ganjil, median adalah data yang tepat di tengah. Kalau genap, median adalah rata-rata dua data di tengah.
- **Modus**: nilai yang paling sering muncul. Kalau ada beberapa, ambil yang terkecil.
- **Jangkauan**: data terbesar dikurangi data terkecil.

Baca n bilangan ke dalam array dan urutkan dari kecil ke besar dengan algoritma pengurutan yang kamu tulis sendiri, di dalam fungsi `void urutkan(int a[], int n)`. Lalu cetak empat baris: data terurut (dipisah satu spasi), `Median: m`, `Modus: d`, dan `Jangkauan: j`.

Median dicetak dengan **tepat satu angka di belakang koma**; angka itu selalu 0 atau 5.

Untuk masukan `6` lalu `7 3 9 3 5 8`, keluarannya:

```
3 3 5 7 8 9
Median: 6.0
Modus: 3
Jangkauan: 6
```

Untuk masukan `4` lalu `8 1 2 5`, keluarannya:

```
1 2 5 8
Median: 3.5
Modus: 1
Jangkauan: 7
```

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Empat baris: data terurut, `Median: m`, `Modus: d`, `Jangkauan: j`.

**Batasan.** 1 ≤ n ≤ 100; tiap bilangan antara 0 dan 100.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
