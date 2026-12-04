# Lembar tinjauan — PBO301 pertemuan 15

Sumber: `docs/soal/pbo301-pertemuan-15.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Luas lewat Pointer Induk (`luas-lewat-pointer`); Luas dan Keliling (`luas-dan-keliling`); Gaji Pegawai (`gaji-pegawai`); Terbang dan Berenang (`terbang-dan-berenang`); Menjumlahkan Dua Vektor (`tambah-vektor`); Kotak Serbaguna (`kotak-sederhana`); Urut Naik dan Turun (`urut-naik-turun`); Exception Buatan Sendiri (`galat-stok`)
- **Mudah:** Pasukan Dibubarkan (`hancur-berurutan`); Turunan yang Masih Abstrak (`tetap-abstrak`); Kasir dan Pencatatnya (`kasir-pencatat`); Strategi Diskon (`strategi-diskon`); Membaca dan Menulis Waktu (`baca-tulis-waktu`); Tumpukan Serbaguna (`tumpukan-sederhana`); Frekuensi Kata (`frekuensi-kata`); Konstruktor yang Gagal (`konstruktor-gagal`)
- **Mudah-sedang:** Diskon Berlapis (`diskon-berlapis`); Pengamat Suhu (`pengamat-suhu`); Kalkulator Pecahan (`hitung-pecahan`); Urutkan Tipe Apa Pun (`urutkan-generik`); Bentuk dengan Pointer Pintar (`bentuk-pintar`); Galat Rekening (`galat-rekening`)
- **Sedang:** Perintah yang Bisa Dibatalkan (`batal-perintah`); Rekening Abstrak (`rekening-abstrak`); Validator Kata Sandi (`validator-sandi`); Matriks 2×2 (`matriks-dua-kali-dua`); Antrean Melingkar (`antrean-generik`); Nilai per Mahasiswa (`nilai-per-mahasiswa`)
- **Sulit:** Penjadwal Tugas (`penjadwal-tugas`); Kalkulator Pecahan Bervariabel (`kalkulator-pecahan`); Daftar Berantai Terurut (`daftar-terurut`); Bank dengan Paket Transaksi (`bank-paket-transaksi`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Luas lewat Pointer Induk (`luas-lewat-pointer`)

*Ulangan dari pertemuan 7 — Polymorphism dan Virtual Functions.*

Sebuah pointer bertipe `Bentuk *` boleh menunjuk objek turunan mana pun. Bila `luas()` virtual, `bentuk->luas()` menjalankan versi milik objek yang sedang ditunjuk.

Buat class `Bentuk` dengan `virtual int luas() const` (mengembalikan 0) dan **destruktor virtual**. Buat turunannya `Persegi` (atribut `sisi`) dan `PersegiPanjang` (atribut `panjang`, `lebar`), masing-masing menimpa `luas()`.

Di `main`, sediakan **satu** variabel `Bentuk *bentuk`. Isi dengan `new Persegi(s)` atau `new PersegiPanjang(p, l)` menurut masukan, cetak `bentuk->luas()`, lalu `delete bentuk`.

Contoh: `persegi 7` → 49; `panjang 3 5` → 15.

**Kode harus memuat class turunan dan fungsi anggota `virtual`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: `persegi <sisi>` atau `panjang <panjang> <lebar>`.

**Keluaran.** Satu bilangan bulat: luas.

**Batasan.** Tiap ukuran antara 1 dan 100

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `POLYMORPHISM`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Exception Buatan Sendiri (`galat-stok`)

*Ulangan dari pertemuan 14 — Exception Handling Lanjut.*

Exception adalah objek biasa, jadi kita boleh membuat class-nya sendiri. Supaya bisa ditangkap bersama exception standar, class itu **mewarisi `std::exception`** dan menimpa method virtualnya:

```
const char *what() const noexcept override
```

Buat class `GalatStok` turunan `public exception` dengan `what()` yang mengembalikan `stok tidak cukup`.

Tulis `int ambil(int stok, int minta)`: bila `minta > stok` lempar `GalatStok()`, selain itu kembalikan `stok - minta`.

Di `main`, baca stok dan minta; panggil `ambil` di dalam `try` dan cetak `Sisa: <sisa>`; tangkap `const GalatStok &e` dan cetak `Galat: <e.what()>`.

Contoh: `10 4` → `Sisa: 6`; `10 11` → `Galat: stok tidak cukup`.

**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: stok dan minta.

**Keluaran.** Satu baris.

**Batasan.** 1 ≤ stok ≤ 50; 1 ≤ minta ≤ 80

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Pasukan Dibubarkan (`hancur-berurutan`)

*Ulangan dari pertemuan 7 — Polymorphism dan Virtual Functions.*

Buat class `Unit` (atribut `protected` `string nama`; konstruktor mencetak `+Unit <nama>`; **destruktor virtual** mencetak `-Unit <nama>`) dan dua turunannya, `Tank` dan `Infanteri`, yang konstruktor dan destruktornya mencetak `+Tank <nama>` / `-Tank <nama>` dan `+Infanteri <nama>` / `-Infanteri <nama>`.

Baca n satuan (jenis dan nama). Buat semuanya dengan `new`, simpan di larik `Unit *pasukan[6]` menurut urutan masukan. Lalu bubarkan dengan `delete` **dari yang terakhir dibuat**.

Karena destruktornya virtual, `delete pasukan[k]` menjalankan destruktor turunan dulu, baru destruktor `Unit`.

Contoh: `tank Alfa`, `infanteri Bravo` →

```
+Unit Alfa
+Tank Alfa
+Unit Bravo
+Infanteri Bravo
-Infanteri Bravo
-Unit Bravo
-Tank Alfa
-Unit Alfa
```

**Kode harus memuat class turunan dan fungsi anggota `virtual`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: jenis dan nama.

**Keluaran.** Empat baris per satuan.

**Batasan.** 1 ≤ n ≤ 6; jenis `tank` atau `infanteri`; nama berbeda-beda.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `POLYMORPHISM`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Konstruktor yang Gagal (`konstruktor-gagal`)

*Ulangan dari pertemuan 14 — Exception Handling Lanjut.*

Konstruktor tidak punya nilai kembalian; satu-satunya cara menyatakan "objek ini tidak bisa dibuat" adalah melempar exception. Akibatnya: objek itu **tidak pernah ada**, jadi **destruktornya tidak dijalankan** — tetapi anggota-anggota yang sudah selesai dibangun tetap dihancurkan, dalam urutan terbalik.

Buat class `Bagian` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`.

Buat class `Mesin` dengan anggota, berurutan: `string nama`, `Bagian rangka` (bernama `rangka`), `Bagian motor` (bernama `motor`). Konstruktor `Mesin(const string &n, int daya)`: bila `daya <= 0` lempar `invalid_argument("daya harus positif")`; selain itu cetak `+Mesin <nama>`. Destruktor mencetak `-Mesin <nama>`. Method `void kerja() const` mencetak `<nama> bekerja`.

Untuk tiap baris `nama daya`: di dalam blok `try`, buat `Mesin` lokal lalu panggil `kerja()`. Di `catch` cetak `Gagal <nama>: <e.what()>`.

Contoh: `Bor 5`, `Pompa 0` →

```
+rangka
+motor
+Mesin Bor
Bor bekerja
-Mesin Bor
-motor
-rangka
+rangka
+motor
-motor
-rangka
Gagal Pompa: daya harus positif
```

**Kode harus memuat `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris `nama daya`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 4; nama satu kata; -5 ≤ daya ≤ 20

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Diskon Berlapis (`diskon-berlapis`)

*Ulangan dari pertemuan 9 — Abstract Class.*

Sebuah toko menerapkan beberapa diskon berurutan pada satu harga. Aturan bersama — potongan tidak boleh melebihi harga, dan setiap penerapan dicatat — ditulis satu kali di class abstrak.

**`Diskon`** (abstrak) —
- `virtual string nama() const = 0;`
- `virtual int potongan(int harga) const = 0;`
- method biasa `int terapkan(int harga) const`: ambil p = `potongan(harga)`; bila p melebihi harga, p = harga; cetak `<nama()>: -<p>, harga <harga − p>`; kembalikan harga − p.

Turunannya:

- `DiskonPersen` (persen q) — nama `Persen`; potongan = harga × q / 100 (pembagian bulat);
- `DiskonTetap` (nilai v) — nama `Tetap`; potongan = v;
- `DiskonBertingkat` (batas b, nilai v) — nama `Bertingkat`; potongan = v bila harga ≥ b, selain itu 0.

Baca harga dan n diskon ke `Diskon *daftar[6]`, lalu terapkan satu per satu: harga hasil diskon yang satu menjadi harga masuk diskon berikutnya. Di akhir cetak `Bayar: <harga akhir>`.

Contoh: harga 200000; `persen 10`, `bertingkat 150000 20000`, `bertingkat 170000 5000`, `tetap 500000` →

```
Persen: -20000, harga 180000
Bertingkat: -20000, harga 160000
Bertingkat: -0, harga 160000
Tetap: -160000, harga 0
Bayar: 0
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: harga. Baris kedua: n. Lalu n baris: `persen <q>`, `tetap <v>`, atau `bertingkat <b> <v>`.

**Keluaran.** n baris, lalu `Bayar: …`.

**Batasan.** 1 ≤ n ≤ 6; 1000 ≤ harga ≤ 400000; 5 ≤ q ≤ 50; 1000 ≤ v ≤ 500000; 50000 ≤ b ≤ 300000

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Galat Rekening (`galat-rekening`)

*Ulangan dari pertemuan 14 — Exception Handling Lanjut.*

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

### Sedang — Perintah yang Bisa Dibatalkan (`batal-perintah`)

*Ulangan dari pertemuan 7 — Polymorphism dan Virtual Functions.*

Tombol *undo* bekerja karena setiap perintah **disimpan sebagai objek** yang tahu cara menjalankan dan cara membatalkan dirinya.

Buat class `Perintah` dengan `virtual int jalankan(int nilai) const` dan `virtual int batalkan(int nilai) const` (keduanya mengembalikan nilai baru). Turunannya:

- `Tambah` (menyimpan x) — menjalankan: nilai + x; membatalkan: nilai − x;
- `Kali` (menyimpan x) — menjalankan: nilai × x; membatalkan: nilai / x.

Program memegang satu bilangan dan riwayat berupa **tumpukan** `Perintah *riwayat[16]`.

Masukan: nilai awal; lalu perintah:

- `tambah x` / `kali x` — buat objeknya, jalankan, simpan di riwayat, cetak nilai sekarang;
- `batal` — ambil perintah **terakhir** dari riwayat, batalkan, `delete`, cetak nilai sekarang; bila riwayat kosong cetak `Tidak ada yang dibatalkan`;
- `selesai` — cetak `Akhir: <nilai>, riwayat <banyak perintah tersisa>`.

Contoh: nilai awal 5; `tambah 3`, `kali 4`, `batal`, `batal`, `batal`, `selesai` →

```
8
32
8
5
Tidak ada yang dibatalkan
Akhir: 5, riwayat 0
```

**Kode harus memuat class turunan dan fungsi anggota `virtual`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: nilai awal. Lalu perintah-perintah, diakhiri `selesai`.

**Keluaran.** Satu baris per perintah, lalu baris akhir.

**Batasan.** Paling banyak 16 perintah; −50 ≤ x ≤ 50 untuk `tambah`; 2 ≤ x ≤ 4 untuk `kali`, paling banyak 6 kali

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `POLYMORPHISM`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Nilai per Mahasiswa (`nilai-per-mahasiswa`)

*Ulangan dari pertemuan 13 — Templates 2 — Specialization dan STL.*

Nilai sebuah `map` boleh berupa kontainer lain. `map<string, vector<int>>` mengelompokkan: `nilai[nama].push_back(x)` menambahkan x ke daftar milik `nama`, dan membuat daftar kosong dulu bila nama itu baru.

Baca n, lalu n baris berisi nama dan satu nilai; nama yang sama bisa muncul beberapa kali. Untuk setiap mahasiswa, **menurut urutan abjad nama**, cetak

`<nama>: <banyak nilai> nilai, total <jumlah>, tertinggi <nilai terbesar>`

dengan `accumulate` dan `max_element` pada vector miliknya. Terakhir cetak `Terbaik: <nama>`, yaitu mahasiswa dengan total terbesar; bila ada yang sama, yang namanya lebih awal menurut abjad.

Contoh: `Budi 80`, `Andi 90`, `Budi 70`, `Citra 85`, `Andi 60` →

```
Andi: 2 nilai, total 150, tertinggi 90
Budi: 2 nilai, total 150, tertinggi 80
Citra: 1 nilai, total 85, tertinggi 85
Terbaik: Andi
```

**Kode harus memakai kontainer STL dan algoritma STL** (fungsi seperti `sort`, `find`, `count_if`, `accumulate`): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: nama dan nilai.

**Keluaran.** Satu baris per mahasiswa, lalu baris `Terbaik`.

**Batasan.** 1 ≤ n ≤ 14; nama satu kata; nilai 50 sampai 100

**Konsep yang wajib ada di kode mahasiswa.** `STL_CONTAINER`, `STL_ALGORITMA`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Penjadwal Tugas (`penjadwal-tugas`)

*Ulangan dari pertemuan 7 — Polymorphism dan Virtual Functions.*

Sebuah penjadwal menjalankan tugas-tugas pada detik 1, 2, …, T. Penjadwal tidak tahu jenis tugasnya; pada tiap detik ia hanya bertanya kepada setiap tugas tiga hal, lewat tiga method virtual.

**`Tugas`** — atribut `protected` `string nama`; `getNama()`;
- `virtual bool waktunya(int t) const` — apakah tugas berjalan pada detik t (bawaan: selalu);
- `virtual void jalan()` — dipanggil saat tugas berjalan (bawaan: tidak berbuat apa-apa);
- `virtual bool tuntas() const` — apakah tugas sudah tidak diperlukan lagi (bawaan: tidak pernah).

Turunannya:

- `Sekali` (detik `kapan`) — berjalan hanya pada detik itu, lalu tuntas;
- `Berulang` (selang s) — berjalan pada setiap detik kelipatan s; tidak pernah tuntas;
- `Terbatas` turunan **`Berulang`** (selang s, sebanyak `kali`) — seperti `Berulang`, tetapi tuntas setelah berjalan `kali` kali.

Masukan: n dan T; lalu n tugas: `tetap <nama>` (sebuah `Tugas` biasa), `sekali <nama> <detik>`, `berulang <nama> <s>`, atau `terbatas <nama> <s> <kali>`. Simpan di `Tugas *daftar[6]`.

Untuk tiap detik t = 1 … T, periksa tugas-tugas **menurut urutan masukan**. Bila `waktunya(t)`: panggil `jalan()` dan cetak `<t>: <nama>`; bila sesudah itu `tuntas()`, cetak `<t>: <nama> selesai`, `delete` tugas itu, dan jangan periksa lagi. Di akhir cetak `Tersisa: <banyak tugas yang belum tuntas>`.

Contoh: n = 3, T = 6; `sekali cadang 2`, `berulang surel 3`, `terbatas lapor 2 2` →

```
2: cadang
2: cadang selesai
2: lapor
3: surel
4: lapor
4: lapor selesai
6: surel
Tersisa: 1
```

**Kode harus memuat class turunan dan fungsi anggota `virtual`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n dan T. Lalu n baris tugas.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 6; 4 ≤ T ≤ 20; nama berbeda-beda; selang 1 sampai 5; `kali` 1 sampai 4

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `POLYMORPHISM`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Bank dengan Paket Transaksi (`bank-paket-transaksi`)

*Ulangan dari pertemuan 14 — Exception Handling Lanjut.*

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
