# Lembar tinjauan — PBO301 pertemuan 10

Sumber: `docs/soal/pbo301-pertemuan-10.json`. Status setelah impor: menunggu tinjauan (`PENDING_REVIEW`).

| Tingkat | Jumlah | Poin |
|---|---|---|
| Mudah sekali | 8 | 24 |
| Mudah | 8 | 40 |
| Mudah-sedang | 6 | 48 |
| Sedang | 6 | 60 |
| Sulit | 4 | 60 |
| **Semua** | **32** | **232** |

## Semua soal

- **Mudah sekali:** Interface Pertama (`antarmuka-pertama`); Suara Berulang (`suara-berulang`); Luas dan Keliling (`luas-dan-keliling`); Terbang dan Berenang (`terbang-dan-berenang`); Kontrak Tarif (`kontrak-tarif`); Destruktor di Interface (`destruktor-antarmuka`); Aturan Lolos (`aturan-lolos`); Dua Pencatat (`dua-pencatat`)
- **Mudah:** Daftar Bayar (`daftar-bayar`); Kendaraan Amfibi (`kendaraan-amfibi`); Tanya Kemampuan (`tanya-kemampuan`); Class Abstrak di Tengah (`abstrak-di-tengah`); Kasir dan Pencatatnya (`kasir-pencatat`); Strategi Diskon (`strategi-diskon`); Data Prajurit (`data-prajurit`); Urut dengan Pembanding (`urut-dengan-pembanding`)
- **Mudah-sedang:** Tumpukan atau Antrean (`tumpukan-atau-antrean`); Pengamat Suhu (`pengamat-suhu`); Plug-in Pengolah Teks (`plugin-teks`); Penulis dan Rekaman (`penulis-dan-rekaman`); Pemisahan Interface Perangkat (`segregasi-perangkat`); Mengurutkan Apa Saja (`urut-apa-saja`)
- **Sedang:** Pelanggan Kabar (`pelanggan-kabar`); Validator Kata Sandi (`validator-sandi`); Tiga Wadah, Satu Kontrak (`tiga-wadah`); Arsip Rekaman (`arsip-rekaman`); Pemutar Musik Berkeadaan (`pemutar-berkeadaan`); Kalkulator Plug-in (`kalkulator-plugin`)
- **Sulit:** Inventaris Petualang (`inventaris-petualang`); Pencatat Berlapis (`pencatat-berlapis`); Adu Strategi Nim (`adu-strategi-nim`); Iterator Koleksi (`iterator-koleksi`)

## Pernyataan lengkap: dua soal per tingkat

### Mudah sekali — Interface Pertama (`antarmuka-pertama`)

Sebuah **interface** di C++ adalah class yang **semua** method-nya virtual murni (`= 0`), tidak punya atribut, dan punya destruktor virtual. Ia hanya menyatakan *apa* yang bisa dilakukan sebuah objek, bukan *bagaimana*. Namanya biasa diawali huruf `I`.

Buat interface `ICetak` dengan satu method `virtual void cetak() const = 0` dan destruktor virtual.

Buat dua class yang mengimplementasikannya, masing-masing dengan atribut `string judul`: `Buku` mencetak `Buku: <judul>` dan `Majalah` mencetak `Majalah: <judul>`.

Tulis **satu** fungsi `void tampilkan(const ICetak &c)` yang memanggil `c.cetak()`. Baca jenis (`buku` atau `majalah`) dan judul, buat objeknya, lalu kirim ke `tampilkan`.

Contoh: `buku Laskar` → `Buku: Laskar`; `majalah Tempo` → `Majalah: Tempo`.

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi jenis dan judul.

**Keluaran.** Satu baris.

**Batasan.** Jenis `buku` atau `majalah`; judul satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah sekali — Dua Pencatat (`dua-pencatat`)

Kode yang *memakai* pencatat (logger) tidak perlu tahu ke mana dan bagaimana catatan ditulis; cukup tahu interface-nya.

Buat interface `IPencatat` dengan `virtual void catat(const string &pesan) = 0`.

- `PencatatBiasa` mencetak `LOG: <pesan>`;
- `PencatatBintang` mencetak `*** <pesan> ***`.

Tulis fungsi `void kerjakan(IPencatat &p, const string &tugas)` yang memanggil `p.catat("mulai " + tugas)` lalu `p.catat("selesai " + tugas)`.

Baca jenis pencatat (`biasa` atau `bintang`) dan nama tugas.

Untuk `biasa cadangan`:

```
LOG: mulai cadangan
LOG: selesai cadangan
```

Untuk `bintang kirim`:

```
*** mulai kirim ***
*** selesai kirim ***
```

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Satu baris berisi jenis pencatat dan nama tugas.

**Keluaran.** Dua baris seperti contoh.

**Batasan.** Nama tugas satu kata.

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Daftar Bayar (`daftar-bayar`)

Bagian keuangan harus membayar pegawai **dan** faktur pemasok. Pegawai dan faktur bukan "sejenis" — tidak wajar menurunkannya dari satu class induk — tetapi keduanya **bisa dibayar**. Kesamaan kemampuan seperti itu dinyatakan dengan interface.

Buat interface `IDibayar` dengan `virtual string nama() const = 0` dan `virtual int bayaran() const = 0`. Yang mengimplementasikannya:

- `PegawaiTetap` (nama, gaji): bayaran = gaji;
- `PegawaiHarian` (nama, hari kerja, upah per hari): bayaran = hari × upah;
- `Faktur` (nomor, jumlah barang, harga satuan): `nama()` mengembalikan nomor faktur; bayaran = jumlah × harga.

Baca n baris: `tetap <nama> <gaji>`, `harian <nama> <hari> <upah>`, atau `faktur <nomor> <jumlah> <harga>`. Simpan semuanya di `IDibayar *daftar[8]`. Cetak `<nama>: <bayaran>` untuk tiap isi menurut urutan masukan, lalu `Total: <jumlah seluruh bayaran>`. Hapus semua objek.

Contoh: `tetap Andi 5000000`, `harian Budi 20 150000`, `faktur F03 3 250000` →

```
Andi: 5000000
Budi: 3000000
F03: 750000
Total: 8750000
```

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris seperti di atas.

**Keluaran.** n baris, lalu baris total.

**Batasan.** 1 ≤ n ≤ 8; setiap bayaran paling besar 9.000.000

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah — Urut dengan Pembanding (`urut-dengan-pembanding`)

Satu fungsi pengurutan bisa menghasilkan urutan apa pun bila aturan "siapa lebih dahulu" diserahkan kepada sebuah objek pembanding.

Interface `IPembanding`: `virtual bool dahulu(int a, int b) const = 0` — benar bila a harus berada **sebelum** b.

- `Menaik`: a < b;
- `Menurun`: a > b;
- `GenapDulu`: bilangan genap sebelum bilangan ganjil; di antara yang sama-sama genap atau sama-sama ganjil, yang lebih kecil dahulu.

Tulis **satu** fungsi `void urutkan(int data[], int n, const IPembanding &p)` (algoritma pengurutan apa pun, ditulis sendiri) yang hanya memakai `p.dahulu(...)` untuk membandingkan.

Baca mode (`naik`, `turun`, `genap`), n, lalu n bilangan. Cetak hasil pengurutannya dalam satu baris.

Contoh: bilangan `5 2 8 3 6` → `naik`: `2 3 5 6 8`; `turun`: `8 6 5 3 2`; `genap`: `2 6 8 3 5`.

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: mode dan n. Baris kedua: n bilangan bulat.

**Keluaran.** Satu baris berisi n bilangan dipisah spasi.

**Batasan.** 1 ≤ n ≤ 10; tiap bilangan antara 0 dan 99

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Tumpukan atau Antrean (`tumpukan-atau-antrean`)

Di mata kuliah Struktur Data, sebuah ADT dirumuskan sebagai daftar operasi tanpa menyebut cara menyimpannya. Di C++, rumusan itu menjadi sebuah **interface**, dan tiap struktur data adalah satu implementasinya.

Interface `IWadah`:
- `virtual void masuk(int x) = 0`;
- `virtual int keluar() = 0` — mengeluarkan dan mengembalikan satu isi (hanya dipanggil bila tidak kosong);
- `virtual bool kosong() const = 0`;
- `virtual int banyak() const = 0`.

`Tumpukan` mengeluarkan isi yang **terakhir** masuk; `Antrean` mengeluarkan isi yang **pertama** masuk. Keduanya menyimpan isinya di larik `int` biasa.

Tulis **satu** fungsi `void layani(IWadah &w, int q)` yang membaca q perintah: `masuk <x>` (tanpa keluaran) atau `keluar` — cetak isi yang keluar, atau `Kosong` bila wadah kosong. Sesudah semua perintah, cetak `Sisa: <banyak()>`.

Baca jenis wadah (`tumpukan` atau `antrean`) dan q, buat wadahnya, dan serahkan ke `layani`.

Contoh: perintah `masuk 3`, `masuk 7`, `keluar`, `masuk 5`, `keluar`, `keluar`, `keluar`. Dengan `tumpukan 7`:

```
7
5
3
Kosong
Sisa: 0
```

Dengan `antrean 7`: `3`, `7`, `5`, `Kosong`, `Sisa: 0`.

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: jenis wadah dan q. Lalu q baris perintah.

**Keluaran.** Satu baris untuk tiap perintah `keluar`, lalu baris `Sisa`.

**Batasan.** 1 ≤ q ≤ 12; 1 ≤ x ≤ 99

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Mudah-sedang — Mengurutkan Apa Saja (`urut-apa-saja`)

Fungsi pengurutan tidak perlu tahu *apa* yang diurutkannya. Cukup setiap objek bisa menjawab satu pertanyaan: "berapa kuncimu?"

Interface `ITerurut`: `virtual int kunci() const = 0` dan `virtual string label() const = 0`.

- `Mahasiswa` (nama, nilai): kunci = nilai; label `<nama> (<nilai>)`;
- `Paket` (kode, berat): kunci = berat; label `<kode> [<berat> kg]`.

Tulis `void urutkan(ITerurut *data[], int n)` yang mengurutkan larik pointer itu menurut `kunci()` dari kecil ke besar. Objek yang kuncinya **sama** harus tetap dalam urutan masukan (pengurutan stabil, misalnya *insertion sort*).

Baca n baris `mahasiswa <nama> <nilai>` atau `paket <kode> <berat>` — boleh bercampur — ke `ITerurut *data[8]`, urutkan, lalu cetak `label()` tiap isinya.

Contoh: `mahasiswa Budi 80`, `paket P02 3`, `mahasiswa Citra 3`, `paket P04 95` →

```
P02 [3 kg]
Citra (3)
Budi (80)
P04 [95 kg]
```

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris seperti di atas.

**Keluaran.** n baris.

**Batasan.** 1 ≤ n ≤ 8; nilai dan berat antara 1 dan 100

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Pelanggan Kabar (`pelanggan-kabar`)

Sebuah penerbit kabar punya pelanggan yang datang dan pergi. Penerbit hanya mengenal interface `IPelanggan`; tiap pelanggan memutuskan sendiri apa yang dilakukannya dengan sebuah kabar.

Interface `IPelanggan`: `virtual string nama() const = 0`; `virtual void terima(int prioritas, const string &isi) = 0`; `virtual int diterima() const = 0` (banyak kabar yang sudah diterimanya).

- `PelangganSemua`: menerima setiap kabar dan mencetak `<nama> <- <isi>`;
- `PelangganPenting`: hanya menerima kabar berprioritas 3 ke atas dan mencetak `<nama> <- <isi>!`; kabar lain diabaikan dan **tidak dihitung**;
- `PelangganDiam`: menerima setiap kabar tanpa mencetak apa-apa (tetap dihitung).

Class `Penerbit` menyimpan `IPelanggan *daftar[8]` dan memilikinya (menghapus yang tersisa di destruktor):

- `void langgan(IPelanggan *p)` — menambah di akhir daftar;
- `void berhenti(const string &nama)` — bila ada, cetak `<nama> berhenti setelah <diterima()> kabar`, hapus objeknya, dan rapatkan daftar tanpa mengubah urutan; bila tidak ada, cetak `Tidak ada <nama>`;
- `void kabar(int prioritas, const string &isi)` — memanggil `terima` pada semua pelanggan menurut urutan daftar;
- `void ringkasan() const` — untuk tiap pelanggan cetak `<nama>: <diterima()>`, lalu `Pelanggan: <banyak>`.

Perintah sampai `selesai`: `langgan <nama> <jenis>` (jenis `semua`, `penting`, `diam`; tanpa keluaran), `berhenti <nama>`, `kabar <prioritas> <isi>`. Sesudah `selesai` panggil `ringkasan()`.

Contoh: `langgan Andi semua`, `langgan Budi penting`, `kabar 2 hujan`, `kabar 4 banjir`, `berhenti Andi`, `berhenti Citra`, `langgan Dewi diam`, `kabar 5 gempa`, `selesai` →

```
Andi <- hujan
Andi <- banjir
Budi <- banjir!
Andi berhenti setelah 2 kabar
Tidak ada Citra
Budi <- gempa!
Budi: 2
Dewi: 1
Pelanggan: 2
```

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris-baris perintah, diakhiri `selesai`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** Paling banyak 12 perintah dan paling banyak 8 perintah `langgan`; nama pada `langgan` tidak pernah berulang; prioritas 1 sampai 5; isi kabar satu kata

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sedang — Kalkulator Plug-in (`kalkulator-plugin`)

Kalkulator ini tidak punya operasi bawaan. Operasi **dipasang dan dilepas** saat program berjalan; kalkulator hanya mengenal interface `IOperasi`, sehingga operasi baru bisa ditambahkan tanpa mengubah class `Kalkulator`.

Interface `IOperasi`: `virtual string nama() const = 0` dan `virtual int hitung(int a, int b) const = 0`.

Empat operasi: `Tambah` (`tambah`, a + b), `Kurang` (`kurang`, a − b), `Kali` (`kali`, a × b), `Maks` (`maks`, yang lebih besar).

Fungsi `IOperasi *buatOperasi(const string &nama)` mengembalikan objek baru untuk empat nama itu dan `nullptr` untuk nama lain.

Class `Kalkulator` menyimpan `IOperasi *terpasang[8]` dan memilikinya: `void pasang(IOperasi *op)`; `bool lepas(const string &nama)` (menghapus objeknya, merapatkan larik tanpa mengubah urutan); `const IOperasi *cari(const string &nama) const` (`nullptr` bila tidak terpasang); `void daftar() const`; destruktor menghapus yang tersisa.

Perintah sampai `selesai`:

- `pasang <nama>` → `<nama> sudah terpasang` bila sudah ada; bila belum dan namanya tidak dikenal `buatOperasi`: `Plugin <nama> tidak dikenal`; selain itu pasang dan cetak `<nama> terpasang`;
- `lepas <nama>` → `<nama> dilepas` atau `<nama> belum terpasang`;
- `hitung <nama> <a> <b>` → `<nama>(<a>, <b>) = <hasil>` atau `<nama> belum terpasang`;
- `daftar` → `Terpasang:` diikuti nama-nama operasi menurut urutan pemasangan, masing-masing didahului spasi; bila tidak ada, `Terpasang: -`.

Contoh: `pasang kali`, `pasang bagi`, `hitung kali 6 -7`, `hitung tambah 1 2`, `pasang tambah`, `pasang kali`, `daftar`, `lepas kali`, `lepas kali`, `daftar`, `selesai` →

```
kali terpasang
Plugin bagi tidak dikenal
kali(6, -7) = -42
tambah belum terpasang
tambah terpasang
kali sudah terpasang
Terpasang: kali tambah
kali dilepas
kali belum terpasang
Terpasang: tambah
```

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris-baris perintah, diakhiri `selesai`.

**Keluaran.** Satu baris untuk tiap perintah.

**Batasan.** Paling banyak 12 perintah; −50 ≤ a, b ≤ 50

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Inventaris Petualang (`inventaris-petualang`)

Tas seorang petualang berisi barang yang kemampuannya berbeda-beda: ada yang bisa **dipakai**, ada yang bisa **dikenakan**, ada yang keduanya, ada yang tidak keduanya. Tiap kemampuan adalah satu interface; tas hanya menyimpan `IBarang *` dan bertanya dengan `dynamic_cast` saat diperlukan.

- `IBarang`: `virtual string nama() const = 0`; `virtual int berat() const = 0`;
- `IBisaDipakai`: `virtual string pakai() = 0` (mengembalikan kalimat yang dicetak); `virtual bool habis() const = 0`;
- `IBisaDikenakan`: `virtual int daya() const = 0`.

Barang:

- `Batu` (nama, berat) — hanya `IBarang`;
- `Ramuan` (nama, berat, isi) — `IBarang`, `IBisaDipakai`: `pakai()` mengurangi isi satu dan mengembalikan `Meminum <nama>, sisa <isi>`; habis bila isi 0;
- `Pedang` (nama, berat, daya) — `IBarang`, `IBisaDikenakan`;
- `Jimat` (nama, berat, daya) — ketiganya: `pakai()` menambah daya satu dan mengembalikan `Menggosok <nama>, daya <daya>`; tidak pernah habis.

Baris pertama masukan: kapasitas berat tas K. Lalu perintah sampai `selesai`; barang disimpan di `IBarang *tas[8]`:

- `ambil batu <nama> <berat>`, `ambil ramuan <nama> <berat> <isi>`, `ambil pedang <nama> <berat> <daya>`, `ambil jimat <nama> <berat> <daya>`: bila berat isi tas + berat barang melebihi K, cetak `Tas penuh: <nama>` (barang tidak masuk); bila tidak, masukkan dan cetak `Ambil <nama> (<berat isi tas>/<K>)`;
- `pakai <nama>`: bila barang itu bukan `IBisaDipakai`, cetak `<nama> tidak bisa dipakai`; bila ya, cetak hasil `pakai()`, dan bila sesudahnya `habis()`, cetak `<nama> habis` dan keluarkan barang itu dari tas;
- `kenakan <nama>`: bila bukan `IBisaDikenakan`, cetak `<nama> tidak bisa dikenakan`; bila ya, barang itu menjadi **satu-satunya** barang yang dikenakan (menggantikan yang sebelumnya) dan cetak `Mengenakan <nama> (daya <daya>)`;
- `buang <nama>`: cetak `Buang <nama>` dan keluarkan dari tas; bila barang itu sedang dikenakan, tidak ada lagi yang dikenakan.

Untuk `pakai`, `kenakan`, `buang`: bila tidak ada barang bernama itu di tas, cetak `Tidak ada <nama>`. Barang yang keluar dari tas di-`delete`.

Di akhir cetak `Tas: <banyak> barang, berat <berat isi tas>` lalu `Dikenakan: <nama> (daya <daya saat ini>)` atau `Dikenakan: -`.

Contoh: K = 10; `ambil pedang Naga 4 7`, `ambil ramuan Merah 2 2`, `ambil batu Kali 5`, `ambil jimat Bulan 1 3`, `kenakan Merah`, `kenakan Naga`, `pakai Naga`, `pakai Merah`, `pakai Merah`, `pakai Merah`, `pakai Bulan`, `kenakan Bulan`, `pakai Bulan`, `buang Naga`, `selesai` →

```
Ambil Naga (4/10)
Ambil Merah (6/10)
Tas penuh: Kali
Ambil Bulan (7/10)
Merah tidak bisa dikenakan
Mengenakan Naga (daya 7)
Naga tidak bisa dipakai
Meminum Merah, sisa 1
Meminum Merah, sisa 0
Merah habis
Tidak ada Merah
Menggosok Bulan, daya 4
Mengenakan Bulan (daya 4)
Menggosok Bulan, daya 5
Buang Naga
Tas: 1 barang, berat 1
Dikenakan: Bulan (daya 5)
```

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: K. Lalu baris-baris perintah, diakhiri `selesai`.

**Keluaran.** Baris-baris seperti contoh.

**Batasan.** 8 ≤ K ≤ 20; paling banyak 16 perintah dan paling banyak 8 perintah `ambil`; nama pada `ambil` tidak pernah berulang; berat 1 sampai 6; isi 1 sampai 3; daya 1 sampai 9

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.

### Sulit — Iterator Koleksi (`iterator-koleksi`)

ADT "koleksi yang bisa ditelusuri" dirumuskan sebagai **dua interface**. Kode yang menelusuri tidak pernah tahu apakah isinya tersimpan di larik, dihitung saat diminta, atau diambil dari koleksi lain.

- `IIterator`: `virtual bool ada() const = 0` (masih ada nilai?); `virtual int nilai() const = 0` (nilai saat ini); `virtual void maju() = 0`;
- `IKoleksi`: `virtual IIterator *buatIterator() const = 0` — iterator baru di awal koleksi, dibuat dengan `new`; **pemanggil** yang menghapusnya.

Empat koleksi, masing-masing dengan class iteratornya sendiri:

- `KoleksiLarik` — menyimpan nilai-nilainya di larik (`void tambah(int x)`);
- `KoleksiRentang(a, b, s)` — nilai a, a + s, a + 2s, … selama tidak melebihi b; tidak menyimpan larik apa pun;
- `KoleksiGenap(sumber)` — nilai-nilai **genap** dari koleksi `sumber`, dalam urutan yang sama; iteratornya membungkus iterator sumber dan melewati nilai ganjil;
- `KoleksiGabung(kiri, kanan)` — semua nilai `kiri` disusul semua nilai `kanan`; iteratornya membungkus dua iterator.

`KoleksiGenap` dan `KoleksiGabung` hanya menyimpan `const IKoleksi *` (tidak memilikinya) dan tidak menyalin nilai apa pun. Iterator pembungkus menghapus iterator yang dibungkusnya.

Tulis `void cetak(const string &label, const IKoleksi &k)` yang — hanya lewat kedua interface — mencetak `<label>:`, lalu tiap nilai didahului satu spasi, lalu ` | banyak <n>, jumlah <s>`.

Masukan: n, lalu n definisi; koleksi ke-i (mulai 1) berlabel `K<i>`: `larik <m> <x1> … <xm>`, `rentang <a> <b> <s>`, `genap <i>`, atau `gabung <i> <j>` — i dan j selalu menunjuk koleksi yang **sudah** didefinisikan. Sesudah semuanya dibuat, cetak setiap koleksi menurut urutan.

Contoh: `larik 4 3 8 -2 5`, `rentang 1 10 3`, `genap 1`, `gabung 3 2`, `genap 4` →

```
K1: 3 8 -2 5 | banyak 4, jumlah 14
K2: 1 4 7 10 | banyak 4, jumlah 22
K3: 8 -2 | banyak 2, jumlah 6
K4: 8 -2 1 4 7 10 | banyak 6, jumlah 28
K5: 8 -2 4 10 | banyak 4, jumlah 20
```

Koleksi kosong dicetak `K1: | banyak 0, jumlah 0`.

**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.

**Masukan.** Baris pertama: n. Lalu n baris definisi.

**Keluaran.** n baris.

**Batasan.** 1 ≤ n ≤ 8; 0 ≤ m ≤ 6; nilai larik −20 sampai 20; −5 ≤ a ≤ 10, b paling besar a + 12 (boleh lebih kecil dari a: rentang kosong), 1 ≤ s ≤ 4

**Konsep yang wajib ada di kode mahasiswa.** `CLASS_OBJECT`, `INHERITANCE`, `INTERFACE`

Mode banding `trimmed`, batas waktu 2000 ms, 2 tes contoh dan 10 tes tersembunyi.
