# Lembar tinjauan — DDP101 pertemuan 11

Sumber: `docs/soal/ddp101-pertemuan-11.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Mengubah lewat Pointer (`ubah-lewat-pointer`); Dua Pointer, Satu Variabel (`dua-pointer-satu-variabel`); Pointer Pindah Sasaran (`pointer-pindah-sasaran`); Tukar lewat Pointer (`tukar-lewat-pointer`); Dua Nilai di Memori Dinamis (`dua-nilai-dinamis`); Array Seukuran Masukan (`balik-urutan-dinamis`); Menjumlah dengan *(p + i) (`jumlah-lewat-pointer`); Nolkan yang Lebih Besar (`nolkan-yang-besar`)
- **Mudah:** Jumlah Berjalan dengan p++ (`jumlah-berjalan`); Jarak Terkecil ke Terbesar (`jarak-min-maks`); Panjang Teks (`panjang-teks`); Pointer ke Pointer (`pointer-ke-pointer`); Menyambung Dua Array (`sambung-dua-array`); Menyaring Bilangan Genap (`saring-genap`); Menghitung Huruf (`hitung-huruf`); Membalik Sebagian Array (`balik-ruas`)
- **Mudah-sedang:** Membalik Teks (`balik-teks`); Menyalin Teks Berulang (`ulang-teks`); Mencari dan Mencoret (`cari-pertama`); Memangkas yang Terbesar (`pangkas-terbesar`); Array yang Tumbuh (`array-tumbuh`); Matriks Dinamis (`transpos-dinamis`)
- **Sedang:** Baris Bergerigi (`baris-bergerigi`); Segitiga Pascal Hemat Memori (`segitiga-pascal-dinamis`); Menyisip ke Array Terurut (`sisip-terurut`); Mencari Teks di Dalam Teks (`cari-teks`); Menukar Baris Tanpa Menyalin (`tukar-baris-matriks`); Mengurutkan Tanpa Memindahkan Data (`urut-lewat-pointer`)
- **Sulit:** Tumpukan yang Membesar Sendiri (`tumpukan-dinamis`); Antrean yang Membesar Sendiri (`antrean-dinamis`); Penyangga Teks (`penyangga-teks`); Menggabung Banyak Array Terurut (`gabung-banyak-array`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Mengubah lewat Pointer (`ubah-lewat-pointer`)

Pointer adalah variabel yang menyimpan **alamat** variabel lain. `int *p = &a;` membuat `p` menunjuk ke `a`, dan `*p` berarti "variabel yang ditunjuk `p`", yaitu `a` itu sendiri.

Baca a dan k. Buat pointer `p` yang menunjuk ke `a`. Lalu, **hanya lewat `*p`** (tanpa menulis `a`), tambahkan k ke a dan kalikan hasilnya dengan 2. Terakhir cetak `a`.

Untuk `5 3` keluarannya 16.

**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi a dan k.

**Keluaran.** Satu bilangan bulat: nilai a sesudah diubah.

**Batasan.** −100 ≤ a ≤ 100; 1 ≤ k ≤ 50

**Konsep yang wajib ada di kode mahasiswa.** `POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Nolkan yang Lebih Besar (`nolkan-yang-besar`)

Pointer berguna ketika program baru tahu **saat berjalan** variabel mana yang harus diubah.

Baca a dan b. Arahkan pointer `p` ke variabel yang nilainya lebih besar (ke `a` bila keduanya sama). Lalu jadikan variabel itu nol dengan `*p = 0;` dan cetak a dan b.

Untuk `7 12` keluarannya `7 0`. Untuk `5 5` keluarannya `0 5`.

**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi a dan b.

**Keluaran.** Satu baris: a dan b sesudah salah satunya dinolkan.

**Batasan.** 1 ≤ a, b ≤ 1000

**Konsep yang wajib ada di kode mahasiswa.** `POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Jumlah Berjalan dengan p++ (`jumlah-berjalan`)

Pointer ke elemen array bisa digeser: `p++` membuatnya menunjuk ke elemen berikutnya, dan `*(p - 1)` adalah elemen tepat sebelum yang ditunjuk. Sebuah array bisa dijelajahi tanpa indeks sama sekali:

`for (int *p = a; p < a + n; p++)`

Baca n bilangan. Ubah array itu **di tempat** sehingga setiap elemen berisi jumlah dirinya dan semua elemen sebelumnya, lalu cetak. Jelajahi array dengan pointer yang digeser, bukan dengan indeks.

Untuk `3 1 4 2` keluarannya `3 4 8 10`.

**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Satu baris: n jumlah berjalan.

**Batasan.** 1 ≤ n ≤ 30; tiap bilangan antara −50 dan 50

**Konsep yang wajib ada di kode mahasiswa.** `POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Membalik Sebagian Array (`balik-ruas`)

Dua pointer ke array yang sama juga boleh **dibandingkan**: `kiri < kanan` benar bila `kiri` menunjuk elemen yang lebih awal.

Baca n bilangan, lalu dua posisi L dan R (elemen pertama bernomor 1). Balik urutan elemen dari posisi L sampai R saja: arahkan pointer `kiri` ke elemen ke-L dan `kanan` ke elemen ke-R; selama `kiri < kanan`, tukar kedua elemen yang ditunjuk, lalu `kiri++` dan `kanan--`. Cetak seluruh array.

Untuk array `1 2 3 4 5 6` dengan L = 2 dan R = 5 keluarannya `1 5 4 3 2 6`.

**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: L dan R.

**Keluaran.** Satu baris: seluruh array sesudah ruas itu dibalik.

**Batasan.** 1 ≤ n ≤ 30; 1 ≤ L ≤ R ≤ n; tiap bilangan antara 1 dan 99

**Konsep yang wajib ada di kode mahasiswa.** `POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Membalik Teks (`balik-teks`)

Tulis fungsi `void balik(char *s)` yang membalik teks `s` **di tempat**, tanpa array kedua. Kali ini parameternya `char *`, bukan `const char *`, karena fungsi memang mengubah teksnya.

Caranya: pointer `kiri` mulai di huruf pertama; pointer `kanan` digeser sampai `'\0'` lalu mundur satu langkah sehingga menunjuk huruf terakhir. Selama `kiri < kanan`, tukar dua huruf yang ditunjuk dan dekatkan kedua pointer. Karakter `'\0'` tetap di tempatnya.

Baca satu kata ke `char kata[51]`, panggil `balik(kata)`, lalu cetak `kata`.

Untuk `kampus` keluarannya `supmak`.

**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai.

**Masukan.** Satu kata dari huruf kecil.

**Keluaran.** Satu baris: kata itu dibalik.

**Batasan.** Panjang kata 1 sampai 50 huruf.

**Konsep yang wajib ada di kode mahasiswa.** `POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Matriks Dinamis (`transpos-dinamis`)

Matriks yang ukurannya baru diketahui saat program berjalan bisa dibuat sebagai **array berisi pointer**: `int **m = new int *[b];` membuat b pointer, lalu tiap `m[i] = new int[k];` membuat satu baris berisi k bilangan. Setelah itu elemennya dipakai seperti biasa, `m[i][j]`.

Menghapusnya berurutan terbalik: `delete[] m[i]` untuk setiap baris, baru kemudian `delete[] m`.

Baca banyak baris b dan banyak kolom k, lalu isi matriksnya. Cetak **transposnya**: baris ke-j keluaran berisi kolom ke-j matriks, dari atas ke bawah.

Untuk matriks 2 × 3

```
1 2 3
4 5 6
```

keluarannya:

```
1 4
2 5
3 6
```

**Kode harus memakai `new` dan `delete`**: keluaran yang benar tanpa alokasi dinamis hanya mendapat setengah nilai.

**Masukan.** Baris pertama: b dan k. Lalu b baris, masing-masing k bilangan bulat.

**Keluaran.** k baris, masing-masing b bilangan.

**Batasan.** 1 ≤ b, k ≤ 6; tiap bilangan antara 0 dan 99

**Konsep yang wajib ada di kode mahasiswa.** `MEMORI_DINAMIS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Baris Bergerigi (`baris-bergerigi`)

Pada matriks yang dibuat sebagai array pointer, tiap baris dialokasikan sendiri-sendiri, jadi **panjang tiap baris boleh berbeda**. Susunan seperti ini disebut array bergerigi. Panjang tiap baris perlu dicatat di array dinamis lain.

Baca banyak baris b. Tiap baris masukan berisi panjang baris itu, k, diikuti k bilangan. Simpan semuanya, masing-masing baris dalam array dinamis yang panjangnya pas.

Lalu cetak baris-baris itu **dari yang terakhir ke yang pertama**. Tiap baris keluaran berisi bilangan-bilangannya, lalu `=`, lalu jumlahnya, semua dipisah satu spasi.

Untuk masukan

```
3
2 5 1
4 2 2 2 2
1 -7
```

keluarannya:

```
-7 = -7
2 2 2 2 = 8
5 1 = 6
```

**Kode harus memakai `new` dan `delete`**: keluaran yang benar tanpa alokasi dinamis hanya mendapat setengah nilai.

**Masukan.** Baris pertama: b. Lalu b baris: k diikuti k bilangan bulat.

**Keluaran.** b baris: isi tiap baris masukan mulai dari yang terakhir, diikuti `=` dan jumlahnya.

**Batasan.** 1 ≤ b ≤ 8; 1 ≤ k ≤ 6; tiap bilangan antara −20 dan 20

**Konsep yang wajib ada di kode mahasiswa.** `MEMORI_DINAMIS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Mengurutkan Tanpa Memindahkan Data (`urut-lewat-pointer`)

Kadang data tidak boleh dipindah-pindah, tetapi tetap perlu dilihat dalam keadaan terurut. Jalan keluarnya: yang diurutkan adalah **array berisi pointer** ke data itu.

Baca n bilangan ke array `a`. Buat array pointer `int *p[20]` dengan `p[i]` menunjuk ke `a[i]`. Urutkan **pointer-pointernya** dengan bubble sort berdasarkan nilai yang ditunjuk, dari kecil ke besar: dua pointer bertetangga ditukar hanya bila `*p[j] > *p[j + 1]` (jadi nilai yang sama tetap dalam urutan aslinya). Array `a` sendiri tidak diubah.

Cetak tiga baris: nilai-nilai `*p[i]`; indeks asal tiap nilai itu di `a`, yaitu `p[i] - a`; dan isi `a` yang tidak berubah.

Untuk `30 10 20 10 40` keluarannya:

```
10 10 20 30 40
1 3 2 0 4
30 10 20 10 40
```

**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Tiga baris: nilai terurut, indeks asalnya (dari 0), dan array semula.

**Batasan.** 1 ≤ n ≤ 20; tiap bilangan antara 1 dan 50

**Konsep yang wajib ada di kode mahasiswa.** `POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Tumpukan yang Membesar Sendiri (`tumpukan-dinamis`)

Tumpukan (*stack*) menyimpan bilangan seperti tumpukan piring: yang terakhir ditaruh adalah yang pertama diambil. Buat tumpukan bilangan bulat yang **mengurus tempatnya sendiri** dengan array dinamis.

Perintahnya:

- `push x` — taruh x di puncak. Tidak mencetak apa-apa, kecuali bila tumpukan harus membesar (lihat di bawah).
- `pop` — ambil bilangan di puncak dan cetak. Bila tumpukan kosong, cetak `kosong`.
- `puncak` — cetak bilangan di puncak tanpa mengambilnya. Bila tumpukan kosong, cetak `kosong`.

Aturan tempatnya: kapasitas awal 2. Bila ada `push` padahal banyak isi sama dengan kapasitas, buat array baru berkapasitas **dua kali** yang lama, salin isinya, `delete[]` array lama, cetak `kapasitas K` (K kapasitas baru), baru kemudian taruh x. Kapasitas tidak pernah mengecil.

Setelah semua perintah, cetak `sisa N` dengan N banyak bilangan yang masih ada, lalu hapus arraynya.

Untuk masukan

```
8
push 5
push 8
push 3
puncak
pop
pop
pop
pop
```

keluarannya:

```
kapasitas 4
3
3
8
5
kosong
sisa 0
```

**Kode harus memakai `new` dan `delete`**: keluaran yang benar tanpa alokasi dinamis hanya mendapat setengah nilai.

**Masukan.** Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.

**Keluaran.** Keluaran tiap perintah sesuai aturan di atas, lalu baris `sisa N`.

**Batasan.** 1 ≤ q ≤ 30; 1 ≤ x ≤ 99

**Konsep yang wajib ada di kode mahasiswa.** `MEMORI_DINAMIS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Menggabung Banyak Array Terurut (`gabung-banyak-array`)

Ada k daftar bilangan, masing-masing **sudah terurut naik** dan panjangnya boleh berbeda-beda. Gabungkan semuanya menjadi satu daftar terurut, lalu buat juga daftar tanpa bilangan kembar.

Tulis fungsi

`int *gabung(const int *a, int n, const int *b, int m)`

yang membuat array dinamis **baru** berukuran n + m berisi gabungan terurut dari dua array terurut, lalu mengembalikan pointernya. Cara menggabung: bandingkan elemen terdepan kedua array yang belum diambil, ambil yang lebih kecil, ulangi; lalu salin sisanya. Array yang dikembalikan menjadi tanggung jawab pemanggil untuk di-`delete[]`.

Di `main`: simpan k daftar itu sebagai array bergerigi (`int **`). Mulai dari hasil kosong, gabungkan daftar satu per satu ke hasil; setiap kali, array hasil yang lama dihapus dan diganti yang baru. Setelah itu buat satu array dinamis lagi, **tepat sebesar banyaknya nilai yang berbeda**, berisi hasil tanpa kembaran.

Cetak empat baris: banyak seluruh bilangan; hasil gabungan; banyak nilai yang berbeda; nilai-nilai berbeda itu.

Untuk masukan

```
3
3 1 4 9
2 4 4
1 -2
```

keluarannya:

```
6
-2 1 4 4 4 9
4
-2 1 4 9
```

Semua memori yang diminta dengan `new[]` harus dikembalikan.

**Kode harus memakai `new` dan `delete`**: keluaran yang benar tanpa alokasi dinamis hanya mendapat setengah nilai.

**Masukan.** Baris pertama: k. Lalu k baris: panjang daftar n, diikuti n bilangan bulat terurut naik.

**Keluaran.** Empat baris: banyak seluruh bilangan, gabungan terurut, banyak nilai berbeda, nilai-nilai berbeda terurut.

**Batasan.** 2 ≤ k ≤ 5; 1 ≤ n ≤ 8; tiap bilangan antara −20 dan 30

**Konsep yang wajib ada di kode mahasiswa.** `MEMORI_DINAMIS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
