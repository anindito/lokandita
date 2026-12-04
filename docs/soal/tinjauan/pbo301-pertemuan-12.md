# Lembar tinjauan — PBO301 pertemuan 12

Sumber: `docs/soal/pbo301-pertemuan-12.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Terbesar dari Dua (`terbesar-dua`); Tukar Dua Nilai (`tukar-nilai`); Cetak Berulang (`cetak-berulang`); Kotak Serbaguna (`kotak-sederhana`); Deduksi atau Eksplisit (`deduksi-atau-eksplisit`); Pasangan Dua Tipe (`pasangan-sederhana`); Tiga Overload Menjadi Satu (`gandakan-satu-template`); Banding Dua Nilai (`banding-dua-nilai`)
- **Mudah:** Overload Function Template (`terbesar-overload`); Balik Larik Tipe Apa Pun (`balik-larik`); Cari di Larik (`cari-di-larik`); Banding Dua Tipe Berbeda (`banding-beda-tipe`); Tumpukan Serbaguna (`tumpukan-sederhana`); Larik Berukuran Tetap (`larik-ukuran-tetap`); Pasangan yang Ditukar (`pasangan-tukar`); Jumlah Larik Tipe Apa Pun (`jumlah-larik-generik`)
- **Mudah-sedang:** Urutkan Tipe Apa Pun (`urutkan-generik`); Prajurit Terkuat (`prajurit-terkuat`); Tumpukan dengan Perintah (`tumpukan-perintah`); Penghitung per Instansiasi (`kotak-penghitung`); Argumen Template Bawaan (`argumen-bawaan`); Fungsi Anggota yang Juga Template (`anggota-template`)
- **Sedang:** Antrean Melingkar (`antrean-generik`); Larik Dinamis (`larik-dinamis`); Rentang Nilai (`rentang-nilai`); Urutkan dengan Pembanding (`urutkan-dengan-pembanding`); Kamus Dua Tipe (`kamus-generik`); Gabung Dua Larik (`larik-gabung`)
- **Sulit:** Kurung Seimbang (`kurung-seimbang`); Daftar Berantai Terurut (`daftar-terurut`); Matriks Berukuran di Tipenya (`matriks-generik`); Antrean Giliran (`antrean-giliran`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Terbesar dari Dua (`terbesar-dua`)

Fungsi `int terbesar(int a, int b)` hanya berlaku untuk `int`. Untuk `double` dan `string` kita harus menulis fungsi yang isinya sama persis. **Function template** menulisnya satu kali; kompiler membuat versi untuk tiap tipe yang dipakai.

Tulis **satu** function template

```
template <typename T>
T terbesar(T a, T b)
```

yang mengembalikan nilai yang lebih besar menurut operator `<` (untuk `string`: urutan abjad).

Baca kata tipe (`int`, `double`, atau `string`) lalu dua nilai bertipe itu, dan cetak `terbesar(a, b)`. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Contoh: `int 3 9` → `9`; `double 2.5 -1.0` → `2.5`; `string apel jeruk` → `jeruk`.

**Kode harus memuat function template (`template <...>` di depan sebuah fungsi)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: kata tipe, lalu dua nilai.

**Keluaran.** Satu baris: nilai yang lebih besar.

**Batasan.** Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil tanpa spasi

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Banding Dua Nilai (`banding-dua-nilai`)

Tulis function template

```
template <typename T>
int banding(const T &a, const T &b)
```

yang mengembalikan -1 bila a lebih kecil dari b, 1 bila a lebih besar, dan 0 bila sama. Di dalamnya pakailah **hanya operator `<`**: dengan begitu template ini berlaku untuk setiap tipe yang punya `<`.

Baca kata tipe (`int`, `double`, atau `string`) dan dua nilai, lalu cetak `<a> < <b>`, `<a> > <b>`, atau `<a> = <b>` menurut hasil `banding(a, b)`. Kata dibandingkan menurut abjad. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Contoh: `int 3 9` → `3 < 9`; `string salak apel` → `salak > apel`; `double 2.5 2.5` → `2.5 = 2.5`.

Petunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan.

**Kode harus memuat function template (`template <...>` di depan sebuah fungsi)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: kata tipe, lalu dua nilai.

**Keluaran.** Satu baris seperti contoh.

**Batasan.** Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil tanpa spasi

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Overload Function Template (`terbesar-overload`)

Function template boleh di-overload seperti fungsi biasa. Tulis tiga function template bernama sama:

- `template <typename T> T terbesar(T a, T b)` — terbesar dari dua nilai;
- `template <typename T> T terbesar(T a, T b, T c)` — terbesar dari tiga nilai; panggil versi dua nilai di dalamnya;
- `template <typename T> T terbesar(const T data[], int n)` — terbesar dari larik berisi n nilai.

Baca kata tipe (`int`, `double`, atau `string`) dan n, lalu n nilai. Bila n = 2 panggil versi pertama dan cetak `dua: <hasil>`; bila n = 3 panggil versi kedua dan cetak `tiga: <hasil>`; selain itu simpan di larik, panggil versi ketiga dan cetak `larik: <hasil>`. Kompiler memilih versinya dari banyak dan bentuk argumen. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Contoh: `int 2` lalu `4 9` → `dua: 9`; `string 3` lalu `salak apel jeruk` → `tiga: salak`; `double 4` lalu `1.5 -2.0 7.5 3.0` → `larik: 7.5`.

Petunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan.

**Kode harus memuat function template (`template <...>` di depan sebuah fungsi)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: kata tipe dan n. Baris kedua: n nilai.

**Keluaran.** Satu baris seperti contoh.

**Batasan.** Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil tanpa spasi; 2 ≤ n ≤ 6

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Jumlah Larik Tipe Apa Pun (`jumlah-larik-generik`)

Di dalam template kita tidak tahu apa "nol"-nya tipe `T`. Ungkapan **`T()`** memberi nilai bawaan tipe itu: 0 untuk `int`, 0.0 untuk `double`, dan string kosong untuk `string`.

Tulis function template

```
template <typename T>
T jumlah(const T data[], int n)
```

yang memulai dengan `T total = T();` lalu menambahkan tiap elemen dengan operator `+`, dari indeks 0 sampai n - 1. Untuk bilangan hasilnya jumlah; untuk `string` hasilnya semua kata disambung.

Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai; cetak `Jumlah: <hasil>`. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Contoh: `int 3` lalu `4 -9 10` → `Jumlah: 5`; `double 2` lalu `1.5 2.5` → `Jumlah: 4`; `string 3` lalu `sa lak ku` → `Jumlah: salakku`.

Petunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan.

**Kode harus memuat function template (`template <...>` di depan sebuah fungsi)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: kata tipe dan n. Baris kedua: n nilai.

**Keluaran.** Satu baris: `Jumlah: <hasil>`.

**Batasan.** Tipe `int`, `double`, atau `string`; 1 ≤ n ≤ 8; bilangan bulat antara -50 dan 99; bilangan pecahan kelipatan 0.5 antara -20.0 dan 40.0; kata terdiri atas huruf kecil

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Urutkan Tipe Apa Pun (`urutkan-generik`)

Algoritma pengurutan tidak peduli apa yang diurutkannya, asal dua elemen bisa dibandingkan. Itu sebabnya pengurutan cocok ditulis sebagai template.

Tulis sendiri (tanpa `std::sort`) function template

```
template <typename T>
void urutkan(T data[], int n)
```

yang mengurutkan larik dari kecil ke besar memakai operator `<` saja, dengan algoritma pilihanmu (misalnya *selection sort*). Tulis juga `template <typename T> void tukar(T &a, T &b)` dan `template <typename T> void cetakLarik(const T data[], int n)` (elemen dipisahkan satu spasi) dan pakai keduanya.

Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai; urutkan lalu cetak. Kata diurutkan menurut abjad. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Contoh: `int 5` lalu `4 -2 9 0 4` → `-2 0 4 4 9`; `string 3` lalu `salak apel duku` → `apel duku salak`.

Petunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan.

**Kode harus memuat function template (`template <...>` di depan sebuah fungsi)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: kata tipe dan n. Baris kedua: n nilai.

**Keluaran.** Satu baris: n nilai terurut naik.

**Batasan.** Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil tanpa spasi; 1 ≤ n ≤ 10

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Fungsi Anggota yang Juga Template (`anggota-template`)

Sebuah fungsi anggota boleh punya parameter template **sendiri**, di samping parameter class-nya. Di dalam `Kotak<T>`, method berikut menerima kotak bertipe isi apa pun:

```
template <typename U>
bool lebihBesar(const Kotak<U> &lain) const
```

Buat class template `Kotak<T>` (atribut privat `T isi`, konstruktor `Kotak(const T &x)`, `T ambil() const`) dengan dua **fungsi anggota template**:

- `lebihBesar` seperti di atas — `true` bila isi kotak ini lebih besar daripada isi `lain`. `Kotak<U>` adalah class lain, jadi atribut privatnya tidak terjangkau: pakai `lain.ambil()`;
- `template <typename U> Kotak<U> sebagai() const` — mengembalikan kotak baru berisi `static_cast<U>(isi)`.

Baca n, lalu n baris berisi `int` a dan `double` b. Buat `Kotak<int> ka(a)` dan `Kotak<double> kb(b)`, lalu cetak tiga baris:

- `<a> > <b>: ` diikuti `ya` atau `tidak` — hasil `ka.lebihBesar(kb)`;
- `<b> sebagai int: <c>` — c adalah isi `kb.sebagai<int>()` (bagian pecahannya dibuang);
- `<a> > <c>: ` diikuti `ya` atau `tidak` — hasil `ka.lebihBesar(...)` terhadap kotak hasil `sebagai<int>()` tadi.

Contoh: `7 6.5` →

```
7 > 6.5: ya
6.5 sebagai int: 6
7 > 6: ya
```

Untuk `-2 -2.5`: `-2 > -2.5: ya`, `-2.5 sebagai int: -2`, `-2 > -2: tidak`.

**Kode harus memuat class template (`template <...>` di depan sebuah class)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: a dan b.

**Keluaran.** Tiga baris untuk tiap baris masukan.

**Batasan.** 1 ≤ n ≤ 4; a antara -9 dan 20; b bersatu angka desimal (bukan 0), antara -11.0 dan 22.0

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Antrean Melingkar (`antrean-generik`)

Antrean (*queue*): yang masuk pertama keluar pertama. Buat class template dengan satu parameter tipe dan satu parameter non-tipe:

```
template <typename T, int N>
class Antrean
```

Isinya disimpan di `T data[N]` sebagai **larik melingkar**: catat indeks `depan` dan `banyak`; elemen ke-i dari depan berada di `data[(depan + i) % N]`, sehingga tidak ada elemen yang perlu digeser. Sediakan:

- `bool masuk(const T &x)` — menaruh x di belakang; `false` bila antrean sudah berisi N nilai;
- `bool keluar(T &hasil)` — melepas nilai terdepan ke `hasil`; `false` bila kosong;
- `int ukuran() const`;
- `T lihat(int i) const` — nilai ke-i dari depan (0 = terdepan), tanpa melepasnya.

Baris pertama masukan adalah kata tipe (`int`, `double`, atau `string`); program memakai `Antrean<tipe, 4>`. Lalu perintah sampai `selesai`:

- `masuk <x>` — cetak `<x> masuk`, atau `Penuh` bila ditolak;
- `keluar` — cetak `<x> keluar`, atau `Kosong`.

Setelah `selesai`, cetak `Isi:` diikuti isi antrean dari depan ke belakang, masing-masing didahului satu spasi; bila kosong cetak `Isi: -`. Jangan memakai `std::queue`. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Contoh: `int`, lalu `masuk 1`, `masuk 2`, `masuk 3`, `masuk 4`, `masuk 5`, `keluar`, `masuk 6`, `keluar`, `selesai` →

```
1 masuk
2 masuk
3 masuk
4 masuk
Penuh
1 keluar
6 masuk
2 keluar
Isi: 3 4 6
```

Petunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan.

**Kode harus memuat class template (`template <...>` di depan sebuah class)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: kata tipe. Lalu perintah, diakhiri `selesai`.

**Keluaran.** Satu baris untuk tiap perintah, lalu baris `Isi:`.

**Batasan.** Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil tanpa spasi; paling banyak 14 perintah

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Gabung Dua Larik (`larik-gabung`)

Ukuran yang menjadi parameter template ikut **ditebak** kompiler dari argumen sebuah function template, dan boleh dihitung: menggabungkan `Larik<T, 3>` dengan `Larik<T, 2>` menghasilkan `Larik<T, 5>` — tipe yang lain lagi.

Buat class template `template <typename T, int N> class Larik` dengan atribut privat `T data[N]`, `int ukuran() const`, serta `T &operator[](int i)` dan versi `const`-nya.

Lalu tulis tiga **function template** di luar class:

- `template <typename T, int N> void cetak(const Larik<T, N> &a)` — mencetak `<N>:` diikuti tiap elemen yang didahului satu spasi;
- `template <typename T, int N> T jumlah(const Larik<T, N> &a)` — mulai dari `T()` lalu menambahkan tiap elemen dengan `+` (untuk `string`: menyambung);
- `template <typename T, int N, int M> Larik<T, N + M> gabung(const Larik<T, N> &a, const Larik<T, M> &b)` — isi a diikuti isi b.

Baca kata tipe (`int`, `double`, atau `string`), lalu 3 nilai untuk `Larik<tipe, 3> a` dan 2 nilai untuk `Larik<tipe, 2> b`. Buat `c = gabung(a, b)` dan `d = gabung(c, a)`. Cetak a, b, c, d dengan `cetak`, lalu `Jumlah: <jumlah(d)>`. Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`.

Untuk `int`, `1 2 3`, `4 5`:

```
3: 1 2 3
2: 4 5
5: 1 2 3 4 5
8: 1 2 3 4 5 1 2 3
Jumlah: 21
```

Petunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan.

**Kode harus memuat class template dan function template (`template <...>` di depan sebuah class dan di depan sebuah fungsi)**: keluaran yang benar tanpa keduanya hanya mendapat setengah nilai.

**Masukan.** Baris pertama: kata tipe. Baris kedua: 3 nilai. Baris ketiga: 2 nilai.

**Keluaran.** Lima baris seperti contoh.

**Batasan.** Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan kelipatan 0.5 antara -20.0 dan 40.0; kata terdiri atas huruf kecil

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`, `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Kurung Seimbang (`kurung-seimbang`)

Satu class template dipakai dengan **dua tipe sekaligus** dalam satu program: `Tumpukan<char>` menyimpan kurung buka yang belum ditutup, `Tumpukan<int>` menyimpan posisinya.

Buat class template `Tumpukan<T>` (di atas larik `T data[100]`; jangan memakai `std::stack`) dengan `void dorong(const T &x)`, `T ambil()`, `T puncak() const`, `bool kosong() const`, dan `int ukuran() const`. Karena exception belum dipelajari, `ambil()` dan `puncak()` pada tumpukan kosong mengembalikan nilai bawaan **`T()`** (untuk `char`: karakter nol, yang bukan kurung apa pun).

Baca satu kata berisi huruf, angka, dan kurung `( ) [ ] { }`. Telusuri dari kiri; posisi dihitung mulai 1.

- Kurung buka: dorong karakternya dan posisinya.
- Kurung tutup: ambil dari kedua tumpukan. Bila tumpukan kosong atau kurung buka yang terambil bukan pasangannya, cetak `Salah di posisi <p>` (p = posisi kurung tutup itu) dan berhenti.
- Karakter lain dilewati.

Bila sampai akhir tidak ada kesalahan: jika masih ada kurung buka yang belum ditutup, cetak `Belum ditutup: posisi <p>` dengan p posisi kurung buka yang **paling akhir** dibuka dan belum ditutup; jika tidak ada, cetak `Seimbang, kedalaman <d>` dengan d banyak isi tumpukan terbesar yang pernah terjadi.

Contoh: `a(b[c]{d})` → `Seimbang, kedalaman 2`; `(a]b` → `Salah di posisi 3`; `x)` → `Salah di posisi 2`; `((a)[` → `Belum ditutup: posisi 5`.

**Kode harus memuat class template (`template <...>` di depan sebuah class)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: satu kata tanpa spasi.

**Keluaran.** Satu baris seperti contoh.

**Batasan.** Panjang kata 1 sampai 50; hanya huruf kecil, angka, dan kurung `( ) [ ] { }`

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Antrean Giliran (`antrean-giliran`)

Argumen sebuah template boleh berupa **instansiasi template lain**: `Antrean<Pasangan<string, int>>` adalah antrean yang tiap isinya sepasang nama dan bilangan.

Buat dua class template (tanpa `std::queue` dan `std::pair`):

- `Pasangan<T1, T2>` — konstruktor tanpa parameter (kedua isi bernilai bawaan `T1()` dan `T2()`), konstruktor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const`, `T2 kedua() const`, `void aturKedua(const T2 &b)`;
- `Antrean<T>` — larik melingkar berkapasitas 16 dengan `bool kosong() const`, `void masuk(const T &x)`, dan `T keluar()` (melepas dan mengembalikan yang terdepan; hanya dipanggil saat tidak kosong).

Sebuah loket melayani orang secara bergiliran. Baca n dan jatah waktu q, lalu n baris `<nama> <perlu>` — waktu layanan yang masih diperlukan orang itu. Masukkan semuanya, menurut urutan masukan, ke `Antrean<Pasangan<string, int>>`.

Selama antrean belum kosong: keluarkan orang terdepan; ia dilayani selama `min(q, perlu)` satuan waktu — jam bertambah sebanyak itu, kebutuhannya berkurang sebanyak itu, dan ini dihitung satu giliran. Bila kebutuhannya masih tersisa ia masuk lagi ke **belakang** antrean; bila habis, cetak `<nama> selesai pada <jam>` dan masukkan namanya ke sebuah `Antrean<string>`.

Terakhir cetak `Urutan selesai:` diikuti nama-nama dari `Antrean<string>` itu (masing-masing didahului satu spasi), lalu `Total giliran: <banyak giliran>`.

Contoh: n = 3, q = 2; `Andi 3`, `Budi 2`, `Citra 5` →

```
Budi selesai pada 4
Andi selesai pada 7
Citra selesai pada 10
Urutan selesai: Budi Andi Citra
Total giliran: 6
```

**Kode harus memuat class template (`template <...>` di depan sebuah class)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n dan q. Lalu n baris: nama dan waktu yang diperlukan.

**Keluaran.** n baris `... selesai pada ...`, lalu dua baris ringkasan.

**Batasan.** 1 ≤ n ≤ 6; 1 ≤ q ≤ 4; waktu yang diperlukan 1 sampai 9; nama satu kata dan berbeda-beda

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
