# Lembar tinjauan — PBO301 pertemuan 14

Sumber: `docs/soal/pbo301-pertemuan-14.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Bagi dengan Aman (`bagi-aman`); Indeks dengan at() (`indeks-at`); Mengubah Teks Menjadi Angka (`ubah-angka`); Urutan Blok catch (`urutan-catch`); Umur yang Sah (`umur-valid`); Exception Buatan Sendiri (`galat-stok`); Exception yang Membawa Data (`galat-nilai`); Pintu yang Selalu Ditutup (`penjaga-pintu`)
- **Mudah:** Hierarki Galat Toko (`galat-toko`); what() yang Disusun Sendiri (`galat-rentang`); Melempar Ulang (`lempar-ulang`); Menerjemahkan Exception (`galat-konfigurasi`); Konstruktor yang Gagal (`konstruktor-gagal`); Pelepasan Tumpukan (`pelepasan-tumpukan`); Penjaga yang Memulihkan (`penjaga-pemulih`); Tanggal yang Sah (`tanggal-sah`)
- **Mudah-sedang:** Galat Rekening (`galat-rekening`); Tumpukan yang Aman (`tumpukan-aman`); Sisip Serentak (`sisip-serentak`); Pabrik Bentuk (`pabrik-bentuk`); Catatan Galat (`catatan-galat`); Pemegang Sumber Daya (`pemegang-sumber`)
- **Sedang:** Transfer Antar-Rekening (`transfer-rekening`); Salin-lalu-Tukar (`salin-tukar`); Inventaris Gudang (`inventaris-gudang`); Pesanan Atomik (`pesanan-atomik`); Mengurai Rentang Waktu (`urai-rentang-waktu`); Dua Jaminan (`dua-jaminan`)
- **Sulit:** Bank dengan Paket Transaksi (`bank-paket-transaksi`); Evaluator Ekspresi (`evaluator-ekspresi`); Mesin Tumpukan Bertransaksi (`mesin-tumpukan`); Perpustakaan dengan Galat Bertingkat (`perpustakaan-bertingkat`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Bagi dengan Aman (`bagi-aman`)

Fungsi yang tidak bisa menyelesaikan tugasnya **melempar** exception dengan `throw`; pemanggilnya **menangkap** dengan `try` / `catch`. Exception ditangkap lewat **referensi const**: `catch (const runtime_error &e)`.

Tulis `int bagi(int a, int b)` yang mengembalikan `a / b`, dan melempar `runtime_error("pembagi nol")` bila `b` nol.

Di `main`, baca a dan b. Di dalam `try`, panggil `bagi` dan cetak `Hasil: <hasil>`. Di `catch`, cetak `Galat: <e.what()>`. Sesudah itu — berhasil atau tidak — cetak `Selesai`.

Contoh: `17 5` →

```
Hasil: 3
Selesai
```

`8 0` →

```
Galat: pembagi nol
Selesai
```

**Kode harus memuat `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: a dan b.

**Keluaran.** Dua baris seperti contoh.

**Batasan.** 0 ≤ a ≤ 100; 0 ≤ b ≤ 12

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Pintu yang Selalu Ditutup (`penjaga-pintu`)

Ketika exception meninggalkan sebuah fungsi, semua objek lokal fungsi itu tetap **dihancurkan** — destruktornya jalan — sebelum `catch` dikerjakan. Karena itu pekerjaan "membereskan" ditaruh di destruktor (RAII), bukan di baris terakhir fungsi.

Buat class `Pintu`: konstruktornya mencetak `Pintu dibuka`, destruktornya mencetak `Pintu ditutup`.

Tulis `void masuk(int orang)`: buat objek lokal `Pintu`; bila `orang > 5` lempar `runtime_error("ruang penuh")`; selain itu cetak `<orang> orang masuk`.

Di `main`, baca `orang`, panggil `masuk` di dalam `try`; di `catch` cetak `Galat: <e.what()>`; terakhir cetak `Selesai`.

Contoh: `3` →

```
Pintu dibuka
3 orang masuk
Pintu ditutup
Selesai
```

`8` →

```
Pintu dibuka
Pintu ditutup
Galat: ruang penuh
Selesai
```

**Kode harus memuat `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu bilangan bulat: banyak orang.

**Keluaran.** Empat baris seperti contoh.

**Batasan.** 1 ≤ orang ≤ 12

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Hierarki Galat Toko (`galat-toko`)

Sebuah aplikasi biasanya punya **hierarki exception sendiri**: satu class induk untuk semua galat aplikasi itu, dan satu turunan untuk tiap macam galat. Pemanggil yang tidak peduli macamnya cukup menangkap induknya.

Buat:

- `GalatToko` turunan `public runtime_error`; konstruktor `GalatToko(const string &pesan)`;
- `BarangTidakAda` turunan `GalatToko`; konstruktor menerima nama barang; pesannya `barang <nama> tidak ada`;
- `StokKurang` turunan `GalatToko`; konstruktor menerima nama dan stok yang tersedia; pesannya `stok <nama> kurang, tersedia <stok>`.

Tulis `void beli(map<string, int> &stok, const string &nama, int jumlah)`: lempar `BarangTidakAda` bila barang tidak ada di `stok`; lempar `StokKurang` bila stoknya kurang dari `jumlah`; selain itu kurangi stoknya.

Baca m barang (nama dan stok), lalu n pembelian (nama dan jumlah). Untuk tiap pembelian cetak `<nama> terjual <jumlah>`, atau — lewat **satu** `catch (const GalatToko &e)` — `Gagal: <e.what()>`. Di akhir cetak `Berhasil: <a>, gagal: <b>`.

Contoh: stok `paku 10`, `lem 2`; pembelian `paku 4`, `lem 3`, `cat 1`, `paku 6`, `paku 1` →

```
paku terjual 4
Gagal: stok lem kurang, tersedia 2
Gagal: barang cat tidak ada
paku terjual 6
Gagal: stok paku kurang, tersedia 0
Berhasil: 2, gagal: 3
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: m. Lalu m baris `nama stok`. Lalu n, dan n baris `nama jumlah`.

**Keluaran.** n baris, lalu satu baris ringkasan.

**Batasan.** 1 ≤ m ≤ 4; 1 ≤ n ≤ 7; stok dan jumlah 1 sampai 20; nama barang satu kata dan berbeda-beda

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Tanggal yang Sah (`tanggal-sah`)

Konstruktor yang melempar exception menjamin satu hal penting: **tidak pernah ada objek yang isinya tidak sah**. Siapa pun yang memegang sebuah `Tanggal` boleh percaya tanggal itu benar.

Buat class `GalatTanggal` turunan `public invalid_argument` (konstruktor menerima `const string &pesan`).

Buat class `Tanggal` dengan konstruktor `Tanggal(int h, int b, int t)` yang memeriksa, berurutan:

1. bulan harus 1 sampai 12; bila tidak, lempar `GalatTanggal` berpesan `bulan <b> tidak sah`;
2. hari harus 1 sampai panjang bulan itu; bila tidak, pesannya `hari <h> tidak sah`. Februari 29 hari pada tahun kabisat (habis dibagi 4 tetapi tidak habis dibagi 100, atau habis dibagi 400), selain itu 28.

Sediakan `string teks() const` yang mengembalikan `<h>-<b>-<t>`.

Untuk tiap baris `h b t`, buat `Tanggal` di dalam `try` dan cetak `<teks()> sah`; di `catch` cetak `Galat: <e.what()>`. Di akhir cetak `Sah: <banyak yang sah> dari <n>`.

Contoh: `29 2 2024`, `29 2 2023`, `10 13 2020` →

```
29-2-2024 sah
Galat: hari 29 tidak sah
Galat: bulan 13 tidak sah
Sah: 1 dari 3
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris `h b t`.

**Keluaran.** n baris, lalu satu baris ringkasan.

**Batasan.** 1 ≤ n ≤ 6; 0 ≤ h ≤ 32; 0 ≤ b ≤ 14; 1900 ≤ t ≤ 2100

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Galat Rekening (`galat-rekening`)

Bila salah satu galat perlu perlakuan khusus, `catch` untuk class **turunan** ditaruh di atas `catch` untuk class **induk**: yang khusus memakai data tambahannya, yang lain jatuh ke penangan umum.

Hierarki exception:

- `GalatBank` turunan `public runtime_error`; konstruktor menerima pesan;
- `JumlahTidakSah` turunan `GalatBank`; pesannya `jumlah harus positif`;
- `SaldoKurang` turunan `GalatBank`; pesannya `saldo kurang`; menyimpan `int kurang` (berapa rupiah kurangnya) dengan `int getKurang() const`.

Class `Rekening` (atribut `private` `int saldo`; konstruktor menerima saldo awal):

- `void setor(int jumlah)` — lempar `JumlahTidakSah` bila jumlah ≤ 0;
- `void tarik(int jumlah)` — lempar `JumlahTidakSah` bila jumlah ≤ 0; lempar `SaldoKurang(jumlah - saldo)` bila jumlah > saldo;
- `int getSaldo() const`.

Baca saldo awal, lalu n perintah `setor <jumlah>` atau `tarik <jumlah>`. Bila berhasil cetak `Saldo: <saldo>`. Sediakan dua `catch` berurutan: `const SaldoKurang &e` → `Ditolak: saldo kurang <e.getKurang()>`; `const GalatBank &e` → `Ditolak: <e.what()>`. Di akhir cetak `Akhir: <saldo>, ditolak <banyak>`.

Contoh: saldo 100; `setor 50`, `tarik 200`, `setor 0`, `tarik 150`, `tarik -5` →

```
Saldo: 150
Ditolak: saldo kurang 50
Ditolak: jumlah harus positif
Saldo: 0
Ditolak: jumlah harus positif
Akhir: 0, ditolak 3
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: saldo awal. Baris kedua: n. Lalu n baris perintah.

**Keluaran.** n baris, lalu satu baris akhir.

**Batasan.** 0 ≤ saldo awal ≤ 200; 1 ≤ n ≤ 8; -50 ≤ jumlah ≤ 500

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Pemegang Sumber Daya (`pemegang-sumber`)

Pekerjaan yang memerlukan beberapa sumber daya harus melepas **semua yang sudah didapat** bila sumber berikutnya gagal diperoleh. Dengan RAII hal itu terjadi sendiri: sumber-sumber dipegang oleh satu objek lokal, dan destruktor objek itulah yang melepas — baik fungsi berakhir biasa maupun ditinggalkan oleh exception.

- `GalatSumber` turunan `public runtime_error`; konstruktor menerima nama; pesannya `sumber <nama> rusak`.
- `Sumber` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor `-<nama>`.
- `Pemegang` menyimpan `vector<unique_ptr<Sumber>>`. `void ambil(const string &nama, bool rusak)`: bila `rusak`, lempar `GalatSumber(nama)`; selain itu buat `Sumber` baru dan simpan. `int banyak() const`. **Destruktornya** melepas sumber satu per satu **dari yang terakhir diambil** (`pop_back` berulang).

Tulis `void jalankan(const vector<pair<string, string>> &rencana)`: buat `Pemegang` lokal, ambil tiap sumber di `rencana` (nama, status) berurutan, lalu cetak `bekerja dengan <banyak> sumber`.

Baca n sesi; tiap sesi satu baris: k lalu k pasang `nama status` (status `baik` atau `rusak`). Untuk sesi ke-j cetak `Sesi <j>`, panggil `jalankan`, lalu cetak `Sesi <j> berhasil` atau `Sesi <j> gagal: <e.what()>`.

Contoh: `2 berkas baik kunci baik` lalu `3 berkas baik soket rusak kunci baik` →

```
Sesi 1
+berkas
+kunci
bekerja dengan 2 sumber
-kunci
-berkas
Sesi 1 berhasil
Sesi 2
+berkas
-berkas
Sesi 2 gagal: sumber soket rusak
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris sesi.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 4; 1 ≤ k ≤ 4; nama sumber dalam satu sesi berbeda-beda

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Transfer Antar-Rekening (`transfer-rekening`)

Transfer terdiri atas dua langkah: menarik dari rekening asal, lalu menyetor ke rekening tujuan. Bila langkah kedua gagal **setelah** langkah pertama berhasil, uangnya hilang — kecuali `transfer` menangkap galat itu, **mengembalikan** uang ke rekening asal, lalu melempar ulang dengan `throw;`. Itulah jaminan kuat: transfer terjadi seluruhnya atau tidak sama sekali.

Hierarki: `GalatTransfer` turunan `public runtime_error`; turunannya (konstruktor menerima nama rekening): `RekeningTidakAda` — pesan `rekening <nama> tidak ada`; `SaldoKurang` — `saldo <nama> kurang`; `MelebihiBatas` — `saldo <nama> melebihi batas`.

Class `Bank` menyimpan `map<string, int>` saldo dan sebuah `batas` (saldo terbesar yang boleh dimiliki satu rekening):

- `void tarik(const string &nama, int jumlah)` — `RekeningTidakAda` bila tidak ada; `SaldoKurang` bila saldonya kurang dari jumlah;
- `void setor(const string &nama, int jumlah)` — `RekeningTidakAda` bila tidak ada; `MelebihiBatas` bila saldo sesudah disetor akan lebih dari batas;
- `void transfer(const string &dari, const string &ke, int jumlah)` — `tarik(dari)`, **lalu** `setor(ke)`; bila `setor` melempar, kembalikan uang `dari` dan lempar ulang.

Baca batas, m rekening (nama dan saldo awal), lalu n transfer `dari ke jumlah`. Cetak `<dari> -> <ke> <jumlah>: berhasil` atau `<dari> -> <ke> <jumlah>: gagal, <e.what()>`. Di akhir cetak semua rekening menurut abjad (`<nama> <saldo>`), lalu `Total: <jumlah semua saldo>`.

Contoh: batas 500; `andi 300`, `budi 400`, `citra 100`; transfer `andi citra 200`, `andi budi 150`, `citra budi 150`, `budi dodi 50`, `eko andi 10` →

```
andi -> citra 200: berhasil
andi -> budi 150: gagal, saldo andi kurang
citra -> budi 150: gagal, saldo budi melebihi batas
budi -> dodi 50: gagal, rekening dodi tidak ada
eko -> andi 10: gagal, rekening eko tidak ada
andi 100
budi 400
citra 300
Total: 800
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: batas. Lalu m dan m baris `nama saldo`. Lalu n dan n baris `dari ke jumlah`.

**Keluaran.** n baris, lalu daftar rekening dan total.

**Batasan.** 300 ≤ batas ≤ 800; 2 ≤ m ≤ 4; 1 ≤ n ≤ 8; 10 ≤ jumlah ≤ 400; saldo awal tidak melebihi batas; `dari` dan `ke` selalu berbeda

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Dua Jaminan (`dua-jaminan`)

Ketika sebuah operasi gagal di tengah, ada dua tingkat janji yang bisa diberikan sebuah class:

- **jaminan dasar** — objek tetap sah dan tidak ada yang bocor, tetapi sebagian pekerjaan mungkin sudah telanjur terjadi;
- **jaminan kuat** — objek persis seperti sebelum operasi dimulai.

Class `Jadwal` menyimpan rentang waktu `[mulai, selesai)` dalam jam yang tidak boleh saling bentrok (misalnya di `map<int, int>`: mulai → selesai).

- `GalatJadwal` turunan `public runtime_error` (konstruktor menerima pesan).
- `void tambah(int m, int s)`: bila m ≥ s lempar `GalatJadwal` berpesan `rentang <m>-<s> tidak sah`. Bila bentrok dengan rentang yang sudah ada (a-b bentrok bila m < b dan a < s), pesannya `<m>-<s> bentrok dengan <a>-<b>`, dengan a-b rentang bentrok yang **mulainya paling awal**. Selain itu simpan.
- `void tambahSemua(const vector<pair<int, int>> &butir, bool ketat)`:
  - `ketat == false` (jaminan dasar): panggil `tambah` untuk tiap butir berurutan; exception dibiarkan lewat — butir sebelumnya **tetap masuk**;
  - `ketat == true` (jaminan kuat): kerjakan pada **salinan** jadwal; bila semua berhasil, tukar isinya dengan salinan itu.

Baca n kelompok, tiap kelompok satu baris: mode (`longgar` atau `ketat`), k, lalu k pasang `mulai selesai`. Cetak `Kelompok <j> (<mode>): masuk <k>` atau `Kelompok <j> (<mode>): gagal, <e.what()>`; lalu **selalu** cetak `Jadwal: <rentang-rentang menurut jam mulai>` (atau `Jadwal: kosong`).

Contoh: `longgar 2 8 10 13 15`; `ketat 2 10 12 9 11`; `longgar 2 10 12 9 11`; `ketat 1 16 16` →

```
Kelompok 1 (longgar): masuk 2
Jadwal: 8-10 13-15
Kelompok 2 (ketat): gagal, 9-11 bentrok dengan 8-10
Jadwal: 8-10 13-15
Kelompok 3 (longgar): gagal, 9-11 bentrok dengan 8-10
Jadwal: 8-10 10-12 13-15
Kelompok 4 (ketat): gagal, rentang 16-16 tidak sah
Jadwal: 8-10 10-12 13-15
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris kelompok.

**Keluaran.** Dua baris untuk tiap kelompok.

**Batasan.** 1 ≤ n ≤ 5; 1 ≤ k ≤ 3; 0 ≤ mulai, selesai ≤ 24

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Bank dengan Paket Transaksi (`bank-paket-transaksi`)

Sebuah bank kecil menerima perintah satu per satu, dan juga **paket**: beberapa perintah yang harus berlaku **semuanya atau tidak sama sekali**.

**Exception.** `GalatBank` turunan `public runtime_error`, konstruktor `(int kode, const string &pesan)`, `int getKode() const`. Turunannya:

- `RekeningTidakAda` — kode 1, pesan `rekening <nama> tidak ada`;
- `RekeningGanda` — kode 2, pesan `rekening <nama> sudah ada`;
- `SaldoKurang` — kode 3, pesan `saldo <nama> kurang <k>` (k = jumlah − saldo).

**Class `Bank`** (saldo dalam `map<string, int>`):

- `buka <nama> <saldo>` — `RekeningGanda` bila sudah ada;
- `setor <nama> <jumlah>` — `RekeningTidakAda` bila tidak ada;
- `tarik <nama> <jumlah>` — `RekeningTidakAda`, lalu `SaldoKurang`;
- `transfer <dari> <ke> <jumlah>` — `tarik(dari)` **lalu** `setor(ke)`; bila `setor` gagal, uang `dari` dikembalikan dan exception dilempar ulang (`throw;`);
- `void tukar(Bank &lain) noexcept` — menukar isi dua bank.

**Masukan.** n perintah tingkat atas. Sebuah perintah bisa berupa salah satu dari empat di atas, atau `paket <k>` yang diikuti k baris perintah (bukan paket).

**Perintah tunggal:** cetak `Berhasil`, atau `Gagal [E<kode>]: <e.what()>`.

**Paket:** baca dulu k perintahnya. Jalankan berurutan pada **salinan** bank. Bila semuanya berhasil, tukar bank dengan salinannya dan cetak `Paket: berhasil (<k> perintah)`. Bila perintah ke-i melempar, hentikan paket, buang salinannya (bank **tidak berubah**), dan cetak `Paket: batal di perintah <i> [E<kode>]: <e.what()>`.

Di akhir cetak semua rekening menurut abjad (`<nama> <saldo>`), `Total: <jumlah saldo>`, lalu `E1: <a>, E2: <b>, E3: <c>` — banyak galat tiap kode, termasuk yang membatalkan paket.

Contoh:

```
7
buka andi 100
buka andi 50
buka budi 20
transfer budi andi 50
paket 3
setor budi 100
transfer andi citra 30
tarik budi 10
paket 2
buka citra 0
transfer andi citra 30
tarik citra 40
```

→

```
Berhasil
Gagal [E2]: rekening andi sudah ada
Berhasil
Gagal [E3]: saldo budi kurang 30
Paket: batal di perintah 2 [E1]: rekening citra tidak ada
Paket: berhasil (2 perintah)
Gagal [E3]: saldo citra kurang 10
andi 70
budi 20
citra 30
Total: 120
E1: 1, E2: 1, E3: 2
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu perintah-perintahnya; `paket <k>` diikuti k baris.

**Keluaran.** Satu baris tiap perintah tingkat atas, lalu daftar rekening, total, dan hitungan galat.

**Batasan.** 1 ≤ n ≤ 9; 2 ≤ k ≤ 4; 0 ≤ saldo awal ≤ 200; 10 ≤ jumlah ≤ 150; pada `transfer`, `dari` dan `ke` berbeda

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Perpustakaan dengan Galat Bertingkat (`perpustakaan-bertingkat`)

Hierarki exception boleh lebih dari dua tingkat. Penangan bisa memilih seberapa khusus ia menangkap: satu galat tertentu, satu **kelompok** galat, atau semuanya.

```
GalatPustaka (turunan runtime_error)
├── GalatAnggota
│   ├── AnggotaTidakAda   anggota <nama> tidak terdaftar
│   └── BatasPinjam       anggota <nama> sudah meminjam <L> buku
└── GalatBuku
    ├── BukuTidakAda      buku <kode> tidak ada
    ├── BukuDipinjam      buku <kode> sedang dipinjam <nama peminjam>
    └── BukanPeminjam     buku <kode> tidak dipinjam <nama>
```

Class `Pustaka` mengenal anggota, buku, siapa meminjam buku apa, dan batas L (banyak buku paling banyak per anggota).

- `pinjam <nama> <kode>` — periksa berurutan: anggota terdaftar (`AnggotaTidakAda`); buku ada (`BukuTidakAda`); buku tidak sedang dipinjam (`BukuDipinjam`); anggota belum meminjam L buku (`BatasPinjam`). Berhasil: `<nama> meminjam <kode>`.
- `kembali <nama> <kode>` — anggota terdaftar; buku ada; buku sedang dipinjam **oleh anggota itu** (`BukanPeminjam`). Berhasil: `<nama> mengembalikan <kode>`.
- `alih <dari> <ke> <kode>` — memindahkan pinjaman: `kembali(dari, kode)` **lalu** `pinjam(ke, kode)`. Bila `pinjam` gagal, buku itu **kembali dipinjam `dari`** dan exception dilempar ulang (`throw;`). Berhasil: `<kode> beralih dari <dari> ke <ke>`.
- perintah lain (sisa barisnya dibuang) — lempar `GalatPustaka` berpesan `perintah <kata> tidak dikenal`.

Sediakan tiga `catch` berurutan: `const GalatAnggota &` → `[anggota] <e.what()>`; `const GalatBuku &` → `[buku] <e.what()>`; `const GalatPustaka &` → `[lain] <e.what()>`.

Di akhir cetak tiap buku menurut urutan kode: `<kode>: <nama peminjam>` atau `<kode>: tersedia`; lalu `Galat anggota: <a>, buku: <b>, lain: <c>`.

Contoh:

```
1
2 andi budi
3 B1 B2 B3
11
pinjam andi B1
pinjam budi B1
pinjam andi B2
pinjam budi B2
alih andi budi B1
kembali budi B1
kembali budi B2
alih andi budi B1
pinjam citra B3
pinjam andi B9
perpanjang andi B1
```

→

```
andi meminjam B1
[buku] buku B1 sedang dipinjam andi
[anggota] anggota andi sudah meminjam 1 buku
budi meminjam B2
[anggota] anggota budi sudah meminjam 1 buku
[buku] buku B1 tidak dipinjam budi
budi mengembalikan B2
B1 beralih dari andi ke budi
[anggota] anggota citra tidak terdaftar
[buku] buku B9 tidak ada
[lain] perintah perpanjang tidak dikenal
B1: budi
B2: tersedia
B3: tersedia
Galat anggota: 3, buku: 3, lain: 1
```

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: L. Baris kedua: banyak anggota lalu nama-namanya. Baris ketiga: banyak buku lalu kode-kodenya. Lalu n dan n baris perintah.

**Keluaran.** n baris, daftar buku, lalu satu baris hitungan galat.

**Batasan.** 1 ≤ L ≤ 2; 2 sampai 3 anggota; 2 sampai 4 buku; 1 ≤ n ≤ 12; kode buku `B1` … `B9`; pada `alih`, `dari` dan `ke` berbeda

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
