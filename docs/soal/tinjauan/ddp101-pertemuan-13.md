# Lembar tinjauan — DDP101 pertemuan 13

Sumber: `docs/soal/ddp101-pertemuan-13.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Kelas Persegi Panjang (`luas-persegi-panjang`); Perkenalan Mahasiswa (`kartu-mahasiswa`); Dua Persegi (`dua-persegi`); Pencacah (`pencacah`); Durasi (`durasi`); Titik yang Berpindah (`titik-pindah`); Lulus atau Tidak (`lulus-ujian`); Dua Dompet (`dua-dompet`)
- **Mudah:** Umur yang Dijaga (`setter-umur`); Rekening Sederhana (`rekening-sederhana`); Mana yang Lebih Luas (`lebih-luas`); Jarak Dua Titik (`jarak-dua-titik`); Jam yang Maju (`jam-maju`); Nilai Huruf (`nilai-huruf`); Laporan Kotak (`laporan-kotak`); Skor Dua Tim (`skor-dua-tim`)
- **Mudah-sedang:** Tangki Bensin (`tangki-bensin`); Nilai Tertinggi di Kelas (`nilai-tertinggi`); Pecahan Paling Sederhana (`pecahan-sederhana`); Menjumlahkan Dua Lama Waktu (`tambah-waktu`); Setter yang Menolak (`setter-produk`); Titik Terjauh dari Rumah (`titik-terjauh`)
- **Sedang:** Rekening dengan Riwayat (`rekening-riwayat`); Kelas Tumpukan (`tumpukan`); Antrean Loket (`antrean-loket`); Transfer Antarrekening (`transfer-rekening`); Inventaris Toko (`inventaris-toko`); Stopwatch (`stopwatch`)
- **Sulit:** Papan Tic-Tac-Toe (`papan-tic-tac-toe`); Kalkulator Pecahan (`kalkulator-pecahan`); Perpustakaan Mini (`perpustakaan-mini`); Kelas Polinom (`polinom`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Kelas Persegi Panjang (`luas-persegi-panjang`)

Sebuah **kelas** (*class*) adalah cetakan: ia menyebut data apa yang dimiliki sebuah benda (**atribut**) dan apa yang bisa dilakukannya (**metode**). Benda yang dibuat dari cetakan itu disebut **objek**.

Tulis kelas `PersegiPanjang` dengan dua atribut `public` bertipe `int`, yaitu `panjang` dan `lebar`, serta dua metode:

- `int luas()` — panjang × lebar;
- `int keliling()` — 2 × (panjang + lebar).

Di `main`, buat satu objek dengan `PersegiPanjang p;`, isi `p.panjang` dan `p.lebar` dari masukan, lalu cetak hasil `p.luas()` dan `p.keliling()`.

Untuk masukan `4 3` keluarannya:

```
Luas: 12
Keliling: 14
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Satu baris: panjang dan lebar.

**Keluaran.** Dua baris: `Luas: ` diikuti luasnya, lalu `Keliling: ` diikuti kelilingnya.

**Batasan.** 1 ≤ panjang, lebar ≤ 1000

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Dua Dompet (`dua-dompet`)

Ani dan Beni masing-masing punya dompet. Ani memberi sejumlah uang kepada Beni.

Tulis kelas `Dompet` dengan atribut `public` `int uang` serta metode `void masuk(int x)` (uang bertambah x) dan `void keluar(int x)` (uang berkurang x). Buat dua objek dompet. Pemberian uang dilakukan dengan memanggil `keluar` pada dompet pertama dan `masuk` pada dompet kedua.

Untuk masukan `50 20 15` (isi dompet pertama, isi dompet kedua, uang yang diberikan) keluarannya:

```
Dompet 1: 35
Dompet 2: 35
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Satu baris: isi dompet pertama, isi dompet kedua, dan x, uang yang diberikan dompet pertama kepada dompet kedua.

**Keluaran.** Dua baris: `Dompet 1: ` dan `Dompet 2: `, masing-masing diikuti isinya sesudah pemberian.

**Batasan.** 0 ≤ isi tiap dompet ≤ 100000; 0 ≤ x ≤ isi dompet pertama.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Umur yang Dijaga (`setter-umur`)

Atribut `public` bisa diisi apa saja dari luar, termasuk nilai yang tidak masuk akal seperti umur −4. Atribut **`private`** hanya bisa disentuh oleh metode kelasnya sendiri, sehingga kelas itu bisa **menjaga** datanya.

Tulis kelas `Orang` dengan atribut `private` `int umur` dan dua metode `public`:

- `void setUmur(int u)` — mengisi umur dengan u **hanya bila 0 ≤ u ≤ 120**; nilai lain diabaikan dan umur lama dipertahankan;
- `int getUmur() const` — mengembalikan umur.

Kata `const` di belakang metode berarti metode itu tidak mengubah objeknya.

Mula-mula umur diisi dengan nilai awal (selalu sah). Lalu ada n percobaan mengubah umur; sesudah tiap percobaan cetak umur saat itu.

Contoh: umur awal 20, lalu percobaan 21, −4, 130, 22 → keluarannya 21, 21, 21, 22 (satu per baris).

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: umur awal. Baris kedua: n. Lalu n baris, masing-masing satu nilai yang dicoba.

**Keluaran.** n baris: umur sesudah tiap percobaan.

**Batasan.** 0 ≤ umur awal ≤ 120; 1 ≤ n ≤ 10; nilai yang dicoba antara −50 dan 200.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Skor Dua Tim (`skor-dua-tim`)

Dua tim basket bertanding. Setiap kali sebuah tim mencetak angka, papan skor mencatat nama tim dan poinnya (1, 2 atau 3).

Tulis kelas `Tim` dengan atribut `private` `nama` dan `skor`, serta metode `public`:

- `void atur(string n)` — mengisi nama dan menjadikan skor 0;
- `void tambah(int poin)`;
- `string getNama() const` dan `int getSkor() const`.

Buat dua objek tim, proses semua catatan, lalu cetak nama dan skor kedua tim (urut seperti di masukan) dan pemenangnya. Bila skornya sama, cetak `Seri`.

Contoh masukan:

```
Elang Macan
4
Elang 2
Macan 3
Elang 2
Elang 1
```

Keluarannya:

```
Elang 5
Macan 3
Pemenang: Elang
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: nama kedua tim (masing-masing satu kata, berbeda). Baris kedua: n. Lalu n baris berisi nama tim dan poinnya.

**Keluaran.** Tiga baris: nama dan skor tim pertama, nama dan skor tim kedua, lalu `Pemenang: <nama>` atau `Seri`.

**Batasan.** 1 ≤ n ≤ 20; tiap poin 1, 2 atau 3.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Tangki Bensin (`tangki-bensin`)

Sebuah mobil menghabiskan **1 liter bensin tiap 10 km**. Tangkinya punya kapasitas tertentu.

Tulis kelas `Mobil` dengan atribut `private` `kapasitas` dan `bensin` (keduanya dalam liter), serta metode `public`:

- `void atur(int k, int b)` — mengisi kapasitas dan bensin awal;
- `int isiBensin(int liter)` — mengisi tangki, tetapi tidak melebihi kapasitas; mengembalikan banyak liter yang **benar-benar masuk**;
- `bool jalan(int km)` — bila bensin cukup untuk jarak itu, bensin berkurang dan metode mengembalikan `true`; bila tidak cukup, mobil tidak berangkat sama sekali, bensin tidak berubah, dan metode mengembalikan `false`;
- `int getBensin() const`.

Jalankan n perintah. Untuk `isi x` cetak `Masuk <y> liter` (y = yang benar-benar masuk). Untuk `jalan k` cetak `Jalan <k> km` atau `Bensin kurang`. Di akhir cetak sisa bensin dan total jarak yang ditempuh; total jarak dihitung oleh program di `main`.

Contoh masukan:

```
40 10
4
jalan 150
isi 50
jalan 150
jalan 300
```

Keluarannya:

```
Bensin kurang
Masuk 30 liter
Jalan 150 km
Bensin kurang
Sisa: 25 liter
Jarak: 150 km
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: kapasitas tangki dan bensin awal. Baris kedua: n. Lalu n baris berisi `isi x` (x liter) atau `jalan k` (k km).

**Keluaran.** Satu baris untuk tiap perintah, lalu `Sisa: <bensin> liter` dan `Jarak: <total> km`.

**Batasan.** 10 ≤ kapasitas ≤ 100; 0 ≤ bensin awal ≤ kapasitas; 1 ≤ n ≤ 12; 1 ≤ x ≤ 100; k kelipatan 10, 10 ≤ k ≤ 1000.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Titik Terjauh dari Rumah (`titik-terjauh`)

Titik pertama di masukan adalah rumah. Titik-titik berikutnya adalah tempat yang ingin dikunjungi. Tempat mana yang paling jauh dari rumah?

Jarak dihitung seperti berjalan di kota berpetak: |x₁ − x₂| + |y₁ − y₂|.

Tulis kelas `Titik` dengan atribut `private` `x` dan `y`, serta metode `public` `void atur(int xBaru, int yBaru)` dan `int jarakKe(const Titik &lain) const`. Simpan semua titik dalam **array objek**, lalu cari titik (nomor 2 sampai n) yang jaraknya dari titik 1 paling besar. Bila ada beberapa, pilih yang nomornya paling kecil.

Contoh masukan:

```
4
0 0
1 1
-3 0
2 -1
```

Jaraknya 2, 3 dan 3, jadi keluarannya `Titik 3: jarak 3`.

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris berisi x dan y; baris pertama di antaranya adalah rumah (titik 1).

**Keluaran.** Satu baris: `Titik <nomor>: jarak <jarak>`.

**Batasan.** 2 ≤ n ≤ 20; semua koordinat antara −1000 dan 1000.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Rekening dengan Riwayat (`rekening-riwayat`)

Rekening bank mencatat setiap transaksi yang berhasil. Catatan itu disimpan **di dalam objeknya**, dalam sebuah array bilangan.

Tulis kelas `Rekening` dengan atribut `private` `int saldo`, `int riwayat[50]` dan `int banyak` (banyak transaksi tercatat), serta metode `public`:

- `void mulai(int s)` — mengisi saldo awal dan mengosongkan riwayat;
- `void setor(int x)` — menambah saldo dan mencatat `+x`;
- `bool tarik(int x)` — bila x tidak lebih besar daripada saldo: mengurangi saldo, mencatat `-x`, mengembalikan `true`; bila lebih besar: tidak mengubah apa pun, tidak mencatat, mengembalikan `false`;
- `int getSaldo() const` dan `int getBanyak() const`;
- `void cetakRiwayat() const` — mencetak semua catatan, satu per baris, urut dari yang paling awal; setoran dengan tanda `+`, penarikan dengan tanda `-`.

Jalankan n perintah. Untuk penarikan yang gagal cetak `Saldo tidak cukup`. Di akhir cetak saldo, banyak transaksi yang berhasil, lalu riwayatnya.

Contoh masukan:

```
1000
4
setor 500
tarik 2000
tarik 300
setor 50
```

Keluarannya:

```
Saldo tidak cukup
Saldo akhir: 1250
Transaksi berhasil: 3
+500
-300
+50
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: saldo awal. Baris kedua: n. Lalu n baris berisi `setor x` atau `tarik x`.

**Keluaran.** `Saldo tidak cukup` untuk tiap penarikan yang gagal; lalu `Saldo akhir: <saldo>`, `Transaksi berhasil: <banyak>`, dan satu baris untuk tiap transaksi yang berhasil.

**Batasan.** 0 ≤ saldo awal ≤ 100000; 1 ≤ n ≤ 50; 1 ≤ x ≤ 100000

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Stopwatch (`stopwatch`)

Sebuah stopwatch menjumlahkan lama waktu selama ia berjalan. Ia bisa dijalankan dan dihentikan berkali-kali; waktunya terus bertambah dari yang sudah terkumpul, sampai di-*reset*.

Setiap perintah disertai t, yaitu detik saat tombol ditekan (dihitung dari suatu waktu awal). Nilai t tidak pernah turun dari satu perintah ke perintah berikutnya.

Tulis kelas `Stopwatch` dengan atribut `private` (misalnya waktu yang sudah terkumpul, detik saat terakhir dijalankan, dan apakah sedang berjalan) serta metode `public`:

- `void nol()` — waktu terkumpul 0 dan stopwatch berhenti;
- `bool mulai(int t)` — menjalankan; mengembalikan `false` bila memang sedang berjalan (tidak ada yang berubah);
- `bool berhenti(int t)` — menghentikan dan menambahkan lama berjalan ke waktu terkumpul; mengembalikan `false` bila sedang tidak berjalan;
- `int lihat(int t) const` — waktu terkumpul sampai detik t, termasuk bagian yang sedang berjalan.

Mula-mula stopwatch nol dan berhenti. Jalankan n perintah:

- `mulai t` — bila gagal cetak `Sudah berjalan`;
- `berhenti t` — bila gagal cetak `Belum berjalan`;
- `reset t` — memanggil `nol()`, tidak mencetak apa-apa;
- `lihat t` — cetak waktu terkumpul dalam bentuk `MM:DD` (menit dan detik, masing-masing dua angka).

Contoh masukan:

```
6
mulai 10
lihat 25
mulai 30
berhenti 70
berhenti 80
lihat 200
```

Keluarannya:

```
00:15
Sudah berjalan
Belum berjalan
01:00
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris berisi satu perintah dan t. Perintah terakhir selalu `lihat`.

**Keluaran.** Baris-baris hasil perintah seperti dijelaskan.

**Batasan.** 1 ≤ n ≤ 20; 0 ≤ t ≤ 5999; t tidak pernah turun.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Papan Tic-Tac-Toe (`papan-tic-tac-toe`)

Tic-tac-toe dimainkan di papan 3 × 3. Pemain `X` dan `O` bergantian menaruh simbolnya di petak kosong; `X` jalan lebih dulu. Pemain yang lebih dulu mengisi tiga petak segaris (satu baris, satu kolom, atau satu diagonal) menang. Bila papan penuh tanpa pemenang, hasilnya seri.

Tulis kelas `Papan` yang menyimpan petak-petaknya di atribut `private` `char petak[3][3]` (petak kosong berisi `.`), dengan metode `public`:

- `void kosongkan()` — mengisi semua petak dengan `.`;
- `bool taruh(int b, int k, char simbol)` — menaruh simbol di baris b kolom k; bila petak itu sudah terisi, papan tidak berubah dan metode mengembalikan `false`;
- `char pemenang() const` — `X` atau `O` bila ada yang menang, selain itu `.`;
- `bool penuh() const`;
- `void tampil() const` — mencetak papan: tiga baris, masing-masing tiga karakter tanpa spasi.

Masukan berisi n langkah, masing-masing baris dan kolom (1 sampai 3). Jalankan satu per satu:

- bila petaknya sudah terisi, cetak `Petak terisi`; giliran **tidak** berpindah, langkah berikutnya milik pemain yang sama;
- bila berhasil, giliran berpindah ke pemain lain;
- begitu ada pemenang atau papan penuh, permainan selesai dan semua langkah sisanya **diabaikan** (tidak mencetak apa pun).

Di akhir tampilkan papan, lalu cetak `Pemenang: X`, `Pemenang: O`, `Seri`, atau `Belum selesai` (bila langkah habis sebelum permainan selesai).

Contoh masukan:

```
7
2 2
1 1
2 2
1 2
3 1
3 2
3 3
```

Keluarannya:

```
Petak terisi
OX.
.X.
OX.
Pemenang: X
```

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris berisi nomor baris dan nomor kolom.

**Keluaran.** `Petak terisi` untuk tiap langkah ke petak yang sudah terisi; lalu tiga baris papan; lalu satu baris hasil.

**Batasan.** 1 ≤ n ≤ 12; nomor baris dan kolom antara 1 dan 3.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Kelas Polinom (`polinom`)

Polinom seperti x² + 2x − 3 bisa disimpan sebagai array koefisien: `koef[i]` adalah koefisien dari xⁱ. Untuk polinom tadi, `koef[2] = 1`, `koef[1] = 2`, `koef[0] = −3`, dan koefisien lainnya 0.

Tulis kelas `Polinom` dengan atribut `private` `int koef[11]` dan metode `public`:

- `void kosongkan()` — menjadikan semua koefisien 0;
- `void setKoef(int pangkat, int nilai)`;
- `int derajat() const` — pangkat tertinggi yang koefisiennya bukan 0; bila semua koefisien 0, derajatnya 0;
- `Polinom tambah(const Polinom &lain) const` — mengembalikan polinom baru, jumlah keduanya;
- `Polinom kali(const Polinom &lain) const` — mengembalikan polinom baru, hasil kali keduanya: koefisien xⁱ dikali koefisien xʲ menambah koefisien xⁱ⁺ʲ;
- `int nilai(int x) const` — nilai polinom untuk x tertentu;
- `void tampil() const` — mencetak koefisien dari pangkat `derajat()` turun sampai pangkat 0, dipisah satu spasi.

Baca dua polinom P dan Q serta sebuah bilangan x. Cetak P + Q, P × Q, lalu nilai P(x) dan Q(x).

Contoh: P = x² + 2x − 3, Q = −x² + 4, x = 2. Masukannya:

```
2 1 2 -3
2 -1 0 4
2
```

Keluarannya:

```
Jumlah: 2 1
Kali: -1 -2 7 8 -12
Nilai: 5 0
```

P + Q = 2x + 1: suku x² saling menghapus, jadi derajatnya turun menjadi 1 dan hanya dua koefisien yang dicetak. Bila P + Q bernilai nol seluruhnya, yang dicetak `Jumlah: 0`.

**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai.

**Masukan.** Baris pertama: derajat P, lalu koefisien-koefisiennya dari pangkat tertinggi sampai pangkat 0. Baris kedua: sama, untuk Q. Baris ketiga: x.

**Keluaran.** Tiga baris: `Jumlah: ` dan koefisien P + Q; `Kali: ` dan koefisien P × Q; `Nilai: ` diikuti P(x) dan Q(x).

**Batasan.** 0 ≤ derajat P, derajat Q ≤ 5; tiap koefisien antara −9 dan 9; koefisien pangkat tertinggi di masukan tidak pernah 0; −5 ≤ x ≤ 5.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
