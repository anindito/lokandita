# Lembar tinjauan — DDP101 pertemuan 12

Sumber: `docs/soal/ddp101-pertemuan-12.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Titik di Bidang (`titik-di-bidang`); Data Mahasiswa (`data-mahasiswa`); Luas dan Keliling (`luas-dan-keliling`); Jam Selesai Kuliah (`jam-selesai-kuliah`); Salinan Struct (`salinan-struct`); Siapa Lebih Tua (`siapa-lebih-tua`); Hari Berikutnya (`hari-berikutnya`); Total Harga Barang (`total-harga-barang`)
- **Mudah:** Jarak Dua Titik (`jarak-dua-titik`); Geser Titik (`geser-titik`); Detik ke Waktu (`detik-ke-waktu`); Nilai Tertinggi di Kelas (`nilai-tertinggi-kelas`); Rata-rata Kelas (`rata-rata-kelas`); Cari NIM (`cari-nim`); Status Pesanan (`status-pesanan`); Diskon lewat Pointer (`diskon-lewat-pointer`)
- **Mudah-sedang:** Pegawai Terlama (`pegawai-terlama`); Titik di Dalam Persegi Panjang (`titik-dalam-persegi-panjang`); Urut Harga (`urut-harga`); Titik Terjauh (`titik-terjauh`); Nilai Angka atau Huruf (`nilai-angka-atau-huruf`); Total Durasi (`total-durasi`)
- **Sedang:** Peringkat Kelas (`peringkat-kelas`); Hitung Pecahan (`hitung-pecahan`); Rekap Penjualan (`rekap-penjualan`); Kalkulator Postfix (`kalkulator-postfix`); Antrean Loket (`antrean-loket`); Jadwal Kuliah (`jadwal-kuliah`)
- **Sulit:** Inventaris Gudang (`inventaris-gudang`); Daftar Berantai (`daftar-berantai`); Pinjam Buku (`pinjam-buku`); Klasemen Liga (`klasemen-liga`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Titik di Bidang (`titik-di-bidang`)

Sebuah titik di bidang punya dua bilangan: x dan y. Dengan `struct`, keduanya bisa disimpan dalam **satu** variabel:

```
struct Titik {
    int x;
    int y;
};
```

Buat struct `Titik` seperti di atas, buat satu variabel bertipe `Titik`, isi `x` dan `y`-nya dari masukan (anggota dipakai dengan titik: `t.x`), lalu cetak dua baris: titik itu dalam bentuk `(x, y)`, dan jaraknya dari titik (0, 0) bila hanya boleh berjalan mendatar dan tegak, yaitu |x| + |y|.

Untuk `3 -4` keluarannya `(3, -4)` lalu `7`.

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi x dan y.

**Keluaran.** Baris pertama: `(x, y)`. Baris kedua: |x| + |y|.

**Batasan.** −100 ≤ x, y ≤ 100

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Total Harga Barang (`total-harga-barang`)

`typedef` memberi **nama lain** untuk tipe yang sudah ada, supaya kode lebih mudah dibaca. Setelah

```
typedef int Rupiah;
```

`Rupiah` bisa dipakai di mana saja `int` bisa dipakai, dan pembaca kode langsung tahu bahwa bilangan itu adalah uang.

Buat `typedef` di atas dan struct `Barang` dengan anggota `nama` (string, satu kata), `harga` (bertipe `Rupiah`) dan `jumlah` (int). Baca satu barang, hitung total harganya (harga × jumlah) dalam variabel bertipe `Rupiah`, lalu cetak `<nama> x <jumlah> = <total>`.

Untuk `pensil 2500 4` keluarannya `pensil x 4 = 10000`.

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Satu baris: nama, harga satuan, jumlah.

**Keluaran.** Satu baris: `<nama> x <jumlah> = <total>`.

**Batasan.** Nama satu kata; 500 ≤ harga ≤ 100000; 1 ≤ jumlah ≤ 100

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Jarak Dua Titik (`jarak-dua-titik`)

Struct bisa dikirim ke fungsi seperti variabel biasa. Fungsi menerima **salinan**-nya.

Buat struct `Titik` (anggota `x` dan `y`) dan dua fungsi:

- `int jarakKuadrat(Titik a, Titik b)` — kuadrat jarak lurus kedua titik: (selisih x)² + (selisih y)²;
- `int jarakManhattan(Titik a, Titik b)` — |selisih x| + |selisih y|.

Baca dua titik, lalu cetak hasil kedua fungsi itu.

Untuk masukan

```
1 2
4 6
```

keluarannya:

```
25
7
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Dua baris, masing-masing x dan y satu titik.

**Keluaran.** Dua baris: kuadrat jarak, lalu jarak Manhattan.

**Batasan.** −100 ≤ x, y ≤ 100

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Diskon lewat Pointer (`diskon-lewat-pointer`)

Pointer bisa menunjuk ke struct. Anggota struct yang ditunjuk dipakai dengan tanda panah: `p->harga` (sama artinya dengan `(*p).harga`).

Buat struct `Barang` dengan anggota `nama` (string, satu kata) dan `harga` (int), dan fungsi `void potong(Barang *b, int p)` yang mengurangi harga barang yang ditunjuk `b` sebesar p.

Baca dua barang, lalu p. Buat pointer `Barang *mahal` yang menunjuk ke barang yang **lebih mahal** (ke barang pertama bila harganya sama), dan potong harganya lewat pointer itu. Cetak kedua barang dalam urutan masukan.

Untuk masukan

```
buku 12000
tas 85000
5000
```

keluarannya:

```
buku 12000
tas 80000
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Dua baris berisi nama dan harga barang, lalu satu baris berisi p.

**Keluaran.** Dua baris: nama dan harga tiap barang setelah potongan.

**Batasan.** 5000 ≤ harga ≤ 100500; 500 ≤ p ≤ 5000

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Pegawai Terlama (`pegawai-terlama`)

Anggota sebuah struct boleh berupa struct lain (**struct bersarang**). Tanggal masuk kerja seorang pegawai adalah satu kesatuan — hari, bulan, tahun — jadi pantas dijadikan tipe sendiri. Buat tipe itu dengan `typedef`:

```
typedef struct {
    int hari;
    int bulan;
    int tahun;
} Tanggal;

struct Pegawai {
    string nama;
    Tanggal masuk;
};
```

Anggota di dalam anggota dipakai dengan dua titik: `p.masuk.tahun`.

Buat juga fungsi `bool lebihAwal(Tanggal a, Tanggal b)` yang benar bila tanggal a jatuh sebelum tanggal b. Baca n pegawai, lalu cetak:

1. nama pegawai yang masuk **paling awal** dan tanggalnya dalam bentuk `HH-BB-TTTT` (hari dan bulan dua digit); bila ada beberapa dengan tanggal yang sama, yang paling dulu muncul di masukan;
2. `Tahun yang sama: K`, dengan K banyak pegawai (termasuk dia) yang tahun masuknya sama dengan tahun masuk pegawai itu.

Untuk masukan

```
3
Andi 5 3 2019
Budi 17 11 2015
Citra 2 1 2015
```

keluarannya:

```
Citra 02-01-2015
Tahun yang sama: 2
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: nama, hari, bulan, tahun.

**Keluaran.** Dua baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 15; 1 ≤ hari ≤ 28; 1 ≤ bulan ≤ 12; 2005 ≤ tahun ≤ 2024; nama satu kata

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Total Durasi (`total-durasi`)

Seorang pelari mencatat lama tiap sesi latihannya sebagai jam, menit dan detik. Hitung lama seluruh latihannya.

Buat struct `Waktu` (anggota `jam`, `menit`, `detik`) dan fungsi `Waktu tambah(Waktu a, Waktu b)` yang mengembalikan jumlah dua durasi dengan menit dan detik yang sudah dirapikan (selalu 0–59). Mulai dari `Waktu total = {0, 0, 0};`, tambahkan setiap sesi dengan fungsi itu, lalu cetak total dalam bentuk `J:MM:SS` — jam apa adanya, menit dan detik dua digit.

Untuk masukan

```
2
1 50 40
0 20 30
```

keluarannya:

```
2:11:10
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris berisi jam, menit, detik satu sesi.

**Keluaran.** Satu baris: `J:MM:SS`.

**Batasan.** 1 ≤ n ≤ 20; 0 ≤ jam ≤ 5; 0 ≤ menit, detik ≤ 59

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Peringkat Kelas (`peringkat-kelas`)

Susun peringkat kelas: nilai **tertinggi** di atas. Mahasiswa yang nilainya sama diurutkan menurut **nama, sesuai abjad** (dua `string` bisa dibandingkan dengan `<`).

Buat struct `Mahasiswa` (anggota `nama` dan `nilai`) dan fungsi `bool lebihDulu(Mahasiswa a, Mahasiswa b)` yang benar bila a harus berada di atas b. Baca n mahasiswa, urutkan array of struct itu dengan pengurutan tulisan sendiri yang memakai fungsi tersebut, lalu cetak tiap mahasiswa dalam bentuk `<urutan>. <nama> <nilai>`. Semua nama berbeda dan diawali huruf besar.

Untuk masukan

```
4
Dewi 80
Andi 90
Citra 80
Budi 70
```

keluarannya:

```
1. Andi 90
2. Citra 80
3. Dewi 80
4. Budi 70
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris berisi nama dan nilai.

**Keluaran.** n baris: `<urutan>. <nama> <nilai>`, urutan mulai dari 1.

**Batasan.** 1 ≤ n ≤ 20; 50 ≤ nilai ≤ 100; nama satu kata, semuanya berbeda

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Jadwal Kuliah (`jadwal-kuliah`)

Susun jadwal kuliah seminggu dan periksa apakah ada yang bentrok. Satu jadwal punya nama mata kuliah, hari, waktu mulai dan waktu selesai — dua anggota terakhir itu sendiri struct:

```
typedef struct {
    int jam;
    int menit;
} Waktu;

enum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT };

struct Jadwal {
    string matkul;
    Hari hari;
    Waktu mulai;
    Waktu selesai;
};
```

Tiap baris masukan berisi nama mata kuliah (satu kata), kode hari (0 = Senin … 4 = Jumat), jam dan menit mulai, lalu lama kuliah dalam menit. Waktu selesai dihitung dari situ.

Urutkan jadwal menurut **hari**, lalu **waktu mulai**, lalu nama mata kuliah sesuai abjad, dan cetak tiap jadwal dalam bentuk `<Hari> JJ:MM-JJ:MM <matkul>` dengan nama hari `Senin`, `Selasa`, `Rabu`, `Kamis`, `Jumat`. Di baris terakhir cetak `Bentrok: K`, dengan K banyak **pasangan** jadwal yang bentrok: harinya sama dan waktunya bertumpang-tindih. Kuliah yang mulai tepat saat kuliah lain selesai tidak bentrok.

Untuk masukan

```
3
Kalkulus 0 9 0 100
Algoritma 0 7 30 100
Fisika 2 13 0 50
```

keluarannya:

```
Senin 07:30-09:10 Algoritma
Senin 09:00-10:40 Kalkulus
Rabu 13:00-13:50 Fisika
Bentrok: 1
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: nama mata kuliah, kode hari, jam mulai, menit mulai, lama (menit).

**Keluaran.** n baris jadwal terurut, lalu `Bentrok: K`.

**Batasan.** 1 ≤ n ≤ 10; mulai antara 07:00 dan 15:30; lama 50, 100 atau 150 menit; nama mata kuliah semuanya berbeda

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Inventaris Gudang (`inventaris-gudang`)

Buat pencatat isi gudang. Gudang mulai kosong dan paling banyak memuat 20 macam barang. Tiap barang disimpan dalam struct `Barang` dengan anggota `nama` (string, satu kata, huruf kecil) dan `stok` (int); seluruh gudang adalah array of struct ditambah satu pencacah banyak macam barang.

Perintahnya:

- `masuk <nama> <jumlah>` — stok barang itu bertambah. Bila barangnya belum pernah ada, ia ditambahkan ke array dulu dengan stok 0. Cetak `<nama>: <stok>` (stok sesudahnya).
- `keluar <nama> <jumlah>` — bila barang itu belum pernah ada: cetak `<nama> tidak ada`. Bila stoknya kurang dari jumlah: cetak `stok <nama> kurang` dan stok tidak berubah. Selain itu stok berkurang dan dicetak `<nama>: <stok>`.
- `cek <nama>` — cetak `<nama>: <stok>`, atau `<nama> tidak ada` bila belum pernah ada.

Barang yang stoknya habis **tetap tercatat** (stoknya 0), jadi `cek` tetap menemukannya.

Setelah semua perintah, cetak `Laporan:`, lalu semua barang yang stoknya lebih dari 0, **urut nama sesuai abjad**, dalam bentuk `<nama> <stok>`; lalu `Jenis: J` (banyak barang yang stoknya lebih dari 0) dan `Total: T` (jumlah seluruh stok).

Untuk masukan

```
7
masuk pensil 10
masuk buku 4
keluar pensil 3
keluar buku 9
keluar tinta 1
cek buku
keluar buku 4
```

keluarannya:

```
pensil: 10
buku: 4
pensil: 7
stok buku kurang
tinta tidak ada
buku: 4
buku: 0
Laporan:
pensil 7
Jenis: 1
Total: 7
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.

**Keluaran.** Satu baris untuk tiap perintah, lalu laporan seperti di atas.

**Batasan.** 1 ≤ q ≤ 30; 1 ≤ jumlah ≤ 20; paling banyak 20 macam barang

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Klasemen Liga (`klasemen-liga`)

Susun klasemen sebuah liga sepak bola kampus dari daftar hasil pertandingan.

Tiap tim disimpan dalam struct `Tim` dengan anggota `nama`, `tanding` (banyak pertandingan), `menang`, `seri`, `kalah`, `gol` (gol yang dicetak), `bobol` (gol yang diderita) dan `poin`. Banyak tim baru diketahui saat program berjalan, jadi buat array-nya dengan `new Tim[n]` dan kembalikan dengan `delete[]` di akhir.

Tiap hasil pertandingan ditulis `<timA> <golA> <golB> <timB>`. Menang bernilai 3 poin, seri 1 poin, kalah 0. Tulis fungsi `void catat(Tim *t, int golSendiri, int golLawan)` yang memperbarui satu tim lewat pointer (`t->poin`, …) dan panggil dua kali untuk tiap pertandingan.

Urutan klasemen, tulis sebagai fungsi `bool lebihDulu(Tim a, Tim b)`:

1. poin lebih banyak di atas;
2. bila sama: selisih gol (gol − bobol) lebih besar di atas;
3. bila masih sama: gol lebih banyak di atas;
4. bila masih sama: nama sesuai abjad.

Cetak tiap tim sebagai `<urutan>. <nama> <tanding> <menang>-<seri>-<kalah> <gol>:<bobol> <poin>`. Tim yang belum bertanding tetap dicetak.

Untuk masukan

```
3
Garuda
Elang
Camar
3
Garuda 2 1 Elang
Elang 0 0 Camar
Camar 1 3 Garuda
```

keluarannya:

```
1. Garuda 2 2-0-0 5:2 6
2. Elang 2 0-1-1 1:2 1
3. Camar 2 0-1-1 1:3 1
```

**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris nama tim (satu kata). Lalu m, dan m baris hasil pertandingan.

**Keluaran.** n baris klasemen.

**Batasan.** 2 ≤ n ≤ 6; 1 ≤ m ≤ 12; 0 ≤ gol ≤ 4; nama tim semuanya berbeda; dua tim boleh bertemu lebih dari sekali

**Konsep yang wajib ada di kode mahasiswa.** `STRUCT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
