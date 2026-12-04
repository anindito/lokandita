# Lembar tinjauan — PBO301 pertemuan 9

Sumber: `docs/soal/pbo301-pertemuan-9.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Bentuk Abstrak (`bentuk-abstrak`); Luas dan Keliling (`luas-dan-keliling`); Suara yang Wajib Diisi (`suara-wajib`); Aset Dikerahkan (`aset-dikerahkan`); Gaji Pegawai (`gaji-pegawai`); Destruktor di Class Abstrak (`destruktor-abstrak`); Menyeduh Minuman (`seduh-minuman`); Tiket Bioskop (`tiket-bioskop`)
- **Mudah:** Larik Bentuk Abstrak (`larik-bentuk-abstrak`); Tingkat Kesiapan Aset (`aset-kesiapan`); Virtual Murni yang Punya Isi (`murni-berbadan`); Turunan yang Masih Abstrak (`tetap-abstrak`); Slip Gaji Pegawai (`slip-pegawai`); Pabrik Bentuk (`pabrik-bentuk`); Pembayaran Abstrak (`bayar-abstrak`); Membaca Sensor (`baca-sensor`)
- **Mudah-sedang:** Melipat Data (`lipat-data`); Membandingkan Bentuk (`banding-bentuk`); Diskon Berlapis (`diskon-berlapis`); Notifikasi dengan Isi Bawaan (`notifikasi-bawaan`); Mengurutkan Gaji (`urut-gaji`); Tangki Kendaraan (`tangki-kendaraan`)
- **Sedang:** Gudang Aset (`gudang-aset`); Duel Dua Petarung (`duel-petarung`); Menyaring Kata (`saring-kata`); Rekening Abstrak (`rekening-abstrak`); Aset Tiga Tingkat (`aset-tiga-tingkat`); Pintu Putar (`pintu-putar`)
- **Sulit:** Mesin Instruksi (`mesin-instruksi`); Gaji Berjenjang (`gaji-berjenjang`); Pertempuran Dua Regu (`pertempuran-regu`); Sewa Kendaraan (`sewa-kendaraan`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Bentuk Abstrak (`bentuk-abstrak`)

Class **abstrak** adalah class yang punya paling sedikit satu **fungsi virtual murni**: fungsi yang dideklarasikan dengan `= 0` dan tidak diberi isi. Objek class abstrak tidak bisa dibuat; ia hanya menjadi induk. Meski begitu, ia boleh punya atribut, konstruktor, dan method biasa.

Buat class abstrak `Bentuk`: atribut `private` `string nama` yang diisi konstruktor `Bentuk(const string &n)`, destruktor virtual, `virtual int luas() const = 0;`, dan method biasa `void info() const` yang mencetak `<nama>: <luas()>`.

Buat turunannya `Persegi` (atribut `sisi`; namanya `persegi`) dan `PersegiPanjang` (atribut `panjang`, `lebar`; namanya `persegi panjang`). Masing-masing mengisi `luas()`.

Baca satu bentuk, buat dengan `new`, simpan di `Bentuk *`, panggil `info()`, lalu `delete`.

Contoh: `persegi 7` → `persegi: 49`; `panjang 3 5` → `persegi panjang: 15`.

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: `persegi <sisi>` atau `panjang <panjang> <lebar>`.

**Keluaran.** Satu baris.

**Batasan.** Tiap ukuran antara 1 dan 100

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Tiket Bioskop (`tiket-bioskop`)

Class abstrak boleh menghitung dengan nilai yang **belum ia ketahui**: method biasa di induk memanggil fungsi virtual murni, dan turunanlah yang nanti menjawab.

Buat class abstrak `Tiket`: atribut `protected` `int jumlah`, konstruktor, destruktor virtual, `virtual int hargaSatuan() const = 0;`, method biasa `int total() const` (jumlah × `hargaSatuan()`), dan `void cetak() const` yang mencetak `<jumlah> x <hargaSatuan()> = <total()>`.

Turunannya hanya mengisi `hargaSatuan()`: `TiketReguler` 35000, `TiketPremium` 60000, `TiketAnak` 20000.

Contoh: `premium 3` → `3 x 60000 = 180000`; `anak 2` → `2 x 20000 = 40000`.

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: jenis (`reguler`, `premium`, `anak`) dan jumlah tiket.

**Keluaran.** Satu baris.

**Batasan.** 1 ≤ jumlah ≤ 20

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Larik Bentuk Abstrak (`larik-bentuk-abstrak`)

Objek `Bentuk` tidak bisa dibuat, tetapi **pointer** `Bentuk *` tetap boleh ada, dan larik `Bentuk *daftar[10]` bisa menampung campuran semua turunannya.

Buat class abstrak `Bentuk` dengan tiga fungsi virtual murni — `string nama() const`, `int luas() const`, `int keliling() const` — destruktor virtual, dan method biasa `void cetak() const` yang mencetak `<nama>: luas <luas>, keliling <keliling>`.

Turunannya: `Persegi` (sisi; nama `persegi`), `PersegiPanjang` (panjang, lebar; nama `persegi panjang`), dan `Segitiga` siku-siku (alas, tinggi, sisi miring; nama `segitiga`; luas = alas × tinggi / 2; keliling = jumlah ketiga sisi).

Baca n bentuk ke dalam larik, panggil `cetak()` untuk tiap bentuk, lalu cetak jumlah luas dan jumlah keliling. Hapus semua objek di akhir.

Contoh: `persegi 4`, `panjang 2 5`, `segitiga 3 4 5` →

```
persegi: luas 16, keliling 16
persegi panjang: luas 10, keliling 14
segitiga: luas 6, keliling 12
Total luas: 32
Total keliling: 42
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: `persegi <sisi>`, `panjang <panjang> <lebar>`, atau `segitiga <alas> <tinggi> <miring>`.

**Keluaran.** n baris bentuk, lalu `Total luas: …` dan `Total keliling: …`.

**Batasan.** 1 ≤ n ≤ 8; tiap ukuran antara 1 dan 100; alas × tinggi selalu genap

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Membaca Sensor (`baca-sensor`)

Setiap sensor menyimpan angka mentah 0–1023 dan tempat pemasangannya. Itu sama untuk semua sensor, jadi disimpan di class abstrak. Cara mengubah angka mentah menjadi nilai, dan satuannya, berbeda tiap jenis.

**`Sensor`** (abstrak) — atribut `protected` `string tempat` dan `int mentah`; konstruktor `Sensor(const string &t, int m)`; `virtual int nilai() const = 0;`; `virtual string satuan() const = 0;`; method biasa `void lapor() const` yang mencetak `<tempat>: <nilai()> <satuan()>`.

Turunannya (semua pembagian bulat):

- `SensorSuhu` — nilai = mentah / 10 − 40; satuan `C`;
- `SensorJarak` — nilai = mentah × 2; satuan `cm`;
- `SensorCahaya` — nilai = mentah × 100 / 1023; satuan `%`.

Baca n sensor ke `Sensor *sensor[10]`, lalu panggil `lapor()` untuk tiap sensor.

Contoh: `suhu dapur 655`, `jarak garasi 120`, `cahaya teras 512` →

```
dapur: 25 C
garasi: 240 cm
teras: 50 %
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: `<jenis> <tempat> <mentah>` dengan jenis `suhu`, `jarak`, atau `cahaya`.

**Keluaran.** n baris.

**Batasan.** 1 ≤ n ≤ 8; 0 ≤ mentah ≤ 1023; tempat satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Melipat Data (`lipat-data`)

Menjumlah, mencari yang terbesar, dan menghitung bilangan genap punya kerangka yang sama: mulai dari sebuah nilai awal, lalu gabungkan dengan tiap data satu per satu. Kerangka itu ditulis **satu kali** di class abstrak.

**`Pengolah`** (abstrak) —
- `virtual string nama() const = 0;`
- `virtual int awal() const = 0;`
- `virtual int gabung(int hasil, int x) const = 0;`
- method biasa `int proses(const int data[], int n) const`: `hasil = awal()`, lalu untuk tiap data berurutan `hasil = gabung(hasil, data[k])`; kembalikan `hasil`.

Turunannya (tidak ada yang menulis perulangan sendiri):

| class | nama | awal | gabung(hasil, x) |
|---|---|---|---|
| `Jumlah` | `jumlah` | 0 | hasil + x |
| `Terbesar` | `terbesar` | −1000 | yang lebih besar di antara hasil dan x |
| `Genap` | `genap` | 0 | hasil + 1 bila x genap, selain itu hasil |
| `Kuadrat` | `kuadrat` | 0 | hasil + x × x |

Baca n data, lalu m nama pengolah. Untuk tiap nama, buat objeknya lewat fungsi `Pengolah *buatPengolah(const string &jenis)` dan cetak `<nama()>: <proses(data, n)>`.

Contoh: data `3 -4 7 10`, pengolah `jumlah terbesar genap kuadrat` →

```
jumlah: 16
terbesar: 10
genap: 2
kuadrat: 174
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan. Baris ketiga: m. Baris keempat: m nama pengolah.

**Keluaran.** m baris.

**Batasan.** 1 ≤ n ≤ 10; tiap data antara −100 dan 100; 1 ≤ m ≤ 4

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Tangki Kendaraan (`tangki-kendaraan`)

Semua kendaraan berjalan dan mengisi bensin dengan cara yang sama; yang berbeda hanya dua angka: borosnya dan kapasitas tangkinya. Class abstrak menyimpan keadaan dan aturan bersama, turunan hanya menjawab dua angka itu.

**`Kendaraan`** (abstrak) — atribut `protected` `int bbm` (isi tangki, mililiter) dan `int jarak` (mulai 0); konstruktor `Kendaraan(int b)`; `getBbm()`, `getJarak()`;
- `virtual int boros() const = 0;` — mililiter per kilometer;
- `virtual int kapasitas() const = 0;` — mililiter;
- method biasa `int jalan(int km)`: kendaraan menempuh sejauh yang diminta, tetapi tidak lebih dari `bbm / boros()` kilometer (pembagian bulat); kurangi `bbm`, tambah `jarak`, kembalikan kilometer yang ditempuh;
- method biasa `void isi(int ml)`: tambah `bbm`, tetapi tidak melebihi `kapasitas()`.

Turunannya: `Motor` (boros 25, kapasitas 4000), `Mobil` (80, 40000), `Truk` (250, 100000).

Baca jenis dan isi tangki awal, lalu q perintah:

- `jalan <km>` — cetak `Jalan <ditempuh> km, sisa <bbm> ml`; bila yang ditempuh kurang dari yang diminta, cetak juga baris `Bensin tidak cukup`;
- `isi <ml>` — cetak `Tangki <bbm> ml`.

Di akhir cetak `Total jarak: <jarak> km`.

Contoh: `motor 1000`; `jalan 30`, `jalan 20`, `isi 5000`, `jalan 100` →

```
Jalan 30 km, sisa 250 ml
Jalan 10 km, sisa 0 ml
Bensin tidak cukup
Tangki 4000 ml
Jalan 100 km, sisa 1500 ml
Total jarak: 140 km
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: jenis (`motor`, `mobil`, `truk`) dan isi tangki awal. Baris kedua: q. Lalu q baris perintah.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ q ≤ 8; isi awal tidak melebihi kapasitas; 1 ≤ km ≤ 400; 500 ≤ ml ≤ 80000

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Gudang Aset (`gudang-aset`)

Sebuah gudang mencatat aset militer dan mengerahkannya. Seluruh program — daftar, pencarian, perintah — hanya mengenal tipe abstrak `Aset`; hanya fungsi pabrik yang tahu class konkretnya.

**`Aset`** (abstrak) — atribut `protected` `string id` dan `int kesiapan`; konstruktor `Aset(const string &i, int k)`; **destruktor virtual yang mencetak `<id> dibongkar`**; `getId()`, `getKesiapan()`;
- `virtual string jenis() const = 0;`
- `virtual string aksi() const = 0;`
- `virtual int aus() const = 0;`
- method biasa `bool kerahkan()`: bila `kesiapan` di bawah 70, kembalikan `false`; bila tidak, cetak `<id> <aksi()>`, kurangi `kesiapan` dengan `aus()`, kembalikan `true`;
- method biasa `void rawat()`: `kesiapan` menjadi 100.

| class | jenis | aksi | aus |
|---|---|---|---|
| `Tank` | `tank` | `bergerak di darat` | 20 |
| `Pesawat` | `pesawat` | `terbang di udara` | 30 |
| `Radar` | `radar` | `memindai langit` | 5 |

Fungsi pabrik `Aset *buatAset(const string &jenis, const string &id, int kesiapan)` mengembalikan `nullptr` untuk jenis lain. Simpan aset di `Aset *daftar[20]` menurut urutan pendaftaran.

Perintah (sampai `selesai`):

- `tambah <jenis> <id> <kesiapan>` — bila id sudah terdaftar: `<id> sudah ada`; bila tidak dan jenisnya tidak dikenal: `Jenis <jenis> tidak dikenal`; selain itu daftarkan dan cetak `<id> terdaftar`;
- `kerahkan <id>` — panggil `kerahkan()`; bila hasilnya `false` cetak `<id> belum siap (<kesiapan>)`;
- `rawat <id>` — cetak `<id> dirawat`;
- `hapus <id>` — `delete` aset itu (destruktornya yang mencetak) dan rapatkan larik.

Untuk tiga perintah terakhir, bila id tidak terdaftar cetak `<id> tidak ada`.

Setelah `selesai`: cetak tiap aset yang tersisa sebagai `<id> <jenis> <kesiapan>`, lalu `Sisa: <banyaknya>`, lalu `delete` semuanya menurut urutan daftar.

Contoh: `tambah tank T-1 90`, `tambah kapal K-1 80`, `tambah radar T-1 100`, `tambah radar R-1 69`, `kerahkan T-1`, `kerahkan T-1`, `kerahkan T-1`, `kerahkan R-1`, `rawat R-1`, `kerahkan R-1`, `hapus T-1`, `hapus T-1`, `selesai` →

```
T-1 terdaftar
Jenis kapal tidak dikenal
T-1 sudah ada
R-1 terdaftar
T-1 bergerak di darat
T-1 bergerak di darat
T-1 belum siap (50)
R-1 belum siap (69)
R-1 dirawat
R-1 memindai langit
T-1 dibongkar
T-1 tidak ada
R-1 radar 95
Sisa: 1
R-1 dibongkar
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Beberapa baris perintah, diakhiri baris `selesai`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** Paling banyak 14 perintah; 0 ≤ kesiapan ≤ 100; id satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Pintu Putar (`pintu-putar`)

Pintu putar stasiun selalu berada dalam satu **keadaan**, dan setiap keadaan tahu sendiri keadaan apa yang menyusul sebuah peristiwa. `main` hanya memegang satu pointer `Keadaan *` dan tidak pernah bertanya "sedang dalam keadaan apa".

**`Keadaan`** (abstrak) — atribut `private` `string nama`, konstruktor `Keadaan(const string &n)`, `getNama()`, dan

`virtual Keadaan *terima(const string &peristiwa, int &lewat) = 0;`

yang mengembalikan **objek keadaan baru** (`new ...`) bila keadaan berganti, atau `this` bila tetap.

Turunannya:

- `Terkunci` (nama `Terkunci`) — `koin` → `Terbuka`; `tendang` → `Rusak`; peristiwa lain: tetap;
- `Terbuka` (nama `Terbuka`) — `dorong` → satu orang lewat (`lewat` bertambah 1) lalu `Terkunci`; `tendang` → `Rusak`; peristiwa lain: tetap;
- `Rusak` (nama `Rusak`) — `perbaiki` → `Terkunci`; peristiwa lain: tetap.

Karena ketiga class saling menyebut, deklarasikan dulu semuanya, lalu tulis isi `terima` di luar class (`Keadaan *Terkunci::terima(...) { ... }`).

Pintu mulai `Terkunci`. Untuk tiap peristiwa panggil `terima`. Bila hasilnya objek lain: `delete` keadaan lama, pakai yang baru, cetak `<peristiwa>: <nama baru>`. Bila sama: cetak `<peristiwa>: tetap <nama>`. Di akhir cetak `Lewat: <banyak orang>` dan `Akhir: <nama keadaan>`.

Contoh: `dorong koin koin dorong tendang koin perbaiki` →

```
dorong: tetap Terkunci
koin: Terbuka
koin: tetap Terbuka
dorong: Terkunci
tendang: Rusak
koin: tetap Rusak
perbaiki: Terkunci
Lewat: 1
Akhir: Terkunci
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Baris kedua: n peristiwa (`koin`, `dorong`, `tendang`, `perbaiki`).

**Keluaran.** n baris, lalu `Lewat: …` dan `Akhir: …`.

**Batasan.** 1 ≤ n ≤ 15

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Mesin Instruksi (`mesin-instruksi`)

Sebuah mesin kecil punya empat register `a`, `b`, `c`, `d` (bertipe `long long`, mula-mula 0) dan sebuah program berisi n instruksi bernomor 1 sampai n. Mesin tidak tahu jenis instruksinya: ia hanya memanggil satu fungsi virtual murni yang menjalankan instruksi dan **mengembalikan nomor instruksi berikutnya**.

**`Instruksi`** (abstrak) — atribut `protected` `int reg` (indeks register yang dikenai: 0 untuk `a` … 3 untuk `d`), konstruktor `Instruksi(int r)`, destruktor virtual, dan

`virtual int jalankan(long long nilai[], int pc) const = 0;`

dengan `nilai` larik keempat register dan `pc` nomor instruksi ini.

| class | masukan | yang dilakukan | nilai kembali |
|---|---|---|---|
| `Isi` | `isi x v` | register x = v | pc + 1 |
| `Tambah` | `tambah x y` | register x += register y | pc + 1 |
| `Kurang` | `kurang x v` | register x −= v | pc + 1 |
| `Cetak` | `cetak x` | mencetak isi register x pada satu baris | pc + 1 |
| `Lompat` | `lompat x t` | tidak mengubah apa pun | t bila register x ≠ 0, selain itu pc + 1 |

Baca program ke `Instruksi *daftar[12]`. Mulai dari `pc = 1`; selama `pc` tidak melebihi n, jalankan instruksi nomor `pc` dan ganti `pc` dengan nilai kembalinya. Bila 50 instruksi sudah dijalankan dan program belum selesai, cetak `Batas langkah` dan berhenti. Di akhir (selesai atau dihentikan) cetak `a=<a> b=<b> c=<c> d=<d>`.

Contoh: `isi a 3`, `isi b 5`, `tambah c b`, `cetak c`, `kurang a 1`, `lompat a 3` →

```
5
10
15
a=0 b=5 c=15 d=0
```

Program `isi a 1`, `lompat a 2` tidak pernah selesai: keluarannya `Batas langkah` lalu `a=1 b=0 c=0 d=0`.

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris instruksi.

**Keluaran.** Keluaran instruksi `cetak`, mungkin `Batas langkah`, lalu satu baris isi register.

**Batasan.** 1 ≤ n ≤ 12; x dan y salah satu dari `a`, `b`, `c`, `d`; 0 ≤ v ≤ 99; 1 ≤ t ≤ n

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Sewa Kendaraan (`sewa-kendaraan`)

Sebuah tempat persewaan mengelola armadanya lewat tipe abstrak `Kendaraan`. Status sewa dan cara menghitung tagihan sama untuk semua kendaraan dan disimpan di class abstrak; tarif dan denda dijawab tiap jenis.

**`Kendaraan`** (abstrak) — atribut `private` `string kode`, `bool disewa` (mula-mula `false`), `int janji` (lama sewa yang dijanjikan); `getKode()`; `bool sedangDisewa() const`;
- `virtual string jenis() const = 0;`
- `virtual int tarif() const = 0;` — per hari;
- `virtual int denda(int telat) const = 0;` — untuk `telat` hari keterlambatan;
- `void sewa(int hari)`: tandai disewa dan catat `janji = hari`;
- `int kembali(int pakai)`: tandai tidak disewa; telat = pakai − janji (paling kecil 0); kembalikan `tarif() × pakai + denda(telat)`.

| class | jenis | tarif | denda(telat) |
|---|---|---|---|
| `Mobil` | `mobil` | 300000 | 100000 × telat |
| `Motor` | `motor` | 75000 | 25000 × telat, paling besar 100000 |
| `Sepeda` | `sepeda` | 20000 | 0 |
| `Bus` (banyak kursi s) | `bus` | 500000 + 10000 × s | 2 × tarif × telat |

Masukan: n, lalu n kendaraan (`mobil <kode>`, `motor <kode>`, `sepeda <kode>`, `bus <kode> <s>`) ke `Kendaraan *armada[5]`, lalu perintah sampai `selesai`:

- `sewa <kode> <hari>` — `<kode> sedang disewa` bila sedang disewa; selain itu `<kode> disewa <hari> hari`;
- `kembali <kode> <pakai>` — `<kode> tidak sedang disewa` bila tidak sedang disewa; selain itu `<kode> kembali: <tagihan>`;
- `daftar` — tiap kendaraan yang **tidak** sedang disewa, menurut urutan armada: `<kode> <jenis> <tarif>`; bila tidak ada: `Semua disewa`.

Untuk `sewa` dan `kembali`, bila kode tidak ada di armada: `<kode> tidak ada`.

Di akhir cetak `Pendapatan: <jumlah semua tagihan>` dan `Masih disewa: <banyak kendaraan yang belum kembali>`.

Contoh: armada `mobil K1`, `motor K2`, `bus K3 30`; perintah `sewa K1 2`, `sewa K1 3`, `sewa K2 1`, `daftar`, `kembali K1 4`, `kembali K2 9`, `kembali K2 1`, `sewa K9 1`, `sewa K3 2`, `selesai` →

```
K1 disewa 2 hari
K1 sedang disewa
K2 disewa 1 hari
K3 bus 800000
K1 kembali: 1400000
K2 kembali: 775000
K2 tidak sedang disewa
K9 tidak ada
K3 disewa 2 hari
Pendapatan: 2175000
Masih disewa: 1
```

**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris kendaraan. Lalu baris-baris perintah, diakhiri `selesai`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 5; kode berbeda-beda; paling banyak 14 perintah; 1 ≤ hari ≤ 7; 1 ≤ pakai ≤ 10; 20 ≤ s ≤ 50

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `ABSTRACT_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
