# Lembar tinjauan — PBO301 pertemuan 13

Sumber: `docs/soal/pbo301-pertemuan-13.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Tampil Khusus bool (`tampil-khusus-bool`); Tumpukan Generik (`tumpukan-generik`); Balik dengan std::stack (`balik-dengan-stack`); Urut Naik dan Turun (`urut-naik-turun`); Himpunan Unik (`himpunan-unik`); Cari Posisi (`cari-posisi`); Statistik Nilai (`statistik-nilai`); Pemilik Tunggal (`pemilik-tunggal`)
- **Mudah:** Ubah ke Teks (`ubah-ke-teks`); Terbesar untuk const char * (`terbesar-cstring`); Antrean Melingkar Generik (`antrean-melingkar`); Frekuensi Kata (`frekuensi-kata`); Peringkat Nilai (`peringkat-nilai`); Antrean Loket (`antrean-loket`); Pindah Kepemilikan (`pindah-kepemilikan`); Hitung Pemilik (`hitung-pemilik`)
- **Mudah-sedang:** Larik Khusus bool (`larik-bool`); Kotak untuk Pointer (`kotak-pointer`); Daftar Berantai Generik (`daftar-berantai-generik`); Jendela Geser (`jendela-geser`); Katalog Buku (`katalog-buku`); Bentuk dengan Pointer Pintar (`bentuk-pintar`)
- **Sedang:** Pasangan dengan Tiga Versi (`pasangan-khusus`); Daftar Berantai Terurut (`daftar-terurut`); Satu Tumpukan, Dua Tipe (`tumpukan-dua-tipe`); Objek Fungsi (`objek-fungsi`); Nilai per Mahasiswa (`nilai-per-mahasiswa`); Pemantau yang Tidak Memiliki (`pemantau-lemah`)
- **Sulit:** Daftar dengan Iterator Sendiri (`daftar-beriterator`); Pendaftaran Mata Kuliah (`pendaftaran-kuliah`); Klasemen Liga (`klasemen-liga`); Rantai yang Membersihkan Diri (`rantai-unik`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Tampil Khusus bool (`tampil-khusus-bool`)

Fungsi template `tampil` di bawah bekerja untuk semua tipe, tetapi untuk `bool` hasilnya kurang enak dibaca (`1` atau `0`). **Spesialisasi penuh** memberi satu tipe tertentu implementasinya sendiri; kompiler memilihnya setiap kali `T` adalah tipe itu.

Tulis fungsi template `template <typename T> void tampil(const T &nilai)` yang mencetak `Nilai: <nilai>`.

Tambahkan spesialisasinya, `template <> void tampil<bool>(const bool &nilai)`, yang mencetak `Nilai: benar` atau `Nilai: salah`.

Baca jenis (`int`, `bool`, atau `kata`) dan satu nilai (untuk `bool`: 1 atau 0); simpan di variabel bertipe `int`, `bool`, atau `string`, lalu panggil `tampil`.

Contoh: `int 42` → `Nilai: 42`; `bool 1` → `Nilai: benar`; `bool 0` → `Nilai: salah`; `kata api` → `Nilai: api`.

**Kode harus memuat fungsi template** (`template <...>` di depan fungsi): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: jenis dan nilai.

**Keluaran.** Satu baris.

**Batasan.** Bilangan antara −999 dan 999; kata satu kata huruf kecil; nilai `bool` 1 atau 0.

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Pemilik Tunggal (`pemilik-tunggal`)

Objek yang dibuat dengan `new` harus di-`delete` sendiri. **`unique_ptr<T>`** dari `<memory>` mengambil alih tugas itu: ia memiliki objeknya seorang diri dan menghancurkannya saat `unique_ptr` itu sendiri keluar dari cakupan. Objeknya dibuat dengan `make_unique<T>(argumen)` dan dipakai dengan `->` seperti pointer biasa.

Buat class `Hewan` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`, dan `void bersuara() const` mencetak `<nama> bersuara`.

Baca dua nama, a dan b. Di `main`, tanpa `new` dan tanpa `delete`:

1. buat `unique_ptr<Hewan> pertama` berisi hewan a;
2. buka blok `{ ... }`; di dalamnya buat `unique_ptr<Hewan> kedua` berisi hewan b, panggil `kedua->bersuara()`, cetak `Akhir blok`; tutup blok;
3. panggil `pertama->bersuara()`, cetak `Akhir main`.

Untuk `Oyen Rex`:

```
+Oyen
+Rex
Rex bersuara
Akhir blok
-Rex
Oyen bersuara
Akhir main
-Oyen
```

**Kode harus memuat class dan smart pointer** (`unique_ptr`, `shared_ptr`, atau `weak_ptr`): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: dua nama.

**Keluaran.** Delapan baris seperti contoh.

**Batasan.** Kedua nama berbeda, masing-masing satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `SMART_POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Ubah ke Teks (`ubah-ke-teks`)

Satu fungsi template boleh mempunyai **beberapa** spesialisasi penuh, satu untuk tiap tipe yang perlu perlakuan khusus.

Tulis `template <typename T> string keTeks(const T &x)` yang mengembalikan `to_string(x)`. Lalu tulis tiga spesialisasinya:

- `keTeks<bool>` mengembalikan `ya` atau `tidak`;
- `keTeks<char>` mengembalikan karakter itu di antara tanda petik tunggal, misalnya `'k'`;
- `keTeks<string>` mengembalikan teks itu di antara tanda petik ganda, misalnya `"api"`.

Baca n, lalu n baris berisi jenis (`int`, `bool`, `kar`, `kata`) dan nilainya (untuk `bool`: 1 atau 0). Simpan nilai di variabel `int`, `bool`, `char`, atau `string`, lalu cetak hasil `keTeks`.

Contoh: `int 5`, `bool 0`, `kar k`, `kata api` →

```
5
tidak
'k'
"api"
```

**Kode harus memuat fungsi template** (`template <...>` di depan fungsi): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: jenis dan nilai.

**Keluaran.** n baris.

**Batasan.** 1 ≤ n ≤ 8; bilangan antara −999 dan 999; karakter dan kata huruf kecil.

**Konsep yang wajib ada di kode mahasiswa.** `TEMPLATE_FUNGSI`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Hitung Pemilik (`hitung-pemilik`)

**`shared_ptr<T>`** boleh disalin: setiap salinan ikut **memiliki** objek yang sama, dan `use_count()` melaporkan banyak pemiliknya. Objek baru dihancurkan ketika pemilik **terakhir** dilepas.

Buat class `Dokumen` (atribut `string judul`): konstruktor mencetak `+<judul>`, destruktor mencetak `-<judul>`.

Baca judul dan m. Buat `shared_ptr<Dokumen> asli = make_shared<Dokumen>(judul)` dan `vector<shared_ptr<Dokumen>> salinan` yang kosong. Untuk tiap perintah:

- `salin` → `salinan.push_back(asli);`
- `lepas` → bila `salinan` kosong cetak `Tidak ada salinan`, selain itu `salinan.pop_back();`

lalu cetak `Pemilik: <asli.use_count()>`.

Sesudah semua perintah, berurutan: `asli.reset();`, cetak `Asli dilepas`, cetak `Sisa pemilik: <salinan.size()>`, `salinan.clear();`, cetak `Tamat`. Baris `-<judul>` muncul tepat ketika pemilik terakhir hilang.

Contoh: `Laporan`, perintah `salin`, `salin`, `lepas` →

```
+Laporan
Pemilik: 2
Pemilik: 3
Pemilik: 2
Asli dilepas
Sisa pemilik: 1
-Laporan
Tamat
```

Contoh: `Jurnal`, perintah `lepas` →

```
+Jurnal
Tidak ada salinan
Pemilik: 1
-Jurnal
Asli dilepas
Sisa pemilik: 0
Tamat
```

**Kode harus memuat class dan smart pointer** (`unique_ptr`, `shared_ptr`, atau `weak_ptr`): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: judul dan m. Lalu m baris perintah.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ m ≤ 9; judul satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `SMART_POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Larik Khusus bool (`larik-bool`)

Sebuah class template juga bisa dispesialisasi penuh: `template <> class Larik<bool> { ... };` adalah class yang **sama sekali terpisah** — isi, penyimpanan, dan method-nya boleh berbeda dari template utamanya. Contoh terkenalnya `vector<bool>`, yang menyimpan tiap nilai dalam satu bit.

**Template utama** `template <typename T> class Larik`: menyimpan di `T data[20]`; `void tambah(const T &x)`, `int ukuran() const`, dan `void cetak() const` yang mencetak isi dipisah spasi.

**Spesialisasi** `Larik<bool>`: menyimpan semua nilai dalam **satu** `unsigned int` (nilai ke-k di bit ke-k); `void tambah(bool x)`, `int ukuran() const`, `void cetak() const` yang mencetak `1` / `0` **tanpa spasi**, dan method tambahan `int hitungBenar() const`.

Baca jenis (`int`, `kata`, atau `bool`) dan n, lalu n nilai (untuk `bool`: 1 atau 0). Masukkan ke `Larik` yang sesuai, panggil `cetak()`, cetak `Ukuran: <ukuran>`; khusus `bool`, cetak juga `Benar: <hitungBenar()>`.

Contoh: `bool 6` dengan `1 0 1 1 0 0` →

```
101100
Ukuran: 6
Benar: 3
```

`int 4` dengan `7 -2 7 10` →

```
7 -2 7 10
Ukuran: 4
```

**Kode harus memuat class template** (`template <...>` di depan class): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: jenis dan n. Baris kedua: n nilai.

**Keluaran.** Dua baris, atau tiga untuk `bool`.

**Batasan.** 1 ≤ n ≤ 20; bilangan antara −99 dan 99; kata tanpa spasi.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Bentuk dengan Pointer Pintar (`bentuk-pintar`)

Larik `Bentuk *` berisi objek hasil `new` menuntut `delete` satu per satu. Dengan **`vector<unique_ptr<Bentuk>>`** tidak ada `delete` yang perlu ditulis: setiap elemen yang dibuang dari vector menghancurkan objeknya sendiri, dan polimorfisme tetap berjalan lewat `->`.

Buat class abstrak `Bentuk` (`virtual string nama() const = 0`, `virtual int luas() const = 0`, destruktor virtual) dan turunannya: `Persegi` (sisi; nama `persegi`), `PersegiPanjang` (panjang, lebar; nama `persegi panjang`), `Segitiga` (alas, tinggi; luas `alas * tinggi / 2`; nama `segitiga`). **Destruktor tiap turunan** mencetak `-<nama> <luas>`.

Baca n bentuk (`persegi <s>`, `panjang <p> <l>`, `segitiga <a> <t>`) ke `vector<unique_ptr<Bentuk>> daftar`; buat objeknya dengan `make_unique`. Lalu:

1. cetak `<nama>: <luas>` untuk tiap bentuk, kemudian `Total: <jumlah luas>`;
2. pindahkan bentuk terluas keluar dari vector: `unique_ptr<Bentuk> juara = move(daftar[k]);` (bila ada beberapa yang terluas, ambil yang paling awal);
3. kosongkan vector dengan `pop_back()` berulang-ulang — bentuk dihancurkan dari yang terakhir; elemen yang sudah dipindahkan tidak mencetak apa-apa;
4. cetak `Juara: <nama> <luas>`. Juara dihancurkan sendiri di akhir `main`.

Contoh: `persegi 4`, `panjang 2 5`, `segitiga 6 3` →

```
persegi: 16
persegi panjang: 10
segitiga: 9
Total: 35
-segitiga 9
-persegi panjang 10
Juara: persegi 16
-persegi 16
```

**Kode harus memuat class dan smart pointer** (`unique_ptr`, `shared_ptr`, atau `weak_ptr`): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris bentuk.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 8; tiap ukuran antara 1 dan 30; alas segitiga selalu genap

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `SMART_POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Pasangan dengan Tiga Versi (`pasangan-khusus`)

Sebuah class template dengan dua parameter bisa mempunyai beberapa versi sekaligus. Kompiler selalu memilih versi yang **paling khusus** yang cocok:

1. **Template utama** `template <typename A, typename B> class Pasangan` — `info()` mencetak `campuran: <a> | <b>`.
2. **Spesialisasi parsial** `template <typename T> class Pasangan<T, T>` — untuk dua tipe yang sama; `info()` mencetak `sejenis: <a> <b>, terbesar <yang lebih besar>` (dibandingkan dengan `<`; bila sama, nilai itu sendiri).
3. **Spesialisasi penuh** `template <> class Pasangan<int, int>` — `info()` mencetak `bilangan: <a> <b>, jumlah <a + b>`.

Ketiganya mempunyai konstruktor dengan dua argumen dan method `void info() const`.

Baca n, lalu n baris berbentuk `<tipe> <nilai> <tipe> <nilai>`, dengan tipe `int`, `kar` (satu karakter, `char`), atau `kata` (`string`). Buat `Pasangan` dengan dua tipe itu dan panggil `info()`. Kata dibandingkan menurut abjad.

Contoh: `int 3 int 9`, `kata api kata air`, `int 3 kata api`, `kar b kar k` →

```
bilangan: 3 9, jumlah 12
sejenis: api air, terbesar api
campuran: 3 | api
sejenis: b k, terbesar k
```

Petunjuk: agar tidak menulis sembilan cabang, baca nilai pertama lalu teruskan ke sebuah fungsi template `template <typename A> void bacaKedua(const A &a)` yang membaca nilai kedua.

**Kode harus memuat class template** (`template <...>` di depan class): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris: tipe, nilai, tipe, nilai.

**Keluaran.** n baris.

**Batasan.** 1 ≤ n ≤ 8; bilangan antara −50 dan 50; karakter dan kata huruf kecil.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Pemantau yang Tidak Memiliki (`pemantau-lemah`)

**`weak_ptr<T>`** menunjuk objek milik `shared_ptr` **tanpa ikut memiliki**: ia tidak menambah `use_count()` dan tidak menahan objek tetap hidup. `expired()` memberi tahu apakah objeknya sudah dihancurkan; `lock()` mengembalikan `shared_ptr` ke objek itu, atau `shared_ptr` kosong bila objeknya sudah tidak ada.

Buat class `Sumber` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`.

Program menyimpan dua tabel: `map<string, vector<shared_ptr<Sumber>>> pemilik` (para pemilik tiap sumber) dan `map<string, weak_ptr<Sumber>> daftar` (katalog yang hanya memantau). Perintah dibaca sampai `selesai`:

- `buat <nama>` — buat objek dengan `make_shared`, catat di `daftar`, dan simpan satu pemilik di `pemilik[nama]`;
- `pinjam <nama>` — ambil `daftar[nama].lock()`. Bila kosong, cetak `<nama> sudah tidak ada`. Selain itu tambahkan `shared_ptr` itu ke `pemilik[nama]` dan cetak `<nama> dipinjam, pemilik <banyak pemilik di pemilik[nama]>`;
- `kembali <nama>` — bila `pemilik[nama]` kosong, cetak `<nama> sudah tidak ada`. Selain itu buang satu pemilik (`pop_back`), lalu cetak `<nama> dikembalikan, pemilik <banyak pemilik yang tersisa>`. Bila itu pemilik terakhir, objeknya hancur dan baris `-<nama>` tercetak lebih dulu;
- `cek <nama>` — cetak `<nama>: hilang` bila `daftar[nama].expired()`, selain itu `<nama>: hidup, pemilik <banyak pemilik>`.

Setelah `selesai`, cetak `Masih hidup: <banyak sumber yang belum hancur>`, lalu lepaskan semua pemilik yang tersisa, sumber demi sumber **menurut urutan abjad nama**.

Contoh: `buat log`, `pinjam log`, `kembali log`, `buat peta`, `kembali log`, `cek log`, `pinjam log`, `selesai` →

```
+log
log dipinjam, pemilik 2
log dikembalikan, pemilik 1
+peta
-log
log dikembalikan, pemilik 0
log: hilang
log sudah tidak ada
Masih hidup: 1
-peta
```

**Kode harus memuat class dan smart pointer** (`unique_ptr`, `shared_ptr`, atau `weak_ptr`): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu perintah per baris, diakhiri `selesai`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** Paling banyak 15 perintah; setiap nama di-`buat` paling banyak sekali dan selalu sebelum dipakai perintah lain.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `SMART_POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Daftar dengan Iterator Sendiri (`daftar-beriterator`)

Di STL, **iterator** adalah jembatan antara kontainer dan algoritma: algoritma tidak tahu bentuk kontainernya, ia hanya memakai `*it`, `++it`, dan `it != akhir`. Kontainer buatan sendiri yang menyediakan `begin()` dan `end()` bahkan bisa dipakai di `for (x : daftar)`.

**`template <typename T> class Daftar`** — daftar berantai tunggal (simpul `struct Simpul { T nilai; Simpul *berikut; };`, pointer `kepala` dan `ekor`) dengan `void tambah(const T &x)` (di belakang), destruktor, dan class bersarang publik **`Iterator`** yang menyimpan `Simpul *`:

- `T &operator*() const` — nilai simpul yang ditunjuk;
- `Iterator &operator++()` — maju ke simpul berikutnya;
- `bool operator!=(const Iterator &lain) const`.

`begin()` mengembalikan iterator ke `kepala`, `end()` iterator berisi `nullptr`.

Tulis juga dua **fungsi template** yang hanya mengenal iterator, bukan `Daftar`:

- `template <typename It, typename Syarat> int hitungJika(It awal, It akhir, Syarat syarat)` — banyak elemen yang memenuhi `syarat`;
- `template <typename It, typename T> It cari(It awal, It akhir, const T &x)` — iterator ke elemen pertama yang sama dengan x, atau `akhir`.

Masukan: n dan n bilangan (ke `Daftar<int>`); m dan m kata (ke `Daftar<string>`); k; lalu bilangan x dan kata w. Cetak:

1. `Bilangan:` diikuti semua bilangan, lalu `Kata:` diikuti semua kata — keduanya dengan `for (… : daftar)`;
2. `Bilangan > <k>: <banyaknya>` dan `Kata lebih panjang dari <k>: <banyaknya>` — `hitungJika` dengan lambda;
3. untuk x lalu w, hasil `cari`: `Cari <x>: tidak ada`; atau, bila ditemukan, majukan iteratornya satu langkah: `Cari <x>: ada, sesudahnya <elemen berikutnya>`, atau `Cari <x>: ada, di ujung` bila tidak ada elemen berikutnya.

Contoh: bilangan `4 9 2 7`; kata `api angin laut`; k = 3; x = 9, w = `laut` →

```
Bilangan: 4 9 2 7
Kata: api angin laut
Bilangan > 3: 3
Kata lebih panjang dari 3: 2
Cari 9: ada, sesudahnya 2
Cari laut: ada, di ujung
```

**Kode harus memuat class template** (`template <...>` di depan class): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris 1: n. Baris 2: n bilangan. Baris 3: m. Baris 4: m kata. Baris 5: k. Baris 6: x dan w.

**Keluaran.** Enam baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 8; 1 ≤ m ≤ 6; bilangan 1 sampai 99; kata huruf kecil; 3 ≤ k ≤ 5

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `TEMPLATE_CLASS`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Rantai yang Membersihkan Diri (`rantai-unik`)

Daftar berantai dari SDA memerlukan destruktor yang men-`delete` simpul satu per satu. Bila setiap simpul **memiliki** simpul berikutnya lewat `unique_ptr`, pekerjaan itu hilang: menghancurkan satu simpul otomatis menghancurkan semua simpul di belakangnya, berurutan dari depan.

**`Simpul`** — anggota publik `int nilai` dan `unique_ptr<Simpul> berikut`; konstruktor `Simpul(int n)`; destruktor mencetak `-<nilai>`.

**`Rantai`** — anggota `private` `unique_ptr<Simpul> kepala`; **tanpa destruktor, tanpa `new`, tanpa `delete`**:

- `void tambahDepan(int x)` — simpul baru mengambil alih `kepala` lama dengan `move`;
- `void tambahBelakang(int x)` — berjalan dengan pointer biasa (`get()`) sampai simpul terakhir;
- `bool hapusDepan()` — `kepala = move(kepala->berikut);`; `false` bila kosong;
- `void potong(int k)` — menyisakan k simpul pertama: `reset()` pada `berikut` milik simpul ke-k (untuk k = 0, `kepala.reset()`); bila isinya tidak lebih dari k, tidak terjadi apa-apa;
- `void cetak() const` — `[a b c]`; rantai kosong `[]`.

Perintah dibaca sampai `selesai`: `depan <x>`, `belakang <x>`, `hapus` (mencetak `Kosong` bila tidak ada yang dihapus), `potong <k>`, `cetak`. Setiap simpul yang hancur mencetak barisnya sendiri. Setelah `selesai` cetak `Selesai`; simpul yang masih ada hancur sendiri di akhir `main`, dari depan ke belakang.

Contoh: `belakang 5`, `belakang 8`, `depan 3`, `belakang 9`, `cetak`, `hapus`, `potong 1`, `depan 7`, `selesai` →

```
[3 5 8 9]
-3
-8
-9
Selesai
-7
-5
```

**Kode harus memuat class dan smart pointer** (`unique_ptr`, `shared_ptr`, atau `weak_ptr`): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu perintah per baris, diakhiri `selesai`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** Paling banyak 18 perintah; nilai 1 sampai 99; k pada `potong` 0 sampai 4

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `SMART_POINTER`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
