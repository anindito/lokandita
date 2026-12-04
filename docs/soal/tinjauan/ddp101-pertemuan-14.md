# Lembar tinjauan — DDP101 pertemuan 14

Sumber: `docs/soal/ddp101-pertemuan-14.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Tulis lalu Baca (`tulis-lalu-baca`); Simpan Nama (`simpan-nama`); Jumlah dari Berkas (`jumlah-dari-berkas`); Berkas Tidak Ada (`berkas-tidak-ada`); Bagi dengan Aman (`bagi-aman`); Umur yang Valid (`umur-valid`); Kode Galat (`kode-galat`); Stok Tidak Cukup (`stok-tidak-cukup`)
- **Mudah:** Nomori Baris (`nomori-baris`); Tambah ke Berkas (`tambah-ke-berkas`); Salin yang Genap (`salin-genap`); Nilai Tertinggi (`nilai-tertinggi`); Tiga Macam Catch (`tiga-catch`); Indeks yang Aman (`indeks-aman`); Angka atau Bukan (`angka-atau-bukan`); Tangkap Semua (`tangkap-semua`)
- **Mudah-sedang:** Cari di Berkas (`cari-di-berkas`); Statistik Teks (`statistik-teks`); Lulus dan Tidak Lulus (`lulus-dan-gagal`); Kalkulator yang Aman (`kalkulator-aman`); Tarik Tunai (`tarik-tunai`); Turun Tingkat (`turun-tingkat`)
- **Sedang:** Rekaman Biner (`rekaman-biner`); Perbarui Stok (`perbarui-stok`); Lempar Ulang (`lempar-ulang`); Tumpukan yang Aman (`tumpukan-aman`); Data yang Rusak (`data-rusak`); Jumlah Isi Berkas (`jumlah-berkas`)
- **Sulit:** Gabung Dua Berkas Terurut (`gabung-berkas-terurut`); Kalkulator Postfix (`kalkulator-postfix`); Buku Kas (`buku-kas`); Transfer Antar-Rekening (`transfer-rekening`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Tulis lalu Baca (`tulis-lalu-baca`)

Program bisa menyimpan data ke **berkas** (file) supaya data itu tidak hilang. Di C++, `ofstream` dipakai untuk menulis ke berkas dan `ifstream` untuk membacanya; keduanya ada di `<fstream>` dan dipakai seperti `cout` dan `cin`.

Baca satu bilangan bulat dari masukan. Lalu:

1. buka berkas `angka.txt` untuk ditulis (`ofstream tulis("angka.txt");`), tulis bilangan itu, lalu tutup dengan `close()`;
2. buka berkas yang sama untuk dibaca (`ifstream baca("angka.txt");`), baca bilangannya ke variabel **lain**;
3. cetak `Isi berkas: ` diikuti bilangan yang dibaca dari berkas.

Untuk masukan `42` keluarannya `Isi berkas: 42`.

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Satu bilangan bulat.

**Keluaran.** Satu baris: `Isi berkas: ` diikuti bilangan yang dibaca dari berkas.

**Batasan.** Bilangan antara −1000 dan 1000.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Stok Tidak Cukup (`stok-tidak-cukup`)

C++ menyediakan tipe exception siap pakai di `<stdexcept>`, misalnya `runtime_error`. Pesannya diberikan saat melempar dan dibaca kembali dengan `what()`:

```
throw runtime_error("Stok tidak cukup");
…
catch (const exception &e) {
    cout << e.what();
}
```

Exception biasanya dilempar **di dalam fungsi** dan ditangkap oleh pemanggilnya. Tulis fungsi `int ambil(int stok, int minta)` yang mengembalikan sisa stok (stok − minta), atau melempar `runtime_error("Stok tidak cukup")` kalau minta lebih besar dari stok.

Di `main`, baca stok dan minta, panggil `ambil` di dalam `try`, lalu cetak `Sisa stok: ` diikuti hasilnya. Kalau ada exception, cetak `Galat: ` diikuti `e.what()`.

Contoh: `10 4` → `Sisa stok: 6`; `10 15` → `Galat: Stok tidak cukup`.

**Soal ini mensyaratkan exception** (`try`, `throw`, `catch`): keluaran yang benar tanpa exception hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi stok dan minta.

**Keluaran.** Satu baris: `Sisa stok: <sisa>` atau `Galat: Stok tidak cukup`.

**Batasan.** 1 ≤ stok ≤ 100; 1 ≤ minta ≤ 150

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Nomori Baris (`nomori-baris`)

Baca n baris teks dan tulis semuanya ke berkas `catatan.txt`. Tutup berkasnya, lalu buka lagi untuk dibaca.

Baca berkas itu baris demi baris dengan `while (getline(baca, baris))` — perulangan ini berhenti sendiri di akhir berkas. Cetak setiap baris dengan nomor urutnya di depan, lalu di akhir cetak banyak baris yang ditemukan di berkas.

Ingat: sesudah `cin >> n` masih ada sisa ganti baris di masukan; buang dulu dengan `cin.ignore()` sebelum `getline` yang pertama.

Contoh masukan:

```
2
kopi pagi
hujan
```

Keluarannya:

```
1: kopi pagi
2: hujan
Banyak baris: 2
```

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Baris pertama n. Lalu n baris teks; tiap baris berisi satu sampai lima kata huruf kecil dipisah satu spasi.

**Keluaran.** Tiap baris berkas sebagai `<nomor>: <isi baris>`, lalu `Banyak baris: <n>`.

**Batasan.** 1 ≤ n ≤ 12

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Tangkap Semua (`tangkap-semua`)

`catch (...)` — dengan tiga titik — menangkap **apa pun** yang dilempar, apa pun tipenya. Blok ini ditaruh paling akhir, sebagai jaring pengaman untuk galat yang tidak terduga. Di dalamnya, benda yang dilempar tidak bisa dibaca.

Tulis fungsi `void uji(int x)`:

- kalau x negatif, lempar x (sebuah `int`);
- kalau x nol, lempar `string("nol")`;
- kalau x lebih dari 100, lempar karakter `'B'`;
- selain itu fungsi tidak melakukan apa-apa.

Baca q bilangan. Untuk tiap bilangan x, panggil `uji(x)` di dalam `try` yang hanya punya **dua** blok `catch`:

- tidak ada galat → cetak x diikuti ` baik`;
- `catch (int kode)` → cetak kode diikuti ` negatif`;
- `catch (...)` → cetak x diikuti ` galat lain`.

Di akhir cetak `Galat: g dari q`, dengan g banyak bilangan yang menimbulkan galat.

Contoh: bilangan `40 -3 0 250` →

```
40 baik
-3 negatif
0 galat lain
250 galat lain
Galat: 3 dari 4
```

**Soal ini mensyaratkan exception** (`try`, `throw`, `catch`): keluaran yang benar tanpa exception hanya mendapat setengah nilai.

**Masukan.** Baris pertama q. Baris kedua q bilangan bulat.

**Keluaran.** Satu baris untuk tiap bilangan, lalu `Galat: <g> dari <q>`.

**Batasan.** 1 ≤ q ≤ 10; tiap bilangan antara −50 dan 300.

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Cari di Berkas (`cari-di-berkas`)

Data mahasiswa disimpan di berkas `mhs.txt`, satu mahasiswa per baris: `nim nama nilai`.

Baca n mahasiswa dari masukan dan tulis ke `mhs.txt`. Tutup berkasnya.

Lalu baca q NIM yang dicari. Untuk **setiap** pencarian, buka `mhs.txt` dari awal, baca catatan demi catatan sampai NIM-nya cocok atau berkas habis, lalu tutup lagi. Tulis ini sebagai fungsi, misalnya `bool cari(int dicari, string &nama, int &nilai)`.

- Kalau ketemu, cetak nama dan nilainya dipisah spasi.
- Kalau tidak, cetak `Tidak ditemukan`.

Contoh: berkas berisi `101 ani 80` dan `105 budi 65`; pencarian `105` → `budi 65`; pencarian `103` → `Tidak ditemukan`.

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Baris pertama n. Lalu n baris `nim nama nilai`. Lalu satu baris berisi q, dan satu baris berisi q NIM yang dicari.

**Keluaran.** Satu baris untuk tiap pencarian: `<nama> <nilai>` atau `Tidak ditemukan`.

**Batasan.** 1 ≤ n ≤ 12; 1 ≤ q ≤ 6; NIM antara 101 dan 199 dan semuanya berbeda; nama satu kata; 0 ≤ nilai ≤ 100.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Turun Tingkat (`turun-tingkat`)

Exception yang dilempar di dalam sebuah fungsi tidak harus ditangkap di fungsi itu. Kalau tidak ada `catch` di sana, fungsi itu **langsung berakhir**, begitu juga pemanggilnya, dan pemanggil dari pemanggilnya — sampai ditemukan `catch` yang cocok. Sisa perintah di semua fungsi yang dilewati tidak dijalankan.

Tulis fungsi rekursif `void turun(int tingkat, int batas, int bom)`:

1. cetak `Masuk ` diikuti tingkat;
2. kalau tingkat sama dengan bom, `throw tingkat;`
3. kalau tingkat masih kurang dari batas, panggil `turun(tingkat + 1, batas, bom)`;
4. cetak `Keluar ` diikuti tingkat.

Di `main`, baca batas dan bom, lalu panggil `turun(1, batas, bom)` di dalam `try`. Kalau pemanggilan selesai, cetak `Selesai tanpa galat`. Kalau ada `int` yang tertangkap, cetak `Tertangkap: galat di tingkat ` diikuti bilangan itu. Di dalam `turun` tidak ada `try`.

Contoh `3 2`:

```
Masuk 1
Masuk 2
Tertangkap: galat di tingkat 2
```

Tidak ada `Keluar` yang tercetak. Contoh `2 0` (tidak ada bom):

```
Masuk 1
Masuk 2
Keluar 2
Keluar 1
Selesai tanpa galat
```

**Soal ini mensyaratkan exception** (`try`, `throw`, `catch`): keluaran yang benar tanpa exception hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi batas dan bom.

**Keluaran.** Baris-baris `Masuk …` dan `Keluar …`, lalu satu baris penutup.

**Batasan.** 1 ≤ batas ≤ 8; 0 ≤ bom ≤ 10. Kalau bom 0 atau lebih besar dari batas, tidak ada yang dilempar.

**Konsep yang wajib ada di kode mahasiswa.** `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Rekaman Biner (`rekaman-biner`)

Berkas teks menyimpan bilangan sebagai deretan karakter, jadi panjang tiap bilangan berbeda-beda. **Berkas biner** menyimpan bilangan persis seperti di memori: setiap `int` memakan `sizeof(int)` byte. Karena semua rekaman sama panjang, program bisa **melompat langsung** ke rekaman ke-k tanpa membaca yang sebelumnya.

- Buka dengan mode biner: `ofstream tulis("data.bin", ios::binary);`
- Tulis sebuah `int x`: `tulis.write((char *) &x, sizeof(x));`
- Baca sebuah `int x`: `baca.read((char *) &x, sizeof(x));`
- Pindah ke byte ke-p dari awal: `baca.seekg(p, ios::beg);` — pindah ke akhir berkas: `baca.seekg(0, ios::end);`
- Posisi sekarang (dalam byte): `baca.tellg()`

Baca n bilangan dan tulis ke `data.bin` secara biner. Tutup, lalu buka lagi untuk dibaca (juga dengan `ios::binary`).

1. Pindah ke akhir berkas, ambil posisinya, dan dari situ hitung banyak rekaman. Cetak `Banyak rekaman: ` diikuti hasilnya.
2. Baca q nomor rekaman (rekaman pertama bernomor 1). Untuk tiap nomor k, lompat ke rekaman itu dengan `seekg`, baca, dan cetak `Rekaman k: nilainya`. Kalau k kurang dari 1 atau lebih dari banyak rekaman, cetak `Rekaman k tidak ada`.

Contoh: bilangan `50 -7 1200`, nomor `3 1 4` →

```
Banyak rekaman: 3
Rekaman 3: 1200
Rekaman 1: 50
Rekaman 4 tidak ada
```

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Baris pertama n, baris kedua n bilangan bulat. Baris ketiga q, baris keempat q nomor rekaman.

**Keluaran.** `Banyak rekaman: <n>`, lalu satu baris untuk tiap nomor.

**Batasan.** 1 ≤ n ≤ 15; 1 ≤ q ≤ 8; tiap bilangan antara −9999 dan 9999; tiap nomor antara 0 dan n + 2.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Jumlah Isi Berkas (`jumlah-berkas`)

Fungsi yang membuka berkas tidak selalu tahu apa yang harus dilakukan kalau berkasnya tidak ada. Lebih baik fungsi itu **melempar exception** dan membiarkan pemanggilnya memutuskan.

Tulis fungsi `int jumlahBerkas(string nama)` yang membuka berkas bernama itu dan mengembalikan jumlah semua bilangan di dalamnya. Fungsi ini melempar:

- `runtime_error("Gagal membuka " + nama)` kalau berkas tidak bisa dibuka;
- `runtime_error("Berkas kosong: " + nama)` kalau berkas bisa dibuka tetapi tidak berisi satu bilangan pun.

Program utama:

1. baca n bilangan dan tulis ke `a.txt`; baca m bilangan dan tulis ke `b.txt` (m boleh 0: berkasnya tetap dibuat, tetapi kosong);
2. baca q nama berkas; untuk tiap nama panggil `jumlahBerkas` di dalam `try`, lalu cetak `<nama>: <jumlah>` atau `Galat: ` diikuti pesan exception-nya;
3. cetak `Berhasil: x dari q`.

Nama yang ditanyakan selalu salah satu dari `a.txt`, `b.txt`, `c.txt`, `hilang.txt`. Program hanya boleh membuat `a.txt` dan `b.txt`.

Contoh: `a.txt` berisi `4 5 6`, `b.txt` kosong; pertanyaan `a.txt`, `hilang.txt`, `b.txt` →

```
a.txt: 15
Galat: Gagal membuka hilang.txt
Galat: Berkas kosong: b.txt
Berhasil: 1 dari 3
```

**Soal ini mensyaratkan berkas dan exception** (`ofstream` / `ifstream` serta `try`, `throw`, `catch`): keluaran yang benar tanpa keduanya hanya mendapat setengah nilai.

**Masukan.** Baris pertama n, baris kedua n bilangan (isi `a.txt`). Baris ketiga m, baris keempat m bilangan (isi `b.txt`; baris kosong kalau m = 0). Baris kelima q, lalu q baris berisi nama berkas.

**Keluaran.** Satu baris untuk tiap nama berkas, lalu `Berhasil: <x> dari <q>`.

**Batasan.** 1 ≤ n ≤ 8; 0 ≤ m ≤ 8; 1 ≤ q ≤ 6; tiap bilangan antara −50 dan 50.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Gabung Dua Berkas Terurut (`gabung-berkas-terurut`)

Dua berkas masing-masing berisi bilangan yang **sudah terurut naik**. Gabungkan keduanya menjadi satu berkas yang juga terurut — tanpa memuat isinya ke array. Begitulah berkas yang terlalu besar untuk memori digabungkan.

Caranya: pegang satu bilangan dari tiap berkas. Tulis yang lebih kecil ke berkas hasil, lalu ambil bilangan berikutnya **dari berkas yang sama**. Kalau kedua bilangan sama, dahulukan yang dari berkas pertama. Kalau salah satu berkas habis, salin sisa berkas yang lain.

1. Baca n bilangan terurut dan tulis ke `a.txt`; baca m bilangan terurut dan tulis ke `b.txt`.
2. Buka keduanya untuk dibaca dan `gabung.txt` untuk ditulis; gabungkan dengan cara di atas.
3. Baca `gabung.txt`, cetak semua bilangannya dalam satu baris dipisah spasi, lalu `Banyak: ` diikuti banyak bilangan di dalamnya.

Fungsi kecil seperti `bool ambil(ifstream &berkas, int &x)` — mengembalikan `false` kalau berkas sudah habis — membuat perulangannya rapi. Stream harus diteruskan ke fungsi lewat referensi.

Contoh: `a.txt` berisi `2 5 9`, `b.txt` berisi `1 5` → baris pertama `1 2 5 5 9`, baris kedua `Banyak: 5`.

**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai.

**Masukan.** Baris pertama n, baris kedua n bilangan terurut naik. Baris ketiga m, baris keempat m bilangan terurut naik (baris kosong kalau m = 0).

**Keluaran.** Baris pertama: isi `gabung.txt` dipisah satu spasi. Baris kedua: `Banyak: <n + m>`.

**Batasan.** 1 ≤ n ≤ 12; 0 ≤ m ≤ 12; tiap bilangan antara 1 dan 199.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Transfer Antar-Rekening (`transfer-rekening`)

Sebuah bank kecil menyimpan rekeningnya di berkas `rekening.txt`, satu rekening per baris: `nomor saldo`. Setiap transfer yang gagal dicatat di berkas log `galat.txt`, supaya bisa diperiksa belakangan.

**Persiapan.** Baca n rekening dan tulis ke `rekening.txt`. Kosongkan `galat.txt` (buka untuk ditulis, lalu tutup) — berkas dari percobaan sebelumnya bisa masih ada.

**Transfer.** Baca q transfer berbentuk `dari ke jumlah`, bernomor 1, 2, …, q. Tulis fungsi `void transfer(int dari, int ke, int jumlah)` yang memuat `rekening.txt` ke array, memeriksa, mengubah kedua saldo, dan menulis ulang berkasnya. Pemeriksaan, **dalam urutan ini**:

1. jumlah ≤ 0 → `invalid_argument("Jumlah harus positif")`
2. dari sama dengan ke → `invalid_argument("Rekening sama")`
3. rekening `dari` tidak ada → `runtime_error("Rekening asal tidak ada")`
4. rekening `ke` tidak ada → `runtime_error("Rekening tujuan tidak ada")`
5. saldo `dari` kurang dari jumlah → `runtime_error("Saldo tidak cukup")`

Kalau ada exception, berkas rekening tidak berubah. Di `main`, panggil `transfer` di dalam `try`:

- berhasil → cetak `Transfer <t> berhasil`;
- gagal → **tambahkan** baris `Transfer <t>: <pesan>` ke `galat.txt` (mode `ios::app`), dan cetak `Transfer <t> gagal`.

**Laporan.** Cetak `Rekening:` lalu isi `rekening.txt`; kemudian `Log galat:` lalu isi `galat.txt`. Keduanya dibaca dari berkasnya.

Contoh: rekening `11 100` dan `22 50`; transfer `11 22 30`, `22 33 10`, `22 11 500` →

```
Transfer 1 berhasil
Transfer 2 gagal
Transfer 3 gagal
Rekening:
11 70
22 80
Log galat:
Transfer 2: Rekening tujuan tidak ada
Transfer 3: Saldo tidak cukup
```

**Soal ini mensyaratkan berkas dan exception** (`ofstream` / `ifstream` serta `try`, `throw`, `catch`): keluaran yang benar tanpa keduanya hanya mendapat setengah nilai.

**Masukan.** Baris pertama n, lalu n baris `nomor saldo`. Lalu satu baris q, dan q baris `dari ke jumlah`.

**Keluaran.** Satu baris untuk tiap transfer, lalu `Rekening:` dan isi `rekening.txt`, lalu `Log galat:` dan isi `galat.txt` (tidak ada baris sesudahnya kalau log kosong).

**Batasan.** 2 ≤ n ≤ 6; 1 ≤ q ≤ 10; nomor rekening antara 11 dan 99 dan semuanya berbeda; 0 ≤ saldo awal ≤ 300; −30 ≤ jumlah ≤ 900.

**Konsep yang wajib ada di kode mahasiswa.** `FILE_IO`, `EXCEPTION`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
