# Lembar tinjauan — DDP101 pertemuan 15

Sumber: `docs/soal/ddp101-pertemuan-15.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Terkecil dan Posisinya (`terkecil-dan-posisinya`); Hitung Kemunculan (`hitung-kemunculan`); Jumlah Tiap Baris (`jumlah-tiap-baris`); Diagonal Utama (`diagonal-utama`); Mengubah lewat Pointer (`ubah-lewat-pointer`); Data Mahasiswa (`data-mahasiswa`); Kelas Persegi Panjang (`luas-persegi-panjang`); Jumlah dari Berkas (`jumlah-dari-berkas`)
- **Mudah:** Terbesar Kedua (`terbesar-kedua`); Transpose (`transpose`); Menyaring Bilangan Genap (`saring-genap`); Panjang Teks (`panjang-teks`); Nilai Tertinggi di Kelas (`nilai-tertinggi-kelas`); Status Pesanan (`status-pesanan`); Rekening Sederhana (`rekening-sederhana`); Indeks yang Aman (`indeks-aman`)
- **Mudah-sedang:** Sisipkan Elemen (`sisip-elemen`); Kali Dua Matriks (`kali-dua-matriks`); Array yang Tumbuh (`array-tumbuh`); Urut Harga (`urut-harga`); Tangki Bensin (`tangki-bensin`); Lulus dan Tidak Lulus (`lulus-dan-gagal`)
- **Sedang:** Gabung Dua Array Terurut (`gabung-terurut`); Urutan Spiral (`urutan-spiral`); Baris Bergerigi (`baris-bergerigi`); Peringkat Kelas (`peringkat-kelas`); Kelas Tumpukan (`tumpukan`); Data yang Rusak (`data-rusak`)
- **Sulit:** Tumpukan yang Membesar Sendiri (`tumpukan-dinamis`); Inventaris Gudang (`inventaris-gudang`); Kalkulator Pecahan (`kalkulator-pecahan`); Buku Kas (`buku-kas`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Terkecil dan Posisinya (`terkecil-dan-posisinya`)

*Ulangan dari pertemuan 9 — Array Satu Dimensi.*

Baca n bilangan ke dalam array. Cetak bilangan **terkecil** dan **posisinya**. Posisi dihitung dari 1: bilangan pertama ada di posisi 1.

Kalau bilangan terkecil muncul lebih dari sekali, cetak posisi kemunculannya yang pertama.

Cara yang biasa dipakai: simpan *indeks* elemen terkecil yang sudah ditemukan, bukan nilainya.

Untuk masukan `5` lalu `8 3 6 3 9`, keluarannya `3 2`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Satu baris: bilangan terkecil, lalu posisinya.

**Batasan.** 1 ≤ n ≤ 100; tiap bilangan antara 0 dan 50.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Jumlah dari Berkas (`jumlah-dari-berkas`)

*Ulangan dari pertemuan 14 — File Handling dan Exception.*

Baca n bilangan bulat dan tulis ke berkas `data.txt`, satu bilangan per baris. Tutup berkasnya.

Buka lagi `data.txt` untuk dibaca, lalu jumlahkan **semua bilangan di dalamnya** tanpa memakai n: perulangan `while (baca >> x)` berjalan selama masih ada bilangan yang berhasil dibaca dan berhenti sendiri di akhir berkas.

Cetak `Jumlah: ` diikuti hasilnya. Untuk bilangan `4 -1 7` keluarannya `Jumlah: 10`.

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Baris pertama n. Baris kedua n bilangan bulat.

**Keluaran.** Satu baris: `Jumlah: ` diikuti jumlah semua bilangan di berkas.

**Batasan.** 1 ≤ n ≤ 20; tiap bilangan antara −100 dan 100.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Terbesar Kedua (`terbesar-kedua`)

*Ulangan dari pertemuan 9 — Array Satu Dimensi.*

Baca n bilangan ke dalam array. Cetak bilangan **terbesar kedua**, yaitu bilangan terbesar di antara yang lebih kecil daripada bilangan terbesar.

Bilangan yang sama dihitung satu: pada `9 5 9 7`, yang terbesar adalah 9 dan terbesar kedua adalah 7. Kalau semua bilangan sama, cetak `Tidak ada`.

Contoh: `4` lalu `9 5 9 7` → `7`; `3` lalu `4 4 4` → `Tidak ada`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat.

**Keluaran.** Bilangan terbesar kedua, atau `Tidak ada`.

**Batasan.** 2 ≤ n ≤ 100; tiap bilangan antara 1 dan 100.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Indeks yang Aman (`indeks-aman`)

*Ulangan dari pertemuan 14 — File Handling dan Exception.*

C++ tidak memeriksa indeks array: `a[k]` dengan k di luar batas diam-diam membaca memori lain. Pemeriksaannya harus ditulis sendiri.

Tulis fungsi `int ambil(int a[], int n, int k)` yang mengembalikan `a[k]` kalau 0 ≤ k < n, dan selain itu melempar `out_of_range("Indeks di luar batas")` (dari `<stdexcept>`).

Baca sebuah array berisi n bilangan, lalu q indeks. Untuk tiap indeks k, panggil `ambil` di dalam `try`:

- berhasil → cetak `a[k] = nilai`, misalnya `a[2] = 15`;
- gagal → cetak `Galat: ` diikuti `e.what()`.

`try` dan `catch` ada **di dalam perulangan**, jadi sesudah sebuah galat program terus mengerjakan indeks berikutnya. Di akhir, cetak `Gagal: ` diikuti banyak indeks yang gagal.

Contoh: array `10 20 15`, indeks `2 3 0` →

```
a[2] = 15
Galat: Indeks di luar batas
a[0] = 10
Gagal: 1
```

**Soal ini mensyaratkan exception** (`try`, `throw`, `catch`): keluaran yang benar tanpa exception hanya mendapat setengah nilai.

**Masukan.** Baris pertama n, baris kedua n bilangan. Baris ketiga q, baris keempat q indeks.

**Keluaran.** Satu baris untuk tiap indeks, lalu `Gagal: <banyak galat>`.

**Batasan.** 1 ≤ n ≤ 10; 1 ≤ q ≤ 8; isi array antara −99 dan 99; tiap indeks antara −3 dan n + 2.

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Sisipkan Elemen (`sisip-elemen`)

*Ulangan dari pertemuan 9 — Array Satu Dimensi.*

Menyisipkan sebuah bilangan ke tengah array berarti **menggeser** semua elemen sesudahnya satu tempat ke kanan lebih dulu, mulai dari elemen paling belakang, supaya tidak ada yang tertimpa.

Baca array berisi n bilangan, lalu p dan x. Sisipkan x sehingga ia menjadi bilangan ke-p (posisi dihitung dari 1); bilangan yang tadinya di posisi p dan sesudahnya bergeser ke kanan. p = n + 1 berarti x ditaruh di paling belakang. Cetak n + 1 bilangan hasilnya.

Kerjakan penyisipan itu di dalam array yang sama.

Untuk masukan `4`, `10 20 30 40`, `2 500`, keluarannya `10 500 20 30 40`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: p dan x.

**Keluaran.** Satu baris: n + 1 bilangan setelah penyisipan.

**Batasan.** 1 ≤ n ≤ 99; 1 ≤ p ≤ n + 1; tiap bilangan antara 1 dan 999.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Lulus dan Tidak Lulus (`lulus-dan-gagal`)

*Ulangan dari pertemuan 14 — File Handling dan Exception.*

Baca n catatan `nama nilai` dan tulis ke `semua.txt`.

Lalu baca `semua.txt` dan **pisahkan** isinya ke dua berkas: catatan dengan nilai 60 atau lebih disalin ke `lulus.txt`, sisanya ke `gagal.txt`. Urutan catatan tidak berubah. Kedua berkas itu dibuka dengan mode biasa, jadi isi lamanya (kalau ada) terhapus — juga kalau tidak ada catatan yang masuk ke sana.

Terakhir, cetak `Lulus: ` diikuti banyak catatan di `lulus.txt`, lalu isi `lulus.txt`; kemudian `Tidak lulus: ` diikuti banyak catatan di `gagal.txt`, lalu isi `gagal.txt`. Isi berkas dicetak dengan membacanya kembali; fungsi seperti `void cetakBerkas(string namaBerkas)` bisa dipakai untuk keduanya (`ifstream baca(namaBerkas.c_str());`).

Contoh: catatan `ani 80`, `budi 45`, `citra 60` →

```
Lulus: 2
ani 80
citra 60
Tidak lulus: 1
budi 45
```

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Baris pertama n. Lalu n baris `nama nilai`.

**Keluaran.** `Lulus: <banyak>`, isi `lulus.txt`, `Tidak lulus: <banyak>`, isi `gagal.txt`.

**Batasan.** 1 ≤ n ≤ 12; 0 ≤ nilai ≤ 100; nama satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Gabung Dua Array Terurut (`gabung-terurut`)

*Ulangan dari pertemuan 9 — Array Satu Dimensi.*

Dua array, a dan b, masing-masing **sudah terurut** dari kecil ke besar. Gabungkan keduanya menjadi satu array c yang juga terurut, lalu cetak c.

Tidak perlu mengurutkan lagi. Pegang satu penunjuk di depan a dan satu di depan b. Bandingkan dua elemen yang ditunjuk, salin yang lebih kecil ke c, dan majukan penunjuknya. Kalau salah satu array sudah habis, salin sisa array yang lain.

Untuk masukan `3`, `1 4 9`, `4`, `2 3 9 10`, keluarannya `1 2 3 4 9 9 10`.

**Masukan.** Baris pertama: n. Baris kedua: n bilangan isi a, terurut naik. Baris ketiga: m. Baris keempat: m bilangan isi b, terurut naik.

**Keluaran.** Satu baris: n + m bilangan, terurut naik.

**Batasan.** 1 ≤ n, m ≤ 100; tiap bilangan antara 1 dan 99; bilangan yang sama boleh muncul berulang.

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Data yang Rusak (`data-rusak`)

*Ulangan dari pertemuan 14 — File Handling dan Exception.*

Berkas data yang diketik tangan sering berisi baris yang salah. Program yang baik **melaporkan** baris itu dan terus bekerja, bukan berhenti.

Baca n baris dan tulis apa adanya ke `data.txt`. Baris yang benar berbentuk `nama nilai`: satu kata, satu spasi, lalu bilangan bulat 0 sampai 100.

Tulis fungsi `int nilaiDari(string baris)` yang mengembalikan nilai dari sebuah baris, atau melempar (diperiksa dalam urutan ini):

- `invalid_argument("Kolom kurang")` kalau baris tidak mengandung spasi;
- `invalid_argument("Nilai bukan angka")` kalau bagian sesudah spasi memuat karakter selain digit `0`–`9`;
- `out_of_range("Nilai di luar rentang")` kalau nilainya lebih dari 100.

Buka `data.txt`, baca baris demi baris dengan `getline`, dan panggil `nilaiDari` di dalam `try`. Untuk baris yang gagal, cetak `Baris <nomor>: ` diikuti pesan exception-nya (baris pertama bernomor 1). Di akhir cetak banyak baris yang valid, banyak baris yang rusak, dan jumlah nilai dari baris yang valid.

Petunjuk: `baris.find(' ')` memberi letak spasi, atau `string::npos` kalau tidak ada; `baris.substr(p + 1)` memberi bagian sesudah letak p.

Contoh: baris `ani 80`, `budi`, `citra 8o`, `dedi 250` →

```
Baris 2: Kolom kurang
Baris 3: Nilai bukan angka
Baris 4: Nilai di luar rentang
Valid: 1
Rusak: 3
Jumlah nilai: 80
```

**Soal ini mensyaratkan berkas dan exception** (`ofstream` / `ifstream` serta `try`, `throw`, `catch`): keluaran yang benar tanpa keduanya hanya mendapat setengah nilai.

**Masukan.** Baris pertama n. Lalu n baris; tiap baris berisi satu kata, atau satu kata, satu spasi, dan satu kata lagi.

**Keluaran.** Satu baris untuk tiap baris yang rusak, lalu `Valid: …`, `Rusak: …`, `Jumlah nilai: …`.

**Batasan.** 1 ≤ n ≤ 12; bagian nilai paling panjang 3 karakter.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Tumpukan yang Membesar Sendiri (`tumpukan-dinamis`)

*Ulangan dari pertemuan 11 — Pointer dan Memori Dinamis.*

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

### Sulit — Buku Kas (`buku-kas`)

*Ulangan dari pertemuan 14 — File Handling dan Exception.*

Buat program buku kas kecil. Catatan (nama dan jumlah uang) disimpan di memori dalam array `struct Catatan { string nama; int jumlah; };`, dan bisa disimpan ke berkas `kas.txt` lalu dimuat lagi.

**Di awal program**, kosongkan `kas.txt` dengan membukanya untuk ditulis lalu menutupnya: program dijalankan berkali-kali, dan berkas dari percobaan sebelumnya bisa masih ada.

Lalu baca q perintah, satu per baris:

- `tambah nama jumlah` — tambah catatan di belakang; cetak `Ditambah: <nama>`. Galat: jumlah ≤ 0 → `invalid_argument("Jumlah harus positif")`; kalau jumlahnya sah tetapi nama itu sudah ada → `runtime_error("Nama sudah ada")`.
- `hapus nama` — hapus catatan itu, urutan yang lain tetap; cetak `Dihapus: <nama>`. Galat: `runtime_error("Nama tidak ditemukan")`.
- `simpan` — tulis semua catatan di memori ke `kas.txt` (isi lamanya diganti), satu baris `nama jumlah` per catatan; cetak `Tersimpan: <banyak catatan>`.
- `muat` — **ganti** catatan di memori dengan isi `kas.txt`; cetak `Dimuat: <banyak catatan>`. Perubahan yang belum disimpan hilang.
- `daftar` — cetak semua catatan di memori, satu baris `nama jumlah` per catatan, atau `(kosong)`.
- `total` — cetak `Total: ` diikuti jumlah semua catatan di memori.
- kata lain apa pun — `invalid_argument("Perintah tidak dikenal")`; sisa baris itu dibuang (misalnya dengan `getline`).

Setiap galat dilempar sebagai exception oleh fungsi yang menemukannya dan ditangkap di perulangan perintah, yang mencetak `Galat: ` diikuti pesannya lalu melanjutkan ke perintah berikutnya. Di akhir cetak `Banyak galat: ` diikuti banyak perintah yang gagal.

Contoh, tujuh perintah `tambah ani 50`, `tambah budi 20`, `simpan`, `hapus ani`, `tambah ani 0`, `muat`, `daftar` →

```
Ditambah: ani
Ditambah: budi
Tersimpan: 2
Dihapus: ani
Galat: Jumlah harus positif
Dimuat: 2
ani 50
budi 20
Banyak galat: 1
```

**Soal ini mensyaratkan berkas dan exception** (`ofstream` / `ifstream` serta `try`, `throw`, `catch`): keluaran yang benar tanpa keduanya hanya mendapat setengah nilai.

**Masukan.** Baris pertama q. Lalu q baris perintah.

**Keluaran.** Keluaran tiap perintah, lalu `Banyak galat: <banyak>`.

**Batasan.** 1 ≤ q ≤ 15; nama satu kata huruf kecil; −99 ≤ jumlah ≤ 90; catatan di memori tidak pernah lebih dari 15.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
