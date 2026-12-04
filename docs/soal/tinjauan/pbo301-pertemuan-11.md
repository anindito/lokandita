# Lembar tinjauan — PBO301 pertemuan 11

Sumber: `docs/soal/pbo301-pertemuan-11.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Menjumlahkan Dua Vektor (`tambah-vektor`); Titik Sama atau Beda (`titik-sama-atau-beda`); Mencetak Waktu dengan << (`cetak-waktu`); Menyetor Uang dengan += (`setor-uang`); Minus di Depan Vektor (`negatif-vektor`); Vektor Kali Bilangan (`kali-skalar`); Siapa Lebih Pendek (`siapa-lebih-pendek`); Objek yang Dipanggil seperti Fungsi (`objek-pengali`)
- **Mudah:** Awalan atau Akhiran (`awalan-atau-akhiran`); Membaca dan Menulis Waktu (`baca-tulis-waktu`); Skalar di Kiri atau di Kanan (`skalar-kiri-kanan`); Setoran Berantai (`rantai-setoran`); Membandingkan Versi (`banding-versi`); Deret dengan Kurung Siku (`indeks-deret`); Saringan Rentang (`saringan-rentang`); Stok Masih Ada? (`stok-masih-ada`)
- **Mudah-sedang:** Kalkulator Pecahan (`hitung-pecahan`); Jadwal Sehari (`jadwal-waktu`); Bilangan Kompleks Bulat (`kompleks-bulat`); Jarak ke Meter (`jarak-ke-meter`); Kurung Siku: const atau Bukan (`indeks-const-atau-bukan`); Vector3D Lengkap (`vektor-tiga-dimensi`)
- **Sedang:** Matriks 2×2 (`matriks-dua-kali-dua`); Polinom (`polinom`); Mengurutkan Pecahan (`urut-pecahan`); Operasi Himpunan (`operasi-himpunan`); Dompet Uang (`dompet-uang`); Mengurutkan dengan Objek Pembanding (`urut-dengan-pembanding`)
- **Sulit:** Bilangan Besar (`bilangan-besar`); Kalender (`kalender-tanggal`); Teks dengan Memori Dinamis (`teks-dinamis`); Kalkulator Pecahan Bervariabel (`kalkulator-pecahan`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Menjumlahkan Dua Vektor (`tambah-vektor`)

Untuk `int`, kita menulis `a + b`. Dengan **operator overloading**, tulisan yang sama bisa dipakai untuk objek buatan sendiri: `a + b` diterjemahkan kompiler menjadi `a.operator+(b)`.

Buat class `Vektor2D` dengan atribut privat `int x`, `int y`, konstruktor `Vektor2D(int x, int y)`, dan

- `Vektor2D operator+(const Vektor2D &lain) const` — mengembalikan vektor **baru** hasil penjumlahan tiap komponen;
- `void cetak() const` — mencetak `(x, y)`.

Baca dua vektor, hitung `Vektor2D c = a + b;` lalu panggil `c.cetak()`.

Contoh: `3 4 1 -6` → `(4, -2)`.

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: x dan y vektor pertama, lalu x dan y vektor kedua.

**Keluaran.** Satu baris berbentuk `(x, y)`.

**Batasan.** Tiap komponen antara -50 dan 50

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Objek yang Dipanggil seperti Fungsi (`objek-pengali`)

Tanda kurung pemanggilan pun sebuah operator: `operator()`. Objek yang memilikinya bisa "dipanggil" seperti fungsi, tetapi tetap membawa datanya sendiri. Objek semacam ini disebut **objek fungsi** (functor).

Buat class `Pengali` (atribut privat `int faktor`) dengan konstruktor `Pengali(int faktor)` dan

```
int operator()(int x) const
```

yang mengembalikan `x * faktor`.

Baca faktor dan x. Buat `Pengali kali(faktor);` lalu cetak `kali(x)` dan, di baris berikutnya, `kali(kali(x))`.

Contoh: `3 7` →

```
21
63
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: faktor dan x.

**Keluaran.** Dua baris, masing-masing satu bilangan bulat.

**Batasan.** -9 ≤ faktor ≤ 9; -50 ≤ x ≤ 50

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Awalan atau Akhiran (`awalan-atau-akhiran`)

`++a` dan `a++` sama-sama menaikkan `a`, tetapi **nilai ekspresinya** berbeda: `++a` bernilai `a` yang sudah naik, `a++` bernilai `a` yang lama. Kompiler membedakan keduanya lewat parameter `int` tiruan:

- `Pencacah &operator++()` — **awalan**: naikkan, lalu `return *this;`
- `Pencacah operator++(int)` — **akhiran**: simpan salinan, naikkan, kembalikan **salinan lama** itu.

Buat class `Pencacah` (atribut privat `int nilai`, `int getNilai() const`) dengan keempat operator: `++` awalan dan akhiran, `--` awalan dan akhiran.

Baca nilai awal `a` dan q, lalu q perintah, masing-masing salah satu dari `++a`, `a++`, `--a`, `a--`. Untuk tiap perintah jalankan `Pencacah hasil = <perintah>;` dan cetak `<perintah>: hasil <nilai hasil>, a <nilai a>`.

Contoh: nilai awal 5 dengan perintah `a++`, `++a`, `a--`, `--a` →

```
a++: hasil 5, a 6
++a: hasil 7, a 7
a--: hasil 7, a 6
--a: hasil 5, a 5
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: nilai awal dan q. Lalu q baris, masing-masing satu perintah.

**Keluaran.** q baris seperti contoh.

**Batasan.** -20 ≤ nilai awal ≤ 20; 2 ≤ q ≤ 8

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Stok Masih Ada? (`stok-masih-ada`)

Sebuah **operator konversi** mengajarkan cara mengubah objek menjadi tipe lain. `operator bool` membuat objek bisa dipakai langsung sebagai syarat: `if (stok)`. Kata `explicit` di depannya mencegah konversi diam-diam yang tidak diinginkan (misalnya `int x = stok;`), tetapi `if (stok)` dan `!stok` tetap boleh.

Buat class `Stok` (atribut privat `int jumlah`, `int getJumlah() const`) dengan

- `explicit operator bool() const` — benar bila `jumlah > 0` (perhatikan: operator konversi tidak menuliskan tipe kembalian);
- `Stok &operator-=(int k)` — mengurangi jumlah sebanyak k.

Baca nama barang dan stok awal, lalu q permintaan. Untuk tiap permintaan sebanyak m: bila `if (stok)` benar, jual sebanyak m atau seluruh sisa stok bila sisa kurang dari m, kurangi dengan `-=`, dan cetak `Terjual <banyaknya>`; bila tidak, cetak `Habis`. Di akhir cetak `Sisa <nama>: <jumlah>`.

Contoh: `pensil 5` dengan permintaan `2 4 1` →

```
Terjual 2
Terjual 3
Habis
Sisa pensil: 0
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: nama barang dan stok awal. Baris kedua: q. Baris ketiga: q permintaan.

**Keluaran.** q + 1 baris seperti contoh.

**Batasan.** 0 ≤ stok awal ≤ 20; 2 ≤ q ≤ 6; tiap permintaan 1 sampai 9

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Kalkulator Pecahan (`hitung-pecahan`)

Class `Pecahan` menyimpan pembilang dan penyebut, dan **selalu dalam bentuk paling sederhana**: konstruktornya membagi keduanya dengan FPB dan menjaga penyebut tetap positif (tanda minus pindah ke pembilang). Jadi `2/4` tersimpan sebagai `1/2`, dan `3/-6` sebagai `-1/2`.

Buat class `Pecahan` dengan konstruktor `Pecahan(long long pembilang = 0, long long penyebut = 1)` dan

- `operator+`, `operator-`, `operator*`, `operator/` — masing-masing menerima `const Pecahan &` dan mengembalikan `Pecahan` baru;
- `friend istream &operator>>` — membaca bentuk `a/b`;
- `friend ostream &operator<<` — menulis `pembilang/penyebut`, atau **hanya pembilang** bila penyebutnya 1.

Baca pecahan, satu karakter operator (`+`, `-`, `*`, `/`), dan pecahan kedua. Cetak `<a> <operator> <b> = <hasil>`; ketiganya dicetak lewat `<<`, jadi sudah sederhana.

Contoh: `1/2 + 1/3` → `1/2 + 1/3 = 5/6`; `2/4 * 6/3` → `1/2 * 2 = 1`; `1/2 / -1/4` → `1/2 / -1/4 = -2`.

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris: pecahan, operator, pecahan, dipisah spasi.

**Keluaran.** Satu baris.

**Batasan.** Pembilang antara -20 dan 20; penyebut antara 1 dan 12; pembagi tidak pernah nol

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Vector3D Lengkap (`vektor-tiga-dimensi`)

Lengkapi class `Vector3D` (atribut privat `int x`, `int y`, `int z`) dengan seluruh operator yang wajar untuk sebuah vektor:

- `Vector3D operator+(const Vector3D &) const` dan `operator-` — tiap komponen;
- `Vector3D operator*(int k) const` — vektor kali skalar;
- fungsi bebas `Vector3D operator*(int k, const Vector3D &v)` — skalar kali vektor;
- `int operator*(const Vector3D &) const` — **hasil kali titik** x₁x₂ + y₁y₂ + z₁z₂ (operator yang sama, parameter berbeda, hasil berbeda tipe);
- `bool operator==(const Vector3D &) const`;
- `int panjangKuadrat() const` — x² + y² + z²;
- `friend operator<<` — menulis `(x, y, z)`.

Baca vektor a, vektor b, dan skalar k. Cetak tujuh baris seperti contoh.

Contoh: a = `1 2 3`, b = `4 -5 6`, k = 2 →

```
a + b = (5, -3, 9)
a - b = (-3, 7, -3)
a * 2 = (2, 4, 6)
2 * b = (8, -10, 12)
a . b = 12
|a|^2 = 14
a == b: tidak
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: x y z vektor a. Baris kedua: x y z vektor b. Baris ketiga: k.

**Keluaran.** Tujuh baris seperti contoh; baris terakhir `a == b: ya` atau `a == b: tidak`.

**Batasan.** Tiap komponen antara -9 dan 9; -5 ≤ k ≤ 5

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Matriks 2×2 (`matriks-dua-kali-dua`)

Perkalian matriks **tidak komutatif**: A × B umumnya berbeda dari B × A. Operator yang di-overload mengikuti urutan operannya, jadi perbedaan itu muncul sendiri.

Buat class `Matriks2x2` (atribut privat `long long e[2][2]`). Konstruktor bawaannya membuat **matriks identitas** (1 0 / 0 1). Operatornya:

- `long long &operator()(int baris, int kolom)` dan versi `const`-nya — mengakses satu elemen (`operator[]` hanya boleh menerima satu indeks; `operator()` boleh dua): `m(0, 1) = 5;`
- `operator+` — tiap elemen;
- `operator*` — perkalian matriks: elemen (b, k) hasil = e[b][0]·lain[0][k] + e[b][1]·lain[1][k];
- `Matriks2x2 &operator*=(const Matriks2x2 &)`;
- `operator==`;
- `friend operator<<` — dua baris, tiap baris dua bilangan dipisah satu spasi, **tanpa** ganti baris di akhir.

Baca A (empat bilangan, baris demi baris), B, dan n. Cetak A + B, A × B, B × A, lalu `Komutatif: ya` bila `a * b == b * a` (selain itu `Komutatif: tidak`), lalu Aⁿ yang dihitung dengan mulai dari matriks identitas dan menjalankan `pangkat *= a` sebanyak n kali.

Contoh: A = `1 2 3 4`, B = `0 1 1 0`, n = 2 →

```
A + B:
1 3
4 4
A * B:
2 1
4 3
B * A:
3 4
1 2
Komutatif: tidak
A^2:
7 10
15 22
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: empat elemen A. Baris kedua: empat elemen B. Baris ketiga: n.

**Keluaran.** Empat belas baris seperti contoh.

**Batasan.** Tiap elemen antara -5 dan 5; 0 ≤ n ≤ 6

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Mengurutkan dengan Objek Pembanding (`urut-dengan-pembanding`)

`operator()` boleh `virtual` seperti method lain. Dengan begitu **satu** fungsi pengurutan bisa menerima "cara membandingkan" sebagai objek, dan objek itulah yang menentukan urutannya.

Buat class abstrak `Pembanding` dengan `virtual bool operator()(int a, int b) const = 0;` — benar bila a harus berada **sebelum** b — dan destruktor virtual. Turunannya:

- `Naik` — a sebelum b bila a < b;
- `Turun` — a sebelum b bila a > b;
- `MenurutSatuan` — menurut **angka satuan** (a % 10) dari kecil ke besar; bila angka satuannya sama, yang nilainya lebih kecil lebih dulu.

Tulis **satu** fungsi `void urutkan(int larik[], int n, const Pembanding &lebihDulu)` yang mengurutkan dengan pengurutan tulisan sendiri dan hanya membandingkan lewat `lebihDulu(x, y)`.

Baca n bilangan. Urutkan salinannya tiga kali, dengan `Naik`, `Turun`, dan `MenurutSatuan`, dan cetak tiap hasil di satu baris dengan label `naik:`, `turun:`, `satuan:`.

Contoh: `12 7 30 21 9` →

```
naik: 7 9 12 21 30
turun: 30 21 12 9 7
satuan: 30 21 12 7 9
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan.

**Keluaran.** Tiga baris seperti contoh.

**Batasan.** 1 ≤ n ≤ 10; tiap bilangan antara 0 dan 999

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Bilangan Besar (`bilangan-besar`)

`long long` hanya memuat sekitar 19 angka. Class `BilanganBesar` menyimpan bilangan bulat tak negatif sebagai **deretan angka** (misalnya dalam sebuah `string`) dan, berkat operator overloading, tetap dipakai seperti bilangan biasa: `a + b`, `a * b`, `a < b`, `cout << a`.

Buat class `BilanganBesar` dengan

- `operator+` — penjumlahan bersusun dari angka paling kanan, dengan simpanan;
- `operator-` — pengurangan bersusun dengan pinjaman; hanya dipanggil bila objek kiri **tidak lebih kecil** dari objek kanan;
- `operator*` — perkalian bersusun (tiap angka dikali tiap angka);
- `bool operator<` dan `bool operator==` — bilangan dengan angka lebih sedikit lebih kecil; bila sama panjang, bandingkan angka demi angka dari kiri;
- `friend operator>>` dan `friend operator<<`.

Hasil tidak boleh berawalan nol (kecuali bilangan `0` itu sendiri).

Baca A dan B. Cetak A + B, A × B, lalu `Banding: A < B`, `Banding: A == B`, atau `Banding: A > B`, lalu `Selisih:` yaitu yang lebih besar dikurangi yang lebih kecil.

Contoh: A = `999`, B = `1` →

```
A + B = 1000
A * B = 999
Banding: A > B
Selisih: 998
```

A = `123456789012345678901234567890`, B = `987654321098765432109876543210` →

```
A + B = 1111111110111111111011111111100
A * B = 121932631137021795226185032733622923332237463801111263526900
Banding: A < B
Selisih: 864197532086419753208641975320
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: A. Baris kedua: B.

**Keluaran.** Empat baris seperti contoh.

**Batasan.** A dan B bilangan bulat tak negatif, paling banyak 30 angka, tanpa nol di depan

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Kalkulator Pecahan Bervariabel (`kalkulator-pecahan`)

Sebuah kalkulator menyimpan tiga pecahan bernama `a`, `b`, `c`, semuanya 0 pada awalnya. Seluruh hitungannya dikerjakan oleh operator class `Pecahan`, yang selalu sederhana (dibagi FPB, penyebut positif; dicetak `p/q`, atau `p` saja bila penyebutnya 1).

Operator `Pecahan` yang diperlukan:

- `Pecahan &operator+=`, `-=`, `*=`, `/=` (dengan `const Pecahan &`);
- `Pecahan operator-() const` — minus uner;
- `Pecahan &operator++()` dan `Pecahan &operator--()` — menambah / mengurangi **satu**;
- `bool operator<`, `bool operator==`;
- `explicit operator bool() const` — benar bila pecahan itu **bukan nol**;
- `friend operator>>` (membaca `p/q`) dan `friend operator<<`.

Baca q, lalu q perintah; `v` dan `w` adalah nama variabel:

- `isi v p/q` — v menjadi p/q;
- `tambah v p/q`, `kurang v p/q`, `kali v p/q` — `v += f`, `v -= f`, `v *= f`;
- `bagi v p/q` — bila `!f` (pembaginya nol), cetak `Tidak bisa dibagi nol` dan v tidak berubah; selain itu `v /= f`;
- `naik v` — `++v`; `turun v` — `--v`; `negatif v` — `v = -v`;
- `banding v w` — cetak `<nilai v> <simbol> <nilai w>` dengan simbol `<`, `==`, atau `>`.

Setiap perintah selain `banding` dan pembagian yang gagal mencetak `<v> = <nilai v>`.

Contoh: `isi a 1/2`, `tambah a 1/3`, `isi b 5/6`, `banding a b`, `bagi a 0/5`, `naik b`, `negatif b` →

```
a = 1/2
a = 5/6
b = 5/6
5/6 == 5/6
Tidak bisa dibagi nol
b = 11/6
b = -11/6
```

**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: q. Lalu q baris perintah.

**Keluaran.** Satu baris untuk tiap perintah.

**Batasan.** 4 ≤ q ≤ 10; pada tiap pecahan di masukan pembilang antara -9 dan 9 dan penyebut antara 1 dan 9; semua hasil antara muat di `long long`

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `OPERATOR_OVERLOAD`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
