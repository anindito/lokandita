#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-9.json.

PBO301 pertemuan 9 — Abstraction 1: Abstract Class dan Pure Virtual Function.
Konsep yang diizinkan di produksi: 21 konsep dasar, MODERN_CPP, CLASS_OBJECT,
CONSTRUCTOR_DESTRUCTOR, COPY_SEMANTICS, ENCAPSULATION, KOMPOSISI_AGREGASI,
INHERITANCE, POLYMORPHISM, ABSTRACT_CLASS.

Yang BELUM diizinkan dan tidak dipakai solusi referensi: INTERFACE (class yang
semua methodnya virtual murni dan tanpa atribut, pertemuan 10) — karena itu
setiap class abstrak di sini punya atribut, konstruktor, atau method biasa di
samping fungsi virtual murninya; operator overloading; template; kontainer STL
(objek polimorfik disimpan di larik pointer induk dengan `new` / `delete`);
exception.

Yang dibuat terlihat di keluaran: method biasa di class abstrak yang memanggil
fungsi virtual murni (template method); class abstrak dengan konstruktor dan
atribut `protected`; destruktor virtual dan urutannya; fungsi virtual murni
yang tetap punya isi dan dipanggil dengan `Induk::f()`; class turunan yang
masih abstrak sampai cucunya melengkapi; hierarki pertemuan 7 (bentuk dengan
luas / keliling, pembayaran, pegawai, aset militer) yang dijadikan abstrak;
fungsi pabrik yang mengembalikan pointer induk; simulasi kecil yang hanya
digerakkan lewat tipe abstrak.

Setiap soal mensyaratkan CLASS_OBJECT, INHERITANCE dan ABSTRACT_CLASS di kode
mahasiswa. Pemeriksaannya: ada class dengan daftar induk dan ada fungsi virtual
murni (`= 0`). Apakah class abstrak itu benar-benar dipakai sebagai tipe
pointer / referensi tidak diperiksa judge.

Dilewati dari silabus pertemuan 9 (tidak bisa dinilai dari keluaran): notasi
UML untuk class dan method abstrak; uraian tingkatan abstraksi; kasus "tidak
terkompilasi" (membuat objek class abstrak, turunan yang belum mengisi semua
fungsi virtual murni lalu dibuat objeknya); pemanggilan fungsi virtual murni
dari konstruktor (perilaku tak terdefinisi).

    python3 docs/soal/buat-pbo301-pertemuan-9.py
"""
from bangun import program, soal, tulis

W = ("CLASS_OBJECT", "INHERITANCE", "ABSTRACT_CLASS")
W_ID = "\n\n**Kode harus memuat class turunan dan fungsi virtual murni (`= 0`)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai."
W_EN = "\n\n**The code must contain a derived class and a pure virtual function (`= 0`)**: correct output without them gets only half the marks."
W_AR = "\n\n**يجب أن يحتوي الكود على صنف مشتق ودالة افتراضية بحتة (`= 0`)**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط."

NAMA = "NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']\n"
HEWAN = "HEWAN = ['Belang', 'Oyen', 'Hitam', 'Putih', 'Bruno', 'Molly', 'Rex', 'Kopi', 'Kiki', 'Momo', 'Cemong', 'Gembul']\n"
SATUAN = "SATUAN = ['Alfa', 'Bravo', 'Charlie', 'Delta', 'Elang', 'Garuda', 'Harimau', 'Rajawali', 'Banteng', 'Macan', 'Kobra', 'Hiu']\n"

# Hierarki bentuk abstrak yang dipakai beberapa soal. Segitiga selalu siku-siku
# dengan tiga sisi bulat (alas, tinggi, sisi miring), supaya luas dan keliling bulat.
BENTUK = r'''
class Bentuk {
public:
    virtual ~Bentuk() {
    }

    virtual string nama() const = 0;
    virtual int luas() const = 0;
    virtual int keliling() const = 0;

    void cetak() const {
        cout << nama() << ": luas " << luas() << ", keliling " << keliling() << endl;
    }
};

class Persegi : public Bentuk {
private:
    int sisi;

public:
    Persegi(int s) : sisi(s) {
    }

    string nama() const override {
        return "persegi";
    }

    int luas() const override {
        return sisi * sisi;
    }

    int keliling() const override {
        return 4 * sisi;
    }
};

class PersegiPanjang : public Bentuk {
private:
    int panjang;
    int lebar;

public:
    PersegiPanjang(int p, int l) : panjang(p), lebar(l) {
    }

    string nama() const override {
        return "persegi panjang";
    }

    int luas() const override {
        return panjang * lebar;
    }

    int keliling() const override {
        return 2 * (panjang + lebar);
    }
};

class Segitiga : public Bentuk {
private:
    int alas;
    int tinggi;
    int miring;

public:
    Segitiga(int a, int t, int m) : alas(a), tinggi(t), miring(m) {
    }

    string nama() const override {
        return "segitiga";
    }

    int luas() const override {
        return alas * tinggi / 2;
    }

    int keliling() const override {
        return alas + tinggi + miring;
    }
};

Bentuk *bacaBentuk() {
    string jenis;
    cin >> jenis;
    if (jenis == "persegi") {
        int s;
        cin >> s;
        return new Persegi(s);
    }
    if (jenis == "panjang") {
        int p, l;
        cin >> p >> l;
        return new PersegiPanjang(p, l);
    }
    int a, t, m;
    cin >> a >> t >> m;
    return new Segitiga(a, t, m);
}'''

# Satu baris bentuk acak; segitiga dari tripel Pythagoras yang diperbesar.
GEN_SATU_BENTUK = '''def bentuk(j):
    if j == 'persegi':
        return 'persegi %d' % r.randint(1, 30)
    if j == 'panjang':
        return 'panjang %d %d' % (r.randint(1, 30), r.randint(1, 30))
    a, t, m = r.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (8, 15, 17), (15, 8, 17)])
    k = r.randint(1, 4)
    return 'segitiga %d %d %d' % (a * k, t * k, m * k)
'''
GEN_BENTUK = GEN_SATU_BENTUK + '''n = {2: 1}.get(i, r.randint(2, 8))
print(n)
for _ in range(n):
    print(bentuk(r.choice(['persegi', 'panjang', 'segitiga'])))
'''

# Hierarki pegawai abstrak yang dipakai dua soal.
PEGAWAI = r'''
class Pegawai {
private:
    string nama;

public:
    Pegawai(const string &n) : nama(n) {
    }

    virtual ~Pegawai() {
    }

    string getNama() const {
        return nama;
    }

    virtual string jenis() const = 0;
    virtual int gaji() const = 0;

    void slip() const {
        cout << nama << " (" << jenis() << "): " << gaji() << endl;
    }
};

class PegawaiTetap : public Pegawai {
private:
    int pokok;
    int tunjangan;

public:
    PegawaiTetap(const string &n, int p, int t) : Pegawai(n), pokok(p), tunjangan(t) {
    }

    string jenis() const override {
        return "tetap";
    }

    int gaji() const override {
        return pokok + tunjangan;
    }
};

class PegawaiHarian : public Pegawai {
private:
    int hari;
    int upah;

public:
    PegawaiHarian(const string &n, int h, int u) : Pegawai(n), hari(h), upah(u) {
    }

    string jenis() const override {
        return "harian";
    }

    int gaji() const override {
        return hari * upah;
    }
};

class PegawaiMagang : public Pegawai {
private:
    int bulan;

public:
    PegawaiMagang(const string &n, int b) : Pegawai(n), bulan(b) {
    }

    string jenis() const override {
        return "magang";
    }

    int gaji() const override {
        return 1000000 + 100000 * bulan;
    }
};

Pegawai *bacaPegawai() {
    string jenis, nama;
    cin >> jenis >> nama;
    if (jenis == "tetap") {
        int p, t;
        cin >> p >> t;
        return new PegawaiTetap(nama, p, t);
    }
    if (jenis == "harian") {
        int h, u;
        cin >> h >> u;
        return new PegawaiHarian(nama, h, u);
    }
    int b;
    cin >> b;
    return new PegawaiMagang(nama, b);
}'''

GEN_PEGAWAI = NAMA + '''n = {2: 1}.get(i, r.randint(2, 8))
print(n)
for nama in r.sample(NAMA, n):
    j = r.choice(['tetap', 'harian', 'magang'])
    if j == 'tetap':
        print(j, nama, r.randint(30, 80) * 100000, r.randint(0, 20) * 100000)
    elif j == 'harian':
        print(j, nama, r.randint(5, 26), r.randint(10, 30) * 10000)
    else:
        print(j, nama, r.randint(1, 12))
'''

# ============================== MUDAH SEKALI (8) ==============================

soal("bentuk-abstrak", "mudah_sekali", "trimmed", "if i % 2 == 0:\n    print('persegi', r.randint(1, 100))\nelse:\n    print('panjang', r.randint(1, 100), r.randint(1, 100))\n",
     program(r'''
class Bentuk {
private:
    string nama;

public:
    Bentuk(const string &n) : nama(n) {
    }

    virtual ~Bentuk() {
    }

    virtual int luas() const = 0;

    void info() const {
        cout << nama << ": " << luas() << endl;
    }
};

class Persegi : public Bentuk {
private:
    int sisi;

public:
    Persegi(int s) : Bentuk("persegi"), sisi(s) {
    }

    int luas() const override {
        return sisi * sisi;
    }
};

class PersegiPanjang : public Bentuk {
private:
    int panjang;
    int lebar;

public:
    PersegiPanjang(int p, int l) : Bentuk("persegi panjang"), panjang(p), lebar(l) {
    }

    int luas() const override {
        return panjang * lebar;
    }
};''', r'''    string jenis;
    cin >> jenis;
    Bentuk *bentuk = nullptr;
    if (jenis == "persegi") {
        int s;
        cin >> s;
        bentuk = new Persegi(s);
    } else {
        int p, l;
        cin >> p >> l;
        bentuk = new PersegiPanjang(p, l);
    }
    bentuk->info();
    delete bentuk;''', "string"), wajib=W,
     id=("Bentuk Abstrak", "Class **abstrak** adalah class yang punya paling sedikit satu **fungsi virtual murni**: fungsi yang dideklarasikan dengan `= 0` dan tidak diberi isi. Objek class abstrak tidak bisa dibuat; ia hanya menjadi induk. Meski begitu, ia boleh punya atribut, konstruktor, dan method biasa.\n\n"
         "Buat class abstrak `Bentuk`: atribut `private` `string nama` yang diisi konstruktor `Bentuk(const string &n)`, destruktor virtual, `virtual int luas() const = 0;`, dan method biasa `void info() const` yang mencetak `<nama>: <luas()>`.\n\n"
         "Buat turunannya `Persegi` (atribut `sisi`; namanya `persegi`) dan `PersegiPanjang` (atribut `panjang`, `lebar`; namanya `persegi panjang`). Masing-masing mengisi `luas()`.\n\n"
         "Baca satu bentuk, buat dengan `new`, simpan di `Bentuk *`, panggil `info()`, lalu `delete`.\n\nContoh: `persegi 7` → `persegi: 49`; `panjang 3 5` → `persegi panjang: 15`." + W_ID,
         "Satu baris: `persegi <sisi>` atau `panjang <panjang> <lebar>`.", "Satu baris.", "Tiap ukuran antara 1 dan 100"),
     en=("An Abstract Shape", "An **abstract** class is a class with at least one **pure virtual function**: a function declared with `= 0` and given no body. No object of an abstract class can be created; it only serves as a base. Even so, it may have attributes, constructors and ordinary methods.\n\n"
         "Make an abstract class `Bentuk` (shape): a `private` attribute `string nama` filled by the constructor `Bentuk(const string &n)`, a virtual destructor, `virtual int luas() const = 0;` (area), and an ordinary method `void info() const` that prints `<nama>: <luas()>`.\n\n"
         "Make its derived classes `Persegi` (square; attribute `sisi`; its name is `persegi`) and `PersegiPanjang` (rectangle; attributes `panjang`, `lebar`; its name is `persegi panjang`). Each implements `luas()`.\n\n"
         "Read one shape, create it with `new`, keep it in a `Bentuk *`, call `info()`, then `delete` it.\n\nExamples: `persegi 7` → `persegi: 49`; `panjang 3 5` → `persegi panjang: 15`." + W_EN,
         "One line: `persegi <side>` or `panjang <length> <width>`.", "One line.", "Each size is between 1 and 100"),
     ar=("شكل مجرّد", "الصنف **المجرّد** صنف فيه **دالة افتراضية بحتة** واحدة على الأقل: دالة يُصرَّح بها مع `= 0` بلا جسم. لا يمكن إنشاء كائن من صنف مجرّد؛ فهو يصلح أساسًا فقط. ومع ذلك يجوز أن تكون له خصائص وبانيات وطرائق عادية.\n\n"
         "أنشئ صنفًا مجرّدًا `Bentuk` (شكل): خاصية `private` هي `string nama` يملؤها الباني `Bentuk(const string &n)`، وهادم افتراضي، و `virtual int luas() const = 0;` (المساحة)، وطريقة عادية `void info() const` تطبع `<nama>: <luas()>`.\n\n"
         "أنشئ مشتقَّيه `Persegi` (مربع؛ الخاصية `sisi`؛ واسمه `persegi`) و `PersegiPanjang` (مستطيل؛ الخاصيتان `panjang` و `lebar`؛ واسمه `persegi panjang`). كلٌّ منهما يعرّف `luas()`.\n\n"
         "اقرأ شكلًا واحدًا وأنشئه بـ `new` واحفظه في `Bentuk *` واستدعِ `info()` ثم احذفه بـ `delete`.\n\nأمثلة: `persegi 7` ← `persegi: 49`؛ `panjang 3 5` ← `persegi panjang: 15`." + W_AR,
         "سطر واحد: `persegi <الضلع>` أو `panjang <الطول> <العرض>`.", "سطر واحد.", "كل قياس بين 1 و 100"))

soal("luas-dan-keliling", "mudah_sekali", "trimmed", GEN_SATU_BENTUK + "print(bentuk(['persegi', 'panjang', 'segitiga'][i % 3]))\n",
     program(r'''
class Bentuk {
public:
    virtual ~Bentuk() {
    }

    virtual int luas() const = 0;
    virtual int keliling() const = 0;

    void cetak() const {
        cout << "Luas: " << luas() << endl;
        cout << "Keliling: " << keliling() << endl;
    }
};

class Persegi : public Bentuk {
private:
    int sisi;

public:
    Persegi(int s) : sisi(s) {
    }

    int luas() const override {
        return sisi * sisi;
    }

    int keliling() const override {
        return 4 * sisi;
    }
};

class PersegiPanjang : public Bentuk {
private:
    int panjang;
    int lebar;

public:
    PersegiPanjang(int p, int l) : panjang(p), lebar(l) {
    }

    int luas() const override {
        return panjang * lebar;
    }

    int keliling() const override {
        return 2 * (panjang + lebar);
    }
};

class Segitiga : public Bentuk {
private:
    int alas;
    int tinggi;
    int miring;

public:
    Segitiga(int a, int t, int m) : alas(a), tinggi(t), miring(m) {
    }

    int luas() const override {
        return alas * tinggi / 2;
    }

    int keliling() const override {
        return alas + tinggi + miring;
    }
};''', r'''    string jenis;
    cin >> jenis;
    Bentuk *bentuk = nullptr;
    if (jenis == "persegi") {
        int s;
        cin >> s;
        bentuk = new Persegi(s);
    } else if (jenis == "panjang") {
        int p, l;
        cin >> p >> l;
        bentuk = new PersegiPanjang(p, l);
    } else {
        int a, t, m;
        cin >> a >> t >> m;
        bentuk = new Segitiga(a, t, m);
    }
    bentuk->cetak();
    delete bentuk;''', "string"), wajib=W,
     id=("Luas dan Keliling", "Pada pertemuan 7, `Bentuk::luas()` mengembalikan 0 — jawaban yang tidak bermakna, karena \"bentuk\" saja tidak punya luas. Sekarang nyatakan itu dengan jujur: jadikan `luas()` dan `keliling()` **virtual murni**.\n\n"
         "Buat class abstrak `Bentuk` dengan `virtual int luas() const = 0;`, `virtual int keliling() const = 0;`, destruktor virtual, dan method biasa `void cetak() const` yang mencetak dua baris: `Luas: <luas()>` lalu `Keliling: <keliling()>`.\n\n"
         "Turunannya: `Persegi` (sisi), `PersegiPanjang` (panjang, lebar), dan `Segitiga` siku-siku (alas, tinggi, sisi miring; luas = alas × tinggi / 2, keliling = jumlah ketiga sisi).\n\n"
         "Baca satu bentuk, simpan di `Bentuk *`, panggil `cetak()`.\n\nUntuk `segitiga 6 8 10`:\n\n```\nLuas: 24\nKeliling: 24\n```\n\nUntuk `panjang 3 5`: `Luas: 15` lalu `Keliling: 16`." + W_ID,
         "Satu baris: `persegi <sisi>`, `panjang <panjang> <lebar>`, atau `segitiga <alas> <tinggi> <miring>`.", "Dua baris seperti contoh.", "Tiap ukuran antara 1 dan 100; alas × tinggi selalu genap"),
     en=("Area and Perimeter", "In meeting 7, `Bentuk::luas()` returned 0 — a meaningless answer, because a mere \"shape\" has no area. Now say so honestly: make `luas()` (area) and `keliling()` (perimeter) **pure virtual**.\n\n"
         "Make an abstract class `Bentuk` with `virtual int luas() const = 0;`, `virtual int keliling() const = 0;`, a virtual destructor, and an ordinary method `void cetak() const` that prints two lines: `Luas: <luas()>` then `Keliling: <keliling()>`.\n\n"
         "Its derived classes: `Persegi` (square; side), `PersegiPanjang` (rectangle; length, width) and a right-angled `Segitiga` (triangle; base, height, hypotenuse; area = base × height / 2, perimeter = sum of the three sides).\n\n"
         "Read one shape, keep it in a `Bentuk *`, call `cetak()`.\n\nFor `segitiga 6 8 10`:\n\n```\nLuas: 24\nKeliling: 24\n```\n\nFor `panjang 3 5`: `Luas: 15` then `Keliling: 16`." + W_EN,
         "One line: `persegi <side>`, `panjang <length> <width>`, or `segitiga <base> <height> <hypotenuse>`.", "Two lines as in the example.", "Each size is between 1 and 100; base × height is always even"),
     ar=("المساحة والمحيط", "في اللقاء 7 كانت `Bentuk::luas()` تُرجع 0 — جواب بلا معنى، لأن «الشكل» المجرد لا مساحة له. الآن عبِّر عن ذلك بصدق: اجعل `luas()` (المساحة) و `keliling()` (المحيط) **افتراضيتين بحتتين**.\n\n"
         "أنشئ صنفًا مجرّدًا `Bentuk` فيه `virtual int luas() const = 0;` و `virtual int keliling() const = 0;` وهادم افتراضي وطريقة عادية `void cetak() const` تطبع سطرين: `Luas: <luas()>` ثم `Keliling: <keliling()>`.\n\n"
         "مشتقاته: `Persegi` (مربع؛ الضلع) و `PersegiPanjang` (مستطيل؛ الطول والعرض) و `Segitiga` قائم الزاوية (مثلث؛ القاعدة والارتفاع والوتر؛ المساحة = القاعدة × الارتفاع / 2، والمحيط = مجموع الأضلاع الثلاثة).\n\n"
         "اقرأ شكلًا واحدًا واحفظه في `Bentuk *` واستدعِ `cetak()`.\n\nعند `segitiga 6 8 10`:\n\n```\nLuas: 24\nKeliling: 24\n```\n\nوعند `panjang 3 5`: `Luas: 15` ثم `Keliling: 16`." + W_AR,
         "سطر واحد: `persegi <الضلع>` أو `panjang <الطول> <العرض>` أو `segitiga <القاعدة> <الارتفاع> <الوتر>`.", "سطران كما في المثال.", "كل قياس بين 1 و 100؛ والقاعدة × الارتفاع عدد زوجي دائمًا"))

soal("suara-wajib", "mudah_sekali", "trimmed", HEWAN + "print(['kucing', 'anjing', 'burung'][i % 3], r.choice(HEWAN))\n",
     program(r'''
class Hewan {
protected:
    string nama;

public:
    Hewan(const string &n) : nama(n) {
    }

    virtual ~Hewan() {
    }

    virtual string suara() const = 0;

    void bicara() const {
        cout << nama << " berkata " << suara() << endl;
    }
};

class Kucing : public Hewan {
public:
    Kucing(const string &n) : Hewan(n) {
    }

    string suara() const override {
        return "meong";
    }
};

class Anjing : public Hewan {
public:
    Anjing(const string &n) : Hewan(n) {
    }

    string suara() const override {
        return "guk";
    }
};

class Burung : public Hewan {
public:
    Burung(const string &n) : Hewan(n) {
    }

    string suara() const override {
        return "cuit";
    }
};''', r'''    string jenis, nama;
    cin >> jenis >> nama;
    Hewan *hewan = nullptr;
    if (jenis == "kucing") {
        hewan = new Kucing(nama);
    } else if (jenis == "anjing") {
        hewan = new Anjing(nama);
    } else {
        hewan = new Burung(nama);
    }
    hewan->bicara();
    delete hewan;''', "string"), wajib=W,
     id=("Suara yang Wajib Diisi", "Pada pertemuan 7, `Hewan::suara()` mengembalikan `...` sebagai jawaban bawaan. Dengan fungsi virtual murni, tidak ada jawaban bawaan: **setiap turunan wajib mengisi** `suara()`, kalau tidak, objeknya tidak bisa dibuat.\n\n"
         "Buat class abstrak `Hewan`: atribut `protected` `string nama`, konstruktor `Hewan(const string &n)`, destruktor virtual, `virtual string suara() const = 0;`, dan method biasa `void bicara() const` yang mencetak `<nama> berkata <suara()>`.\n\n"
         "Buat turunannya `Kucing` (`meong`), `Anjing` (`guk`), dan `Burung` (`cuit`). Konstruktor tiap turunan meneruskan nama ke konstruktor `Hewan`.\n\n"
         "Baca jenis dan nama, buat objeknya dengan `new` di `Hewan *`, panggil `bicara()`.\n\nContoh: `kucing Oyen` → `Oyen berkata meong`; `burung Kiki` → `Kiki berkata cuit`." + W_ID,
         "Satu baris berisi jenis dan nama.", "Satu baris.", "Jenis `kucing`, `anjing`, atau `burung`; nama satu kata."),
     en=("A Sound That Must Be Supplied", "In meeting 7, `Hewan::suara()` returned `...` as a default answer. With a pure virtual function there is no default: **every derived class must implement** `suara()`, otherwise no object of it can be created.\n\n"
         "Make an abstract class `Hewan` (animal): a `protected` attribute `string nama`, a constructor `Hewan(const string &n)`, a virtual destructor, `virtual string suara() const = 0;` (sound), and an ordinary method `void bicara() const` that prints `<nama> berkata <suara()>` (\"berkata\" = says).\n\n"
         "Make its derived classes `Kucing` (cat, `meong`), `Anjing` (dog, `guk`) and `Burung` (bird, `cuit`). The constructor of each derived class passes the name on to the constructor of `Hewan`.\n\n"
         "Read the kind and the name, create the object with `new` in a `Hewan *`, call `bicara()`.\n\nExamples: `kucing Oyen` → `Oyen berkata meong`; `burung Kiki` → `Kiki berkata cuit`." + W_EN,
         "One line with the kind and the name.", "One line.", "The kind is `kucing`, `anjing` or `burung`; the name is one word."),
     ar=("صوت يجب تعريفه", "في اللقاء 7 كانت `Hewan::suara()` تُرجع `...` جوابًا افتراضيًا. مع الدالة الافتراضية البحتة لا يوجد جواب افتراضي: **كل صنف مشتق ملزَم بتعريف** `suara()` وإلا تعذّر إنشاء كائن منه.\n\n"
         "أنشئ صنفًا مجرّدًا `Hewan` (حيوان): خاصية `protected` هي `string nama`، وبانٍ `Hewan(const string &n)`، وهادم افتراضي، و `virtual string suara() const = 0;` (الصوت)، وطريقة عادية `void bicara() const` تطبع `<nama> berkata <suara()>` (كلمة «berkata» تعني: يقول).\n\n"
         "أنشئ مشتقاته `Kucing` (قطة، `meong`) و `Anjing` (كلب، `guk`) و `Burung` (طائر، `cuit`). باني كل مشتق يمرّر الاسم إلى باني `Hewan`.\n\n"
         "اقرأ النوع والاسم وأنشئ الكائن بـ `new` في `Hewan *` واستدعِ `bicara()`.\n\nأمثلة: `kucing Oyen` ← `Oyen berkata meong`؛ `burung Kiki` ← `Kiki berkata cuit`." + W_AR,
         "سطر واحد فيه النوع والاسم.", "سطر واحد.", "النوع `kucing` أو `anjing` أو `burung`؛ والاسم كلمة واحدة."))

soal("aset-dikerahkan", "mudah_sekali", "trimmed", "j = ['tank', 'kapal', 'pesawat'][i % 3]\nprint(j, '%s-%d' % (j[0].upper(), r.randint(1, 99)))\n",
     program(r'''
class AsetMiliter {
private:
    string id;

public:
    AsetMiliter(const string &i) : id(i) {
    }

    virtual ~AsetMiliter() {
    }

    string getId() const {
        return id;
    }

    virtual string kerahkan() const = 0;
};

class Tank : public AsetMiliter {
public:
    Tank(const string &i) : AsetMiliter(i) {
    }

    string kerahkan() const override {
        return "bergerak di darat";
    }
};

class Kapal : public AsetMiliter {
public:
    Kapal(const string &i) : AsetMiliter(i) {
    }

    string kerahkan() const override {
        return "berlayar di laut";
    }
};

class Pesawat : public AsetMiliter {
public:
    Pesawat(const string &i) : AsetMiliter(i) {
    }

    string kerahkan() const override {
        return "terbang di udara";
    }
};

void perintah(const AsetMiliter &aset) {
    cout << "[" << aset.getId() << "] " << aset.kerahkan() << endl;
}''', r'''    string jenis, id;
    cin >> jenis >> id;
    if (jenis == "tank") {
        Tank t(id);
        perintah(t);
    } else if (jenis == "kapal") {
        Kapal k(id);
        perintah(k);
    } else {
        Pesawat p(id);
        perintah(p);
    }''', "string"), wajib=W,
     id=("Aset Dikerahkan", "Abstraksi memisahkan **apa** yang dilakukan dari **bagaimana** melakukannya. Komandan cukup tahu bahwa setiap aset militer bisa dikerahkan; caranya urusan tiap jenis aset.\n\n"
         "Buat class abstrak `AsetMiliter`: atribut `private` `string id`, konstruktor, destruktor virtual, method biasa `string getId() const`, dan `virtual string kerahkan() const = 0;`.\n\n"
         "Turunannya: `Tank` (`bergerak di darat`), `Kapal` (`berlayar di laut`), `Pesawat` (`terbang di udara`).\n\n"
         "Tulis **satu** fungsi `void perintah(const AsetMiliter &aset)` yang mencetak `[<getId()>] <kerahkan()>`. Baca jenis dan id, buat objeknya, kirim ke `perintah`.\n\nContoh: `tank T-12` → `[T-12] bergerak di darat`; `kapal K-7` → `[K-7] berlayar di laut`." + W_ID,
         "Satu baris berisi jenis dan id.", "Satu baris.", "Jenis `tank`, `kapal`, atau `pesawat`; id satu kata."),
     en=("An Asset Deployed", "Abstraction separates **what** is done from **how** it is done. The commander only needs to know that every military asset can be deployed; how is the business of each kind of asset.\n\n"
         "Make an abstract class `AsetMiliter` (military asset): a `private` attribute `string id`, a constructor, a virtual destructor, an ordinary method `string getId() const`, and `virtual string kerahkan() const = 0;` (deploy).\n\n"
         "Its derived classes: `Tank` (`bergerak di darat`, moves on land), `Kapal` (ship; `berlayar di laut`, sails at sea), `Pesawat` (aircraft; `terbang di udara`, flies in the air).\n\n"
         "Write **one** function `void perintah(const AsetMiliter &aset)` that prints `[<getId()>] <kerahkan()>`. Read the kind and the id, create the object, pass it to `perintah`.\n\nExamples: `tank T-12` → `[T-12] bergerak di darat`; `kapal K-7` → `[K-7] berlayar di laut`." + W_EN,
         "One line with the kind and the id.", "One line.", "The kind is `tank`, `kapal` or `pesawat`; the id is one word."),
     ar=("نشر الأصل العسكري", "التجريد يفصل **ما** يُفعل عن **كيف** يُفعل. يكفي القائد أن يعلم أن كل أصل عسكري يمكن نشره؛ أما الكيفية فشأن كل نوع.\n\n"
         "أنشئ صنفًا مجرّدًا `AsetMiliter` (أصل عسكري): خاصية `private` هي `string id`، وبانٍ، وهادم افتراضي، وطريقة عادية `string getId() const`، و `virtual string kerahkan() const = 0;` (النشر).\n\n"
         "مشتقاته: `Tank` (دبابة؛ `bergerak di darat` أي تتحرك على البر) و `Kapal` (سفينة؛ `berlayar di laut` أي تبحر في البحر) و `Pesawat` (طائرة؛ `terbang di udara` أي تطير في الجو).\n\n"
         "اكتب دالة **واحدة** `void perintah(const AsetMiliter &aset)` تطبع `[<getId()>] <kerahkan()>`. اقرأ النوع والمعرّف وأنشئ الكائن ومرِّره إلى `perintah`.\n\nأمثلة: `tank T-12` ← `[T-12] bergerak di darat`؛ `kapal K-7` ← `[K-7] berlayar di laut`." + W_AR,
         "سطر واحد فيه النوع والمعرّف.", "سطر واحد.", "النوع `tank` أو `kapal` أو `pesawat`؛ والمعرّف كلمة واحدة."))

soal("gaji-pegawai", "mudah_sekali", "trimmed",
     NAMA + "if i % 2 == 0:\n    print('tetap', r.choice(NAMA), r.randint(30, 80) * 100000, r.randint(0, 20) * 100000)\nelse:\n    print('harian', r.choice(NAMA), r.randint(5, 26), r.randint(10, 30) * 10000)\n",
     program(r'''
class Pegawai {
private:
    string nama;

public:
    Pegawai(const string &n) : nama(n) {
    }

    virtual ~Pegawai() {
    }

    string getNama() const {
        return nama;
    }

    virtual int gaji() const = 0;
};

class PegawaiTetap : public Pegawai {
private:
    int pokok;
    int tunjangan;

public:
    PegawaiTetap(const string &n, int p, int t) : Pegawai(n), pokok(p), tunjangan(t) {
    }

    int gaji() const override {
        return pokok + tunjangan;
    }
};

class PegawaiHarian : public Pegawai {
private:
    int hari;
    int upah;

public:
    PegawaiHarian(const string &n, int h, int u) : Pegawai(n), hari(h), upah(u) {
    }

    int gaji() const override {
        return hari * upah;
    }
};

void cetakSlip(const Pegawai &p) {
    cout << p.getNama() << ": " << p.gaji() << endl;
}''', r'''    string jenis, nama;
    int a, b;
    cin >> jenis >> nama >> a >> b;
    if (jenis == "tetap") {
        PegawaiTetap p(nama, a, b);
        cetakSlip(p);
    } else {
        PegawaiHarian p(nama, a, b);
        cetakSlip(p);
    }''', "string"), wajib=W,
     id=("Gaji Pegawai", "Setiap pegawai punya nama dan menerima gaji, tetapi \"pegawai\" saja tidak punya rumus gaji. Karena itu `Pegawai` dijadikan class abstrak.\n\n"
         "Buat class abstrak `Pegawai`: atribut `private` `string nama`, konstruktor, destruktor virtual, `string getNama() const`, dan `virtual int gaji() const = 0;`.\n\n"
         "Turunannya:\n\n- `PegawaiTetap` (gaji pokok, tunjangan): gaji = pokok + tunjangan;\n- `PegawaiHarian` (banyak hari, upah per hari): gaji = hari × upah.\n\n"
         "Tulis **satu** fungsi `void cetakSlip(const Pegawai &p)` yang mencetak `<nama>: <gaji>`.\n\nContoh: `tetap Budi 4000000 500000` → `Budi: 4500000`; `harian Citra 20 150000` → `Citra: 3000000`." + W_ID,
         "Satu baris: `tetap <nama> <pokok> <tunjangan>` atau `harian <nama> <hari> <upah>`.", "Satu baris.", "Gaji tidak melebihi 20000000; nama satu kata."),
     en=("Employee Pay", "Every employee has a name and receives pay, but a mere \"employee\" has no pay formula. That is why `Pegawai` becomes an abstract class.\n\n"
         "Make an abstract class `Pegawai` (employee): a `private` attribute `string nama`, a constructor, a virtual destructor, `string getNama() const`, and `virtual int gaji() const = 0;` (pay).\n\n"
         "Its derived classes:\n\n- `PegawaiTetap` (permanent; basic pay `pokok`, allowance `tunjangan`): pay = pokok + tunjangan;\n- `PegawaiHarian` (daily; number of days, wage per day): pay = days × wage.\n\n"
         "Write **one** function `void cetakSlip(const Pegawai &p)` that prints `<name>: <pay>`.\n\nExamples: `tetap Budi 4000000 500000` → `Budi: 4500000`; `harian Citra 20 150000` → `Citra: 3000000`." + W_EN,
         "One line: `tetap <name> <basic> <allowance>` or `harian <name> <days> <wage>`.", "One line.", "The pay does not exceed 20000000; the name is one word."),
     ar=("راتب الموظف", "لكل موظف اسم وراتب، لكن «الموظف» المجرد لا صيغة لراتبه. لذلك يصير `Pegawai` صنفًا مجرّدًا.\n\n"
         "أنشئ صنفًا مجرّدًا `Pegawai` (موظف): خاصية `private` هي `string nama`، وبانٍ، وهادم افتراضي، و `string getNama() const`، و `virtual int gaji() const = 0;` (الراتب).\n\n"
         "مشتقاته:\n\n- `PegawaiTetap` (دائم؛ الراتب الأساسي `pokok` والبدل `tunjangan`): الراتب = pokok + tunjangan؛\n- `PegawaiHarian` (يومي؛ عدد الأيام وأجر اليوم): الراتب = الأيام × الأجر.\n\n"
         "اكتب دالة **واحدة** `void cetakSlip(const Pegawai &p)` تطبع `<الاسم>: <الراتب>`.\n\nأمثلة: `tetap Budi 4000000 500000` ← `Budi: 4500000`؛ `harian Citra 20 150000` ← `Citra: 3000000`." + W_AR,
         "سطر واحد: `tetap <الاسم> <الأساسي> <البدل>` أو `harian <الاسم> <الأيام> <الأجر>`.", "سطر واحد.", "الراتب لا يتجاوز 20000000؛ والاسم كلمة واحدة."))

soal("destruktor-abstrak", "mudah_sekali", "trimmed", SATUAN + "print(['tank', 'zeni'][i % 2], r.choice(SATUAN))\n",
     program(r'''
class Unit {
protected:
    string nama;

public:
    Unit(const string &n) : nama(n) {
        cout << "+Unit " << nama << endl;
    }

    virtual ~Unit() {
        cout << "-Unit " << nama << endl;
    }

    virtual string tugas() const = 0;
};

class Tank : public Unit {
public:
    Tank(const string &n) : Unit(n) {
        cout << "+Tank " << nama << endl;
    }

    ~Tank() override {
        cout << "-Tank " << nama << endl;
    }

    string tugas() const override {
        return "menyerang";
    }
};

class Zeni : public Unit {
public:
    Zeni(const string &n) : Unit(n) {
        cout << "+Zeni " << nama << endl;
    }

    ~Zeni() override {
        cout << "-Zeni " << nama << endl;
    }

    string tugas() const override {
        return "membangun";
    }
};''', r'''    string jenis, nama;
    cin >> jenis >> nama;
    Unit *unit = nullptr;
    if (jenis == "tank") {
        unit = new Tank(nama);
    } else {
        unit = new Zeni(nama);
    }
    cout << nama << " " << unit->tugas() << endl;
    delete unit;''', "string"), wajib=W,
     id=("Destruktor di Class Abstrak", "Objek class abstrak memang tidak bisa dibuat, tetapi **konstruktor dan destruktornya tetap berjalan** sebagai bagian dari setiap objek turunan. Karena objek turunan selalu dihapus lewat pointer induk, destruktor class abstrak harus **virtual**.\n\n"
         "Buat class abstrak `Unit` (atribut `protected` `string nama`): konstruktor mencetak `+Unit <nama>`, destruktor virtual mencetak `-Unit <nama>`, dan `virtual string tugas() const = 0;`.\n\n"
         "Turunannya `Tank` (`+Tank <nama>` / `-Tank <nama>`; tugasnya `menyerang`) dan `Zeni` (`+Zeni <nama>` / `-Zeni <nama>`; tugasnya `membangun`).\n\n"
         "Baca jenis (`tank` atau `zeni`) dan nama. Buat objeknya dengan `new` di `Unit *unit`, cetak `<nama> <unit->tugas()>`, lalu `delete unit;`.\n\nUntuk `tank Garuda`:\n\n```\n+Unit Garuda\n+Tank Garuda\nGaruda menyerang\n-Tank Garuda\n-Unit Garuda\n```" + W_ID,
         "Satu baris berisi jenis dan nama.", "Lima baris seperti contoh.", "Jenis `tank` atau `zeni`; nama satu kata."),
     en=("The Destructor of an Abstract Class", "No object of an abstract class can be created, yet **its constructor and destructor still run** as part of every derived object. Because derived objects are always deleted through a base pointer, the destructor of an abstract class must be **virtual**.\n\n"
         "Make an abstract class `Unit` (`protected` attribute `string nama`): the constructor prints `+Unit <name>`, the virtual destructor prints `-Unit <name>`, and `virtual string tugas() const = 0;` (duty).\n\n"
         "Its derived classes `Tank` (`+Tank <name>` / `-Tank <name>`; its duty is `menyerang`, attacking) and `Zeni` (engineers; `+Zeni <name>` / `-Zeni <name>`; its duty is `membangun`, building).\n\n"
         "Read the kind (`tank` or `zeni`) and the name. Create the object with `new` in `Unit *unit`, print `<name> <unit->tugas()>`, then `delete unit;`.\n\nFor `tank Garuda`:\n\n```\n+Unit Garuda\n+Tank Garuda\nGaruda menyerang\n-Tank Garuda\n-Unit Garuda\n```" + W_EN,
         "One line with the kind and the name.", "Five lines as in the example.", "The kind is `tank` or `zeni`; the name is one word."),
     ar=("هادم الصنف المجرّد", "لا يمكن إنشاء كائن من صنف مجرّد، لكن **بانيه وهادمه يعملان** جزءًا من كل كائن مشتق. ولأن الكائنات المشتقة تُحذف دائمًا عبر مؤشر الأساس، يجب أن يكون هادم الصنف المجرّد **افتراضيًا**.\n\n"
         "أنشئ صنفًا مجرّدًا `Unit` (الخاصية المحمية `string nama`): الباني يطبع `+Unit <الاسم>` والهادم الافتراضي يطبع `-Unit <الاسم>`، وفيه `virtual string tugas() const = 0;` (المهمة).\n\n"
         "مشتقاه `Tank` (`+Tank <الاسم>` / `-Tank <الاسم>`؛ مهمته `menyerang` أي الهجوم) و `Zeni` (سلاح المهندسين؛ `+Zeni <الاسم>` / `-Zeni <الاسم>`؛ مهمته `membangun` أي البناء).\n\n"
         "اقرأ النوع (`tank` أو `zeni`) والاسم. أنشئ الكائن بـ `new` في `Unit *unit` واطبع `<الاسم> <unit->tugas()>` ثم `delete unit;`.\n\nعند `tank Garuda`:\n\n```\n+Unit Garuda\n+Tank Garuda\nGaruda menyerang\n-Tank Garuda\n-Unit Garuda\n```" + W_AR,
         "سطر واحد فيه النوع والاسم.", "خمسة أسطر كما في المثال.", "النوع `tank` أو `zeni`؛ والاسم كلمة واحدة."))

soal("seduh-minuman", "mudah_sekali", "trimmed", "print(['kopi', 'teh', 'jahe'][i % 3], r.randint(1, 12))\n",
     program(r'''
class Minuman {
protected:
    int gelas;

public:
    Minuman(int g) : gelas(g) {
    }

    virtual ~Minuman() {
    }

    virtual string seduh() const = 0;

    void sajikan() const {
        cout << "Rebus air untuk " << gelas << " gelas" << endl;
        cout << seduh() << endl;
        cout << "Tuang ke " << gelas << " gelas" << endl;
    }
};

class Kopi : public Minuman {
public:
    Kopi(int g) : Minuman(g) {
    }

    string seduh() const override {
        return "Seduh kopi bubuk";
    }
};

class Teh : public Minuman {
public:
    Teh(int g) : Minuman(g) {
    }

    string seduh() const override {
        return "Celup kantong teh";
    }
};

class Jahe : public Minuman {
public:
    Jahe(int g) : Minuman(g) {
    }

    string seduh() const override {
        return "Rebus jahe geprek";
    }
};''', r'''    string jenis;
    int gelas;
    cin >> jenis >> gelas;
    Minuman *minuman = nullptr;
    if (jenis == "kopi") {
        minuman = new Kopi(gelas);
    } else if (jenis == "teh") {
        minuman = new Teh(gelas);
    } else {
        minuman = new Jahe(gelas);
    }
    minuman->sajikan();
    delete minuman;''', "string"), wajib=W,
     id=("Menyeduh Minuman", "Langkah menyajikan minuman panas selalu sama: rebus air, seduh, tuang. Hanya langkah tengah yang berbeda. Class abstrak menuliskan urutannya **satu kali** di method biasa, dan menyerahkan langkah yang berbeda kepada turunan lewat fungsi virtual murni.\n\n"
         "Buat class abstrak `Minuman`: atribut `protected` `int gelas`, konstruktor, destruktor virtual, `virtual string seduh() const = 0;`, dan method biasa `void sajikan() const` yang mencetak tiga baris:\n\n```\nRebus air untuk <gelas> gelas\n<seduh()>\nTuang ke <gelas> gelas\n```\n\n"
         "Turunannya: `Kopi` (`Seduh kopi bubuk`), `Teh` (`Celup kantong teh`), `Jahe` (`Rebus jahe geprek`). Turunan **tidak** menulis ulang `sajikan()`.\n\n"
         "Untuk `teh 3`:\n\n```\nRebus air untuk 3 gelas\nCelup kantong teh\nTuang ke 3 gelas\n```" + W_ID,
         "Satu baris berisi jenis dan banyak gelas.", "Tiga baris seperti contoh.", "Jenis `kopi`, `teh`, atau `jahe`; 1 ≤ gelas ≤ 12"),
     en=("Brewing a Drink", "The steps for serving a hot drink are always the same: boil water, brew, pour. Only the middle step differs. An abstract class writes the sequence **once** in an ordinary method and leaves the differing step to the derived classes through a pure virtual function.\n\n"
         "Make an abstract class `Minuman` (drink): a `protected` attribute `int gelas` (glasses), a constructor, a virtual destructor, `virtual string seduh() const = 0;` (brew), and an ordinary method `void sajikan() const` (serve) that prints three lines:\n\n```\nRebus air untuk <gelas> gelas\n<seduh()>\nTuang ke <gelas> gelas\n```\n\n"
         "Its derived classes: `Kopi` (coffee; `Seduh kopi bubuk`), `Teh` (tea; `Celup kantong teh`), `Jahe` (ginger; `Rebus jahe geprek`). The derived classes do **not** rewrite `sajikan()`.\n\n"
         "For `teh 3`:\n\n```\nRebus air untuk 3 gelas\nCelup kantong teh\nTuang ke 3 gelas\n```" + W_EN,
         "One line with the kind and the number of glasses.", "Three lines as in the example.", "The kind is `kopi`, `teh` or `jahe`; 1 ≤ glasses ≤ 12"),
     ar=("تحضير مشروب", "خطوات تقديم المشروب الساخن واحدة دائمًا: غلي الماء ثم التحضير ثم الصبّ. الخطوة الوسطى وحدها تختلف. الصنف المجرّد يكتب التسلسل **مرة واحدة** في طريقة عادية ويترك الخطوة المختلفة للمشتقات عبر دالة افتراضية بحتة.\n\n"
         "أنشئ صنفًا مجرّدًا `Minuman` (مشروب): خاصية `protected` هي `int gelas` (عدد الأكواب)، وبانٍ، وهادم افتراضي، و `virtual string seduh() const = 0;` (التحضير)، وطريقة عادية `void sajikan() const` (التقديم) تطبع ثلاثة أسطر:\n\n```\nRebus air untuk <gelas> gelas\n<seduh()>\nTuang ke <gelas> gelas\n```\n\n"
         "مشتقاته: `Kopi` (قهوة؛ `Seduh kopi bubuk`) و `Teh` (شاي؛ `Celup kantong teh`) و `Jahe` (زنجبيل؛ `Rebus jahe geprek`). المشتقات **لا** تعيد كتابة `sajikan()`.\n\n"
         "عند `teh 3`:\n\n```\nRebus air untuk 3 gelas\nCelup kantong teh\nTuang ke 3 gelas\n```" + W_AR,
         "سطر واحد فيه النوع وعدد الأكواب.", "ثلاثة أسطر كما في المثال.", "النوع `kopi` أو `teh` أو `jahe`؛ 1 ≤ الأكواب ≤ 12"))

soal("tiket-bioskop", "mudah_sekali", "trimmed", "print(['reguler', 'premium', 'anak'][i % 3], r.randint(1, 20))\n",
     program(r'''
class Tiket {
protected:
    int jumlah;

public:
    Tiket(int j) : jumlah(j) {
    }

    virtual ~Tiket() {
    }

    virtual int hargaSatuan() const = 0;

    int total() const {
        return jumlah * hargaSatuan();
    }

    void cetak() const {
        cout << jumlah << " x " << hargaSatuan() << " = " << total() << endl;
    }
};

class TiketReguler : public Tiket {
public:
    TiketReguler(int j) : Tiket(j) {
    }

    int hargaSatuan() const override {
        return 35000;
    }
};

class TiketPremium : public Tiket {
public:
    TiketPremium(int j) : Tiket(j) {
    }

    int hargaSatuan() const override {
        return 60000;
    }
};

class TiketAnak : public Tiket {
public:
    TiketAnak(int j) : Tiket(j) {
    }

    int hargaSatuan() const override {
        return 20000;
    }
};''', r'''    string jenis;
    int jumlah;
    cin >> jenis >> jumlah;
    Tiket *tiket = nullptr;
    if (jenis == "reguler") {
        tiket = new TiketReguler(jumlah);
    } else if (jenis == "premium") {
        tiket = new TiketPremium(jumlah);
    } else {
        tiket = new TiketAnak(jumlah);
    }
    tiket->cetak();
    delete tiket;''', "string"), wajib=W,
     id=("Tiket Bioskop", "Class abstrak boleh menghitung dengan nilai yang **belum ia ketahui**: method biasa di induk memanggil fungsi virtual murni, dan turunanlah yang nanti menjawab.\n\n"
         "Buat class abstrak `Tiket`: atribut `protected` `int jumlah`, konstruktor, destruktor virtual, `virtual int hargaSatuan() const = 0;`, method biasa `int total() const` (jumlah × `hargaSatuan()`), dan `void cetak() const` yang mencetak `<jumlah> x <hargaSatuan()> = <total()>`.\n\n"
         "Turunannya hanya mengisi `hargaSatuan()`: `TiketReguler` 35000, `TiketPremium` 60000, `TiketAnak` 20000.\n\n"
         "Contoh: `premium 3` → `3 x 60000 = 180000`; `anak 2` → `2 x 20000 = 40000`." + W_ID,
         "Satu baris: jenis (`reguler`, `premium`, `anak`) dan jumlah tiket.", "Satu baris.", "1 ≤ jumlah ≤ 20"),
     en=("Cinema Tickets", "An abstract class may compute with a value it **does not yet know**: an ordinary method in the base calls a pure virtual function, and the derived class supplies the answer later.\n\n"
         "Make an abstract class `Tiket` (ticket): a `protected` attribute `int jumlah` (quantity), a constructor, a virtual destructor, `virtual int hargaSatuan() const = 0;` (unit price), an ordinary method `int total() const` (jumlah × `hargaSatuan()`), and `void cetak() const` that prints `<jumlah> x <hargaSatuan()> = <total()>`.\n\n"
         "The derived classes only implement `hargaSatuan()`: `TiketReguler` 35000, `TiketPremium` 60000, `TiketAnak` (child) 20000.\n\n"
         "Examples: `premium 3` → `3 x 60000 = 180000`; `anak 2` → `2 x 20000 = 40000`." + W_EN,
         "One line: the kind (`reguler`, `premium`, `anak`) and the number of tickets.", "One line.", "1 ≤ quantity ≤ 20"),
     ar=("تذاكر السينما", "يجوز للصنف المجرّد أن يحسب بقيمة **لا يعرفها بعد**: طريقة عادية في الأساس تستدعي دالة افتراضية بحتة، والمشتق هو الذي يجيب لاحقًا.\n\n"
         "أنشئ صنفًا مجرّدًا `Tiket` (تذكرة): خاصية `protected` هي `int jumlah` (العدد)، وبانٍ، وهادم افتراضي، و `virtual int hargaSatuan() const = 0;` (سعر الواحدة)، وطريقة عادية `int total() const` (jumlah × `hargaSatuan()`)، و `void cetak() const` تطبع `<jumlah> x <hargaSatuan()> = <total()>`.\n\n"
         "المشتقات تعرّف `hargaSatuan()` فقط: `TiketReguler` 35000 و `TiketPremium` 60000 و `TiketAnak` (طفل) 20000.\n\n"
         "أمثلة: `premium 3` ← `3 x 60000 = 180000`؛ `anak 2` ← `2 x 20000 = 40000`." + W_AR,
         "سطر واحد: النوع (`reguler` أو `premium` أو `anak`) وعدد التذاكر.", "سطر واحد.", "1 ≤ العدد ≤ 20"))

# ================================= MUDAH (8) =================================

soal("larik-bentuk-abstrak", "mudah", "trimmed", GEN_BENTUK,
     program(BENTUK, r'''    int n;
    cin >> n;
    Bentuk *daftar[10];
    for (int k = 0; k < n; k++) {
        daftar[k] = bacaBentuk();
    }
    int totalLuas = 0;
    int totalKeliling = 0;
    for (int k = 0; k < n; k++) {
        daftar[k]->cetak();
        totalLuas += daftar[k]->luas();
        totalKeliling += daftar[k]->keliling();
    }
    cout << "Total luas: " << totalLuas << endl;
    cout << "Total keliling: " << totalKeliling << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Larik Bentuk Abstrak", "Objek `Bentuk` tidak bisa dibuat, tetapi **pointer** `Bentuk *` tetap boleh ada, dan larik `Bentuk *daftar[10]` bisa menampung campuran semua turunannya.\n\n"
         "Buat class abstrak `Bentuk` dengan tiga fungsi virtual murni — `string nama() const`, `int luas() const`, `int keliling() const` — destruktor virtual, dan method biasa `void cetak() const` yang mencetak `<nama>: luas <luas>, keliling <keliling>`.\n\n"
         "Turunannya: `Persegi` (sisi; nama `persegi`), `PersegiPanjang` (panjang, lebar; nama `persegi panjang`), dan `Segitiga` siku-siku (alas, tinggi, sisi miring; nama `segitiga`; luas = alas × tinggi / 2; keliling = jumlah ketiga sisi).\n\n"
         "Baca n bentuk ke dalam larik, panggil `cetak()` untuk tiap bentuk, lalu cetak jumlah luas dan jumlah keliling. Hapus semua objek di akhir.\n\n"
         "Contoh: `persegi 4`, `panjang 2 5`, `segitiga 3 4 5` →\n\n```\npersegi: luas 16, keliling 16\npersegi panjang: luas 10, keliling 14\nsegitiga: luas 6, keliling 12\nTotal luas: 32\nTotal keliling: 42\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `persegi <sisi>`, `panjang <panjang> <lebar>`, atau `segitiga <alas> <tinggi> <miring>`.", "n baris bentuk, lalu `Total luas: …` dan `Total keliling: …`.", "1 ≤ n ≤ 8; tiap ukuran antara 1 dan 100; alas × tinggi selalu genap"),
     en=("An Array of Abstract Shapes", "No `Bentuk` object can be created, but a **pointer** `Bentuk *` may exist, and an array `Bentuk *daftar[10]` can hold a mixture of all its derived classes.\n\n"
         "Make an abstract class `Bentuk` (shape) with three pure virtual functions — `string nama() const`, `int luas() const` (area), `int keliling() const` (perimeter) — a virtual destructor, and an ordinary method `void cetak() const` that prints `<nama>: luas <area>, keliling <perimeter>`.\n\n"
         "Its derived classes: `Persegi` (square; side; name `persegi`), `PersegiPanjang` (rectangle; length, width; name `persegi panjang`) and a right-angled `Segitiga` (triangle; base, height, hypotenuse; name `segitiga`; area = base × height / 2; perimeter = sum of the three sides).\n\n"
         "Read n shapes into the array, call `cetak()` for each, then print the sum of the areas and the sum of the perimeters. Delete all objects at the end.\n\n"
         "Example: `persegi 4`, `panjang 2 5`, `segitiga 3 4 5` →\n\n```\npersegi: luas 16, keliling 16\npersegi panjang: luas 10, keliling 14\nsegitiga: luas 6, keliling 12\nTotal luas: 32\nTotal keliling: 42\n```" + W_EN,
         "First line: n. Then n lines: `persegi <side>`, `panjang <length> <width>`, or `segitiga <base> <height> <hypotenuse>`.", "n shape lines, then `Total luas: …` and `Total keliling: …`.", "1 ≤ n ≤ 8; each size is between 1 and 100; base × height is always even"),
     ar=("مصفوفة أشكال مجرّدة", "لا يمكن إنشاء كائن `Bentuk`، لكن **المؤشر** `Bentuk *` جائز، والمصفوفة `Bentuk *daftar[10]` تستوعب خليطًا من كل مشتقاته.\n\n"
         "أنشئ صنفًا مجرّدًا `Bentuk` (شكل) فيه ثلاث دوال افتراضية بحتة — `string nama() const` و `int luas() const` (المساحة) و `int keliling() const` (المحيط) — وهادم افتراضي وطريقة عادية `void cetak() const` تطبع `<nama>: luas <المساحة>, keliling <المحيط>`.\n\n"
         "مشتقاته: `Persegi` (مربع؛ الضلع؛ الاسم `persegi`) و `PersegiPanjang` (مستطيل؛ الطول والعرض؛ الاسم `persegi panjang`) و `Segitiga` قائم الزاوية (مثلث؛ القاعدة والارتفاع والوتر؛ الاسم `segitiga`؛ المساحة = القاعدة × الارتفاع / 2؛ المحيط = مجموع الأضلاع الثلاثة).\n\n"
         "اقرأ n شكلًا في المصفوفة واستدعِ `cetak()` لكل شكل ثم اطبع مجموع المساحات ومجموع المحيطات. احذف كل الكائنات في النهاية.\n\n"
         "مثال: `persegi 4` و `panjang 2 5` و `segitiga 3 4 5` ←\n\n```\npersegi: luas 16, keliling 16\npersegi panjang: luas 10, keliling 14\nsegitiga: luas 6, keliling 12\nTotal luas: 32\nTotal keliling: 42\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `persegi <الضلع>` أو `panjang <الطول> <العرض>` أو `segitiga <القاعدة> <الارتفاع> <الوتر>`.", "n سطر للأشكال ثم `Total luas: …` و `Total keliling: …`.", "1 ≤ n ≤ 8؛ كل قياس بين 1 و 100؛ والقاعدة × الارتفاع عدد زوجي دائمًا"))

soal("aset-kesiapan", "mudah", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor k in range(n):\n    j = r.choice(['tank', 'kapal', 'pesawat'])\n    kode = '%s-%d' % (j[0].upper(), k + 1)\n    if j == 'tank':\n        print(j, kode, r.choice([r.randint(0, 100), r.randint(0, 100), 70, 69, 100]))\n    elif j == 'kapal':\n        print(j, kode, r.randint(0, 80), r.randint(20, 60))\n    else:\n        print(j, kode, r.choice([r.randint(0, 150), r.randint(0, 60), 30, 31]))\n",
     program(r'''
class AsetMiliter {
private:
    string id;

public:
    AsetMiliter(const string &i) : id(i) {
    }

    virtual ~AsetMiliter() {
    }

    string getId() const {
        return id;
    }

    virtual string kerahkan() const = 0;
    virtual int tingkatKesiapan() const = 0;

    bool siap() const {
        return tingkatKesiapan() >= 70;
    }
};

class Tank : public AsetMiliter {
private:
    int bbm;

public:
    Tank(const string &i, int b) : AsetMiliter(i), bbm(b) {
    }

    string kerahkan() const override {
        return "bergerak di darat";
    }

    int tingkatKesiapan() const override {
        return bbm;
    }
};

class Kapal : public AsetMiliter {
private:
    int awak;
    int kebutuhan;

public:
    Kapal(const string &i, int a, int k) : AsetMiliter(i), awak(a), kebutuhan(k) {
    }

    string kerahkan() const override {
        return "berlayar di laut";
    }

    int tingkatKesiapan() const override {
        return min(100, awak * 100 / kebutuhan);
    }
};

class Pesawat : public AsetMiliter {
private:
    int jamTerbang;

public:
    Pesawat(const string &i, int j) : AsetMiliter(i), jamTerbang(j) {
    }

    string kerahkan() const override {
        return "terbang di udara";
    }

    int tingkatKesiapan() const override {
        return max(0, 100 - jamTerbang);
    }
};''', r'''    int n;
    cin >> n;
    AsetMiliter *aset[10];
    for (int k = 0; k < n; k++) {
        string jenis, id;
        cin >> jenis >> id;
        if (jenis == "tank") {
            int b;
            cin >> b;
            aset[k] = new Tank(id, b);
        } else if (jenis == "kapal") {
            int a, perlu;
            cin >> a >> perlu;
            aset[k] = new Kapal(id, a, perlu);
        } else {
            int j;
            cin >> j;
            aset[k] = new Pesawat(id, j);
        }
    }
    int siap = 0;
    for (int k = 0; k < n; k++) {
        if (aset[k]->siap()) {
            cout << aset[k]->getId() << " " << aset[k]->kerahkan();
            siap++;
        } else {
            cout << aset[k]->getId() << " belum siap";
        }
        cout << " (kesiapan " << aset[k]->tingkatKesiapan() << ")" << endl;
    }
    cout << "Siap: " << siap << " dari " << n << endl;
    for (int k = 0; k < n; k++) {
        delete aset[k];
    }''', "string"), wajib=W,
     id=("Tingkat Kesiapan Aset", "Class abstrak `AsetMiliter` punya bagian yang sudah jadi dan bagian yang diserahkan kepada turunan.\n\n"
         "**`AsetMiliter`** — atribut `private` `string id`; `string getId() const`; destruktor virtual;\n- `virtual string kerahkan() const = 0;`\n- `virtual int tingkatKesiapan() const = 0;` (0 sampai 100)\n- method biasa `bool siap() const`: benar bila `tingkatKesiapan()` paling sedikit 70.\n\n"
         "Turunannya:\n\n- `Tank` (bahan bakar b, 0–100): kesiapan = b; `bergerak di darat`;\n- `Kapal` (awak a, kebutuhan k): kesiapan = a × 100 / k (pembagian bulat), paling besar 100; `berlayar di laut`;\n- `Pesawat` (jam terbang j sejak perawatan): kesiapan = 100 − j, paling kecil 0; `terbang di udara`.\n\n"
         "Baca n aset ke `AsetMiliter *aset[10]`. Untuk tiap aset cetak `<id> <kerahkan()> (kesiapan <x>)` bila siap, atau `<id> belum siap (kesiapan <x>)`. Di akhir cetak `Siap: <banyak yang siap> dari <n>`.\n\n"
         "Contoh: `tank T-1 80`, `kapal K-2 30 60`, `pesawat P-3 20` →\n\n```\nT-1 bergerak di darat (kesiapan 80)\nK-2 belum siap (kesiapan 50)\nP-3 terbang di udara (kesiapan 80)\nSiap: 2 dari 3\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `tank <id> <b>`, `kapal <id> <a> <k>`, atau `pesawat <id> <j>`.", "n baris aset, lalu satu baris `Siap: …`.", "1 ≤ n ≤ 8; 0 ≤ b ≤ 100; 0 ≤ a ≤ 80; 20 ≤ k ≤ 60; 0 ≤ j ≤ 150"),
     en=("Asset Readiness", "The abstract class `AsetMiliter` (military asset) has a finished part and a part left to the derived classes.\n\n"
         "**`AsetMiliter`** — `private` attribute `string id`; `string getId() const`; a virtual destructor;\n- `virtual string kerahkan() const = 0;` (deploy)\n- `virtual int tingkatKesiapan() const = 0;` (readiness level, 0 to 100)\n- an ordinary method `bool siap() const` (ready): true when `tingkatKesiapan()` is at least 70.\n\n"
         "Its derived classes:\n\n- `Tank` (fuel b, 0–100): readiness = b; `bergerak di darat`;\n- `Kapal` (ship; crew a, required crew k): readiness = a × 100 / k (integer division), at most 100; `berlayar di laut`;\n- `Pesawat` (aircraft; flight hours j since maintenance): readiness = 100 − j, at least 0; `terbang di udara`.\n\n"
         "Read n assets into `AsetMiliter *aset[10]`. For each asset print `<id> <kerahkan()> (kesiapan <x>)` when it is ready, or `<id> belum siap (kesiapan <x>)` (\"belum siap\" = not ready). At the end print `Siap: <number ready> dari <n>`.\n\n"
         "Example: `tank T-1 80`, `kapal K-2 30 60`, `pesawat P-3 20` →\n\n```\nT-1 bergerak di darat (kesiapan 80)\nK-2 belum siap (kesiapan 50)\nP-3 terbang di udara (kesiapan 80)\nSiap: 2 dari 3\n```" + W_EN,
         "First line: n. Then n lines: `tank <id> <b>`, `kapal <id> <a> <k>`, or `pesawat <id> <j>`.", "n asset lines, then one line `Siap: …`.", "1 ≤ n ≤ 8; 0 ≤ b ≤ 100; 0 ≤ a ≤ 80; 20 ≤ k ≤ 60; 0 ≤ j ≤ 150"),
     ar=("جاهزية الأصول", "في الصنف المجرّد `AsetMiliter` (أصل عسكري) جزء جاهز وجزء متروك للمشتقات.\n\n"
         "**`AsetMiliter`** — الخاصية الخاصة `string id`؛ و `string getId() const`؛ وهادم افتراضي؛\n- `virtual string kerahkan() const = 0;` (النشر)\n- `virtual int tingkatKesiapan() const = 0;` (مستوى الجاهزية من 0 إلى 100)\n- طريقة عادية `bool siap() const` (جاهز): صحيحة إذا كان `tingkatKesiapan()` 70 على الأقل.\n\n"
         "مشتقاته:\n\n- `Tank` (الوقود b من 0 إلى 100): الجاهزية = b؛ `bergerak di darat`؛\n- `Kapal` (سفينة؛ الطاقم a والمطلوب k): الجاهزية = a × 100 / k (قسمة صحيحة) وأقصاها 100؛ `berlayar di laut`؛\n- `Pesawat` (طائرة؛ ساعات الطيران j منذ الصيانة): الجاهزية = 100 − j وأدناها 0؛ `terbang di udara`.\n\n"
         "اقرأ n أصلًا في `AsetMiliter *aset[10]`. لكل أصل اطبع `<id> <kerahkan()> (kesiapan <x>)` إن كان جاهزًا، أو `<id> belum siap (kesiapan <x>)` (أي: غير جاهز). في النهاية اطبع `Siap: <عدد الجاهز> dari <n>`.\n\n"
         "مثال: `tank T-1 80` و `kapal K-2 30 60` و `pesawat P-3 20` ←\n\n```\nT-1 bergerak di darat (kesiapan 80)\nK-2 belum siap (kesiapan 50)\nP-3 terbang di udara (kesiapan 80)\nSiap: 2 dari 3\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `tank <id> <b>` أو `kapal <id> <a> <k>` أو `pesawat <id> <j>`.", "n سطر للأصول ثم سطر `Siap: …`.", "1 ≤ n ≤ 8؛ 0 ≤ b ≤ 100؛ 0 ≤ a ≤ 80؛ 20 ≤ k ≤ 60؛ 0 ≤ j ≤ 150"))

soal("murni-berbadan", "mudah", "trimmed",
     "JUDUL = ['Keuangan', 'Logistik', 'Personel', 'Latihan', 'Operasi', 'Inventaris', 'Anggaran', 'Patroli']\nj = ['singkat', 'lengkap', 'rahasia'][i % 3]\nif j == 'lengkap':\n    print(j, r.choice(JUDUL), r.randint(1, 300))\nelse:\n    print(j, r.choice(JUDUL))\n",
     program(r'''
class Laporan {
protected:
    string judul;

public:
    Laporan(const string &j) : judul(j) {
    }

    virtual ~Laporan() {
    }

    virtual void cetak() const = 0;
};

void Laporan::cetak() const {
    cout << "== " << judul << " ==" << endl;
}

class LaporanSingkat : public Laporan {
public:
    LaporanSingkat(const string &j) : Laporan(j) {
    }

    void cetak() const override {
        Laporan::cetak();
    }
};

class LaporanLengkap : public Laporan {
private:
    int halaman;

public:
    LaporanLengkap(const string &j, int h) : Laporan(j), halaman(h) {
    }

    void cetak() const override {
        Laporan::cetak();
        cout << "Halaman: " << halaman << endl;
    }
};

class LaporanRahasia : public Laporan {
public:
    LaporanRahasia(const string &j) : Laporan(j) {
    }

    void cetak() const override {
        cout << "== RAHASIA ==" << endl;
    }
};''', r'''    string jenis, judul;
    cin >> jenis >> judul;
    Laporan *laporan = nullptr;
    if (jenis == "singkat") {
        laporan = new LaporanSingkat(judul);
    } else if (jenis == "lengkap") {
        int h;
        cin >> h;
        laporan = new LaporanLengkap(judul, h);
    } else {
        laporan = new LaporanRahasia(judul);
    }
    laporan->cetak();
    delete laporan;''', "string"), wajib=W,
     id=("Virtual Murni yang Punya Isi", "Kasus khusus: fungsi virtual murni **boleh tetap diberi isi**, asalkan isinya ditulis di luar class:\n\n```\nvoid Laporan::cetak() const { ... }\n```\n\nClass-nya tetap abstrak dan turunan tetap wajib menulis `cetak()` sendiri, tetapi turunan boleh memakai isi bawaan itu dengan memanggil `Laporan::cetak()` secara terang-terangan.\n\n"
         "Buat class abstrak `Laporan` (atribut `protected` `string judul`) dengan `virtual void cetak() const = 0;` yang isinya mencetak `== <judul> ==`.\n\n"
         "Turunannya:\n\n- `LaporanSingkat` — `cetak()` hanya memanggil `Laporan::cetak()`;\n- `LaporanLengkap` (banyak halaman) — memanggil `Laporan::cetak()`, lalu mencetak `Halaman: <halaman>`;\n- `LaporanRahasia` — **tidak** memakai isi bawaan; mencetak `== RAHASIA ==`.\n\n"
         "Baca satu laporan, simpan di `Laporan *`, panggil `cetak()`.\n\nContoh: `singkat Keuangan` → `== Keuangan ==`; `rahasia Operasi` → `== RAHASIA ==`; `lengkap Logistik 12` →\n\n```\n== Logistik ==\nHalaman: 12\n```" + W_ID,
         "Satu baris: `singkat <judul>`, `lengkap <judul> <halaman>`, atau `rahasia <judul>`.", "Satu atau dua baris.", "Judul satu kata; 1 ≤ halaman ≤ 300"),
     en=("A Pure Virtual Function with a Body", "A special case: a pure virtual function **may still be given a body**, provided the body is written outside the class:\n\n```\nvoid Laporan::cetak() const { ... }\n```\n\nThe class stays abstract and the derived classes must still write their own `cetak()`, but a derived class may use that default body by calling `Laporan::cetak()` explicitly.\n\n"
         "Make an abstract class `Laporan` (report; `protected` attribute `string judul`, the title) with `virtual void cetak() const = 0;` whose body prints `== <judul> ==`.\n\n"
         "Its derived classes:\n\n- `LaporanSingkat` (short) — `cetak()` only calls `Laporan::cetak()`;\n- `LaporanLengkap` (full; number of pages) — calls `Laporan::cetak()`, then prints `Halaman: <pages>`;\n- `LaporanRahasia` (secret) — does **not** use the default body; prints `== RAHASIA ==`.\n\n"
         "Read one report, keep it in a `Laporan *`, call `cetak()`.\n\nExamples: `singkat Keuangan` → `== Keuangan ==`; `rahasia Operasi` → `== RAHASIA ==`; `lengkap Logistik 12` →\n\n```\n== Logistik ==\nHalaman: 12\n```" + W_EN,
         "One line: `singkat <title>`, `lengkap <title> <pages>`, or `rahasia <title>`.", "One or two lines.", "The title is one word; 1 ≤ pages ≤ 300"),
     ar=("دالة افتراضية بحتة لها جسم", "حالة خاصة: الدالة الافتراضية البحتة **يجوز أن يكون لها جسم** بشرط أن يُكتب خارج الصنف:\n\n```\nvoid Laporan::cetak() const { ... }\n```\n\nيبقى الصنف مجرّدًا وتبقى المشتقات ملزَمة بكتابة `cetak()` خاصة بها، لكن يجوز للمشتق أن يستعمل ذلك الجسم الافتراضي باستدعاء `Laporan::cetak()` صراحةً.\n\n"
         "أنشئ صنفًا مجرّدًا `Laporan` (تقرير؛ الخاصية المحمية `string judul` أي العنوان) فيه `virtual void cetak() const = 0;` وجسمها يطبع `== <judul> ==`.\n\n"
         "مشتقاته:\n\n- `LaporanSingkat` (موجز) — `cetak()` تستدعي `Laporan::cetak()` فقط؛\n- `LaporanLengkap` (كامل؛ عدد الصفحات) — تستدعي `Laporan::cetak()` ثم تطبع `Halaman: <الصفحات>`؛\n- `LaporanRahasia` (سرّي) — **لا** يستعمل الجسم الافتراضي؛ يطبع `== RAHASIA ==`.\n\n"
         "اقرأ تقريرًا واحدًا واحفظه في `Laporan *` واستدعِ `cetak()`.\n\nأمثلة: `singkat Keuangan` ← `== Keuangan ==`؛ `rahasia Operasi` ← `== RAHASIA ==`؛ `lengkap Logistik 12` ←\n\n```\n== Logistik ==\nHalaman: 12\n```" + W_AR,
         "سطر واحد: `singkat <العنوان>` أو `lengkap <العنوان> <الصفحات>` أو `rahasia <العنوان>`.", "سطر أو سطران.", "العنوان كلمة واحدة؛ 1 ≤ الصفحات ≤ 300"))

soal("tetap-abstrak", "mudah", "trimmed",
     NAMA + "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor nama in r.sample(NAMA, n):\n    print(r.choice(['bebek', 'sport', 'mobil']), nama)\n",
     program(r'''
class Kendaraan {
protected:
    string pemilik;

public:
    Kendaraan(const string &p) : pemilik(p) {
    }

    virtual ~Kendaraan() {
    }

    virtual int roda() const = 0;
    virtual string suara() const = 0;

    void info() const {
        cout << pemilik << ": " << roda() << " roda, " << suara() << endl;
    }
};

class Motor : public Kendaraan {
public:
    Motor(const string &p) : Kendaraan(p) {
    }

    int roda() const override {
        return 2;
    }
};

class MotorBebek : public Motor {
public:
    MotorBebek(const string &p) : Motor(p) {
    }

    string suara() const override {
        return "tret-tet";
    }
};

class MotorSport : public Motor {
public:
    MotorSport(const string &p) : Motor(p) {
    }

    string suara() const override {
        return "ngeng";
    }
};

class Mobil : public Kendaraan {
public:
    Mobil(const string &p) : Kendaraan(p) {
    }

    int roda() const override {
        return 4;
    }

    string suara() const override {
        return "brum";
    }
};''', r'''    int n;
    cin >> n;
    Kendaraan *daftar[10];
    for (int k = 0; k < n; k++) {
        string jenis, pemilik;
        cin >> jenis >> pemilik;
        if (jenis == "bebek") {
            daftar[k] = new MotorBebek(pemilik);
        } else if (jenis == "sport") {
            daftar[k] = new MotorSport(pemilik);
        } else {
            daftar[k] = new Mobil(pemilik);
        }
    }
    int totalRoda = 0;
    for (int k = 0; k < n; k++) {
        daftar[k]->info();
        totalRoda += daftar[k]->roda();
    }
    cout << "Total roda: " << totalRoda << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Turunan yang Masih Abstrak", "Turunan yang hanya mengisi **sebagian** fungsi virtual murni induknya masih abstrak. Baru class yang mengisi semuanya — sendiri atau lewat induk-induknya — yang konkret dan bisa dibuat objeknya.\n\n"
         "**`Kendaraan`** (abstrak) — atribut `protected` `string pemilik`; `virtual int roda() const = 0;`; `virtual string suara() const = 0;`; method biasa `void info() const` yang mencetak `<pemilik>: <roda()> roda, <suara()>`.\n\n"
         "**`Motor`** turunan `Kendaraan` — hanya mengisi `roda()` (2). **Masih abstrak.**\n\n"
         "**`MotorBebek`** dan **`MotorSport`** turunan `Motor` — mengisi `suara()`: `tret-tet` dan `ngeng`.\n\n"
         "**`Mobil`** turunan `Kendaraan` — mengisi keduanya: 4 roda, `brum`.\n\n"
         "Baca n kendaraan (`bebek`, `sport`, atau `mobil`, diikuti nama pemilik) ke `Kendaraan *daftar[10]`, panggil `info()` untuk tiap kendaraan, lalu cetak `Total roda: <jumlah>`.\n\n"
         "Contoh: `bebek Andi`, `mobil Budi`, `sport Citra` →\n\n```\nAndi: 2 roda, tret-tet\nBudi: 4 roda, brum\nCitra: 2 roda, ngeng\nTotal roda: 8\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi jenis dan nama pemilik.", "n baris kendaraan, lalu `Total roda: …`.", "1 ≤ n ≤ 8; nama satu kata."),
     en=("A Derived Class That Is Still Abstract", "A derived class that implements only **some** of its base's pure virtual functions is still abstract. Only a class for which all of them are implemented — by itself or by its bases — is concrete and can have objects.\n\n"
         "**`Kendaraan`** (vehicle, abstract) — `protected` attribute `string pemilik` (owner); `virtual int roda() const = 0;` (wheels); `virtual string suara() const = 0;` (sound); an ordinary method `void info() const` that prints `<pemilik>: <roda()> roda, <suara()>`.\n\n"
         "**`Motor`** (motorcycle) derived from `Kendaraan` — implements only `roda()` (2). **Still abstract.**\n\n"
         "**`MotorBebek`** and **`MotorSport`** derived from `Motor` — implement `suara()`: `tret-tet` and `ngeng`.\n\n"
         "**`Mobil`** (car) derived from `Kendaraan` — implements both: 4 wheels, `brum`.\n\n"
         "Read n vehicles (`bebek`, `sport` or `mobil`, followed by the owner's name) into `Kendaraan *daftar[10]`, call `info()` for each, then print `Total roda: <sum>`.\n\n"
         "Example: `bebek Andi`, `mobil Budi`, `sport Citra` →\n\n```\nAndi: 2 roda, tret-tet\nBudi: 4 roda, brum\nCitra: 2 roda, ngeng\nTotal roda: 8\n```" + W_EN,
         "First line: n. Then n lines with the kind and the owner's name.", "n vehicle lines, then `Total roda: …`.", "1 ≤ n ≤ 8; the name is one word."),
     ar=("مشتق ما زال مجرّدًا", "المشتق الذي يعرّف **بعض** الدوال الافتراضية البحتة لأساسه فقط يبقى مجرّدًا. والصنف الذي عُرِّفت له كلها — بنفسه أو عبر أسسه — هو وحده الصنف المحدَّد الذي يمكن إنشاء كائناته.\n\n"
         "**`Kendaraan`** (مركبة، مجرّد) — الخاصية المحمية `string pemilik` (المالك)؛ `virtual int roda() const = 0;` (العجلات)؛ `virtual string suara() const = 0;` (الصوت)؛ وطريقة عادية `void info() const` تطبع `<pemilik>: <roda()> roda, <suara()>`.\n\n"
         "**`Motor`** (دراجة نارية) المشتق من `Kendaraan` — يعرّف `roda()` فقط (2). **ما زال مجرّدًا.**\n\n"
         "**`MotorBebek`** و **`MotorSport`** المشتقان من `Motor` — يعرّفان `suara()`: `tret-tet` و `ngeng`.\n\n"
         "**`Mobil`** (سيارة) المشتق من `Kendaraan` — يعرّف الاثنتين: 4 عجلات و `brum`.\n\n"
         "اقرأ n مركبة (`bebek` أو `sport` أو `mobil` يتبعها اسم المالك) في `Kendaraan *daftar[10]` واستدعِ `info()` لكل مركبة ثم اطبع `Total roda: <المجموع>`.\n\n"
         "مثال: `bebek Andi` و `mobil Budi` و `sport Citra` ←\n\n```\nAndi: 2 roda, tret-tet\nBudi: 4 roda, brum\nCitra: 2 roda, ngeng\nTotal roda: 8\n```" + W_AR,
         "السطر الأول: n. ثم n سطر فيها النوع واسم المالك.", "n سطر للمركبات ثم `Total roda: …`.", "1 ≤ n ≤ 8؛ والاسم كلمة واحدة."))

soal("slip-pegawai", "mudah", "trimmed", GEN_PEGAWAI,
     program(PEGAWAI, r'''    int n;
    cin >> n;
    Pegawai *daftar[12];
    for (int k = 0; k < n; k++) {
        daftar[k] = bacaPegawai();
    }
    int total = 0;
    int terbaik = 0;
    for (int k = 0; k < n; k++) {
        daftar[k]->slip();
        total += daftar[k]->gaji();
        if (daftar[k]->gaji() > daftar[terbaik]->gaji()) {
            terbaik = k;
        }
    }
    cout << "Total: " << total << endl;
    cout << "Tertinggi: " << daftar[terbaik]->getNama() << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Slip Gaji Pegawai", "Bagian penggajian mencetak slip dengan bentuk yang sama untuk semua pegawai. Bentuk slip ditulis satu kali di class abstrak; jenis dan besar gaji dijawab tiap turunan.\n\n"
         "**`Pegawai`** (abstrak) — atribut `private` `string nama`; `string getNama() const`; `virtual string jenis() const = 0;`; `virtual int gaji() const = 0;`; method biasa `void slip() const` yang mencetak `<nama> (<jenis()>): <gaji()>`.\n\n"
         "Turunannya:\n\n- `PegawaiTetap` (pokok, tunjangan) — jenis `tetap`; gaji = pokok + tunjangan;\n- `PegawaiHarian` (hari, upah) — jenis `harian`; gaji = hari × upah;\n- `PegawaiMagang` (bulan ke-b) — jenis `magang`; gaji = 1000000 + 100000 × b.\n\n"
         "Baca n pegawai ke `Pegawai *daftar[12]`, panggil `slip()` untuk tiap pegawai, lalu cetak `Total: <jumlah gaji>` dan `Tertinggi: <nama pegawai bergaji tertinggi>` (bila ada yang sama, yang lebih dulu di masukan).\n\n"
         "Contoh: `tetap Budi 4000000 500000`, `harian Citra 20 150000`, `magang Eko 3` →\n\n```\nBudi (tetap): 4500000\nCitra (harian): 3000000\nEko (magang): 1300000\nTotal: 8800000\nTertinggi: Budi\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `tetap <nama> <pokok> <tunjangan>`, `harian <nama> <hari> <upah>`, atau `magang <nama> <b>`.", "n baris slip, lalu `Total: …` dan `Tertinggi: …`.", "1 ≤ n ≤ 8; nama berbeda-beda; gaji tiap pegawai tidak melebihi 20000000"),
     en=("Employee Pay Slips", "The payroll office prints a slip of the same form for every employee. The form is written once in the abstract class; the kind and the amount are answered by each derived class.\n\n"
         "**`Pegawai`** (employee, abstract) — `private` attribute `string nama`; `string getNama() const`; `virtual string jenis() const = 0;` (kind); `virtual int gaji() const = 0;` (pay); an ordinary method `void slip() const` that prints `<nama> (<jenis()>): <gaji()>`.\n\n"
         "Its derived classes:\n\n- `PegawaiTetap` (permanent; basic `pokok`, allowance `tunjangan`) — kind `tetap`; pay = pokok + tunjangan;\n- `PegawaiHarian` (daily; days, wage) — kind `harian`; pay = days × wage;\n- `PegawaiMagang` (intern; month number b) — kind `magang`; pay = 1000000 + 100000 × b.\n\n"
         "Read n employees into `Pegawai *daftar[12]`, call `slip()` for each, then print `Total: <sum of pay>` and `Tertinggi: <name of the highest-paid employee>` (on a tie, the one earlier in the input).\n\n"
         "Example: `tetap Budi 4000000 500000`, `harian Citra 20 150000`, `magang Eko 3` →\n\n```\nBudi (tetap): 4500000\nCitra (harian): 3000000\nEko (magang): 1300000\nTotal: 8800000\nTertinggi: Budi\n```" + W_EN,
         "First line: n. Then n lines: `tetap <name> <basic> <allowance>`, `harian <name> <days> <wage>`, or `magang <name> <b>`.", "n slip lines, then `Total: …` and `Tertinggi: …`.", "1 ≤ n ≤ 8; all names differ; each pay does not exceed 20000000"),
     ar=("قسائم رواتب الموظفين", "قسم الرواتب يطبع قسيمة بالشكل نفسه لكل موظف. يُكتب شكل القسيمة مرة واحدة في الصنف المجرّد؛ أما النوع والمبلغ فيجيب عنهما كل مشتق.\n\n"
         "**`Pegawai`** (موظف، مجرّد) — الخاصية الخاصة `string nama`؛ `string getNama() const`؛ `virtual string jenis() const = 0;` (النوع)؛ `virtual int gaji() const = 0;` (الراتب)؛ وطريقة عادية `void slip() const` تطبع `<nama> (<jenis()>): <gaji()>`.\n\n"
         "مشتقاته:\n\n- `PegawaiTetap` (دائم؛ الأساسي `pokok` والبدل `tunjangan`) — النوع `tetap`؛ الراتب = pokok + tunjangan؛\n- `PegawaiHarian` (يومي؛ الأيام والأجر) — النوع `harian`؛ الراتب = الأيام × الأجر؛\n- `PegawaiMagang` (متدرب؛ الشهر رقم b) — النوع `magang`؛ الراتب = 1000000 + 100000 × b.\n\n"
         "اقرأ n موظفًا في `Pegawai *daftar[12]` واستدعِ `slip()` لكل موظف ثم اطبع `Total: <مجموع الرواتب>` و `Tertinggi: <اسم صاحب أعلى راتب>` (عند التساوي: الأسبق في المدخل).\n\n"
         "مثال: `tetap Budi 4000000 500000` و `harian Citra 20 150000` و `magang Eko 3` ←\n\n```\nBudi (tetap): 4500000\nCitra (harian): 3000000\nEko (magang): 1300000\nTotal: 8800000\nTertinggi: Budi\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `tetap <الاسم> <الأساسي> <البدل>` أو `harian <الاسم> <الأيام> <الأجر>` أو `magang <الاسم> <b>`.", "n سطر قسائم ثم `Total: …` و `Tertinggi: …`.", "1 ≤ n ≤ 8؛ الأسماء مختلفة؛ وراتب كل موظف لا يتجاوز 20000000"))

soal("pabrik-bentuk", "mudah", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor _ in range(n):\n    j = r.choice(['persegi', 'panjang', 'segitiga', 'persegi', 'panjang', 'segitiga', 'lingkaran', 'trapesium', 'bintang'])\n    print(j, r.randint(1, 15) * 2, r.randint(1, 30))\n",
     program(r'''
class Bentuk {
public:
    virtual ~Bentuk() {
    }

    virtual string nama() const = 0;
    virtual int luas() const = 0;

    void cetak() const {
        cout << nama() << ": " << luas() << endl;
    }
};

class Persegi : public Bentuk {
private:
    int sisi;

public:
    Persegi(int s) : sisi(s) {
    }

    string nama() const override {
        return "persegi";
    }

    int luas() const override {
        return sisi * sisi;
    }
};

class PersegiPanjang : public Bentuk {
private:
    int panjang;
    int lebar;

public:
    PersegiPanjang(int p, int l) : panjang(p), lebar(l) {
    }

    string nama() const override {
        return "persegi panjang";
    }

    int luas() const override {
        return panjang * lebar;
    }
};

class Segitiga : public Bentuk {
private:
    int alas;
    int tinggi;

public:
    Segitiga(int a, int t) : alas(a), tinggi(t) {
    }

    string nama() const override {
        return "segitiga";
    }

    int luas() const override {
        return alas * tinggi / 2;
    }
};

Bentuk *buatBentuk(const string &jenis, int a, int b) {
    if (jenis == "persegi") {
        return new Persegi(a);
    }
    if (jenis == "panjang") {
        return new PersegiPanjang(a, b);
    }
    if (jenis == "segitiga") {
        return new Segitiga(a, b);
    }
    return nullptr;
}''', r'''    int n;
    cin >> n;
    int dibuat = 0;
    for (int k = 0; k < n; k++) {
        string jenis;
        int a, b;
        cin >> jenis >> a >> b;
        Bentuk *bentuk = buatBentuk(jenis, a, b);
        if (bentuk == nullptr) {
            cout << "Jenis " << jenis << " tidak dikenal" << endl;
            continue;
        }
        bentuk->cetak();
        dibuat++;
        delete bentuk;
    }
    cout << "Dibuat: " << dibuat << " dari " << n << endl;''', "string"), wajib=W,
     id=("Pabrik Bentuk", "Kalau `main` hanya mengenal tipe abstrak `Bentuk`, harus ada satu tempat yang tahu class konkretnya. Tempat itu adalah **fungsi pabrik**: menerima kata jenis, mengembalikan `Bentuk *`.\n\n"
         "Buat class abstrak `Bentuk` (`virtual string nama() const = 0;`, `virtual int luas() const = 0;`, destruktor virtual, method biasa `void cetak() const` yang mencetak `<nama>: <luas>`), dengan turunan `Persegi` (nama `persegi`), `PersegiPanjang` (`persegi panjang`), dan `Segitiga` (`segitiga`; luas = alas × tinggi / 2).\n\n"
         "Tulis fungsi `Bentuk *buatBentuk(const string &jenis, int a, int b)`:\n\n- `persegi` → `new Persegi(a)` (b diabaikan);\n- `panjang` → `new PersegiPanjang(a, b)`;\n- `segitiga` → `new Segitiga(a, b)` (alas a, tinggi b);\n- jenis lain → `nullptr`.\n\n"
         "Untuk tiap baris masukan panggil `buatBentuk`. Bila hasilnya `nullptr`, cetak `Jenis <jenis> tidak dikenal`; bila tidak, panggil `cetak()` lalu `delete`. Di akhir cetak `Dibuat: <banyak yang berhasil> dari <n>`.\n\n"
         "Contoh: `persegi 4 9`, `lingkaran 2 2`, `segitiga 6 3` →\n\n```\npersegi: 16\nJenis lingkaran tidak dikenal\nsegitiga: 9\nDibuat: 2 dari 3\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `<jenis> <a> <b>`.", "n baris, lalu satu baris `Dibuat: …`.", "1 ≤ n ≤ 8; 1 ≤ a, b ≤ 30; a selalu genap"),
     en=("A Shape Factory", "If `main` knows only the abstract type `Bentuk`, there must be one place that knows the concrete classes. That place is a **factory function**: it takes the word for the kind and returns a `Bentuk *`.\n\n"
         "Make an abstract class `Bentuk` (shape; `virtual string nama() const = 0;`, `virtual int luas() const = 0;` (area), a virtual destructor, an ordinary method `void cetak() const` that prints `<nama>: <area>`), with derived classes `Persegi` (square; name `persegi`), `PersegiPanjang` (rectangle; `persegi panjang`) and `Segitiga` (triangle; `segitiga`; area = base × height / 2).\n\n"
         "Write the function `Bentuk *buatBentuk(const string &jenis, int a, int b)`:\n\n- `persegi` → `new Persegi(a)` (b is ignored);\n- `panjang` → `new PersegiPanjang(a, b)`;\n- `segitiga` → `new Segitiga(a, b)` (base a, height b);\n- any other kind → `nullptr`.\n\n"
         "For each input line call `buatBentuk`. If the result is `nullptr`, print `Jenis <kind> tidak dikenal` (unknown kind); otherwise call `cetak()` and then `delete`. At the end print `Dibuat: <number created> dari <n>`.\n\n"
         "Example: `persegi 4 9`, `lingkaran 2 2`, `segitiga 6 3` →\n\n```\npersegi: 16\nJenis lingkaran tidak dikenal\nsegitiga: 9\nDibuat: 2 dari 3\n```" + W_EN,
         "First line: n. Then n lines: `<kind> <a> <b>`.", "n lines, then one line `Dibuat: …`.", "1 ≤ n ≤ 8; 1 ≤ a, b ≤ 30; a is always even"),
     ar=("مصنع الأشكال", "إذا كانت `main` لا تعرف إلا النوع المجرّد `Bentuk` فلا بد من موضع واحد يعرف الأصناف المحدَّدة. ذلك الموضع هو **دالة المصنع**: تستقبل كلمة النوع وتُرجع `Bentuk *`.\n\n"
         "أنشئ صنفًا مجرّدًا `Bentuk` (شكل؛ `virtual string nama() const = 0;` و `virtual int luas() const = 0;` (المساحة) وهادم افتراضي وطريقة عادية `void cetak() const` تطبع `<nama>: <المساحة>`) ومشتقاته `Persegi` (مربع؛ الاسم `persegi`) و `PersegiPanjang` (مستطيل؛ `persegi panjang`) و `Segitiga` (مثلث؛ `segitiga`؛ المساحة = القاعدة × الارتفاع / 2).\n\n"
         "اكتب الدالة `Bentuk *buatBentuk(const string &jenis, int a, int b)`:\n\n- `persegi` ← `new Persegi(a)` (تُهمل b)؛\n- `panjang` ← `new PersegiPanjang(a, b)`؛\n- `segitiga` ← `new Segitiga(a, b)` (القاعدة a والارتفاع b)؛\n- أي نوع آخر ← `nullptr`.\n\n"
         "لكل سطر مدخل استدعِ `buatBentuk`. إذا كانت النتيجة `nullptr` فاطبع `Jenis <النوع> tidak dikenal` (نوع غير معروف)؛ وإلا فاستدعِ `cetak()` ثم `delete`. في النهاية اطبع `Dibuat: <عدد ما أُنشئ> dari <n>`.\n\n"
         "مثال: `persegi 4 9` و `lingkaran 2 2` و `segitiga 6 3` ←\n\n```\npersegi: 16\nJenis lingkaran tidak dikenal\nsegitiga: 9\nDibuat: 2 dari 3\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `<النوع> <a> <b>`.", "n سطر ثم سطر `Dibuat: …`.", "1 ≤ n ≤ 8؛ 1 ≤ a, b ≤ 30؛ و a عدد زوجي دائمًا"))

soal("bayar-abstrak", "mudah", "trimmed",
     "j = ['tunai', 'kartu', 'dompet'][i % 3] if i < 3 else r.choice(['tunai', 'kartu', 'dompet'])\nS = r.randint(2, 20) * 50000\nprint(j, S)\nif i == 3:\n    a = r.randint(1, S // 1000 - 1) * 1000\n    print(3)\n    print(a, S - a, 1000)\nelse:\n    q = {2: 1}.get(i, r.randint(2, 8))\n    print(q)\n    print(' '.join(str(r.choice([r.randint(1, 300), r.randint(1, 99), r.randint(100, 150)]) * 1000) for _ in range(q)))\n",
     program(r'''
class Pembayaran {
protected:
    int saldo;

public:
    Pembayaran(int s) : saldo(s) {
    }

    virtual ~Pembayaran() {
    }

    int getSaldo() const {
        return saldo;
    }

    virtual string nama() const = 0;
    virtual int biaya(int jumlah) const = 0;

    bool bayar(int jumlah) {
        int total = jumlah + biaya(jumlah);
        if (total > saldo) {
            return false;
        }
        saldo -= total;
        return true;
    }
};

class Tunai : public Pembayaran {
public:
    Tunai(int s) : Pembayaran(s) {
    }

    string nama() const override {
        return "Tunai";
    }

    int biaya(int) const override {
        return 0;
    }
};

class Kartu : public Pembayaran {
public:
    Kartu(int s) : Pembayaran(s) {
    }

    string nama() const override {
        return "Kartu";
    }

    int biaya(int jumlah) const override {
        return jumlah / 50;
    }
};

class Dompet : public Pembayaran {
public:
    Dompet(int s) : Pembayaran(s) {
    }

    string nama() const override {
        return "Dompet";
    }

    int biaya(int jumlah) const override {
        if (jumlah < 100000) {
            return 1000;
        }
        return 0;
    }
};''', r'''    string jenis;
    int saldo, q;
    cin >> jenis >> saldo >> q;
    Pembayaran *p = nullptr;
    if (jenis == "tunai") {
        p = new Tunai(saldo);
    } else if (jenis == "kartu") {
        p = new Kartu(saldo);
    } else {
        p = new Dompet(saldo);
    }
    for (int k = 0; k < q; k++) {
        int jumlah;
        cin >> jumlah;
        cout << p->nama() << " " << jumlah << ": ";
        if (p->bayar(jumlah)) {
            cout << "berhasil, sisa " << p->getSaldo() << endl;
        } else {
            cout << "ditolak" << endl;
        }
    }
    cout << "Sisa: " << p->getSaldo() << endl;
    delete p;''', "string"), wajib=W,
     id=("Pembayaran Abstrak", "Semua cara pembayaran memotong saldo dengan aturan yang sama; yang berbeda hanya **biaya tambahannya**. Aturan bersama ditulis satu kali di class abstrak.\n\n"
         "**`Pembayaran`** (abstrak) — atribut `protected` `int saldo`; konstruktor `Pembayaran(int s)`; `int getSaldo() const`;\n- `virtual string nama() const = 0;`\n- `virtual int biaya(int jumlah) const = 0;`\n- method biasa `bool bayar(int jumlah)`: hitung total = jumlah + `biaya(jumlah)`; bila total melebihi saldo, kembalikan `false` tanpa mengubah apa pun; bila tidak, kurangi saldo dengan total dan kembalikan `true`.\n\n"
         "Turunannya:\n\n- `Tunai` — nama `Tunai`; biaya 0;\n- `Kartu` — nama `Kartu`; biaya 2% dari jumlah (jumlah / 50);\n- `Dompet` — nama `Dompet`; biaya 1000 bila jumlah di bawah 100000, selain itu 0.\n\n"
         "Baca jenis dan saldo awal, lalu q jumlah pembayaran. Untuk tiap pembayaran cetak `<nama> <jumlah>: berhasil, sisa <saldo>` atau `<nama> <jumlah>: ditolak`. Di akhir cetak `Sisa: <saldo>`.\n\n"
         "Contoh: `kartu 200000`, pembayaran `100000 150000 50000` →\n\n```\nKartu 100000: berhasil, sisa 98000\nKartu 150000: ditolak\nKartu 50000: berhasil, sisa 47000\nSisa: 47000\n```" + W_ID,
         "Baris pertama: jenis (`tunai`, `kartu`, `dompet`) dan saldo. Baris kedua: q. Baris ketiga: q jumlah.", "q baris, lalu `Sisa: …`.", "1 ≤ q ≤ 8; saldo dan jumlah kelipatan 1000, paling besar 1000000"),
     en=("Abstract Payment", "All payment methods reduce the balance by the same rule; only the **extra fee** differs. The common rule is written once in the abstract class.\n\n"
         "**`Pembayaran`** (payment, abstract) — `protected` attribute `int saldo` (balance); constructor `Pembayaran(int s)`; `int getSaldo() const`;\n- `virtual string nama() const = 0;`\n- `virtual int biaya(int jumlah) const = 0;` (fee for an amount)\n- an ordinary method `bool bayar(int jumlah)` (pay): compute total = jumlah + `biaya(jumlah)`; if the total exceeds the balance, return `false` and change nothing; otherwise subtract the total from the balance and return `true`.\n\n"
         "Its derived classes:\n\n- `Tunai` (cash) — name `Tunai`; fee 0;\n- `Kartu` (card) — name `Kartu`; fee 2% of the amount (jumlah / 50);\n- `Dompet` (e-wallet) — name `Dompet`; fee 1000 when the amount is below 100000, otherwise 0.\n\n"
         "Read the kind and the opening balance, then q payment amounts. For each payment print `<nama> <amount>: berhasil, sisa <balance>` (succeeded, remaining) or `<nama> <amount>: ditolak` (rejected). At the end print `Sisa: <balance>`.\n\n"
         "Example: `kartu 200000`, payments `100000 150000 50000` →\n\n```\nKartu 100000: berhasil, sisa 98000\nKartu 150000: ditolak\nKartu 50000: berhasil, sisa 47000\nSisa: 47000\n```" + W_EN,
         "First line: the kind (`tunai`, `kartu`, `dompet`) and the balance. Second line: q. Third line: q amounts.", "q lines, then `Sisa: …`.", "1 ≤ q ≤ 8; the balance and the amounts are multiples of 1000, at most 1000000"),
     ar=("الدفع المجرّد", "كل طرق الدفع تخصم من الرصيد بالقاعدة نفسها؛ والمختلف هو **الرسم الإضافي** فقط. تُكتب القاعدة المشتركة مرة واحدة في الصنف المجرّد.\n\n"
         "**`Pembayaran`** (دفع، مجرّد) — الخاصية المحمية `int saldo` (الرصيد)؛ الباني `Pembayaran(int s)`؛ `int getSaldo() const`؛\n- `virtual string nama() const = 0;`\n- `virtual int biaya(int jumlah) const = 0;` (رسم المبلغ)\n- طريقة عادية `bool bayar(int jumlah)` (ادفع): احسب الإجمالي = jumlah + `biaya(jumlah)`؛ إذا تجاوز الإجمالي الرصيد فأرجع `false` دون تغيير شيء؛ وإلا فاخصم الإجمالي من الرصيد وأرجع `true`.\n\n"
         "مشتقاته:\n\n- `Tunai` (نقدًا) — الاسم `Tunai`؛ الرسم 0؛\n- `Kartu` (بطاقة) — الاسم `Kartu`؛ الرسم 2% من المبلغ (jumlah / 50)؛\n- `Dompet` (محفظة إلكترونية) — الاسم `Dompet`؛ الرسم 1000 إذا كان المبلغ أقل من 100000 وإلا 0.\n\n"
         "اقرأ النوع والرصيد الابتدائي ثم q مبلغًا. لكل دفعة اطبع `<nama> <المبلغ>: berhasil, sisa <الرصيد>` (نجحت، والباقي) أو `<nama> <المبلغ>: ditolak` (مرفوضة). في النهاية اطبع `Sisa: <الرصيد>`.\n\n"
         "مثال: `kartu 200000` والدفعات `100000 150000 50000` ←\n\n```\nKartu 100000: berhasil, sisa 98000\nKartu 150000: ditolak\nKartu 50000: berhasil, sisa 47000\nSisa: 47000\n```" + W_AR,
         "السطر الأول: النوع (`tunai` أو `kartu` أو `dompet`) والرصيد. السطر الثاني: q. السطر الثالث: q مبلغًا.", "q سطر ثم `Sisa: …`.", "1 ≤ q ≤ 8؛ الرصيد والمبالغ من مضاعفات 1000 وأقصاها 1000000"))

soal("baca-sensor", "mudah", "trimmed",
     "TEMPAT = ['dapur', 'teras', 'gudang', 'kamar', 'garasi', 'taman', 'atap', 'lorong']\nn = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor t in r.sample(TEMPAT, n):\n    print(r.choice(['suhu', 'jarak', 'cahaya']), t, r.choice([r.randint(0, 1023), r.randint(0, 1023), 0, 1023, 399]))\n",
     program(r'''
class Sensor {
protected:
    string tempat;
    int mentah;

public:
    Sensor(const string &t, int m) : tempat(t), mentah(m) {
    }

    virtual ~Sensor() {
    }

    virtual int nilai() const = 0;
    virtual string satuan() const = 0;

    void lapor() const {
        cout << tempat << ": " << nilai() << " " << satuan() << endl;
    }
};

class SensorSuhu : public Sensor {
public:
    SensorSuhu(const string &t, int m) : Sensor(t, m) {
    }

    int nilai() const override {
        return mentah / 10 - 40;
    }

    string satuan() const override {
        return "C";
    }
};

class SensorJarak : public Sensor {
public:
    SensorJarak(const string &t, int m) : Sensor(t, m) {
    }

    int nilai() const override {
        return mentah * 2;
    }

    string satuan() const override {
        return "cm";
    }
};

class SensorCahaya : public Sensor {
public:
    SensorCahaya(const string &t, int m) : Sensor(t, m) {
    }

    int nilai() const override {
        return mentah * 100 / 1023;
    }

    string satuan() const override {
        return "%";
    }
};''', r'''    int n;
    cin >> n;
    Sensor *sensor[10];
    for (int k = 0; k < n; k++) {
        string jenis, tempat;
        int mentah;
        cin >> jenis >> tempat >> mentah;
        if (jenis == "suhu") {
            sensor[k] = new SensorSuhu(tempat, mentah);
        } else if (jenis == "jarak") {
            sensor[k] = new SensorJarak(tempat, mentah);
        } else {
            sensor[k] = new SensorCahaya(tempat, mentah);
        }
    }
    for (int k = 0; k < n; k++) {
        sensor[k]->lapor();
    }
    for (int k = 0; k < n; k++) {
        delete sensor[k];
    }''', "string"), wajib=W,
     id=("Membaca Sensor", "Setiap sensor menyimpan angka mentah 0–1023 dan tempat pemasangannya. Itu sama untuk semua sensor, jadi disimpan di class abstrak. Cara mengubah angka mentah menjadi nilai, dan satuannya, berbeda tiap jenis.\n\n"
         "**`Sensor`** (abstrak) — atribut `protected` `string tempat` dan `int mentah`; konstruktor `Sensor(const string &t, int m)`; `virtual int nilai() const = 0;`; `virtual string satuan() const = 0;`; method biasa `void lapor() const` yang mencetak `<tempat>: <nilai()> <satuan()>`.\n\n"
         "Turunannya (semua pembagian bulat):\n\n- `SensorSuhu` — nilai = mentah / 10 − 40; satuan `C`;\n- `SensorJarak` — nilai = mentah × 2; satuan `cm`;\n- `SensorCahaya` — nilai = mentah × 100 / 1023; satuan `%`.\n\n"
         "Baca n sensor ke `Sensor *sensor[10]`, lalu panggil `lapor()` untuk tiap sensor.\n\n"
         "Contoh: `suhu dapur 655`, `jarak garasi 120`, `cahaya teras 512` →\n\n```\ndapur: 25 C\ngarasi: 240 cm\nteras: 50 %\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `<jenis> <tempat> <mentah>` dengan jenis `suhu`, `jarak`, atau `cahaya`.", "n baris.", "1 ≤ n ≤ 8; 0 ≤ mentah ≤ 1023; tempat satu kata."),
     en=("Reading Sensors", "Every sensor stores a raw number 0–1023 and the place where it is installed. That is the same for all sensors, so it is kept in the abstract class. How the raw number becomes a value, and its unit, differ per kind.\n\n"
         "**`Sensor`** (abstract) — `protected` attributes `string tempat` (place) and `int mentah` (raw); constructor `Sensor(const string &t, int m)`; `virtual int nilai() const = 0;` (value); `virtual string satuan() const = 0;` (unit); an ordinary method `void lapor() const` (report) that prints `<tempat>: <nilai()> <satuan()>`.\n\n"
         "Its derived classes (all divisions are integer divisions):\n\n- `SensorSuhu` (temperature) — value = mentah / 10 − 40; unit `C`;\n- `SensorJarak` (distance) — value = mentah × 2; unit `cm`;\n- `SensorCahaya` (light) — value = mentah × 100 / 1023; unit `%`.\n\n"
         "Read n sensors into `Sensor *sensor[10]`, then call `lapor()` for each.\n\n"
         "Example: `suhu dapur 655`, `jarak garasi 120`, `cahaya teras 512` →\n\n```\ndapur: 25 C\ngarasi: 240 cm\nteras: 50 %\n```" + W_EN,
         "First line: n. Then n lines: `<kind> <place> <raw>` with kind `suhu`, `jarak` or `cahaya`.", "n lines.", "1 ≤ n ≤ 8; 0 ≤ raw ≤ 1023; the place is one word."),
     ar=("قراءة الحسّاسات", "كل حسّاس يخزّن رقمًا خامًا من 0 إلى 1023 ومكان تركيبه. هذا مشترك بين كل الحسّاسات فيُحفظ في الصنف المجرّد. أما تحويل الرقم الخام إلى قيمة، ووحدتها، فيختلفان بحسب النوع.\n\n"
         "**`Sensor`** (مجرّد) — الخاصيتان المحميتان `string tempat` (المكان) و `int mentah` (الخام)؛ الباني `Sensor(const string &t, int m)`؛ `virtual int nilai() const = 0;` (القيمة)؛ `virtual string satuan() const = 0;` (الوحدة)؛ وطريقة عادية `void lapor() const` (التقرير) تطبع `<tempat>: <nilai()> <satuan()>`.\n\n"
         "مشتقاته (كل القسمات صحيحة):\n\n- `SensorSuhu` (الحرارة) — القيمة = mentah / 10 − 40؛ الوحدة `C`؛\n- `SensorJarak` (المسافة) — القيمة = mentah × 2؛ الوحدة `cm`؛\n- `SensorCahaya` (الضوء) — القيمة = mentah × 100 / 1023؛ الوحدة `%`.\n\n"
         "اقرأ n حسّاسًا في `Sensor *sensor[10]` ثم استدعِ `lapor()` لكل حسّاس.\n\n"
         "مثال: `suhu dapur 655` و `jarak garasi 120` و `cahaya teras 512` ←\n\n```\ndapur: 25 C\ngarasi: 240 cm\nteras: 50 %\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `<النوع> <المكان> <الخام>` والنوع `suhu` أو `jarak` أو `cahaya`.", "n سطر.", "1 ≤ n ≤ 8؛ 0 ≤ الخام ≤ 1023؛ والمكان كلمة واحدة."))

# ============================== MUDAH SEDANG (6) ==============================

soal("lipat-data", "mudah_sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 10))\nprint(n)\nif i == 3:\n    print(' '.join(str(r.randint(-100, -1)) for _ in range(n)))\nelse:\n    print(' '.join(str(r.randint(-100, 100)) for _ in range(n)))\nm = r.randint(1, 4)\nprint(m)\nprint(' '.join(r.sample(['jumlah', 'terbesar', 'genap', 'kuadrat'], m)))\n",
     program(r'''
class Pengolah {
public:
    virtual ~Pengolah() {
    }

    virtual string nama() const = 0;
    virtual int awal() const = 0;
    virtual int gabung(int hasil, int x) const = 0;

    int proses(const int data[], int n) const {
        int hasil = awal();
        for (int k = 0; k < n; k++) {
            hasil = gabung(hasil, data[k]);
        }
        return hasil;
    }
};

class Jumlah : public Pengolah {
public:
    string nama() const override {
        return "jumlah";
    }

    int awal() const override {
        return 0;
    }

    int gabung(int hasil, int x) const override {
        return hasil + x;
    }
};

class Terbesar : public Pengolah {
public:
    string nama() const override {
        return "terbesar";
    }

    int awal() const override {
        return -1000;
    }

    int gabung(int hasil, int x) const override {
        return max(hasil, x);
    }
};

class Genap : public Pengolah {
public:
    string nama() const override {
        return "genap";
    }

    int awal() const override {
        return 0;
    }

    int gabung(int hasil, int x) const override {
        if (x % 2 == 0) {
            return hasil + 1;
        }
        return hasil;
    }
};

class Kuadrat : public Pengolah {
public:
    string nama() const override {
        return "kuadrat";
    }

    int awal() const override {
        return 0;
    }

    int gabung(int hasil, int x) const override {
        return hasil + x * x;
    }
};

Pengolah *buatPengolah(const string &jenis) {
    if (jenis == "jumlah") {
        return new Jumlah;
    }
    if (jenis == "terbesar") {
        return new Terbesar;
    }
    if (jenis == "genap") {
        return new Genap;
    }
    return new Kuadrat;
}''', r'''    int n, m;
    int data[10];
    cin >> n;
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    cin >> m;
    for (int k = 0; k < m; k++) {
        string jenis;
        cin >> jenis;
        Pengolah *p = buatPengolah(jenis);
        cout << p->nama() << ": " << p->proses(data, n) << endl;
        delete p;
    }''', "string"), wajib=W,
     id=("Melipat Data", "Menjumlah, mencari yang terbesar, dan menghitung bilangan genap punya kerangka yang sama: mulai dari sebuah nilai awal, lalu gabungkan dengan tiap data satu per satu. Kerangka itu ditulis **satu kali** di class abstrak.\n\n"
         "**`Pengolah`** (abstrak) —\n- `virtual string nama() const = 0;`\n- `virtual int awal() const = 0;`\n- `virtual int gabung(int hasil, int x) const = 0;`\n- method biasa `int proses(const int data[], int n) const`: `hasil = awal()`, lalu untuk tiap data berurutan `hasil = gabung(hasil, data[k])`; kembalikan `hasil`.\n\n"
         "Turunannya (tidak ada yang menulis perulangan sendiri):\n\n| class | nama | awal | gabung(hasil, x) |\n|---|---|---|---|\n| `Jumlah` | `jumlah` | 0 | hasil + x |\n| `Terbesar` | `terbesar` | −1000 | yang lebih besar di antara hasil dan x |\n| `Genap` | `genap` | 0 | hasil + 1 bila x genap, selain itu hasil |\n| `Kuadrat` | `kuadrat` | 0 | hasil + x × x |\n\n"
         "Baca n data, lalu m nama pengolah. Untuk tiap nama, buat objeknya lewat fungsi `Pengolah *buatPengolah(const string &jenis)` dan cetak `<nama()>: <proses(data, n)>`.\n\n"
         "Contoh: data `3 -4 7 10`, pengolah `jumlah terbesar genap kuadrat` →\n\n```\njumlah: 16\nterbesar: 10\ngenap: 2\nkuadrat: 174\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n bilangan. Baris ketiga: m. Baris keempat: m nama pengolah.", "m baris.", "1 ≤ n ≤ 10; tiap data antara −100 dan 100; 1 ≤ m ≤ 4"),
     en=("Folding Data", "Summing, finding the largest and counting even numbers share one skeleton: start from an initial value, then combine it with each item in turn. That skeleton is written **once** in the abstract class.\n\n"
         "**`Pengolah`** (processor, abstract) —\n- `virtual string nama() const = 0;`\n- `virtual int awal() const = 0;` (initial value)\n- `virtual int gabung(int hasil, int x) const = 0;` (combine)\n- an ordinary method `int proses(const int data[], int n) const`: `hasil = awal()`, then for each item in order `hasil = gabung(hasil, data[k])`; return `hasil`.\n\n"
         "Its derived classes (none of them writes a loop of its own):\n\n| class | nama | awal | gabung(hasil, x) |\n|---|---|---|---|\n| `Jumlah` | `jumlah` | 0 | hasil + x |\n| `Terbesar` | `terbesar` | −1000 | the larger of hasil and x |\n| `Genap` | `genap` | 0 | hasil + 1 if x is even, otherwise hasil |\n| `Kuadrat` | `kuadrat` | 0 | hasil + x × x |\n\n"
         "Read n items, then m processor names. For each name, create the object through the function `Pengolah *buatPengolah(const string &jenis)` and print `<nama()>: <proses(data, n)>`.\n\n"
         "Example: data `3 -4 7 10`, processors `jumlah terbesar genap kuadrat` →\n\n```\njumlah: 16\nterbesar: 10\ngenap: 2\nkuadrat: 174\n```" + W_EN,
         "First line: n. Second line: n numbers. Third line: m. Fourth line: m processor names.", "m lines.", "1 ≤ n ≤ 10; each item is between −100 and 100; 1 ≤ m ≤ 4"),
     ar=("طيّ البيانات", "الجمع وإيجاد الأكبر وعدّ الأعداد الزوجية لها هيكل واحد: ابدأ من قيمة ابتدائية ثم ادمجها مع كل عنصر بالترتيب. يُكتب هذا الهيكل **مرة واحدة** في الصنف المجرّد.\n\n"
         "**`Pengolah`** (معالِج، مجرّد) —\n- `virtual string nama() const = 0;`\n- `virtual int awal() const = 0;` (القيمة الابتدائية)\n- `virtual int gabung(int hasil, int x) const = 0;` (الدمج)\n- طريقة عادية `int proses(const int data[], int n) const`: `hasil = awal()` ثم لكل عنصر بالترتيب `hasil = gabung(hasil, data[k])`؛ وتُرجع `hasil`.\n\n"
         "مشتقاته (لا يكتب أيٌّ منها حلقة خاصة به):\n\n| class | nama | awal | gabung(hasil, x) |\n|---|---|---|---|\n| `Jumlah` | `jumlah` | 0 | hasil + x |\n| `Terbesar` | `terbesar` | −1000 | الأكبر بين hasil و x |\n| `Genap` | `genap` | 0 | hasil + 1 إذا كان x زوجيًا وإلا hasil |\n| `Kuadrat` | `kuadrat` | 0 | hasil + x × x |\n\n"
         "اقرأ n عنصرًا ثم m اسم معالِج. لكل اسم أنشئ الكائن عبر الدالة `Pengolah *buatPengolah(const string &jenis)` واطبع `<nama()>: <proses(data, n)>`.\n\n"
         "مثال: البيانات `3 -4 7 10` والمعالِجات `jumlah terbesar genap kuadrat` ←\n\n```\njumlah: 16\nterbesar: 10\ngenap: 2\nkuadrat: 174\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n عددًا. السطر الثالث: m. السطر الرابع: m اسم معالِج.", "m سطر.", "1 ≤ n ≤ 10؛ كل عنصر بين −100 و 100؛ 1 ≤ m ≤ 4"))

BENTUK_BANDING = BENTUK.replace("    void cetak() const {", '''    bool lebihLuas(const Bentuk &lain) const {
        return luas() > lain.luas();
    }

    bool lebihRingkas(const Bentuk &lain) const {
        return keliling() < lain.keliling();
    }

    void cetak() const {''')
assert BENTUK_BANDING != BENTUK

soal("banding-bentuk", "mudah_sedang", "trimmed",
     GEN_SATU_BENTUK + "n = {2: 1, 3: 3}.get(i, r.randint(2, 8))\nprint(n)\nif i == 3:\n    s = r.randint(2, 20)\n    print('persegi', s)\n    print('panjang', s, s)\n    print(bentuk('segitiga'))\nelse:\n    for _ in range(n):\n        print(bentuk(r.choice(['persegi', 'panjang', 'segitiga'])))\n",
     program(BENTUK_BANDING, r'''    int n;
    cin >> n;
    Bentuk *daftar[10];
    for (int k = 0; k < n; k++) {
        daftar[k] = bacaBentuk();
    }
    int terluas = 0;
    int teringkas = 0;
    for (int k = 1; k < n; k++) {
        if (daftar[k]->lebihLuas(*daftar[terluas])) {
            terluas = k;
        }
        if (daftar[k]->lebihRingkas(*daftar[teringkas])) {
            teringkas = k;
        }
    }
    cout << "Terluas: bentuk " << terluas + 1 << " (" << daftar[terluas]->nama() << ", luas " << daftar[terluas]->luas() << ")" << endl;
    cout << "Keliling terkecil: bentuk " << teringkas + 1 << " (" << daftar[teringkas]->nama() << ", keliling " << daftar[teringkas]->keliling() << ")" << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Membandingkan Bentuk", "Method biasa di class abstrak boleh menerima **objek abstrak lain** sebagai parameter: `Bentuk` tidak tahu luas siapa pun, tetapi tahu cara membandingkan dua luas.\n\n"
         "Buat class abstrak `Bentuk` dengan `nama()`, `luas()`, `keliling()` virtual murni (seperti soal *Larik Bentuk Abstrak*), ditambah dua method biasa:\n\n- `bool lebihLuas(const Bentuk &lain) const` — benar bila `luas()` objek ini lebih besar dari `lain.luas()`;\n- `bool lebihRingkas(const Bentuk &lain) const` — benar bila `keliling()` objek ini lebih kecil dari `lain.keliling()`.\n\n"
         "Turunannya `Persegi` (`persegi`), `PersegiPanjang` (`persegi panjang`), dan `Segitiga` siku-siku (`segitiga`; alas, tinggi, sisi miring).\n\n"
         "Baca n bentuk ke `Bentuk *daftar[10]`. Dengan kedua method itu, cari bentuk terluas dan bentuk berkeliling terkecil; bila ada yang sama, pilih yang **lebih dulu** di masukan. Bentuk dinomori dari 1. Cetak:\n\n```\nTerluas: bentuk <nomor> (<nama>, luas <luas>)\nKeliling terkecil: bentuk <nomor> (<nama>, keliling <keliling>)\n```\n\n"
         "Contoh: `persegi 4`, `panjang 8 5`, `segitiga 3 4 5` →\n\n```\nTerluas: bentuk 2 (persegi panjang, luas 40)\nKeliling terkecil: bentuk 3 (segitiga, keliling 12)\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `persegi <sisi>`, `panjang <panjang> <lebar>`, atau `segitiga <alas> <tinggi> <miring>`.", "Dua baris seperti contoh.", "1 ≤ n ≤ 8; tiap ukuran antara 1 dan 100; alas × tinggi selalu genap"),
     en=("Comparing Shapes", "An ordinary method of an abstract class may take **another abstract object** as a parameter: `Bentuk` does not know anyone's area, but it knows how to compare two areas.\n\n"
         "Make an abstract class `Bentuk` (shape) with pure virtual `nama()`, `luas()` (area), `keliling()` (perimeter) (as in the problem *An Array of Abstract Shapes*), plus two ordinary methods:\n\n- `bool lebihLuas(const Bentuk &lain) const` — true when this object's `luas()` is greater than `lain.luas()`;\n- `bool lebihRingkas(const Bentuk &lain) const` — true when this object's `keliling()` is smaller than `lain.keliling()`.\n\n"
         "Its derived classes `Persegi` (square, `persegi`), `PersegiPanjang` (rectangle, `persegi panjang`) and a right-angled `Segitiga` (triangle, `segitiga`; base, height, hypotenuse).\n\n"
         "Read n shapes into `Bentuk *daftar[10]`. With those two methods, find the shape with the largest area and the shape with the smallest perimeter; on a tie choose the one **earlier** in the input. Shapes are numbered from 1. Print:\n\n```\nTerluas: bentuk <number> (<nama>, luas <area>)\nKeliling terkecil: bentuk <number> (<nama>, keliling <perimeter>)\n```\n\n"
         "Example: `persegi 4`, `panjang 8 5`, `segitiga 3 4 5` →\n\n```\nTerluas: bentuk 2 (persegi panjang, luas 40)\nKeliling terkecil: bentuk 3 (segitiga, keliling 12)\n```" + W_EN,
         "First line: n. Then n lines: `persegi <side>`, `panjang <length> <width>`, or `segitiga <base> <height> <hypotenuse>`.", "Two lines as in the example.", "1 ≤ n ≤ 8; each size is between 1 and 100; base × height is always even"),
     ar=("مقارنة الأشكال", "يجوز لطريقة عادية في الصنف المجرّد أن تستقبل **كائنًا مجرّدًا آخر** وسيطًا: `Bentuk` لا يعرف مساحة أحد لكنه يعرف كيف يقارن مساحتين.\n\n"
         "أنشئ صنفًا مجرّدًا `Bentuk` (شكل) فيه `nama()` و `luas()` (المساحة) و `keliling()` (المحيط) افتراضية بحتة (كما في مسألة *مصفوفة أشكال مجرّدة*)، مع طريقتين عاديتين:\n\n- `bool lebihLuas(const Bentuk &lain) const` — صحيحة إذا كانت `luas()` لهذا الكائن أكبر من `lain.luas()`؛\n- `bool lebihRingkas(const Bentuk &lain) const` — صحيحة إذا كان `keliling()` لهذا الكائن أصغر من `lain.keliling()`.\n\n"
         "مشتقاته `Persegi` (مربع، `persegi`) و `PersegiPanjang` (مستطيل، `persegi panjang`) و `Segitiga` قائم الزاوية (مثلث، `segitiga`؛ القاعدة والارتفاع والوتر).\n\n"
         "اقرأ n شكلًا في `Bentuk *daftar[10]`. بهاتين الطريقتين أوجد الشكل الأكبر مساحةً والشكل الأصغر محيطًا؛ وعند التساوي اختر **الأسبق** في المدخل. تُرقَّم الأشكال من 1. اطبع:\n\n```\nTerluas: bentuk <الرقم> (<nama>, luas <المساحة>)\nKeliling terkecil: bentuk <الرقم> (<nama>, keliling <المحيط>)\n```\n\n"
         "مثال: `persegi 4` و `panjang 8 5` و `segitiga 3 4 5` ←\n\n```\nTerluas: bentuk 2 (persegi panjang, luas 40)\nKeliling terkecil: bentuk 3 (segitiga, keliling 12)\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `persegi <الضلع>` أو `panjang <الطول> <العرض>` أو `segitiga <القاعدة> <الارتفاع> <الوتر>`.", "سطران كما في المثال.", "1 ≤ n ≤ 8؛ كل قياس بين 1 و 100؛ والقاعدة × الارتفاع عدد زوجي دائمًا"))

soal("diskon-berlapis", "mudah_sedang", "trimmed",
     "print(r.randint(20, 400) * 1000)\nn = {2: 1}.get(i, r.randint(2, 6))\nprint(n)\nfor _ in range(n):\n    j = r.choice(['persen', 'tetap', 'bertingkat'])\n    if j == 'persen':\n        print(j, r.randint(1, 10) * 5)\n    elif j == 'tetap':\n        print(j, r.randint(1, 60) * 1000)\n    else:\n        print(j, r.randint(5, 30) * 10000, r.randint(5, 50) * 1000)\n",
     program(r'''
class Diskon {
public:
    virtual ~Diskon() {
    }

    virtual string nama() const = 0;
    virtual int potongan(int harga) const = 0;

    int terapkan(int harga) const {
        int p = potongan(harga);
        if (p > harga) {
            p = harga;
        }
        cout << nama() << ": -" << p << ", harga " << harga - p << endl;
        return harga - p;
    }
};

class DiskonPersen : public Diskon {
private:
    int persen;

public:
    DiskonPersen(int p) : persen(p) {
    }

    string nama() const override {
        return "Persen";
    }

    int potongan(int harga) const override {
        return harga * persen / 100;
    }
};

class DiskonTetap : public Diskon {
private:
    int nilai;

public:
    DiskonTetap(int v) : nilai(v) {
    }

    string nama() const override {
        return "Tetap";
    }

    int potongan(int) const override {
        return nilai;
    }
};

class DiskonBertingkat : public Diskon {
private:
    int batas;
    int nilai;

public:
    DiskonBertingkat(int b, int v) : batas(b), nilai(v) {
    }

    string nama() const override {
        return "Bertingkat";
    }

    int potongan(int harga) const override {
        if (harga >= batas) {
            return nilai;
        }
        return 0;
    }
};''', r'''    int harga, n;
    cin >> harga >> n;
    Diskon *daftar[6];
    for (int k = 0; k < n; k++) {
        string jenis;
        cin >> jenis;
        if (jenis == "persen") {
            int p;
            cin >> p;
            daftar[k] = new DiskonPersen(p);
        } else if (jenis == "tetap") {
            int v;
            cin >> v;
            daftar[k] = new DiskonTetap(v);
        } else {
            int b, v;
            cin >> b >> v;
            daftar[k] = new DiskonBertingkat(b, v);
        }
    }
    for (int k = 0; k < n; k++) {
        harga = daftar[k]->terapkan(harga);
    }
    cout << "Bayar: " << harga << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Diskon Berlapis", "Sebuah toko menerapkan beberapa diskon berurutan pada satu harga. Aturan bersama — potongan tidak boleh melebihi harga, dan setiap penerapan dicatat — ditulis satu kali di class abstrak.\n\n"
         "**`Diskon`** (abstrak) —\n- `virtual string nama() const = 0;`\n- `virtual int potongan(int harga) const = 0;`\n- method biasa `int terapkan(int harga) const`: ambil p = `potongan(harga)`; bila p melebihi harga, p = harga; cetak `<nama()>: -<p>, harga <harga − p>`; kembalikan harga − p.\n\n"
         "Turunannya:\n\n- `DiskonPersen` (persen q) — nama `Persen`; potongan = harga × q / 100 (pembagian bulat);\n- `DiskonTetap` (nilai v) — nama `Tetap`; potongan = v;\n- `DiskonBertingkat` (batas b, nilai v) — nama `Bertingkat`; potongan = v bila harga ≥ b, selain itu 0.\n\n"
         "Baca harga dan n diskon ke `Diskon *daftar[6]`, lalu terapkan satu per satu: harga hasil diskon yang satu menjadi harga masuk diskon berikutnya. Di akhir cetak `Bayar: <harga akhir>`.\n\n"
         "Contoh: harga 200000; `persen 10`, `bertingkat 150000 20000`, `bertingkat 170000 5000`, `tetap 500000` →\n\n```\nPersen: -20000, harga 180000\nBertingkat: -20000, harga 160000\nBertingkat: -0, harga 160000\nTetap: -160000, harga 0\nBayar: 0\n```" + W_ID,
         "Baris pertama: harga. Baris kedua: n. Lalu n baris: `persen <q>`, `tetap <v>`, atau `bertingkat <b> <v>`.", "n baris, lalu `Bayar: …`.", "1 ≤ n ≤ 6; 1000 ≤ harga ≤ 400000; 5 ≤ q ≤ 50; 1000 ≤ v ≤ 500000; 50000 ≤ b ≤ 300000"),
     en=("Stacked Discounts", "A shop applies several discounts in turn to one price. The common rules — a reduction may not exceed the price, and every application is logged — are written once in the abstract class.\n\n"
         "**`Diskon`** (discount, abstract) —\n- `virtual string nama() const = 0;`\n- `virtual int potongan(int harga) const = 0;` (reduction for a price)\n- an ordinary method `int terapkan(int harga) const` (apply): take p = `potongan(harga)`; if p exceeds the price, p = price; print `<nama()>: -<p>, harga <price − p>`; return price − p.\n\n"
         "Its derived classes:\n\n- `DiskonPersen` (percentage q) — name `Persen`; reduction = price × q / 100 (integer division);\n- `DiskonTetap` (fixed value v) — name `Tetap`; reduction = v;\n- `DiskonBertingkat` (threshold b, value v) — name `Bertingkat`; reduction = v when price ≥ b, otherwise 0.\n\n"
         "Read the price and n discounts into `Diskon *daftar[6]`, then apply them one by one: the price produced by one discount is the price entering the next. At the end print `Bayar: <final price>`.\n\n"
         "Example: price 200000; `persen 10`, `bertingkat 150000 20000`, `bertingkat 170000 5000`, `tetap 500000` →\n\n```\nPersen: -20000, harga 180000\nBertingkat: -20000, harga 160000\nBertingkat: -0, harga 160000\nTetap: -160000, harga 0\nBayar: 0\n```" + W_EN,
         "First line: the price. Second line: n. Then n lines: `persen <q>`, `tetap <v>`, or `bertingkat <b> <v>`.", "n lines, then `Bayar: …`.", "1 ≤ n ≤ 6; 1000 ≤ price ≤ 400000; 5 ≤ q ≤ 50; 1000 ≤ v ≤ 500000; 50000 ≤ b ≤ 300000"),
     ar=("خصومات متتالية", "متجر يطبّق عدة خصومات بالتتابع على سعر واحد. القواعد المشتركة — لا يتجاوز الخصم السعر، ويُسجَّل كل تطبيق — تُكتب مرة واحدة في الصنف المجرّد.\n\n"
         "**`Diskon`** (خصم، مجرّد) —\n- `virtual string nama() const = 0;`\n- `virtual int potongan(int harga) const = 0;` (مقدار الخصم لسعر ما)\n- طريقة عادية `int terapkan(int harga) const` (طبِّق): خذ p = `potongan(harga)`؛ إذا تجاوز p السعر فاجعل p = السعر؛ اطبع `<nama()>: -<p>, harga <السعر − p>`؛ وأرجع السعر − p.\n\n"
         "مشتقاته:\n\n- `DiskonPersen` (النسبة q) — الاسم `Persen`؛ الخصم = السعر × q / 100 (قسمة صحيحة)؛\n- `DiskonTetap` (القيمة v) — الاسم `Tetap`؛ الخصم = v؛\n- `DiskonBertingkat` (الحد b والقيمة v) — الاسم `Bertingkat`؛ الخصم = v إذا كان السعر ≥ b وإلا 0.\n\n"
         "اقرأ السعر و n خصمًا في `Diskon *daftar[6]` ثم طبّقها واحدًا واحدًا: السعر الناتج عن خصمٍ هو السعر الداخل إلى الخصم التالي. في النهاية اطبع `Bayar: <السعر النهائي>`.\n\n"
         "مثال: السعر 200000؛ `persen 10` و `bertingkat 150000 20000` و `bertingkat 170000 5000` و `tetap 500000` ←\n\n```\nPersen: -20000, harga 180000\nBertingkat: -20000, harga 160000\nBertingkat: -0, harga 160000\nTetap: -160000, harga 0\nBayar: 0\n```" + W_AR,
         "السطر الأول: السعر. السطر الثاني: n. ثم n سطر: `persen <q>` أو `tetap <v>` أو `bertingkat <b> <v>`.", "n سطر ثم `Bayar: …`.", "1 ≤ n ≤ 6؛ 1000 ≤ السعر ≤ 400000؛ 5 ≤ q ≤ 50؛ 1000 ≤ v ≤ 500000؛ 50000 ≤ b ≤ 300000"))

soal("notifikasi-bawaan", "mudah_sedang", "trimmed",
     NAMA + "PESAN = ['rapat', 'siaga', 'apel_pagi', 'pulang', 'sepuluhhrf', 'latihan_menembak', 'kumpul_di_lapangan', 'laporan_mingguan', 'ujian_tengah_semester', 'cuti_bersama']\nn = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor _ in range(n):\n    print(r.choice(['surel', 'sms', 'sms', 'darurat', 'senyap']), r.choice(NAMA), r.choice(PESAN))\n",
     program(r'''
class Notifikasi {
protected:
    string tujuan;

public:
    Notifikasi(const string &t) : tujuan(t) {
    }

    virtual ~Notifikasi() {
    }

    virtual void kirim(const string &pesan) const = 0;
};

void Notifikasi::kirim(const string &pesan) const {
    cout << "Kepada " << tujuan << ": " << pesan << endl;
}

class Surel : public Notifikasi {
public:
    Surel(const string &t) : Notifikasi(t) {
    }

    void kirim(const string &pesan) const override {
        Notifikasi::kirim(pesan);
    }
};

class Sms : public Notifikasi {
public:
    Sms(const string &t) : Notifikasi(t) {
    }

    void kirim(const string &pesan) const override {
        Notifikasi::kirim(pesan.substr(0, 10));
    }
};

class Darurat : public Notifikasi {
public:
    Darurat(const string &t) : Notifikasi(t) {
    }

    void kirim(const string &pesan) const override {
        cout << "!!! DARURAT !!!" << endl;
        Notifikasi::kirim(pesan);
    }
};

class Senyap : public Notifikasi {
public:
    Senyap(const string &t) : Notifikasi(t) {
    }

    void kirim(const string &) const override {
        cout << "(" << tujuan << " tidak diganggu)" << endl;
    }
};

Notifikasi *buatNotifikasi(const string &jenis, const string &tujuan) {
    if (jenis == "surel") {
        return new Surel(tujuan);
    }
    if (jenis == "sms") {
        return new Sms(tujuan);
    }
    if (jenis == "darurat") {
        return new Darurat(tujuan);
    }
    return new Senyap(tujuan);
}''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        string jenis, tujuan, pesan;
        cin >> jenis >> tujuan >> pesan;
        Notifikasi *notif = buatNotifikasi(jenis, tujuan);
        notif->kirim(pesan);
        delete notif;
    }''', "string"), wajib=W,
     id=("Notifikasi dengan Isi Bawaan", "Fungsi virtual murni yang diberi isi (ditulis di luar class) berarti: \"ada cara bawaan, tetapi setiap turunan harus **memutuskan sendiri** apakah memakainya\". Turunan tetap wajib menulis `kirim()`; di dalamnya ia boleh memanggil `Notifikasi::kirim(...)`.\n\n"
         "**`Notifikasi`** (abstrak) — atribut `protected` `string tujuan`; `virtual void kirim(const string &pesan) const = 0;` dengan isi bawaan yang mencetak `Kepada <tujuan>: <pesan>`.\n\n"
         "Turunannya:\n\n- `Surel` — memakai isi bawaan apa adanya;\n- `Sms` — memakai isi bawaan, tetapi pesan dipotong menjadi paling banyak 10 huruf pertama;\n- `Darurat` — mencetak `!!! DARURAT !!!`, lalu memakai isi bawaan;\n- `Senyap` — tidak memakai isi bawaan; mencetak `(<tujuan> tidak diganggu)`.\n\n"
         "Tulis fungsi pabrik `Notifikasi *buatNotifikasi(const string &jenis, const string &tujuan)`. Untuk tiap baris masukan (jenis, tujuan, pesan satu kata), buat objeknya, panggil `kirim(pesan)`, lalu hapus.\n\n"
         "Contoh: `surel Budi rapat`, `sms Citra latihan_menembak`, `darurat Eko siaga`, `senyap Dewi pulang` →\n\n```\nKepada Budi: rapat\nKepada Citra: latihan_me\n!!! DARURAT !!!\nKepada Eko: siaga\n(Dewi tidak diganggu)\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `<jenis> <tujuan> <pesan>` dengan jenis `surel`, `sms`, `darurat`, atau `senyap`.", "Satu atau dua baris untuk tiap notifikasi.", "1 ≤ n ≤ 8; tujuan dan pesan masing-masing satu kata, paling panjang 30 huruf"),
     en=("Notifications with a Default Body", "A pure virtual function that is given a body (written outside the class) means: \"there is a default way, but every derived class must **decide for itself** whether to use it\". A derived class must still write `kirim()`; inside it, it may call `Notifikasi::kirim(...)`.\n\n"
         "**`Notifikasi`** (notification, abstract) — `protected` attribute `string tujuan` (recipient); `virtual void kirim(const string &pesan) const = 0;` (send a message) with a default body that prints `Kepada <tujuan>: <pesan>`.\n\n"
         "Its derived classes:\n\n- `Surel` (e-mail) — uses the default body as it is;\n- `Sms` — uses the default body, but the message is cut to at most its first 10 characters;\n- `Darurat` (emergency) — prints `!!! DARURAT !!!`, then uses the default body;\n- `Senyap` (silent) — does not use the default body; prints `(<tujuan> tidak diganggu)` (not disturbed).\n\n"
         "Write a factory function `Notifikasi *buatNotifikasi(const string &jenis, const string &tujuan)`. For each input line (kind, recipient, one-word message), create the object, call `kirim(pesan)`, then delete it.\n\n"
         "Example: `surel Budi rapat`, `sms Citra latihan_menembak`, `darurat Eko siaga`, `senyap Dewi pulang` →\n\n```\nKepada Budi: rapat\nKepada Citra: latihan_me\n!!! DARURAT !!!\nKepada Eko: siaga\n(Dewi tidak diganggu)\n```" + W_EN,
         "First line: n. Then n lines: `<kind> <recipient> <message>` with kind `surel`, `sms`, `darurat` or `senyap`.", "One or two lines per notification.", "1 ≤ n ≤ 8; the recipient and the message are one word each, at most 30 characters"),
     ar=("إشعارات لها جسم افتراضي", "الدالة الافتراضية البحتة التي لها جسم (مكتوب خارج الصنف) تعني: «توجد طريقة افتراضية، لكن على كل مشتق أن **يقرر بنفسه** هل يستعملها». يبقى المشتق ملزَمًا بكتابة `kirim()`؛ ويجوز له داخلها أن يستدعي `Notifikasi::kirim(...)`.\n\n"
         "**`Notifikasi`** (إشعار، مجرّد) — الخاصية المحمية `string tujuan` (المستلم)؛ و `virtual void kirim(const string &pesan) const = 0;` (إرسال رسالة) بجسم افتراضي يطبع `Kepada <tujuan>: <pesan>`.\n\n"
         "مشتقاته:\n\n- `Surel` (بريد إلكتروني) — يستعمل الجسم الافتراضي كما هو؛\n- `Sms` — يستعمل الجسم الافتراضي لكن الرسالة تُقصّ إلى أول 10 أحرف على الأكثر؛\n- `Darurat` (طوارئ) — يطبع `!!! DARURAT !!!` ثم يستعمل الجسم الافتراضي؛\n- `Senyap` (صامت) — لا يستعمل الجسم الافتراضي؛ يطبع `(<tujuan> tidak diganggu)` (أي: لم يُزعَج).\n\n"
         "اكتب دالة مصنع `Notifikasi *buatNotifikasi(const string &jenis, const string &tujuan)`. لكل سطر مدخل (النوع والمستلم ورسالة من كلمة واحدة) أنشئ الكائن واستدعِ `kirim(pesan)` ثم احذفه.\n\n"
         "مثال: `surel Budi rapat` و `sms Citra latihan_menembak` و `darurat Eko siaga` و `senyap Dewi pulang` ←\n\n```\nKepada Budi: rapat\nKepada Citra: latihan_me\n!!! DARURAT !!!\nKepada Eko: siaga\n(Dewi tidak diganggu)\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `<النوع> <المستلم> <الرسالة>` والنوع `surel` أو `sms` أو `darurat` أو `senyap`.", "سطر أو سطران لكل إشعار.", "1 ≤ n ≤ 8؛ المستلم والرسالة كلمة واحدة لكلٍّ منهما، 30 حرفًا على الأكثر"))

soal("urut-gaji", "mudah_sedang", "trimmed",
     NAMA + "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor nama in r.sample(NAMA, n):\n    j = r.choice(['tetap', 'harian', 'magang'])\n    if j == 'tetap':\n        print(j, nama, r.choice([2000000, 3000000, 4000000]), r.choice([0, 500000, 1000000]))\n    elif j == 'harian':\n        print(j, nama, r.choice([10, 15, 20]), r.choice([100000, 150000, 200000]))\n    else:\n        print(j, nama, r.choice([1, 5, 10, 12]))\n",
     program(PEGAWAI + r'''

bool lebihBesar(const Pegawai &a, const Pegawai &b) {
    return a.gaji() > b.gaji();
}''', r'''    int n;
    cin >> n;
    Pegawai *daftar[12];
    for (int k = 0; k < n; k++) {
        daftar[k] = bacaPegawai();
    }
    for (int k = 1; k < n; k++) {
        Pegawai *sisip = daftar[k];
        int j = k - 1;
        while (j >= 0 && lebihBesar(*sisip, *daftar[j])) {
            daftar[j + 1] = daftar[j];
            j--;
        }
        daftar[j + 1] = sisip;
    }
    for (int k = 0; k < n; k++) {
        cout << k + 1 << ". " << daftar[k]->getNama() << " (" << daftar[k]->jenis() << ") " << daftar[k]->gaji() << endl;
    }
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Mengurutkan Gaji", "Kode yang mengurutkan pegawai tidak perlu tahu jenis pegawainya: ia hanya menukar-nukar **pointer** `Pegawai *` dan bertanya `gaji()`.\n\n"
         "Pakai hierarki soal *Slip Gaji Pegawai*: class abstrak `Pegawai` (`nama`, `getNama()`, `jenis()` dan `gaji()` virtual murni) dengan turunan\n\n- `PegawaiTetap` (pokok, tunjangan) — `tetap`; gaji = pokok + tunjangan;\n- `PegawaiHarian` (hari, upah) — `harian`; gaji = hari × upah;\n- `PegawaiMagang` (bulan ke-b) — `magang`; gaji = 1000000 + 100000 × b.\n\n"
         "Tulis fungsi `bool lebihBesar(const Pegawai &a, const Pegawai &b)` yang membandingkan gaji.\n\n"
         "Baca n pegawai ke `Pegawai *daftar[12]`, lalu urutkan lariknya dari gaji **terbesar**; pegawai bergaji sama tetap dalam urutan masukan. Tulis pengurutannya sendiri (misalnya penyisipan); yang dipindah hanya pointernya. Cetak `<peringkat>. <nama> (<jenis>) <gaji>`.\n\n"
         "Contoh: `magang Eko 10`, `tetap Budi 4000000 500000`, `harian Citra 10 200000` →\n\n```\n1. Budi (tetap) 4500000\n2. Eko (magang) 2000000\n3. Citra (harian) 2000000\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `tetap <nama> <pokok> <tunjangan>`, `harian <nama> <hari> <upah>`, atau `magang <nama> <b>`.", "n baris.", "1 ≤ n ≤ 8; nama berbeda-beda; gaji tiap pegawai tidak melebihi 20000000"),
     en=("Sorting by Pay", "Code that sorts employees need not know their kinds: it only moves `Pegawai *` **pointers** around and asks for `gaji()`.\n\n"
         "Use the hierarchy of the problem *Employee Pay Slips*: the abstract class `Pegawai` (employee; `nama`, `getNama()`, pure virtual `jenis()` (kind) and `gaji()` (pay)) with derived classes\n\n- `PegawaiTetap` (permanent; basic, allowance) — `tetap`; pay = basic + allowance;\n- `PegawaiHarian` (daily; days, wage) — `harian`; pay = days × wage;\n- `PegawaiMagang` (intern; month number b) — `magang`; pay = 1000000 + 100000 × b.\n\n"
         "Write a function `bool lebihBesar(const Pegawai &a, const Pegawai &b)` that compares the pay.\n\n"
         "Read n employees into `Pegawai *daftar[12]`, then sort the array from the **highest** pay; employees with equal pay stay in input order. Write the sort yourself (for instance insertion sort); only the pointers move. Print `<rank>. <name> (<kind>) <pay>`.\n\n"
         "Example: `magang Eko 10`, `tetap Budi 4000000 500000`, `harian Citra 10 200000` →\n\n```\n1. Budi (tetap) 4500000\n2. Eko (magang) 2000000\n3. Citra (harian) 2000000\n```" + W_EN,
         "First line: n. Then n lines: `tetap <name> <basic> <allowance>`, `harian <name> <days> <wage>`, or `magang <name> <b>`.", "n lines.", "1 ≤ n ≤ 8; all names differ; each pay does not exceed 20000000"),
     ar=("ترتيب الرواتب", "الكود الذي يرتّب الموظفين لا يحتاج إلى معرفة أنواعهم: إنه ينقل **مؤشرات** `Pegawai *` فقط ويسأل عن `gaji()`.\n\n"
         "استعمل تسلسل مسألة *قسائم رواتب الموظفين*: الصنف المجرّد `Pegawai` (موظف؛ `nama` و `getNama()` و `jenis()` (النوع) و `gaji()` (الراتب) افتراضيتان بحتتان) ومشتقاته\n\n- `PegawaiTetap` (دائم؛ الأساسي والبدل) — `tetap`؛ الراتب = الأساسي + البدل؛\n- `PegawaiHarian` (يومي؛ الأيام والأجر) — `harian`؛ الراتب = الأيام × الأجر؛\n- `PegawaiMagang` (متدرب؛ الشهر رقم b) — `magang`؛ الراتب = 1000000 + 100000 × b.\n\n"
         "اكتب دالة `bool lebihBesar(const Pegawai &a, const Pegawai &b)` تقارن الراتبين.\n\n"
         "اقرأ n موظفًا في `Pegawai *daftar[12]` ثم رتّب المصفوفة من الراتب **الأعلى**؛ والمتساوون في الراتب يبقون بترتيب المدخل. اكتب الترتيب بنفسك (كالترتيب بالإدراج)؛ والذي يُنقل هو المؤشرات فقط. اطبع `<المرتبة>. <الاسم> (<النوع>) <الراتب>`.\n\n"
         "مثال: `magang Eko 10` و `tetap Budi 4000000 500000` و `harian Citra 10 200000` ←\n\n```\n1. Budi (tetap) 4500000\n2. Eko (magang) 2000000\n3. Citra (harian) 2000000\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `tetap <الاسم> <الأساسي> <البدل>` أو `harian <الاسم> <الأيام> <الأجر>` أو `magang <الاسم> <b>`.", "n سطر.", "1 ≤ n ≤ 8؛ الأسماء مختلفة؛ وراتب كل موظف لا يتجاوز 20000000"))

soal("tangki-kendaraan", "mudah_sedang", "trimmed",
     "j = ['motor', 'mobil', 'truk'][i % 3] if i < 3 else r.choice(['motor', 'mobil', 'truk'])\nkap, km, isi = {'motor': (4000, 150, 500), 'mobil': (40000, 400, 5000), 'truk': (100000, 300, 10000)}[j]\nprint(j, r.randint(0, kap // 1000) * 1000)\nq = {2: 1}.get(i, r.randint(2, 8))\nprint(q)\nfor _ in range(q):\n    if r.random() < 0.65:\n        print('jalan', r.randint(1, km))\n    else:\n        print('isi', r.randint(1, 8) * isi)\n",
     program(r'''
class Kendaraan {
protected:
    int bbm;
    int jarak;

public:
    Kendaraan(int b) : bbm(b), jarak(0) {
    }

    virtual ~Kendaraan() {
    }

    int getBbm() const {
        return bbm;
    }

    int getJarak() const {
        return jarak;
    }

    virtual int boros() const = 0;
    virtual int kapasitas() const = 0;

    int jalan(int km) {
        int tempuh = min(km, bbm / boros());
        bbm -= tempuh * boros();
        jarak += tempuh;
        return tempuh;
    }

    void isi(int ml) {
        bbm = min(kapasitas(), bbm + ml);
    }
};

class Motor : public Kendaraan {
public:
    Motor(int b) : Kendaraan(b) {
    }

    int boros() const override {
        return 25;
    }

    int kapasitas() const override {
        return 4000;
    }
};

class Mobil : public Kendaraan {
public:
    Mobil(int b) : Kendaraan(b) {
    }

    int boros() const override {
        return 80;
    }

    int kapasitas() const override {
        return 40000;
    }
};

class Truk : public Kendaraan {
public:
    Truk(int b) : Kendaraan(b) {
    }

    int boros() const override {
        return 250;
    }

    int kapasitas() const override {
        return 100000;
    }
};''', r'''    string jenis;
    int awal, q;
    cin >> jenis >> awal >> q;
    Kendaraan *kendaraan = nullptr;
    if (jenis == "motor") {
        kendaraan = new Motor(awal);
    } else if (jenis == "mobil") {
        kendaraan = new Mobil(awal);
    } else {
        kendaraan = new Truk(awal);
    }
    for (int k = 0; k < q; k++) {
        string perintah;
        int x;
        cin >> perintah >> x;
        if (perintah == "jalan") {
            int tempuh = kendaraan->jalan(x);
            cout << "Jalan " << tempuh << " km, sisa " << kendaraan->getBbm() << " ml" << endl;
            if (tempuh < x) {
                cout << "Bensin tidak cukup" << endl;
            }
        } else {
            kendaraan->isi(x);
            cout << "Tangki " << kendaraan->getBbm() << " ml" << endl;
        }
    }
    cout << "Total jarak: " << kendaraan->getJarak() << " km" << endl;
    delete kendaraan;''', "string"), wajib=W,
     id=("Tangki Kendaraan", "Semua kendaraan berjalan dan mengisi bensin dengan cara yang sama; yang berbeda hanya dua angka: borosnya dan kapasitas tangkinya. Class abstrak menyimpan keadaan dan aturan bersama, turunan hanya menjawab dua angka itu.\n\n"
         "**`Kendaraan`** (abstrak) — atribut `protected` `int bbm` (isi tangki, mililiter) dan `int jarak` (mulai 0); konstruktor `Kendaraan(int b)`; `getBbm()`, `getJarak()`;\n- `virtual int boros() const = 0;` — mililiter per kilometer;\n- `virtual int kapasitas() const = 0;` — mililiter;\n- method biasa `int jalan(int km)`: kendaraan menempuh sejauh yang diminta, tetapi tidak lebih dari `bbm / boros()` kilometer (pembagian bulat); kurangi `bbm`, tambah `jarak`, kembalikan kilometer yang ditempuh;\n- method biasa `void isi(int ml)`: tambah `bbm`, tetapi tidak melebihi `kapasitas()`.\n\n"
         "Turunannya: `Motor` (boros 25, kapasitas 4000), `Mobil` (80, 40000), `Truk` (250, 100000).\n\n"
         "Baca jenis dan isi tangki awal, lalu q perintah:\n\n- `jalan <km>` — cetak `Jalan <ditempuh> km, sisa <bbm> ml`; bila yang ditempuh kurang dari yang diminta, cetak juga baris `Bensin tidak cukup`;\n- `isi <ml>` — cetak `Tangki <bbm> ml`.\n\nDi akhir cetak `Total jarak: <jarak> km`.\n\n"
         "Contoh: `motor 1000`; `jalan 30`, `jalan 20`, `isi 5000`, `jalan 100` →\n\n```\nJalan 30 km, sisa 250 ml\nJalan 10 km, sisa 0 ml\nBensin tidak cukup\nTangki 4000 ml\nJalan 100 km, sisa 1500 ml\nTotal jarak: 140 km\n```" + W_ID,
         "Baris pertama: jenis (`motor`, `mobil`, `truk`) dan isi tangki awal. Baris kedua: q. Lalu q baris perintah.", "Baris-baris seperti contoh.", "1 ≤ q ≤ 8; isi awal tidak melebihi kapasitas; 1 ≤ km ≤ 400; 500 ≤ ml ≤ 80000"),
     en=("The Fuel Tank", "All vehicles drive and refuel in the same way; only two numbers differ: consumption and tank capacity. The abstract class keeps the state and the common rules, the derived classes only answer those two numbers.\n\n"
         "**`Kendaraan`** (vehicle, abstract) — `protected` attributes `int bbm` (fuel in the tank, millilitres) and `int jarak` (distance, starting at 0); constructor `Kendaraan(int b)`; `getBbm()`, `getJarak()`;\n- `virtual int boros() const = 0;` — millilitres per kilometre;\n- `virtual int kapasitas() const = 0;` — millilitres;\n- an ordinary method `int jalan(int km)` (drive): the vehicle covers the distance asked for, but not more than `bbm / boros()` kilometres (integer division); reduce `bbm`, increase `jarak`, return the kilometres covered;\n- an ordinary method `void isi(int ml)` (refuel): add to `bbm`, but not beyond `kapasitas()`.\n\n"
         "Its derived classes: `Motor` (motorcycle; consumption 25, capacity 4000), `Mobil` (car; 80, 40000), `Truk` (truck; 250, 100000).\n\n"
         "Read the kind and the initial fuel, then q commands:\n\n- `jalan <km>` — print `Jalan <covered> km, sisa <bbm> ml`; if less was covered than asked for, also print the line `Bensin tidak cukup` (not enough fuel);\n- `isi <ml>` — print `Tangki <bbm> ml`.\n\nAt the end print `Total jarak: <jarak> km`.\n\n"
         "Example: `motor 1000`; `jalan 30`, `jalan 20`, `isi 5000`, `jalan 100` →\n\n```\nJalan 30 km, sisa 250 ml\nJalan 10 km, sisa 0 ml\nBensin tidak cukup\nTangki 4000 ml\nJalan 100 km, sisa 1500 ml\nTotal jarak: 140 km\n```" + W_EN,
         "First line: the kind (`motor`, `mobil`, `truk`) and the initial fuel. Second line: q. Then q command lines.", "Lines as in the example.", "1 ≤ q ≤ 8; the initial fuel does not exceed the capacity; 1 ≤ km ≤ 400; 500 ≤ ml ≤ 80000"),
     ar=("خزّان المركبة", "كل المركبات تسير وتتزوّد بالوقود بالطريقة نفسها؛ والمختلف رقمان فقط: الاستهلاك وسعة الخزّان. الصنف المجرّد يحفظ الحالة والقواعد المشتركة، والمشتقات تجيب عن هذين الرقمين فقط.\n\n"
         "**`Kendaraan`** (مركبة، مجرّد) — الخاصيتان المحميتان `int bbm` (الوقود في الخزّان بالملّيلتر) و `int jarak` (المسافة، تبدأ من 0)؛ الباني `Kendaraan(int b)`؛ و `getBbm()` و `getJarak()`؛\n- `virtual int boros() const = 0;` — ملّيلتر لكل كيلومتر؛\n- `virtual int kapasitas() const = 0;` — بالملّيلتر؛\n- طريقة عادية `int jalan(int km)` (سِر): تقطع المركبة المسافة المطلوبة لكن لا أكثر من `bbm / boros()` كيلومترًا (قسمة صحيحة)؛ أنقص `bbm` وزِد `jarak` وأرجع الكيلومترات المقطوعة؛\n- طريقة عادية `void isi(int ml)` (املأ): زِد `bbm` دون تجاوز `kapasitas()`.\n\n"
         "مشتقاته: `Motor` (دراجة نارية؛ الاستهلاك 25 والسعة 4000) و `Mobil` (سيارة؛ 80 و 40000) و `Truk` (شاحنة؛ 250 و 100000).\n\n"
         "اقرأ النوع والوقود الابتدائي ثم q أمرًا:\n\n- `jalan <km>` — اطبع `Jalan <المقطوع> km, sisa <bbm> ml`؛ وإذا كان المقطوع أقل من المطلوب فاطبع أيضًا السطر `Bensin tidak cukup` (الوقود لا يكفي)؛\n- `isi <ml>` — اطبع `Tangki <bbm> ml`.\n\nفي النهاية اطبع `Total jarak: <jarak> km`.\n\n"
         "مثال: `motor 1000`؛ `jalan 30` و `jalan 20` و `isi 5000` و `jalan 100` ←\n\n```\nJalan 30 km, sisa 250 ml\nJalan 10 km, sisa 0 ml\nBensin tidak cukup\nTangki 4000 ml\nJalan 100 km, sisa 1500 ml\nTotal jarak: 140 km\n```" + W_AR,
         "السطر الأول: النوع (`motor` أو `mobil` أو `truk`) والوقود الابتدائي. السطر الثاني: q. ثم q سطر أوامر.", "أسطر كما في المثال.", "1 ≤ q ≤ 8؛ الوقود الابتدائي لا يتجاوز السعة؛ 1 ≤ km ≤ 400؛ 500 ≤ ml ≤ 80000"))

# ================================= SEDANG (6) =================================

soal("gudang-aset", "sedang", "trimmed",
     "ID = ['T-1', 'T-2', 'P-1', 'P-2', 'R-1', 'R-2']\nm = {2: 3}.get(i, r.randint(5, 14))\nfor k in range(m):\n    x = r.random()\n    if k < 2 or x < 0.3:\n        print('tambah', r.choice(['tank', 'pesawat', 'radar', 'tank', 'pesawat', 'radar', 'kapal', 'drone']), r.choice(ID), r.choice([100, 100, 90, 75, 70, 69, 40]))\n    elif x < 0.7:\n        print('kerahkan', r.choice(ID))\n    elif x < 0.85:\n        print('rawat', r.choice(ID))\n    else:\n        print('hapus', r.choice(ID))\nprint('selesai')\n",
     program(r'''
class Aset {
protected:
    string id;
    int kesiapan;

public:
    Aset(const string &i, int k) : id(i), kesiapan(k) {
    }

    virtual ~Aset() {
        cout << id << " dibongkar" << endl;
    }

    string getId() const {
        return id;
    }

    int getKesiapan() const {
        return kesiapan;
    }

    virtual string jenis() const = 0;
    virtual string aksi() const = 0;
    virtual int aus() const = 0;

    bool kerahkan() {
        if (kesiapan < 70) {
            return false;
        }
        cout << id << " " << aksi() << endl;
        kesiapan -= aus();
        return true;
    }

    void rawat() {
        kesiapan = 100;
    }
};

class Tank : public Aset {
public:
    Tank(const string &i, int k) : Aset(i, k) {
    }

    string jenis() const override {
        return "tank";
    }

    string aksi() const override {
        return "bergerak di darat";
    }

    int aus() const override {
        return 20;
    }
};

class Pesawat : public Aset {
public:
    Pesawat(const string &i, int k) : Aset(i, k) {
    }

    string jenis() const override {
        return "pesawat";
    }

    string aksi() const override {
        return "terbang di udara";
    }

    int aus() const override {
        return 30;
    }
};

class Radar : public Aset {
public:
    Radar(const string &i, int k) : Aset(i, k) {
    }

    string jenis() const override {
        return "radar";
    }

    string aksi() const override {
        return "memindai langit";
    }

    int aus() const override {
        return 5;
    }
};

Aset *buatAset(const string &jenis, const string &id, int kesiapan) {
    if (jenis == "tank") {
        return new Tank(id, kesiapan);
    }
    if (jenis == "pesawat") {
        return new Pesawat(id, kesiapan);
    }
    if (jenis == "radar") {
        return new Radar(id, kesiapan);
    }
    return nullptr;
}

int cari(Aset *daftar[], int n, const string &id) {
    for (int k = 0; k < n; k++) {
        if (daftar[k]->getId() == id) {
            return k;
        }
    }
    return -1;
}''', r'''    Aset *daftar[20];
    int n = 0;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "tambah") {
            string jenis, id;
            int kesiapan;
            cin >> jenis >> id >> kesiapan;
            if (cari(daftar, n, id) >= 0) {
                cout << id << " sudah ada" << endl;
                continue;
            }
            Aset *baru = buatAset(jenis, id, kesiapan);
            if (baru == nullptr) {
                cout << "Jenis " << jenis << " tidak dikenal" << endl;
                continue;
            }
            daftar[n] = baru;
            n++;
            cout << id << " terdaftar" << endl;
            continue;
        }
        string id;
        cin >> id;
        int posisi = cari(daftar, n, id);
        if (posisi < 0) {
            cout << id << " tidak ada" << endl;
        } else if (perintah == "kerahkan") {
            if (!daftar[posisi]->kerahkan()) {
                cout << id << " belum siap (" << daftar[posisi]->getKesiapan() << ")" << endl;
            }
        } else if (perintah == "rawat") {
            daftar[posisi]->rawat();
            cout << id << " dirawat" << endl;
        } else {
            delete daftar[posisi];
            for (int k = posisi; k < n - 1; k++) {
                daftar[k] = daftar[k + 1];
            }
            n--;
        }
    }
    for (int k = 0; k < n; k++) {
        cout << daftar[k]->getId() << " " << daftar[k]->jenis() << " " << daftar[k]->getKesiapan() << endl;
    }
    cout << "Sisa: " << n << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Gudang Aset", "Sebuah gudang mencatat aset militer dan mengerahkannya. Seluruh program — daftar, pencarian, perintah — hanya mengenal tipe abstrak `Aset`; hanya fungsi pabrik yang tahu class konkretnya.\n\n"
         "**`Aset`** (abstrak) — atribut `protected` `string id` dan `int kesiapan`; konstruktor `Aset(const string &i, int k)`; **destruktor virtual yang mencetak `<id> dibongkar`**; `getId()`, `getKesiapan()`;\n- `virtual string jenis() const = 0;`\n- `virtual string aksi() const = 0;`\n- `virtual int aus() const = 0;`\n- method biasa `bool kerahkan()`: bila `kesiapan` di bawah 70, kembalikan `false`; bila tidak, cetak `<id> <aksi()>`, kurangi `kesiapan` dengan `aus()`, kembalikan `true`;\n- method biasa `void rawat()`: `kesiapan` menjadi 100.\n\n"
         "| class | jenis | aksi | aus |\n|---|---|---|---|\n| `Tank` | `tank` | `bergerak di darat` | 20 |\n| `Pesawat` | `pesawat` | `terbang di udara` | 30 |\n| `Radar` | `radar` | `memindai langit` | 5 |\n\n"
         "Fungsi pabrik `Aset *buatAset(const string &jenis, const string &id, int kesiapan)` mengembalikan `nullptr` untuk jenis lain. Simpan aset di `Aset *daftar[20]` menurut urutan pendaftaran.\n\n"
         "Perintah (sampai `selesai`):\n\n- `tambah <jenis> <id> <kesiapan>` — bila id sudah terdaftar: `<id> sudah ada`; bila tidak dan jenisnya tidak dikenal: `Jenis <jenis> tidak dikenal`; selain itu daftarkan dan cetak `<id> terdaftar`;\n- `kerahkan <id>` — panggil `kerahkan()`; bila hasilnya `false` cetak `<id> belum siap (<kesiapan>)`;\n- `rawat <id>` — cetak `<id> dirawat`;\n- `hapus <id>` — `delete` aset itu (destruktornya yang mencetak) dan rapatkan larik.\n\nUntuk tiga perintah terakhir, bila id tidak terdaftar cetak `<id> tidak ada`.\n\n"
         "Setelah `selesai`: cetak tiap aset yang tersisa sebagai `<id> <jenis> <kesiapan>`, lalu `Sisa: <banyaknya>`, lalu `delete` semuanya menurut urutan daftar.\n\n"
         "Contoh: `tambah tank T-1 90`, `tambah kapal K-1 80`, `tambah radar T-1 100`, `tambah radar R-1 69`, `kerahkan T-1`, `kerahkan T-1`, `kerahkan T-1`, `kerahkan R-1`, `rawat R-1`, `kerahkan R-1`, `hapus T-1`, `hapus T-1`, `selesai` →\n\n```\nT-1 terdaftar\nJenis kapal tidak dikenal\nT-1 sudah ada\nR-1 terdaftar\nT-1 bergerak di darat\nT-1 bergerak di darat\nT-1 belum siap (50)\nR-1 belum siap (69)\nR-1 dirawat\nR-1 memindai langit\nT-1 dibongkar\nT-1 tidak ada\nR-1 radar 95\nSisa: 1\nR-1 dibongkar\n```" + W_ID,
         "Beberapa baris perintah, diakhiri baris `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 14 perintah; 0 ≤ kesiapan ≤ 100; id satu kata."),
     en=("The Asset Depot", "A depot registers military assets and deploys them. The whole program — the list, the search, the commands — knows only the abstract type `Aset`; only the factory function knows the concrete classes.\n\n"
         "**`Aset`** (asset, abstract) — `protected` attributes `string id` and `int kesiapan` (readiness); constructor `Aset(const string &i, int k)`; a **virtual destructor that prints `<id> dibongkar`** (dismantled); `getId()`, `getKesiapan()`;\n- `virtual string jenis() const = 0;` (kind)\n- `virtual string aksi() const = 0;` (action)\n- `virtual int aus() const = 0;` (wear)\n- an ordinary method `bool kerahkan()` (deploy): if `kesiapan` is below 70, return `false`; otherwise print `<id> <aksi()>`, reduce `kesiapan` by `aus()`, return `true`;\n- an ordinary method `void rawat()` (maintain): `kesiapan` becomes 100.\n\n"
         "| class | jenis | aksi | aus |\n|---|---|---|---|\n| `Tank` | `tank` | `bergerak di darat` | 20 |\n| `Pesawat` | `pesawat` | `terbang di udara` | 30 |\n| `Radar` | `radar` | `memindai langit` | 5 |\n\n"
         "The factory function `Aset *buatAset(const string &jenis, const string &id, int kesiapan)` returns `nullptr` for any other kind. Keep the assets in `Aset *daftar[20]` in order of registration.\n\n"
         "Commands (until `selesai`):\n\n- `tambah <kind> <id> <readiness>` (add) — if the id is already registered: `<id> sudah ada`; if not and the kind is unknown: `Jenis <kind> tidak dikenal`; otherwise register it and print `<id> terdaftar`;\n- `kerahkan <id>` — call `kerahkan()`; if it returns `false` print `<id> belum siap (<readiness>)`;\n- `rawat <id>` — print `<id> dirawat`;\n- `hapus <id>` (remove) — `delete` that asset (its destructor does the printing) and close the gap in the array.\n\nFor the last three commands, if the id is not registered print `<id> tidak ada`.\n\n"
         "After `selesai`: print each remaining asset as `<id> <jenis> <kesiapan>`, then `Sisa: <how many>`, then `delete` them all in list order.\n\n"
         "Example: `tambah tank T-1 90`, `tambah kapal K-1 80`, `tambah radar T-1 100`, `tambah radar R-1 69`, `kerahkan T-1`, `kerahkan T-1`, `kerahkan T-1`, `kerahkan R-1`, `rawat R-1`, `kerahkan R-1`, `hapus T-1`, `hapus T-1`, `selesai` →\n\n```\nT-1 terdaftar\nJenis kapal tidak dikenal\nT-1 sudah ada\nR-1 terdaftar\nT-1 bergerak di darat\nT-1 bergerak di darat\nT-1 belum siap (50)\nR-1 belum siap (69)\nR-1 dirawat\nR-1 memindai langit\nT-1 dibongkar\nT-1 tidak ada\nR-1 radar 95\nSisa: 1\nR-1 dibongkar\n```" + W_EN,
         "Several command lines, ended by the line `selesai`.", "Lines as in the example.", "At most 14 commands; 0 ≤ readiness ≤ 100; the id is one word."),
     ar=("مستودع الأصول", "مستودع يسجّل الأصول العسكرية وينشرها. البرنامج كله — القائمة والبحث والأوامر — لا يعرف إلا النوع المجرّد `Aset`؛ ودالة المصنع وحدها تعرف الأصناف المحدَّدة.\n\n"
         "**`Aset`** (أصل، مجرّد) — الخاصيتان المحميتان `string id` و `int kesiapan` (الجاهزية)؛ الباني `Aset(const string &i, int k)`؛ **هادم افتراضي يطبع `<id> dibongkar`** (فُكِّك)؛ و `getId()` و `getKesiapan()`؛\n- `virtual string jenis() const = 0;` (النوع)\n- `virtual string aksi() const = 0;` (الفعل)\n- `virtual int aus() const = 0;` (الاهتراء)\n- طريقة عادية `bool kerahkan()` (انشر): إذا كانت `kesiapan` أقل من 70 فأرجع `false`؛ وإلا فاطبع `<id> <aksi()>` وأنقص `kesiapan` بمقدار `aus()` وأرجع `true`؛\n- طريقة عادية `void rawat()` (صيانة): تصير `kesiapan` 100.\n\n"
         "| class | jenis | aksi | aus |\n|---|---|---|---|\n| `Tank` | `tank` | `bergerak di darat` | 20 |\n| `Pesawat` | `pesawat` | `terbang di udara` | 30 |\n| `Radar` | `radar` | `memindai langit` | 5 |\n\n"
         "دالة المصنع `Aset *buatAset(const string &jenis, const string &id, int kesiapan)` تُرجع `nullptr` لأي نوع آخر. احفظ الأصول في `Aset *daftar[20]` بترتيب التسجيل.\n\n"
         "الأوامر (حتى `selesai`):\n\n- `tambah <النوع> <id> <الجاهزية>` (أضف) — إذا كان المعرّف مسجَّلًا: `<id> sudah ada`؛ وإن لم يكن والنوع غير معروف: `Jenis <النوع> tidak dikenal`؛ وإلا فسجِّله واطبع `<id> terdaftar`؛\n- `kerahkan <id>` — استدعِ `kerahkan()`؛ وإذا أرجعت `false` فاطبع `<id> belum siap (<الجاهزية>)`؛\n- `rawat <id>` — اطبع `<id> dirawat`؛\n- `hapus <id>` (احذف) — احذف الأصل بـ `delete` (وهادمه هو الذي يطبع) وأزل الفراغ من المصفوفة.\n\nفي الأوامر الثلاثة الأخيرة، إذا لم يكن المعرّف مسجَّلًا فاطبع `<id> tidak ada`.\n\n"
         "بعد `selesai`: اطبع كل أصل باقٍ بالصيغة `<id> <jenis> <kesiapan>` ثم `Sisa: <العدد>` ثم احذفها كلها بـ `delete` بترتيب القائمة.\n\n"
         "مثال: `tambah tank T-1 90` و `tambah kapal K-1 80` و `tambah radar T-1 100` و `tambah radar R-1 69` و `kerahkan T-1` و `kerahkan T-1` و `kerahkan T-1` و `kerahkan R-1` و `rawat R-1` و `kerahkan R-1` و `hapus T-1` و `hapus T-1` و `selesai` ←\n\n```\nT-1 terdaftar\nJenis kapal tidak dikenal\nT-1 sudah ada\nR-1 terdaftar\nT-1 bergerak di darat\nT-1 bergerak di darat\nT-1 belum siap (50)\nR-1 belum siap (69)\nR-1 dirawat\nR-1 memindai langit\nT-1 dibongkar\nT-1 tidak ada\nR-1 radar 95\nSisa: 1\nR-1 dibongkar\n```" + W_AR,
         "عدة أسطر أوامر تنتهي بالسطر `selesai`.", "أسطر كما في المثال.", "14 أمرًا على الأكثر؛ 0 ≤ الجاهزية ≤ 100؛ والمعرّف كلمة واحدة."))

soal("duel-petarung", "sedang", "trimmed",
     NAMA + "def petarung(nama):\n    j = r.choice(['kesatria', 'penyihir', 'pemanah'])\n    hp = r.randint(15, 80)\n    k = r.randint(3, 15)\n    if j == 'pemanah':\n        return '%s %s %d %d %d' % (j, nama, hp, k, r.randint(1, 4))\n    return '%s %s %d %d' % (j, nama, hp, k)\na, b = r.sample(NAMA, 2)\nprint(petarung(a))\nprint(petarung(b))\nprint({2: 1}.get(i, r.randint(2, 10)))\n",
     program(r'''
class Petarung {
protected:
    string nama;
    int hp;

public:
    Petarung(const string &n, int h) : nama(n), hp(h) {
    }

    virtual ~Petarung() {
    }

    string getNama() const {
        return nama;
    }

    int getHp() const {
        return hp;
    }

    bool hidup() const {
        return hp > 0;
    }

    void terima(int kerusakan) {
        hp = max(0, hp - kerusakan);
    }

    virtual int serang(int ronde) = 0;
};

class Kesatria : public Petarung {
private:
    int kuat;

public:
    Kesatria(const string &n, int h, int k) : Petarung(n, h), kuat(k) {
    }

    int serang(int) override {
        return kuat;
    }
};

class Penyihir : public Petarung {
private:
    int kuat;

public:
    Penyihir(const string &n, int h, int k) : Petarung(n, h), kuat(k) {
    }

    int serang(int ronde) override {
        if (ronde % 2 == 0) {
            return 2 * kuat;
        }
        return kuat;
    }
};

class Pemanah : public Petarung {
private:
    int kuat;
    int panah;

public:
    Pemanah(const string &n, int h, int k, int p) : Petarung(n, h), kuat(k), panah(p) {
    }

    int serang(int) override {
        if (panah > 0) {
            panah--;
            return kuat;
        }
        return 1;
    }
};

Petarung *bacaPetarung() {
    string jenis, nama;
    int hp, kuat;
    cin >> jenis >> nama >> hp >> kuat;
    if (jenis == "kesatria") {
        return new Kesatria(nama, hp, kuat);
    }
    if (jenis == "penyihir") {
        return new Penyihir(nama, hp, kuat);
    }
    int panah;
    cin >> panah;
    return new Pemanah(nama, hp, kuat, panah);
}

bool pukul(Petarung &penyerang, Petarung &sasaran, int ronde) {
    int kerusakan = penyerang.serang(ronde);
    sasaran.terima(kerusakan);
    cout << "R" << ronde << " " << penyerang.getNama() << " -> " << sasaran.getNama() << ": " << kerusakan
         << ", sisa " << sasaran.getHp() << endl;
    return !sasaran.hidup();
}''', r'''    Petarung *a = bacaPetarung();
    Petarung *b = bacaPetarung();
    int batas;
    cin >> batas;
    Petarung *pemenang = nullptr;
    for (int ronde = 1; ronde <= batas && pemenang == nullptr; ronde++) {
        if (pukul(*a, *b, ronde)) {
            pemenang = a;
        } else if (pukul(*b, *a, ronde)) {
            pemenang = b;
        }
    }
    if (pemenang != nullptr) {
        cout << "Pemenang: " << pemenang->getNama() << endl;
    } else {
        cout << "Belum ada pemenang" << endl;
    }
    delete a;
    delete b;''', "string"), wajib=W,
     id=("Duel Dua Petarung", "Dua petarung saling menyerang bergantian. Aturan duelnya hanya mengenal tipe abstrak `Petarung`: nyawa dan cara menerima serangan sama untuk semua; **besar serangan** dijawab tiap jenis.\n\n"
         "**`Petarung`** (abstrak) — atribut `protected` `string nama` dan `int hp`; `getNama()`, `getHp()`; `bool hidup() const` (hp > 0); `void terima(int kerusakan)` (hp berkurang, paling kecil 0); dan `virtual int serang(int ronde) = 0;` yang mengembalikan besar serangan pada ronde itu.\n\n"
         "Turunannya (masing-masing punya kekuatan k):\n\n- `Kesatria` — selalu k;\n- `Penyihir` — 2 × k pada ronde genap, k pada ronde ganjil;\n- `Pemanah` (punya p anak panah) — selama anak panah masih ada: pakai satu dan serangannya k; setelah habis: 1.\n\n"
         "Tulis fungsi `bool pukul(Petarung &penyerang, Petarung &sasaran, int ronde)`: ambil `penyerang.serang(ronde)`, berikan ke `sasaran.terima(...)`, cetak `R<ronde> <penyerang> -> <sasaran>: <kerusakan>, sisa <hp sasaran>`, dan kembalikan `true` bila sasaran tumbang.\n\n"
         "Masukan: petarung A, petarung B, lalu batas ronde. Pada tiap ronde 1, 2, …: A memukul B; bila B masih hidup, B memukul A. Duel berhenti begitu ada yang tumbang atau batas ronde habis. Cetak `Pemenang: <nama>` atau `Belum ada pemenang`.\n\n"
         "Contoh: `kesatria Andi 20 6`, `penyihir Budi 15 4`, batas 5 →\n\n```\nR1 Andi -> Budi: 6, sisa 9\nR1 Budi -> Andi: 4, sisa 16\nR2 Andi -> Budi: 6, sisa 3\nR2 Budi -> Andi: 8, sisa 8\nR3 Andi -> Budi: 6, sisa 0\nPemenang: Andi\n```" + W_ID,
         "Baris pertama dan kedua: `kesatria <nama> <hp> <k>`, `penyihir <nama> <hp> <k>`, atau `pemanah <nama> <hp> <k> <p>`. Baris ketiga: batas ronde.", "Satu baris tiap pukulan, lalu satu baris hasil.", "15 ≤ hp ≤ 80; 3 ≤ k ≤ 15; 1 ≤ p ≤ 4; 1 ≤ batas ronde ≤ 10; kedua nama berbeda"),
     en=("A Duel of Two Fighters", "Two fighters attack each other in turn. The rules of the duel know only the abstract type `Petarung`: hit points and how a hit is taken are the same for all; the **strength of an attack** is answered by each kind.\n\n"
         "**`Petarung`** (fighter, abstract) — `protected` attributes `string nama` and `int hp`; `getNama()`, `getHp()`; `bool hidup() const` (alive: hp > 0); `void terima(int kerusakan)` (take damage: hp decreases, never below 0); and `virtual int serang(int ronde) = 0;` (attack) returning the strength of the attack in that round.\n\n"
         "Its derived classes (each has a strength k):\n\n- `Kesatria` (knight) — always k;\n- `Penyihir` (wizard) — 2 × k in even rounds, k in odd rounds;\n- `Pemanah` (archer; has p arrows) — while arrows remain: uses one and the attack is k; after that: 1.\n\n"
         "Write a function `bool pukul(Petarung &penyerang, Petarung &sasaran, int ronde)` (hit): take `penyerang.serang(ronde)`, give it to `sasaran.terima(...)`, print `R<round> <attacker> -> <target>: <damage>, sisa <target's hp>`, and return `true` when the target is down.\n\n"
         "Input: fighter A, fighter B, then the round limit. In each round 1, 2, …: A hits B; if B is still alive, B hits A. The duel stops as soon as someone is down or the round limit is reached. Print `Pemenang: <name>` (winner) or `Belum ada pemenang` (no winner yet).\n\n"
         "Example: `kesatria Andi 20 6`, `penyihir Budi 15 4`, limit 5 →\n\n```\nR1 Andi -> Budi: 6, sisa 9\nR1 Budi -> Andi: 4, sisa 16\nR2 Andi -> Budi: 6, sisa 3\nR2 Budi -> Andi: 8, sisa 8\nR3 Andi -> Budi: 6, sisa 0\nPemenang: Andi\n```" + W_EN,
         "First and second lines: `kesatria <name> <hp> <k>`, `penyihir <name> <hp> <k>`, or `pemanah <name> <hp> <k> <p>`. Third line: the round limit.", "One line per hit, then one result line.", "15 ≤ hp ≤ 80; 3 ≤ k ≤ 15; 1 ≤ p ≤ 4; 1 ≤ round limit ≤ 10; the two names differ"),
     ar=("مبارزة بين مقاتلَين", "مقاتلان يتبادلان الهجوم. قواعد المبارزة لا تعرف إلا النوع المجرّد `Petarung`: نقاط الحياة وطريقة تلقّي الضربة واحدة للجميع؛ أما **قوة الهجوم** فيجيب عنها كل نوع.\n\n"
         "**`Petarung`** (مقاتل، مجرّد) — الخاصيتان المحميتان `string nama` و `int hp`؛ و `getNama()` و `getHp()`؛ و `bool hidup() const` (حيّ: hp > 0)؛ و `void terima(int kerusakan)` (تلقّي الضرر: تنقص hp ولا تنزل عن 0)؛ و `virtual int serang(int ronde) = 0;` (الهجوم) تُرجع قوة الهجوم في تلك الجولة.\n\n"
         "مشتقاته (لكلٍّ منها قوة k):\n\n- `Kesatria` (فارس) — دائمًا k؛\n- `Penyihir` (ساحر) — 2 × k في الجولات الزوجية و k في الفردية؛\n- `Pemanah` (رامٍ؛ له p سهمًا) — ما دامت السهام باقية: يستعمل سهمًا والهجوم k؛ وبعد نفادها: 1.\n\n"
         "اكتب دالة `bool pukul(Petarung &penyerang, Petarung &sasaran, int ronde)` (اضرب): خذ `penyerang.serang(ronde)` وأعطه لـ `sasaran.terima(...)` واطبع `R<الجولة> <المهاجم> -> <الهدف>: <الضرر>, sisa <hp الهدف>` وأرجع `true` إذا سقط الهدف.\n\n"
         "المدخل: المقاتل A ثم المقاتل B ثم حدّ الجولات. في كل جولة 1 و 2 …: A يضرب B؛ وإذا بقي B حيًّا فإن B يضرب A. تتوقف المبارزة فور سقوط أحدهما أو بلوغ حدّ الجولات. اطبع `Pemenang: <الاسم>` (الفائز) أو `Belum ada pemenang` (لا فائز بعد).\n\n"
         "مثال: `kesatria Andi 20 6` و `penyihir Budi 15 4` والحدّ 5 ←\n\n```\nR1 Andi -> Budi: 6, sisa 9\nR1 Budi -> Andi: 4, sisa 16\nR2 Andi -> Budi: 6, sisa 3\nR2 Budi -> Andi: 8, sisa 8\nR3 Andi -> Budi: 6, sisa 0\nPemenang: Andi\n```" + W_AR,
         "السطران الأول والثاني: `kesatria <الاسم> <hp> <k>` أو `penyihir <الاسم> <hp> <k>` أو `pemanah <الاسم> <hp> <k> <p>`. السطر الثالث: حدّ الجولات.", "سطر لكل ضربة ثم سطر النتيجة.", "15 ≤ hp ≤ 80؛ 3 ≤ k ≤ 15؛ 1 ≤ p ≤ 4؛ 1 ≤ حدّ الجولات ≤ 10؛ والاسمان مختلفان"))

soal("saring-kata", "sedang", "trimmed",
     "KATA = ['kapal', 'kereta', 'kuda', 'sapi', 'sepeda', 'pesawat', 'perahu', 'bus', 'becak', 'mobil', 'motor', 'truk', 'angkot', 'delman', 'rakit', 'sampan']\nn = {2: 2}.get(i, r.randint(3, 10))\nprint(n)\nprint(' '.join(r.sample(KATA, n)))\nm = {2: 1}.get(i, r.randint(1, 4))\nprint(m)\nfor _ in range(m):\n    j = r.choice(['panjang', 'awalan', 'memuat'])\n    if j == 'panjang':\n        print(j, r.randint(3, 7))\n    elif j == 'awalan':\n        print(j, r.choice(['k', 'ka', 's', 'pe', 'b', 'm', 'sa']))\n    else:\n        print(j, r.choice(['a', 'an', 'e', 'ng', 'u', 'ar', 'ak', 'o']))\n",
     program(r'''
class Penyaring {
public:
    virtual ~Penyaring() {
    }

    virtual string nama() const = 0;
    virtual bool lolos(const string &kata) const = 0;

    int saring(string kata[], int n) const {
        int sisa = 0;
        for (int k = 0; k < n; k++) {
            if (lolos(kata[k])) {
                if (sisa != k) {
                    kata[sisa] = kata[k];
                }
                sisa++;
            }
        }
        return sisa;
    }
};

class SaringPanjang : public Penyaring {
private:
    int minimal;

public:
    SaringPanjang(int m) : minimal(m) {
    }

    string nama() const override {
        return "panjang>=" + to_string(minimal);
    }

    bool lolos(const string &kata) const override {
        int panjang = kata.length();
        return panjang >= minimal;
    }
};

class SaringAwalan : public Penyaring {
private:
    string awalan;

public:
    SaringAwalan(const string &a) : awalan(a) {
    }

    string nama() const override {
        return "awalan=" + awalan;
    }

    bool lolos(const string &kata) const override {
        if (kata.length() < awalan.length()) {
            return false;
        }
        return kata.substr(0, awalan.length()) == awalan;
    }
};

class SaringMemuat : public Penyaring {
private:
    string potongan;

public:
    SaringMemuat(const string &p) : potongan(p) {
    }

    string nama() const override {
        return "memuat=" + potongan;
    }

    bool lolos(const string &kata) const override {
        int panjangKata = kata.length();
        int panjangPotongan = potongan.length();
        for (int k = 0; k + panjangPotongan <= panjangKata; k++) {
            if (kata.substr(k, panjangPotongan) == potongan) {
                return true;
            }
        }
        return false;
    }
};

Penyaring *bacaPenyaring() {
    string jenis;
    cin >> jenis;
    if (jenis == "panjang") {
        int m;
        cin >> m;
        return new SaringPanjang(m);
    }
    string teks;
    cin >> teks;
    if (jenis == "awalan") {
        return new SaringAwalan(teks);
    }
    return new SaringMemuat(teks);
}''', r'''    int n, m;
    string kata[10];
    cin >> n;
    for (int k = 0; k < n; k++) {
        cin >> kata[k];
    }
    cin >> m;
    for (int f = 0; f < m; f++) {
        Penyaring *p = bacaPenyaring();
        n = p->saring(kata, n);
        cout << p->nama() << ":";
        if (n == 0) {
            cout << " (kosong)";
        }
        for (int k = 0; k < n; k++) {
            cout << " " << kata[k];
        }
        cout << endl;
        delete p;
    }''', "string"), wajib=W,
     id=("Menyaring Kata", "Cara membuang kata yang tidak lolos dari sebuah larik sama untuk semua saringan; hanya **syarat lolosnya** yang berbeda.\n\n"
         "**`Penyaring`** (abstrak) —\n- `virtual string nama() const = 0;`\n- `virtual bool lolos(const string &kata) const = 0;`\n- method biasa `int saring(string kata[], int n) const`: rapatkan larik sehingga hanya kata yang `lolos` yang tersisa, dalam urutan semula; kembalikan banyaknya.\n\n"
         "Turunannya:\n\n- `SaringPanjang` (minimal m) — lolos bila panjang kata paling sedikit m; nama `panjang>=<m>`;\n- `SaringAwalan` (teks a) — lolos bila kata diawali a; nama `awalan=<a>`;\n- `SaringMemuat` (teks p) — lolos bila p muncul di dalam kata; nama `memuat=<p>`.\n\n"
         "Baca n kata, lalu m saringan. Terapkan saringan **berurutan pada larik yang sama**: kata yang sudah dibuang tidak kembali. Setelah tiap saringan cetak `<nama()>:` diikuti kata-kata yang tersisa, masing-masing didahului satu spasi; bila tidak ada yang tersisa cetak `<nama()>: (kosong)`.\n\n"
         "Contoh: kata `kapal kuda sapi kereta bus`; saringan `panjang 4`, `awalan k`, `memuat a`, `memuat x` →\n\n```\npanjang>=4: kapal kuda sapi kereta\nawalan=k: kapal kuda kereta\nmemuat=a: kapal kuda kereta\nmemuat=x: (kosong)\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n kata. Baris ketiga: m. Lalu m baris: `panjang <m>`, `awalan <a>`, atau `memuat <p>`.", "m baris.", "1 ≤ n ≤ 10; 1 ≤ m ≤ 4; kata huruf kecil, paling panjang 10 huruf"),
     en=("Filtering Words", "The way of removing the words that fail from an array is the same for every filter; only the **condition for passing** differs.\n\n"
         "**`Penyaring`** (filter, abstract) —\n- `virtual string nama() const = 0;`\n- `virtual bool lolos(const string &kata) const = 0;` (does the word pass)\n- an ordinary method `int saring(string kata[], int n) const` (filter): compact the array so that only the words that pass remain, in their original order; return how many.\n\n"
         "Its derived classes:\n\n- `SaringPanjang` (minimum m) — a word passes if its length is at least m; name `panjang>=<m>`;\n- `SaringAwalan` (text a) — passes if the word starts with a; name `awalan=<a>`;\n- `SaringMemuat` (text p) — passes if p occurs inside the word; name `memuat=<p>`.\n\n"
         "Read n words, then m filters. Apply the filters **in turn to the same array**: a removed word does not come back. After each filter print `<nama()>:` followed by the remaining words, each preceded by one space; if none remains print `<nama()>: (kosong)` (empty).\n\n"
         "Example: words `kapal kuda sapi kereta bus`; filters `panjang 4`, `awalan k`, `memuat a`, `memuat x` →\n\n```\npanjang>=4: kapal kuda sapi kereta\nawalan=k: kapal kuda kereta\nmemuat=a: kapal kuda kereta\nmemuat=x: (kosong)\n```" + W_EN,
         "First line: n. Second line: n words. Third line: m. Then m lines: `panjang <m>`, `awalan <a>`, or `memuat <p>`.", "m lines.", "1 ≤ n ≤ 10; 1 ≤ m ≤ 4; words are lowercase, at most 10 letters"),
     ar=("ترشيح الكلمات", "طريقة حذف الكلمات التي لا تنجح من مصفوفة واحدةٌ لكل المرشِّحات؛ والمختلف هو **شرط النجاح** فقط.\n\n"
         "**`Penyaring`** (مرشِّح، مجرّد) —\n- `virtual string nama() const = 0;`\n- `virtual bool lolos(const string &kata) const = 0;` (هل تنجح الكلمة)\n- طريقة عادية `int saring(string kata[], int n) const` (رشِّح): رُصَّ المصفوفة حتى لا يبقى إلا الكلمات الناجحة بترتيبها الأصلي؛ وأرجع عددها.\n\n"
         "مشتقاته:\n\n- `SaringPanjang` (الحد الأدنى m) — تنجح الكلمة إذا كان طولها m على الأقل؛ الاسم `panjang>=<m>`؛\n- `SaringAwalan` (النص a) — تنجح إذا بدأت الكلمة بـ a؛ الاسم `awalan=<a>`؛\n- `SaringMemuat` (النص p) — تنجح إذا ورد p داخل الكلمة؛ الاسم `memuat=<p>`.\n\n"
         "اقرأ n كلمة ثم m مرشِّحًا. طبّق المرشِّحات **بالتتابع على المصفوفة نفسها**: الكلمة المحذوفة لا تعود. بعد كل مرشِّح اطبع `<nama()>:` تتبعها الكلمات الباقية وقبل كلٍّ منها مسافة واحدة؛ وإذا لم يبقَ شيء فاطبع `<nama()>: (kosong)` (فارغ).\n\n"
         "مثال: الكلمات `kapal kuda sapi kereta bus`؛ والمرشِّحات `panjang 4` و `awalan k` و `memuat a` و `memuat x` ←\n\n```\npanjang>=4: kapal kuda sapi kereta\nawalan=k: kapal kuda kereta\nmemuat=a: kapal kuda kereta\nmemuat=x: (kosong)\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n كلمة. السطر الثالث: m. ثم m سطر: `panjang <m>` أو `awalan <a>` أو `memuat <p>`.", "m سطر.", "1 ≤ n ≤ 10؛ 1 ≤ m ≤ 4؛ الكلمات بأحرف صغيرة، 10 أحرف على الأكثر"))

soal("rekening-abstrak", "sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 4))\nprint(n)\nfor k in range(n):\n    j = r.choice(['tabungan', 'giro', 'deposito'])\n    s = {'tabungan': r.randint(5, 100), 'giro': r.randint(0, 200), 'deposito': r.randint(10, 500)}[j] * 10000\n    print(j, 'R%d' % (k + 1), s)\nm = {2: 3}.get(i, r.randint(4, 12))\nprint(m)\nbulan = 0\nfor _ in range(m):\n    x = r.random()\n    nomor = 'R%d' % r.choice(list(range(1, n + 1)) * 4 + [9])\n    if x < 0.2 and bulan < 3:\n        bulan += 1\n        print('bulan')\n    elif x < 0.5:\n        print('setor', nomor, r.randint(1, 100) * 10000)\n    else:\n        print('tarik', nomor, r.randint(1, 150) * 10000)\n",
     program(r'''
class Rekening {
protected:
    string nomor;
    int saldo;

public:
    Rekening(const string &n, int s) : nomor(n), saldo(s) {
    }

    virtual ~Rekening() {
    }

    string getNomor() const {
        return nomor;
    }

    int getSaldo() const {
        return saldo;
    }

    virtual int batasBawah() const = 0;
    virtual int bunga() const = 0;
    virtual int biaya() const = 0;

    void setor(int jumlah) {
        saldo += jumlah;
    }

    bool tarik(int jumlah) {
        if (saldo - jumlah < batasBawah()) {
            return false;
        }
        saldo -= jumlah;
        return true;
    }

    void tutupBulan() {
        saldo += bunga();
        saldo -= biaya();
    }
};

class Tabungan : public Rekening {
public:
    Tabungan(const string &n, int s) : Rekening(n, s) {
    }

    int batasBawah() const override {
        return 50000;
    }

    int bunga() const override {
        return saldo / 100;
    }

    int biaya() const override {
        return 5000;
    }
};

class Giro : public Rekening {
public:
    Giro(const string &n, int s) : Rekening(n, s) {
    }

    int batasBawah() const override {
        return -1000000;
    }

    int bunga() const override {
        return 0;
    }

    int biaya() const override {
        return 15000;
    }
};

class Deposito : public Rekening {
public:
    Deposito(const string &n, int s) : Rekening(n, s) {
    }

    int batasBawah() const override {
        return saldo;
    }

    int bunga() const override {
        return saldo / 50;
    }

    int biaya() const override {
        return 0;
    }
};

Rekening *cari(Rekening *daftar[], int n, const string &nomor) {
    for (int k = 0; k < n; k++) {
        if (daftar[k]->getNomor() == nomor) {
            return daftar[k];
        }
    }
    return nullptr;
}''', r'''    int n, m;
    cin >> n;
    Rekening *daftar[4];
    for (int k = 0; k < n; k++) {
        string jenis, nomor;
        int saldo;
        cin >> jenis >> nomor >> saldo;
        if (jenis == "tabungan") {
            daftar[k] = new Tabungan(nomor, saldo);
        } else if (jenis == "giro") {
            daftar[k] = new Giro(nomor, saldo);
        } else {
            daftar[k] = new Deposito(nomor, saldo);
        }
    }
    cin >> m;
    for (int p = 0; p < m; p++) {
        string perintah;
        cin >> perintah;
        if (perintah == "bulan") {
            for (int k = 0; k < n; k++) {
                daftar[k]->tutupBulan();
                cout << daftar[k]->getNomor() << " akhir bulan: saldo " << daftar[k]->getSaldo() << endl;
            }
            continue;
        }
        string nomor;
        int jumlah;
        cin >> nomor >> jumlah;
        Rekening *rek = cari(daftar, n, nomor);
        if (rek == nullptr) {
            cout << nomor << " tidak ada" << endl;
        } else if (perintah == "setor") {
            rek->setor(jumlah);
            cout << nomor << " setor " << jumlah << ": saldo " << rek->getSaldo() << endl;
        } else if (rek->tarik(jumlah)) {
            cout << nomor << " tarik " << jumlah << ": saldo " << rek->getSaldo() << endl;
        } else {
            cout << nomor << " tarik " << jumlah << ": ditolak" << endl;
        }
    }
    int total = 0;
    for (int k = 0; k < n; k++) {
        total += daftar[k]->getSaldo();
        delete daftar[k];
    }
    cout << "Total saldo: " << total << endl;''', "string"), wajib=W,
     id=("Rekening Abstrak", "Bank punya tiga jenis rekening. Menyetor, menarik, dan tutup buku akhir bulan berjalan dengan langkah yang sama; tiap jenis hanya menjawab tiga pertanyaan.\n\n"
         "**`Rekening`** (abstrak) — atribut `protected` `string nomor` dan `int saldo`; `getNomor()`, `getSaldo()`;\n- `virtual int batasBawah() const = 0;` — saldo terendah yang diizinkan setelah penarikan;\n- `virtual int bunga() const = 0;` — bunga bulan ini;\n- `virtual int biaya() const = 0;` — biaya admin bulanan;\n- `void setor(int jumlah)`;\n- `bool tarik(int jumlah)`: bila saldo − jumlah lebih kecil dari `batasBawah()`, kembalikan `false` tanpa mengubah saldo; bila tidak, kurangi saldo dan kembalikan `true`;\n- `void tutupBulan()`: saldo ditambah `bunga()`, **kemudian** dikurangi `biaya()`.\n\n"
         "| class | batasBawah | bunga | biaya |\n|---|---|---|---|\n| `Tabungan` | 50000 | saldo / 100 | 5000 |\n| `Giro` | −1000000 (boleh minus) | 0 | 15000 |\n| `Deposito` | saldo saat itu (tidak bisa ditarik) | saldo / 50 | 0 |\n\nSemua pembagian bulat.\n\n"
         "Baca n rekening ke `Rekening *daftar[4]`, lalu m perintah:\n\n- `setor <nomor> <jumlah>` → `<nomor> setor <jumlah>: saldo <saldo>`;\n- `tarik <nomor> <jumlah>` → `<nomor> tarik <jumlah>: saldo <saldo>` atau `<nomor> tarik <jumlah>: ditolak`;\n- `bulan` → `tutupBulan()` untuk tiap rekening menurut urutan masukan, masing-masing mencetak `<nomor> akhir bulan: saldo <saldo>`.\n\nBila nomor tidak ada: `<nomor> tidak ada`. Di akhir cetak `Total saldo: <jumlah semua saldo>`.\n\n"
         "Contoh: `tabungan R1 200000`, `giro R2 100000`, `deposito R3 1000000`; perintah `tarik R1 160000`, `tarik R1 150000`, `tarik R2 300000`, `tarik R3 10000`, `setor R9 50000`, `bulan` →\n\n```\nR1 tarik 160000: ditolak\nR1 tarik 150000: saldo 50000\nR2 tarik 300000: saldo -200000\nR3 tarik 10000: ditolak\nR9 tidak ada\nR1 akhir bulan: saldo 45500\nR2 akhir bulan: saldo -215000\nR3 akhir bulan: saldo 1020000\nTotal saldo: 850500\n```" + W_ID,
         "Baris pertama: n. Lalu n baris `<jenis> <nomor> <saldo>` (jenis `tabungan`, `giro`, `deposito`). Lalu m dan m baris perintah.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 4; 1 ≤ m ≤ 12; paling banyak 3 perintah `bulan`; saldo awal tabungan paling sedikit 50000; semua jumlah kelipatan 10000, paling besar 5000000"),
     en=("Abstract Accounts", "A bank has three kinds of account. Depositing, withdrawing and the end-of-month closing follow the same steps; each kind only answers three questions.\n\n"
         "**`Rekening`** (account, abstract) — `protected` attributes `string nomor` (number) and `int saldo` (balance); `getNomor()`, `getSaldo()`;\n- `virtual int batasBawah() const = 0;` — the lowest balance allowed after a withdrawal;\n- `virtual int bunga() const = 0;` — this month's interest;\n- `virtual int biaya() const = 0;` — the monthly fee;\n- `void setor(int jumlah)` (deposit);\n- `bool tarik(int jumlah)` (withdraw): if balance − amount is less than `batasBawah()`, return `false` and leave the balance unchanged; otherwise reduce the balance and return `true`;\n- `void tutupBulan()` (close the month): the balance is increased by `bunga()`, **then** reduced by `biaya()`.\n\n"
         "| class | batasBawah | bunga | biaya |\n|---|---|---|---|\n| `Tabungan` (savings) | 50000 | saldo / 100 | 5000 |\n| `Giro` (current) | −1000000 (may go negative) | 0 | 15000 |\n| `Deposito` (time deposit) | the current balance (cannot be withdrawn) | saldo / 50 | 0 |\n\nAll divisions are integer divisions.\n\n"
         "Read n accounts into `Rekening *daftar[4]`, then m commands:\n\n- `setor <number> <amount>` → `<number> setor <amount>: saldo <balance>`;\n- `tarik <number> <amount>` → `<number> tarik <amount>: saldo <balance>` or `<number> tarik <amount>: ditolak` (rejected);\n- `bulan` (month) → `tutupBulan()` for each account in input order, each printing `<number> akhir bulan: saldo <balance>`.\n\nIf the number does not exist: `<number> tidak ada`. At the end print `Total saldo: <sum of all balances>`.\n\n"
         "Example: `tabungan R1 200000`, `giro R2 100000`, `deposito R3 1000000`; commands `tarik R1 160000`, `tarik R1 150000`, `tarik R2 300000`, `tarik R3 10000`, `setor R9 50000`, `bulan` →\n\n```\nR1 tarik 160000: ditolak\nR1 tarik 150000: saldo 50000\nR2 tarik 300000: saldo -200000\nR3 tarik 10000: ditolak\nR9 tidak ada\nR1 akhir bulan: saldo 45500\nR2 akhir bulan: saldo -215000\nR3 akhir bulan: saldo 1020000\nTotal saldo: 850500\n```" + W_EN,
         "First line: n. Then n lines `<kind> <number> <balance>` (kind `tabungan`, `giro`, `deposito`). Then m and m command lines.", "Lines as in the example.", "1 ≤ n ≤ 4; 1 ≤ m ≤ 12; at most 3 `bulan` commands; a savings account starts with at least 50000; all amounts are multiples of 10000, at most 5000000"),
     ar=("حسابات مجرّدة", "في المصرف ثلاثة أنواع من الحسابات. الإيداع والسحب وإقفال نهاية الشهر تسير بالخطوات نفسها؛ وكل نوع يجيب عن ثلاثة أسئلة فقط.\n\n"
         "**`Rekening`** (حساب، مجرّد) — الخاصيتان المحميتان `string nomor` (الرقم) و `int saldo` (الرصيد)؛ و `getNomor()` و `getSaldo()`؛\n- `virtual int batasBawah() const = 0;` — أدنى رصيد مسموح بعد السحب؛\n- `virtual int bunga() const = 0;` — فائدة هذا الشهر؛\n- `virtual int biaya() const = 0;` — الرسم الشهري؛\n- `void setor(int jumlah)` (إيداع)؛\n- `bool tarik(int jumlah)` (سحب): إذا كان الرصيد − المبلغ أقل من `batasBawah()` فأرجع `false` دون تغيير الرصيد؛ وإلا فأنقص الرصيد وأرجع `true`؛\n- `void tutupBulan()` (إقفال الشهر): يُزاد الرصيد بمقدار `bunga()` **ثم** يُنقص بمقدار `biaya()`.\n\n"
         "| class | batasBawah | bunga | biaya |\n|---|---|---|---|\n| `Tabungan` (توفير) | 50000 | saldo / 100 | 5000 |\n| `Giro` (جارٍ) | −1000000 (يجوز السالب) | 0 | 15000 |\n| `Deposito` (وديعة) | الرصيد الحالي (لا يُسحب منها) | saldo / 50 | 0 |\n\nكل القسمات صحيحة.\n\n"
         "اقرأ n حسابًا في `Rekening *daftar[4]` ثم m أمرًا:\n\n- `setor <الرقم> <المبلغ>` ← `<الرقم> setor <المبلغ>: saldo <الرصيد>`؛\n- `tarik <الرقم> <المبلغ>` ← `<الرقم> tarik <المبلغ>: saldo <الرصيد>` أو `<الرقم> tarik <المبلغ>: ditolak` (مرفوض)؛\n- `bulan` (شهر) ← `tutupBulan()` لكل حساب بترتيب المدخل، ويُطبع لكلٍّ منها `<الرقم> akhir bulan: saldo <الرصيد>`.\n\nإذا لم يوجد الرقم: `<الرقم> tidak ada`. في النهاية اطبع `Total saldo: <مجموع كل الأرصدة>`.\n\n"
         "مثال: `tabungan R1 200000` و `giro R2 100000` و `deposito R3 1000000`؛ والأوامر `tarik R1 160000` و `tarik R1 150000` و `tarik R2 300000` و `tarik R3 10000` و `setor R9 50000` و `bulan` ←\n\n```\nR1 tarik 160000: ditolak\nR1 tarik 150000: saldo 50000\nR2 tarik 300000: saldo -200000\nR3 tarik 10000: ditolak\nR9 tidak ada\nR1 akhir bulan: saldo 45500\nR2 akhir bulan: saldo -215000\nR3 akhir bulan: saldo 1020000\nTotal saldo: 850500\n```" + W_AR,
         "السطر الأول: n. ثم n سطر `<النوع> <الرقم> <الرصيد>` (النوع `tabungan` أو `giro` أو `deposito`). ثم m و m سطر أوامر.", "أسطر كما في المثال.", "1 ≤ n ≤ 4؛ 1 ≤ m ≤ 12؛ ثلاثة أوامر `bulan` على الأكثر؛ يبدأ حساب التوفير بـ 50000 على الأقل؛ كل المبالغ من مضاعفات 10000 وأقصاها 5000000"))

soal("aset-tiga-tingkat", "sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nfor k in range(n):\n    j = r.choice(['tank', 'truk', 'jet', 'heli'])\n    kode = '%s-%d' % (j[0].upper(), k + 1)\n    if j in ('tank', 'truk'):\n        print(j, kode, r.choice([r.randint(0, 100), r.randint(50, 100), 100]), r.randint(0, 5))\n    else:\n        print(j, kode, r.choice([r.randint(0, 600), r.randint(0, 200), 0]))\n",
     program(r'''
class Aset {
protected:
    string id;

public:
    Aset(const string &i) : id(i) {
    }

    virtual ~Aset() {
    }

    string getId() const {
        return id;
    }

    virtual string jenis() const = 0;
    virtual int kesiapan() const = 0;

    void lapor() const {
        cout << id << " " << jenis() << ": " << kesiapan() << endl;
    }
};

class AsetDarat : public Aset {
protected:
    int bbm;
    int awak;

public:
    AsetDarat(const string &i, int b, int a) : Aset(i), bbm(b), awak(a) {
    }

    virtual int awakPerlu() const = 0;

    int kesiapan() const override {
        int kesiapanAwak = min(100, awak * 100 / awakPerlu());
        return min(bbm, kesiapanAwak);
    }
};

class AsetUdara : public Aset {
protected:
    int jam;

public:
    AsetUdara(const string &i, int j) : Aset(i), jam(j) {
    }

    virtual int batasJam() const = 0;

    int kesiapan() const override {
        return max(0, 100 - jam * 100 / batasJam());
    }
};

class Tank : public AsetDarat {
public:
    Tank(const string &i, int b, int a) : AsetDarat(i, b, a) {
    }

    string jenis() const override {
        return "tank";
    }

    int awakPerlu() const override {
        return 4;
    }
};

class Truk : public AsetDarat {
public:
    Truk(const string &i, int b, int a) : AsetDarat(i, b, a) {
    }

    string jenis() const override {
        return "truk";
    }

    int awakPerlu() const override {
        return 2;
    }
};

class Jet : public AsetUdara {
public:
    Jet(const string &i, int j) : AsetUdara(i, j) {
    }

    string jenis() const override {
        return "jet";
    }

    int batasJam() const override {
        return 200;
    }
};

class Helikopter : public AsetUdara {
public:
    Helikopter(const string &i, int j) : AsetUdara(i, j) {
    }

    string jenis() const override {
        return "helikopter";
    }

    int batasJam() const override {
        return 500;
    }
};

Aset *bacaAset() {
    string jenis, id;
    cin >> jenis >> id;
    if (jenis == "tank" || jenis == "truk") {
        int b, a;
        cin >> b >> a;
        if (jenis == "tank") {
            return new Tank(id, b, a);
        }
        return new Truk(id, b, a);
    }
    int j;
    cin >> j;
    if (jenis == "jet") {
        return new Jet(id, j);
    }
    return new Helikopter(id, j);
}''', r'''    int n;
    cin >> n;
    Aset *daftar[10];
    for (int k = 0; k < n; k++) {
        daftar[k] = bacaAset();
    }
    int jumlah = 0;
    int terbaik = 0;
    for (int k = 0; k < n; k++) {
        daftar[k]->lapor();
        jumlah += daftar[k]->kesiapan();
        if (daftar[k]->kesiapan() > daftar[terbaik]->kesiapan()) {
            terbaik = k;
        }
    }
    cout << "Rata-rata: " << jumlah / n << endl;
    cout << "Paling siap: " << daftar[terbaik]->getId() << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Aset Tiga Tingkat", "Abstraksi bisa bertingkat. `Aset` tidak tahu apa-apa tentang kesiapan; `AsetDarat` dan `AsetUdara` tahu **rumusnya**, tetapi masing-masing masih membutuhkan satu angka dari class di bawahnya — jadi keduanya masih abstrak.\n\n"
         "**`Aset`** (abstrak) — atribut `protected` `string id`; `getId()`; `virtual string jenis() const = 0;`; `virtual int kesiapan() const = 0;`; method biasa `void lapor() const` yang mencetak `<id> <jenis()>: <kesiapan()>`.\n\n"
         "**`AsetDarat`** turunan `Aset` (abstrak) — atribut `bbm` (0–100) dan `awak`; menambah `virtual int awakPerlu() const = 0;`; mengisi `kesiapan()`: yang lebih kecil di antara `bbm` dan kesiapan awak, yaitu `awak × 100 / awakPerlu()` dibatasi paling besar 100.\n\n"
         "**`AsetUdara`** turunan `Aset` (abstrak) — atribut `jam` (jam terbang sejak perawatan); menambah `virtual int batasJam() const = 0;`; mengisi `kesiapan()`: 100 − `jam × 100 / batasJam()`, paling kecil 0.\n\n"
         "Class konkret: `Tank` (`tank`, awak perlu 4) dan `Truk` (`truk`, 2) turunan `AsetDarat`; `Jet` (`jet`, batas 200 jam) dan `Helikopter` (`helikopter`, 500 jam) turunan `AsetUdara`. Semua pembagian bulat.\n\n"
         "Baca n aset ke `Aset *daftar[10]`, panggil `lapor()` untuk tiap aset, lalu cetak `Rata-rata: <jumlah kesiapan / n>` (pembagian bulat) dan `Paling siap: <id>` (bila sama, yang lebih dulu).\n\n"
         "Contoh: `tank T-1 80 3`, `truk T-2 60 2`, `jet J-3 50`, `heli H-4 600` →\n\n```\nT-1 tank: 75\nT-2 truk: 60\nJ-3 jet: 75\nH-4 helikopter: 0\nRata-rata: 52\nPaling siap: T-1\n```" + W_ID,
         "Baris pertama: n. Lalu n baris: `tank <id> <bbm> <awak>`, `truk <id> <bbm> <awak>`, `jet <id> <jam>`, atau `heli <id> <jam>`.", "n baris laporan, lalu `Rata-rata: …` dan `Paling siap: …`.", "1 ≤ n ≤ 8; 0 ≤ bbm ≤ 100; 0 ≤ awak ≤ 5; 0 ≤ jam ≤ 600"),
     en=("Assets on Three Levels", "Abstraction can have levels. `Aset` knows nothing about readiness; `AsetDarat` and `AsetUdara` know the **formula**, but each still needs one number from the class below it — so both are still abstract.\n\n"
         "**`Aset`** (asset, abstract) — `protected` attribute `string id`; `getId()`; `virtual string jenis() const = 0;` (kind); `virtual int kesiapan() const = 0;` (readiness); an ordinary method `void lapor() const` (report) that prints `<id> <jenis()>: <kesiapan()>`.\n\n"
         "**`AsetDarat`** (land asset) derived from `Aset` (abstract) — attributes `bbm` (fuel, 0–100) and `awak` (crew); adds `virtual int awakPerlu() const = 0;` (crew required); implements `kesiapan()`: the smaller of `bbm` and the crew readiness, which is `awak × 100 / awakPerlu()` limited to at most 100.\n\n"
         "**`AsetUdara`** (air asset) derived from `Aset` (abstract) — attribute `jam` (flight hours since maintenance); adds `virtual int batasJam() const = 0;` (hour limit); implements `kesiapan()`: 100 − `jam × 100 / batasJam()`, at least 0.\n\n"
         "Concrete classes: `Tank` (`tank`, crew required 4) and `Truk` (`truk`, 2) derived from `AsetDarat`; `Jet` (`jet`, limit 200 hours) and `Helikopter` (`helikopter`, 500 hours) derived from `AsetUdara`. All divisions are integer divisions.\n\n"
         "Read n assets into `Aset *daftar[10]`, call `lapor()` for each, then print `Rata-rata: <sum of readiness / n>` (average, integer division) and `Paling siap: <id>` (most ready; on a tie the earlier one).\n\n"
         "Example: `tank T-1 80 3`, `truk T-2 60 2`, `jet J-3 50`, `heli H-4 600` →\n\n```\nT-1 tank: 75\nT-2 truk: 60\nJ-3 jet: 75\nH-4 helikopter: 0\nRata-rata: 52\nPaling siap: T-1\n```" + W_EN,
         "First line: n. Then n lines: `tank <id> <bbm> <awak>`, `truk <id> <bbm> <awak>`, `jet <id> <jam>`, or `heli <id> <jam>`.", "n report lines, then `Rata-rata: …` and `Paling siap: …`.", "1 ≤ n ≤ 8; 0 ≤ bbm ≤ 100; 0 ≤ awak ≤ 5; 0 ≤ jam ≤ 600"),
     ar=("أصول على ثلاثة مستويات", "التجريد قد يكون على مستويات. `Aset` لا يعرف شيئًا عن الجاهزية؛ و `AsetDarat` و `AsetUdara` يعرفان **الصيغة**، لكن كلًّا منهما ما زال يحتاج إلى رقم واحد من الصنف الذي تحته — فهما ما زالا مجرّدين.\n\n"
         "**`Aset`** (أصل، مجرّد) — الخاصية المحمية `string id`؛ و `getId()`؛ و `virtual string jenis() const = 0;` (النوع)؛ و `virtual int kesiapan() const = 0;` (الجاهزية)؛ وطريقة عادية `void lapor() const` (التقرير) تطبع `<id> <jenis()>: <kesiapan()>`.\n\n"
         "**`AsetDarat`** (أصل برّي) المشتق من `Aset` (مجرّد) — الخاصيتان `bbm` (الوقود من 0 إلى 100) و `awak` (الطاقم)؛ يضيف `virtual int awakPerlu() const = 0;` (الطاقم المطلوب)؛ ويعرّف `kesiapan()`: الأصغر بين `bbm` وجاهزية الطاقم، وهي `awak × 100 / awakPerlu()` وأقصاها 100.\n\n"
         "**`AsetUdara`** (أصل جوّي) المشتق من `Aset` (مجرّد) — الخاصية `jam` (ساعات الطيران منذ الصيانة)؛ يضيف `virtual int batasJam() const = 0;` (حدّ الساعات)؛ ويعرّف `kesiapan()`: 100 − `jam × 100 / batasJam()` وأدناها 0.\n\n"
         "الأصناف المحدَّدة: `Tank` (`tank`، الطاقم المطلوب 4) و `Truk` (`truk`، 2) المشتقان من `AsetDarat`؛ و `Jet` (`jet`، الحدّ 200 ساعة) و `Helikopter` (`helikopter`، 500 ساعة) المشتقان من `AsetUdara`. كل القسمات صحيحة.\n\n"
         "اقرأ n أصلًا في `Aset *daftar[10]` واستدعِ `lapor()` لكل أصل ثم اطبع `Rata-rata: <مجموع الجاهزية / n>` (المتوسط، قسمة صحيحة) و `Paling siap: <id>` (الأكثر جاهزية؛ وعند التساوي الأسبق).\n\n"
         "مثال: `tank T-1 80 3` و `truk T-2 60 2` و `jet J-3 50` و `heli H-4 600` ←\n\n```\nT-1 tank: 75\nT-2 truk: 60\nJ-3 jet: 75\nH-4 helikopter: 0\nRata-rata: 52\nPaling siap: T-1\n```" + W_AR,
         "السطر الأول: n. ثم n سطر: `tank <id> <bbm> <awak>` أو `truk <id> <bbm> <awak>` أو `jet <id> <jam>` أو `heli <id> <jam>`.", "n سطر تقارير ثم `Rata-rata: …` و `Paling siap: …`.", "1 ≤ n ≤ 8؛ 0 ≤ bbm ≤ 100؛ 0 ≤ awak ≤ 5؛ 0 ≤ jam ≤ 600"))

soal("pintu-putar", "sedang", "trimmed",
     "n = {2: 2}.get(i, r.randint(3, 15))\nprint(n)\nprint(' '.join(r.choice(['koin', 'koin', 'koin', 'koin', 'dorong', 'dorong', 'dorong', 'dorong', 'tendang', 'perbaiki']) for _ in range(n)))\n",
     program(r'''
class Keadaan {
private:
    string nama;

public:
    Keadaan(const string &n) : nama(n) {
    }

    virtual ~Keadaan() {
    }

    string getNama() const {
        return nama;
    }

    virtual Keadaan *terima(const string &peristiwa, int &lewat) = 0;
};

class Terkunci : public Keadaan {
public:
    Terkunci() : Keadaan("Terkunci") {
    }

    Keadaan *terima(const string &peristiwa, int &lewat) override;
};

class Terbuka : public Keadaan {
public:
    Terbuka() : Keadaan("Terbuka") {
    }

    Keadaan *terima(const string &peristiwa, int &lewat) override;
};

class Rusak : public Keadaan {
public:
    Rusak() : Keadaan("Rusak") {
    }

    Keadaan *terima(const string &peristiwa, int &lewat) override;
};

Keadaan *Terkunci::terima(const string &peristiwa, int &) {
    if (peristiwa == "koin") {
        return new Terbuka;
    }
    if (peristiwa == "tendang") {
        return new Rusak;
    }
    return this;
}

Keadaan *Terbuka::terima(const string &peristiwa, int &lewat) {
    if (peristiwa == "dorong") {
        lewat++;
        return new Terkunci;
    }
    if (peristiwa == "tendang") {
        return new Rusak;
    }
    return this;
}

Keadaan *Rusak::terima(const string &peristiwa, int &) {
    if (peristiwa == "perbaiki") {
        return new Terkunci;
    }
    return this;
}''', r'''    int n;
    cin >> n;
    int lewat = 0;
    Keadaan *keadaan = new Terkunci;
    for (int k = 0; k < n; k++) {
        string peristiwa;
        cin >> peristiwa;
        Keadaan *baru = keadaan->terima(peristiwa, lewat);
        if (baru != keadaan) {
            delete keadaan;
            keadaan = baru;
            cout << peristiwa << ": " << keadaan->getNama() << endl;
        } else {
            cout << peristiwa << ": tetap " << keadaan->getNama() << endl;
        }
    }
    cout << "Lewat: " << lewat << endl;
    cout << "Akhir: " << keadaan->getNama() << endl;
    delete keadaan;''', "string"), wajib=W,
     id=("Pintu Putar", "Pintu putar stasiun selalu berada dalam satu **keadaan**, dan setiap keadaan tahu sendiri keadaan apa yang menyusul sebuah peristiwa. `main` hanya memegang satu pointer `Keadaan *` dan tidak pernah bertanya \"sedang dalam keadaan apa\".\n\n"
         "**`Keadaan`** (abstrak) — atribut `private` `string nama`, konstruktor `Keadaan(const string &n)`, `getNama()`, dan\n\n`virtual Keadaan *terima(const string &peristiwa, int &lewat) = 0;`\n\nyang mengembalikan **objek keadaan baru** (`new ...`) bila keadaan berganti, atau `this` bila tetap.\n\n"
         "Turunannya:\n\n- `Terkunci` (nama `Terkunci`) — `koin` → `Terbuka`; `tendang` → `Rusak`; peristiwa lain: tetap;\n- `Terbuka` (nama `Terbuka`) — `dorong` → satu orang lewat (`lewat` bertambah 1) lalu `Terkunci`; `tendang` → `Rusak`; peristiwa lain: tetap;\n- `Rusak` (nama `Rusak`) — `perbaiki` → `Terkunci`; peristiwa lain: tetap.\n\n"
         "Karena ketiga class saling menyebut, deklarasikan dulu semuanya, lalu tulis isi `terima` di luar class (`Keadaan *Terkunci::terima(...) { ... }`).\n\n"
         "Pintu mulai `Terkunci`. Untuk tiap peristiwa panggil `terima`. Bila hasilnya objek lain: `delete` keadaan lama, pakai yang baru, cetak `<peristiwa>: <nama baru>`. Bila sama: cetak `<peristiwa>: tetap <nama>`. Di akhir cetak `Lewat: <banyak orang>` dan `Akhir: <nama keadaan>`.\n\n"
         "Contoh: `dorong koin koin dorong tendang koin perbaiki` →\n\n```\ndorong: tetap Terkunci\nkoin: Terbuka\nkoin: tetap Terbuka\ndorong: Terkunci\ntendang: Rusak\nkoin: tetap Rusak\nperbaiki: Terkunci\nLewat: 1\nAkhir: Terkunci\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n peristiwa (`koin`, `dorong`, `tendang`, `perbaiki`).", "n baris, lalu `Lewat: …` dan `Akhir: …`.", "1 ≤ n ≤ 15"),
     en=("The Turnstile", "A station turnstile is always in one **state**, and each state knows by itself which state follows an event. `main` holds a single `Keadaan *` pointer and never asks \"which state are we in\".\n\n"
         "**`Keadaan`** (state, abstract) — a `private` attribute `string nama`, a constructor `Keadaan(const string &n)`, `getNama()`, and\n\n`virtual Keadaan *terima(const string &peristiwa, int &lewat) = 0;`\n\n(receive an event) which returns a **new state object** (`new ...`) when the state changes, or `this` when it stays.\n\n"
         "Its derived classes:\n\n- `Terkunci` (locked; name `Terkunci`) — `koin` (coin) → `Terbuka`; `tendang` (kick) → `Rusak`; other events: stays;\n- `Terbuka` (open; name `Terbuka`) — `dorong` (push) → one person passes (`lewat` increases by 1) and then `Terkunci`; `tendang` → `Rusak`; other events: stays;\n- `Rusak` (broken; name `Rusak`) — `perbaiki` (repair) → `Terkunci`; other events: stays.\n\n"
         "Because the three classes mention one another, declare them all first, then write the bodies of `terima` outside the classes (`Keadaan *Terkunci::terima(...) { ... }`).\n\n"
         "The turnstile starts `Terkunci`. For each event call `terima`. If the result is a different object: `delete` the old state, use the new one, print `<event>: <new name>`. If it is the same: print `<event>: tetap <name>` (\"tetap\" = stays). At the end print `Lewat: <number of people>` and `Akhir: <name of the state>`.\n\n"
         "Example: `dorong koin koin dorong tendang koin perbaiki` →\n\n```\ndorong: tetap Terkunci\nkoin: Terbuka\nkoin: tetap Terbuka\ndorong: Terkunci\ntendang: Rusak\nkoin: tetap Rusak\nperbaiki: Terkunci\nLewat: 1\nAkhir: Terkunci\n```" + W_EN,
         "First line: n. Second line: n events (`koin`, `dorong`, `tendang`, `perbaiki`).", "n lines, then `Lewat: …` and `Akhir: …`.", "1 ≤ n ≤ 15"),
     ar=("الباب الدوّار", "الباب الدوّار في المحطة يكون دائمًا في **حالة** واحدة، وكل حالة تعرف بنفسها أيّ حالة تلي حدثًا ما. `main` تمسك مؤشرًا واحدًا `Keadaan *` ولا تسأل أبدًا «في أي حالة نحن».\n\n"
         "**`Keadaan`** (حالة، مجرّد) — خاصية `private` هي `string nama`، وبانٍ `Keadaan(const string &n)`، و `getNama()`، و\n\n`virtual Keadaan *terima(const string &peristiwa, int &lewat) = 0;`\n\n(استقبال حدث) تُرجع **كائن حالة جديدًا** (`new ...`) إذا تغيّرت الحالة، أو `this` إذا بقيت.\n\n"
         "مشتقاته:\n\n- `Terkunci` (مقفل؛ الاسم `Terkunci`) — `koin` (عملة) ← `Terbuka`؛ `tendang` (ركلة) ← `Rusak`؛ الأحداث الأخرى: يبقى؛\n- `Terbuka` (مفتوح؛ الاسم `Terbuka`) — `dorong` (دفع) ← يمرّ شخص واحد (يزيد `lewat` بـ 1) ثم `Terkunci`؛ `tendang` ← `Rusak`؛ الأحداث الأخرى: يبقى؛\n- `Rusak` (معطّل؛ الاسم `Rusak`) — `perbaiki` (إصلاح) ← `Terkunci`؛ الأحداث الأخرى: يبقى.\n\n"
         "لأن الأصناف الثلاثة يذكر بعضها بعضًا، صرِّح بها كلها أولًا ثم اكتب أجسام `terima` خارج الأصناف (`Keadaan *Terkunci::terima(...) { ... }`).\n\n"
         "يبدأ الباب `Terkunci`. لكل حدث استدعِ `terima`. إذا كانت النتيجة كائنًا آخر: احذف الحالة القديمة بـ `delete` واستعمل الجديدة واطبع `<الحدث>: <الاسم الجديد>`. وإذا كانت هي نفسها: اطبع `<الحدث>: tetap <الاسم>` (كلمة «tetap» تعني: يبقى). في النهاية اطبع `Lewat: <عدد الأشخاص>` و `Akhir: <اسم الحالة>`.\n\n"
         "مثال: `dorong koin koin dorong tendang koin perbaiki` ←\n\n```\ndorong: tetap Terkunci\nkoin: Terbuka\nkoin: tetap Terbuka\ndorong: Terkunci\ntendang: Rusak\nkoin: tetap Rusak\nperbaiki: Terkunci\nLewat: 1\nAkhir: Terkunci\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n حدثًا (`koin` أو `dorong` أو `tendang` أو `perbaiki`).", "n سطر ثم `Lewat: …` و `Akhir: …`.", "1 ≤ n ≤ 15"))

# ================================= SULIT (4) =================================

soal("mesin-instruksi", "sulit", "trimmed",
     "REG = 'abcd'\ndef acak(n):\n    op = r.choice(['isi', 'isi', 'tambah', 'kurang', 'cetak', 'cetak', 'lompat'])\n    x = r.choice(REG)\n    if op == 'isi':\n        return 'isi %s %d' % (x, r.randint(0, 99))\n    if op == 'tambah':\n        return 'tambah %s %s' % (x, r.choice(REG))\n    if op == 'kurang':\n        return 'kurang %s %d' % (x, r.randint(1, 9))\n    if op == 'cetak':\n        return 'cetak %s' % x\n    return 'lompat %s %d' % (x, r.randint(1, n))\nif i % 3 == 0:\n    baris = ['isi a %d' % r.randint(2, 6), 'isi b %d' % r.randint(1, 9), 'isi c %d' % r.randint(0, 5), 'tambah c b', 'cetak c', 'kurang a 1', 'lompat a 4', 'cetak a']\n    if i % 2 == 0:\n        baris.append('tambah d c')\n        baris.append('cetak d')\nelse:\n    n = {2: 2}.get(i, r.randint(3, 12))\n    baris = [acak(n) for _ in range(n)]\nprint(len(baris))\nprint('\\n'.join(baris))\n",
     program(r'''
class Instruksi {
protected:
    int reg;

public:
    Instruksi(int r) : reg(r) {
    }

    virtual ~Instruksi() {
    }

    virtual int jalankan(long long nilai[], int pc) const = 0;
};

class Isi : public Instruksi {
private:
    int angka;

public:
    Isi(int r, int v) : Instruksi(r), angka(v) {
    }

    int jalankan(long long nilai[], int pc) const override {
        nilai[reg] = angka;
        return pc + 1;
    }
};

class Tambah : public Instruksi {
private:
    int sumber;

public:
    Tambah(int r, int s) : Instruksi(r), sumber(s) {
    }

    int jalankan(long long nilai[], int pc) const override {
        nilai[reg] += nilai[sumber];
        return pc + 1;
    }
};

class Kurang : public Instruksi {
private:
    int angka;

public:
    Kurang(int r, int v) : Instruksi(r), angka(v) {
    }

    int jalankan(long long nilai[], int pc) const override {
        nilai[reg] -= angka;
        return pc + 1;
    }
};

class Cetak : public Instruksi {
public:
    Cetak(int r) : Instruksi(r) {
    }

    int jalankan(long long nilai[], int pc) const override {
        cout << nilai[reg] << endl;
        return pc + 1;
    }
};

class Lompat : public Instruksi {
private:
    int tujuan;

public:
    Lompat(int r, int t) : Instruksi(r), tujuan(t) {
    }

    int jalankan(long long nilai[], int pc) const override {
        if (nilai[reg] != 0) {
            return tujuan;
        }
        return pc + 1;
    }
};

int indeks(const string &nama) {
    return nama[0] - 'a';
}

Instruksi *bacaInstruksi() {
    string op, x;
    cin >> op >> x;
    if (op == "cetak") {
        return new Cetak(indeks(x));
    }
    if (op == "tambah") {
        string y;
        cin >> y;
        return new Tambah(indeks(x), indeks(y));
    }
    int v;
    cin >> v;
    if (op == "isi") {
        return new Isi(indeks(x), v);
    }
    if (op == "kurang") {
        return new Kurang(indeks(x), v);
    }
    return new Lompat(indeks(x), v);
}''', r'''    int n;
    cin >> n;
    Instruksi *daftar[12];
    for (int k = 0; k < n; k++) {
        daftar[k] = bacaInstruksi();
    }
    long long nilai[4] = {0, 0, 0, 0};
    int pc = 1;
    int langkah = 0;
    while (pc <= n) {
        if (langkah == 50) {
            cout << "Batas langkah" << endl;
            break;
        }
        pc = daftar[pc - 1]->jalankan(nilai, pc);
        langkah++;
    }
    cout << "a=" << nilai[0] << " b=" << nilai[1] << " c=" << nilai[2] << " d=" << nilai[3] << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Mesin Instruksi", "Sebuah mesin kecil punya empat register `a`, `b`, `c`, `d` (bertipe `long long`, mula-mula 0) dan sebuah program berisi n instruksi bernomor 1 sampai n. Mesin tidak tahu jenis instruksinya: ia hanya memanggil satu fungsi virtual murni yang menjalankan instruksi dan **mengembalikan nomor instruksi berikutnya**.\n\n"
         "**`Instruksi`** (abstrak) — atribut `protected` `int reg` (indeks register yang dikenai: 0 untuk `a` … 3 untuk `d`), konstruktor `Instruksi(int r)`, destruktor virtual, dan\n\n`virtual int jalankan(long long nilai[], int pc) const = 0;`\n\ndengan `nilai` larik keempat register dan `pc` nomor instruksi ini.\n\n"
         "| class | masukan | yang dilakukan | nilai kembali |\n|---|---|---|---|\n| `Isi` | `isi x v` | register x = v | pc + 1 |\n| `Tambah` | `tambah x y` | register x += register y | pc + 1 |\n| `Kurang` | `kurang x v` | register x −= v | pc + 1 |\n| `Cetak` | `cetak x` | mencetak isi register x pada satu baris | pc + 1 |\n| `Lompat` | `lompat x t` | tidak mengubah apa pun | t bila register x ≠ 0, selain itu pc + 1 |\n\n"
         "Baca program ke `Instruksi *daftar[12]`. Mulai dari `pc = 1`; selama `pc` tidak melebihi n, jalankan instruksi nomor `pc` dan ganti `pc` dengan nilai kembalinya. Bila 50 instruksi sudah dijalankan dan program belum selesai, cetak `Batas langkah` dan berhenti. Di akhir (selesai atau dihentikan) cetak `a=<a> b=<b> c=<c> d=<d>`.\n\n"
         "Contoh: `isi a 3`, `isi b 5`, `tambah c b`, `cetak c`, `kurang a 1`, `lompat a 3` →\n\n```\n5\n10\n15\na=0 b=5 c=15 d=0\n```\n\nProgram `isi a 1`, `lompat a 2` tidak pernah selesai: keluarannya `Batas langkah` lalu `a=1 b=0 c=0 d=0`." + W_ID,
         "Baris pertama: n. Lalu n baris instruksi.", "Keluaran instruksi `cetak`, mungkin `Batas langkah`, lalu satu baris isi register.", "1 ≤ n ≤ 12; x dan y salah satu dari `a`, `b`, `c`, `d`; 0 ≤ v ≤ 99; 1 ≤ t ≤ n"),
     en=("An Instruction Machine", "A small machine has four registers `a`, `b`, `c`, `d` (of type `long long`, initially 0) and a program of n instructions numbered 1 to n. The machine does not know the kinds of instruction: it only calls one pure virtual function that executes the instruction and **returns the number of the next instruction**.\n\n"
         "**`Instruksi`** (instruction, abstract) — a `protected` attribute `int reg` (index of the register acted on: 0 for `a` … 3 for `d`), a constructor `Instruksi(int r)`, a virtual destructor, and\n\n`virtual int jalankan(long long nilai[], int pc) const = 0;`\n\n(execute) where `nilai` is the array of the four registers and `pc` is the number of this instruction.\n\n"
         "| class | input | what it does | return value |\n|---|---|---|---|\n| `Isi` | `isi x v` | register x = v | pc + 1 |\n| `Tambah` | `tambah x y` | register x += register y | pc + 1 |\n| `Kurang` | `kurang x v` | register x −= v | pc + 1 |\n| `Cetak` | `cetak x` | prints register x on one line | pc + 1 |\n| `Lompat` | `lompat x t` | changes nothing | t if register x ≠ 0, otherwise pc + 1 |\n\n"
         "Read the program into `Instruksi *daftar[12]`. Start at `pc = 1`; while `pc` does not exceed n, execute instruction number `pc` and replace `pc` by its return value. If 50 instructions have been executed and the program has not finished, print `Batas langkah` (step limit) and stop. At the end (finished or stopped) print `a=<a> b=<b> c=<c> d=<d>`.\n\n"
         "Example: `isi a 3`, `isi b 5`, `tambah c b`, `cetak c`, `kurang a 1`, `lompat a 3` →\n\n```\n5\n10\n15\na=0 b=5 c=15 d=0\n```\n\nThe program `isi a 1`, `lompat a 2` never finishes: its output is `Batas langkah` and then `a=1 b=0 c=0 d=0`." + W_EN,
         "First line: n. Then n instruction lines.", "The output of the `cetak` instructions, possibly `Batas langkah`, then one line with the registers.", "1 ≤ n ≤ 12; x and y are one of `a`, `b`, `c`, `d`; 0 ≤ v ≤ 99; 1 ≤ t ≤ n"),
     ar=("آلة التعليمات", "آلة صغيرة لها أربعة مسجّلات `a` و `b` و `c` و `d` (من النوع `long long` وقيمتها الابتدائية 0) وبرنامج من n تعليمة مرقّمة من 1 إلى n. الآلة لا تعرف أنواع التعليمات: إنها تستدعي دالة افتراضية بحتة واحدة تنفّذ التعليمة و**تُرجع رقم التعليمة التالية**.\n\n"
         "**`Instruksi`** (تعليمة، مجرّد) — خاصية `protected` هي `int reg` (فهرس المسجّل المقصود: 0 لـ `a` … 3 لـ `d`)، وبانٍ `Instruksi(int r)`، وهادم افتراضي، و\n\n`virtual int jalankan(long long nilai[], int pc) const = 0;`\n\n(نفِّذ) حيث `nilai` مصفوفة المسجّلات الأربعة و `pc` رقم هذه التعليمة.\n\n"
         "| class | المدخل | ما تفعله | القيمة المُرجعة |\n|---|---|---|---|\n| `Isi` | `isi x v` | المسجّل x = v | pc + 1 |\n| `Tambah` | `tambah x y` | المسجّل x += المسجّل y | pc + 1 |\n| `Kurang` | `kurang x v` | المسجّل x −= v | pc + 1 |\n| `Cetak` | `cetak x` | تطبع المسجّل x في سطر | pc + 1 |\n| `Lompat` | `lompat x t` | لا تغيّر شيئًا | t إذا كان المسجّل x ≠ 0 وإلا pc + 1 |\n\n"
         "اقرأ البرنامج في `Instruksi *daftar[12]`. ابدأ من `pc = 1`؛ وما دام `pc` لا يتجاوز n نفِّذ التعليمة رقم `pc` واستبدل بـ `pc` قيمتها المُرجعة. إذا نُفِّذت 50 تعليمة ولم ينتهِ البرنامج فاطبع `Batas langkah` (حدّ الخطوات) وتوقف. في النهاية (انتهى أو أُوقف) اطبع `a=<a> b=<b> c=<c> d=<d>`.\n\n"
         "مثال: `isi a 3` و `isi b 5` و `tambah c b` و `cetak c` و `kurang a 1` و `lompat a 3` ←\n\n```\n5\n10\n15\na=0 b=5 c=15 d=0\n```\n\nالبرنامج `isi a 1` و `lompat a 2` لا ينتهي أبدًا: مخرجه `Batas langkah` ثم `a=1 b=0 c=0 d=0`." + W_AR,
         "السطر الأول: n. ثم n سطر تعليمات.", "مخرجات تعليمات `cetak`، وربما `Batas langkah`، ثم سطر المسجّلات.", "1 ≤ n ≤ 12؛ x و y أحد `a` و `b` و `c` و `d`؛ 0 ≤ v ≤ 99؛ 1 ≤ t ≤ n"))

soal("gaji-berjenjang", "sulit", "trimmed",
     NAMA + "n = {2: 1}.get(i, r.randint(3, 10))\nprint(n)\nmanajer = []\nfor nama in r.sample(NAMA, n):\n    j = r.choice(['manajer', 'manajer', 'staf', 'programmer', 'desainer'])\n    atasan = r.choice(manajer + manajer + ['-']) if manajer else '-'\n    if j in ('manajer', 'staf'):\n        print(j, nama, r.randint(30, 100) * 100000, atasan)\n    else:\n        print(j, nama, r.randint(10, 160), atasan)\n    if j == 'manajer':\n        manajer.append(nama)\n",
     program(r'''
class Pegawai {
protected:
    string nama;

public:
    Pegawai(const string &n) : nama(n) {
    }

    virtual ~Pegawai() {
    }

    string getNama() const {
        return nama;
    }

    virtual string jabatan() const = 0;
    virtual int gaji() const = 0;

    virtual void cetak(int tingkat) const {
        for (int k = 0; k < tingkat; k++) {
            cout << "--";
        }
        cout << nama << " (" << jabatan() << "): " << gaji() << endl;
    }
};

class Staf : public Pegawai {
private:
    int pokok;

public:
    Staf(const string &n, int p) : Pegawai(n), pokok(p) {
    }

    string jabatan() const override {
        return "staf";
    }

    int gaji() const override {
        return pokok;
    }
};

class Lepas : public Pegawai {
protected:
    int jam;

public:
    Lepas(const string &n, int j) : Pegawai(n), jam(j) {
    }

    virtual int tarif() const = 0;

    int gaji() const override {
        return jam * tarif();
    }
};

class Programmer : public Lepas {
public:
    Programmer(const string &n, int j) : Lepas(n, j) {
    }

    string jabatan() const override {
        return "programmer";
    }

    int tarif() const override {
        return 100000;
    }
};

class Desainer : public Lepas {
public:
    Desainer(const string &n, int j) : Lepas(n, j) {
    }

    string jabatan() const override {
        return "desainer";
    }

    int tarif() const override {
        return 80000;
    }
};

class Manajer : public Pegawai {
private:
    int pokok;
    Pegawai *bawahan[10];
    int banyak;

public:
    Manajer(const string &n, int p) : Pegawai(n), pokok(p), banyak(0) {
    }

    void tambah(Pegawai *p) {
        bawahan[banyak] = p;
        banyak++;
    }

    string jabatan() const override {
        return "manajer";
    }

    int gaji() const override {
        int jumlah = 0;
        for (int k = 0; k < banyak; k++) {
            jumlah += bawahan[k]->gaji();
        }
        return pokok + jumlah / 10;
    }

    void cetak(int tingkat) const override {
        Pegawai::cetak(tingkat);
        for (int k = 0; k < banyak; k++) {
            bawahan[k]->cetak(tingkat + 1);
        }
    }
};''', r'''    int n;
    cin >> n;
    Pegawai *semua[10];
    Manajer *manajer[10];
    bool puncak[10];
    for (int k = 0; k < n; k++) {
        string jabatan, nama, atasan;
        int angka;
        cin >> jabatan >> nama >> angka >> atasan;
        manajer[k] = nullptr;
        if (jabatan == "manajer") {
            manajer[k] = new Manajer(nama, angka);
            semua[k] = manajer[k];
        } else if (jabatan == "staf") {
            semua[k] = new Staf(nama, angka);
        } else if (jabatan == "programmer") {
            semua[k] = new Programmer(nama, angka);
        } else {
            semua[k] = new Desainer(nama, angka);
        }
        puncak[k] = atasan == "-";
        for (int j = 0; j < k; j++) {
            if (manajer[j] != nullptr && manajer[j]->getNama() == atasan) {
                manajer[j]->tambah(semua[k]);
            }
        }
    }
    int total = 0;
    for (int k = 0; k < n; k++) {
        if (puncak[k]) {
            semua[k]->cetak(0);
        }
        total += semua[k]->gaji();
    }
    cout << "Total: " << total << endl;
    for (int k = 0; k < n; k++) {
        delete semua[k];
    }''', "string"), wajib=W,
     id=("Gaji Berjenjang", "Sebuah perusahaan punya staf, pekerja lepas, dan manajer. Manajer membawahi pegawai lain — termasuk manajer lain — dan gajinya bergantung pada gaji bawahannya. Manajer hanya mengenal bawahannya sebagai `Pegawai *`.\n\n"
         "**`Pegawai`** (abstrak) — atribut `protected` `string nama`; `getNama()`; `virtual string jabatan() const = 0;`; `virtual int gaji() const = 0;`; dan fungsi virtual **biasa** `virtual void cetak(int tingkat) const` yang mencetak `--` sebanyak `tingkat` kali, lalu `<nama> (<jabatan()>): <gaji()>`.\n\n"
         "**`Staf`** (gaji pokok p) — jabatan `staf`; gaji = p.\n\n"
         "**`Lepas`** turunan `Pegawai`, **masih abstrak** (jam kerja j) — menambah `virtual int tarif() const = 0;` dan mengisi `gaji()` = j × `tarif()`.\n\n"
         "**`Programmer`** (`programmer`, tarif 100000) dan **`Desainer`** (`desainer`, tarif 80000) turunan `Lepas`.\n\n"
         "**`Manajer`** (gaji pokok p) — menyimpan `Pegawai *bawahan[10]` (tidak memilikinya); `void tambah(Pegawai *p)`; jabatan `manajer`; gaji = p + (jumlah gaji bawahan langsungnya) / 10, pembagian bulat; menimpa `cetak`: memanggil `Pegawai::cetak(tingkat)`, lalu `cetak(tingkat + 1)` tiap bawahan menurut urutan ditambahkan.\n\n"
         "Masukan: n baris `<jabatan> <nama> <angka> <atasan>`; angka adalah gaji pokok (staf, manajer) atau jam kerja (programmer, desainer); atasan adalah nama seorang manajer **di baris sebelumnya**, atau `-` bila tidak punya atasan.\n\n"
         "Untuk tiap pegawai tanpa atasan, menurut urutan masukan, panggil `cetak(0)`. Lalu cetak `Total: <jumlah gaji semua pegawai>`. `main` yang menghapus semua objek.\n\n"
         "Contoh: `manajer Andi 8000000 -`, `staf Budi 4000000 Andi`, `manajer Citra 6000000 Andi`, `programmer Dewi 40 Citra`, `desainer Eko 50 -` →\n\n```\nAndi (manajer): 9040000\n--Budi (staf): 4000000\n--Citra (manajer): 6400000\n----Dewi (programmer): 4000000\nEko (desainer): 4000000\nTotal: 27440000\n```" + W_ID,
         "Baris pertama: n. Lalu n baris pegawai.", "Satu baris tiap pegawai, lalu `Total: …`.", "1 ≤ n ≤ 10; nama berbeda-beda; gaji pokok paling besar 10000000; jam kerja 10 sampai 160"),
     en=("Pay Through the Ranks", "A company has staff, freelancers and managers. A manager supervises other employees — including other managers — and the manager's pay depends on the pay of the subordinates. A manager knows the subordinates only as `Pegawai *`.\n\n"
         "**`Pegawai`** (employee, abstract) — `protected` attribute `string nama`; `getNama()`; `virtual string jabatan() const = 0;` (position); `virtual int gaji() const = 0;` (pay); and an **ordinary** virtual function `virtual void cetak(int tingkat) const` that prints `--` `tingkat` times, then `<nama> (<jabatan()>): <gaji()>`.\n\n"
         "**`Staf`** (basic pay p) — position `staf`; pay = p.\n\n"
         "**`Lepas`** (freelancer) derived from `Pegawai`, **still abstract** (hours worked j) — adds `virtual int tarif() const = 0;` (hourly rate) and implements `gaji()` = j × `tarif()`.\n\n"
         "**`Programmer`** (`programmer`, rate 100000) and **`Desainer`** (`desainer`, rate 80000) derived from `Lepas`.\n\n"
         "**`Manajer`** (basic pay p) — keeps `Pegawai *bawahan[10]` (subordinates; it does not own them); `void tambah(Pegawai *p)` (add); position `manajer`; pay = p + (sum of the pay of the direct subordinates) / 10, integer division; overrides `cetak`: calls `Pegawai::cetak(tingkat)`, then `cetak(tingkat + 1)` of each subordinate in the order they were added.\n\n"
         "Input: n lines `<position> <name> <number> <superior>`; the number is the basic pay (staf, manajer) or the hours worked (programmer, desainer); the superior is the name of a manager **on an earlier line**, or `-` when there is none.\n\n"
         "For each employee without a superior, in input order, call `cetak(0)`. Then print `Total: <sum of the pay of all employees>`. `main` deletes all objects.\n\n"
         "Example: `manajer Andi 8000000 -`, `staf Budi 4000000 Andi`, `manajer Citra 6000000 Andi`, `programmer Dewi 40 Citra`, `desainer Eko 50 -` →\n\n```\nAndi (manajer): 9040000\n--Budi (staf): 4000000\n--Citra (manajer): 6400000\n----Dewi (programmer): 4000000\nEko (desainer): 4000000\nTotal: 27440000\n```" + W_EN,
         "First line: n. Then n employee lines.", "One line per employee, then `Total: …`.", "1 ≤ n ≤ 10; all names differ; basic pay at most 10000000; hours worked 10 to 160"),
     ar=("رواتب متدرّجة", "في شركة موظفون ثابتون وعاملون مستقلون ومديرون. المدير يشرف على موظفين آخرين — ومنهم مديرون آخرون — وراتبه يعتمد على رواتب مرؤوسيه. المدير لا يعرف مرؤوسيه إلا بوصفهم `Pegawai *`.\n\n"
         "**`Pegawai`** (موظف، مجرّد) — الخاصية المحمية `string nama`؛ و `getNama()`؛ و `virtual string jabatan() const = 0;` (المنصب)؛ و `virtual int gaji() const = 0;` (الراتب)؛ ودالة افتراضية **عادية** `virtual void cetak(int tingkat) const` تطبع `--` بعدد `tingkat` مرة ثم `<nama> (<jabatan()>): <gaji()>`.\n\n"
         "**`Staf`** (الراتب الأساسي p) — المنصب `staf`؛ الراتب = p.\n\n"
         "**`Lepas`** (مستقل) المشتق من `Pegawai`، **ما زال مجرّدًا** (ساعات العمل j) — يضيف `virtual int tarif() const = 0;` (أجر الساعة) ويعرّف `gaji()` = j × `tarif()`.\n\n"
         "**`Programmer`** (`programmer`، الأجر 100000) و **`Desainer`** (`desainer`، الأجر 80000) المشتقان من `Lepas`.\n\n"
         "**`Manajer`** (الراتب الأساسي p) — يحفظ `Pegawai *bawahan[10]` (المرؤوسون؛ ولا يملكهم)؛ `void tambah(Pegawai *p)` (أضف)؛ المنصب `manajer`؛ الراتب = p + (مجموع رواتب مرؤوسيه المباشرين) / 10 بقسمة صحيحة؛ ويعيد تعريف `cetak`: يستدعي `Pegawai::cetak(tingkat)` ثم `cetak(tingkat + 1)` لكل مرؤوس بترتيب الإضافة.\n\n"
         "المدخل: n سطر `<المنصب> <الاسم> <العدد> <الرئيس>`؛ العدد هو الراتب الأساسي (staf و manajer) أو ساعات العمل (programmer و desainer)؛ والرئيس اسم مدير **في سطر سابق** أو `-` إذا لم يكن له رئيس.\n\n"
         "لكل موظف بلا رئيس، بترتيب المدخل، استدعِ `cetak(0)`. ثم اطبع `Total: <مجموع رواتب كل الموظفين>`. و `main` هي التي تحذف كل الكائنات.\n\n"
         "مثال: `manajer Andi 8000000 -` و `staf Budi 4000000 Andi` و `manajer Citra 6000000 Andi` و `programmer Dewi 40 Citra` و `desainer Eko 50 -` ←\n\n```\nAndi (manajer): 9040000\n--Budi (staf): 4000000\n--Citra (manajer): 6400000\n----Dewi (programmer): 4000000\nEko (desainer): 4000000\nTotal: 27440000\n```" + W_AR,
         "السطر الأول: n. ثم n سطر موظفين.", "سطر لكل موظف ثم `Total: …`.", "1 ≤ n ≤ 10؛ الأسماء مختلفة؛ الراتب الأساسي 10000000 على الأكثر؛ ساعات العمل من 10 إلى 160"))

soal("pertempuran-regu", "sulit", "trimmed",
     SATUAN + "na = {2: 1}.get(i, r.randint(1, 4))\nnb = {2: 1}.get(i, r.randint(1, 4))\nprint(na, nb, r.randint(3, 9))\nfor nama in r.sample(SATUAN, na + nb):\n    print(r.choice(['infanteri', 'penembak', 'artileri']), nama, r.randint(10, 40), r.randint(3, 12))\n",
     program(r'''
class Unit {
protected:
    string nama;
    int hp;
    int kuat;

public:
    Unit(const string &n, int h, int k) : nama(n), hp(h), kuat(k) {
    }

    virtual ~Unit() {
    }

    string getNama() const {
        return nama;
    }

    int getHp() const {
        return hp;
    }

    bool hidup() const {
        return hp > 0;
    }

    void terima(int kerusakan) {
        hp = max(0, hp - kerusakan);
    }

    virtual int kekuatan(int ronde) const = 0;
    virtual int pilihSasaran(Unit *lawan[], int n) const = 0;

    void serang(Unit *lawan[], int n, int ronde) const {
        int kerusakan = kekuatan(ronde);
        if (kerusakan == 0) {
            return;
        }
        Unit *sasaran = lawan[pilihSasaran(lawan, n)];
        sasaran->terima(kerusakan);
        cout << "R" << ronde << " " << nama << " -> " << sasaran->getNama() << ": " << kerusakan
             << ", sisa " << sasaran->getHp() << endl;
        if (!sasaran->hidup()) {
            cout << sasaran->getNama() << " gugur" << endl;
        }
    }
};

class Infanteri : public Unit {
public:
    Infanteri(const string &n, int h, int k) : Unit(n, h, k) {
    }

    int kekuatan(int) const override {
        return kuat;
    }

    int pilihSasaran(Unit *lawan[], int n) const override {
        for (int k = 0; k < n; k++) {
            if (lawan[k]->hidup()) {
                return k;
            }
        }
        return 0;
    }
};

class Penembak : public Unit {
public:
    Penembak(const string &n, int h, int k) : Unit(n, h, k) {
    }

    int kekuatan(int) const override {
        return kuat;
    }

    int pilihSasaran(Unit *lawan[], int n) const override {
        int pilihan = -1;
        for (int k = 0; k < n; k++) {
            if (lawan[k]->hidup() && (pilihan < 0 || lawan[k]->getHp() < lawan[pilihan]->getHp())) {
                pilihan = k;
            }
        }
        return pilihan;
    }
};

class Artileri : public Unit {
public:
    Artileri(const string &n, int h, int k) : Unit(n, h, k) {
    }

    int kekuatan(int ronde) const override {
        if (ronde % 3 == 0) {
            return 2 * kuat;
        }
        return 0;
    }

    int pilihSasaran(Unit *lawan[], int n) const override {
        int pilihan = -1;
        for (int k = 0; k < n; k++) {
            if (lawan[k]->hidup() && (pilihan < 0 || lawan[k]->getHp() > lawan[pilihan]->getHp())) {
                pilihan = k;
            }
        }
        return pilihan;
    }
};

Unit *bacaUnit() {
    string jenis, nama;
    int hp, kuat;
    cin >> jenis >> nama >> hp >> kuat;
    if (jenis == "infanteri") {
        return new Infanteri(nama, hp, kuat);
    }
    if (jenis == "penembak") {
        return new Penembak(nama, hp, kuat);
    }
    return new Artileri(nama, hp, kuat);
}

int hidupRegu(Unit *regu[], int n) {
    int banyak = 0;
    for (int k = 0; k < n; k++) {
        if (regu[k]->hidup()) {
            banyak++;
        }
    }
    return banyak;
}''', r'''    int na, nb, batas;
    cin >> na >> nb >> batas;
    Unit *a[4];
    Unit *b[4];
    for (int k = 0; k < na; k++) {
        a[k] = bacaUnit();
    }
    for (int k = 0; k < nb; k++) {
        b[k] = bacaUnit();
    }
    bool selesai = false;
    for (int ronde = 1; ronde <= batas && !selesai; ronde++) {
        for (int k = 0; k < 4 && !selesai; k++) {
            if (k < na && a[k]->hidup()) {
                a[k]->serang(b, nb, ronde);
                selesai = hidupRegu(b, nb) == 0;
            }
            if (!selesai && k < nb && b[k]->hidup()) {
                b[k]->serang(a, na, ronde);
                selesai = hidupRegu(a, na) == 0;
            }
        }
    }
    if (hidupRegu(b, nb) == 0) {
        cout << "Pemenang: A" << endl;
    } else if (hidupRegu(a, na) == 0) {
        cout << "Pemenang: B" << endl;
    } else {
        cout << "Seri: A " << hidupRegu(a, na) << ", B " << hidupRegu(b, nb) << endl;
    }
    for (int k = 0; k < na; k++) {
        delete a[k];
    }
    for (int k = 0; k < nb; k++) {
        delete b[k];
    }''', "string"), wajib=W,
     id=("Pertempuran Dua Regu", "Dua regu, A dan B, bertempur. Jalannya pertempuran hanya mengenal tipe abstrak `Unit`. Tiap jenis unit menjawab dua hal: **seberapa kuat** serangannya pada ronde ini, dan **siapa** yang dipilihnya sebagai sasaran.\n\n"
         "**`Unit`** (abstrak) — atribut `protected` `string nama`, `int hp`, `int kuat`; `getNama()`, `getHp()`, `bool hidup() const` (hp > 0), `void terima(int kerusakan)` (hp berkurang, paling kecil 0);\n- `virtual int kekuatan(int ronde) const = 0;`\n- `virtual int pilihSasaran(Unit *lawan[], int n) const = 0;` — indeks lawan yang diserang (dijamin ada lawan yang hidup);\n- method biasa `void serang(Unit *lawan[], int n, int ronde) const`: ambil `kekuatan(ronde)`; bila 0, tidak terjadi apa-apa dan tidak ada yang dicetak; bila tidak, sasaran dari `pilihSasaran` menerima kerusakan itu, cetak `R<ronde> <nama> -> <sasaran>: <kerusakan>, sisa <hp sasaran>`, dan bila sasaran tumbang cetak juga `<sasaran> gugur`.\n\n"
         "| class | kekuatan | sasaran (hanya lawan yang masih hidup) |\n|---|---|---|\n| `Infanteri` | kuat | yang paling depan (indeks terkecil) |\n| `Penembak` | kuat | yang hp-nya paling kecil; bila sama, yang lebih depan |\n| `Artileri` | 2 × kuat pada ronde kelipatan 3, selain itu 0 | yang hp-nya paling besar; bila sama, yang lebih depan |\n\n"
         "Masukan: banyak unit regu A, regu B, dan batas ronde; lalu unit-unit A, lalu unit-unit B, masing-masing `<jenis> <nama> <hp> <kuat>`. Simpan di `Unit *a[4]` dan `Unit *b[4]`.\n\n"
         "Tiap ronde 1, 2, …: untuk k = 1, 2, 3, 4 berurutan, unit ke-k regu A menyerang (bila ada dan masih hidup), lalu unit ke-k regu B menyerang (bila ada dan masih hidup). Pertempuran berhenti **seketika** begitu semua unit salah satu regu gugur. Di akhir cetak `Pemenang: A`, `Pemenang: B`, atau — bila batas ronde habis — `Seri: A <unit hidup A>, B <unit hidup B>`.\n\n"
         "Contoh: `2 2 3`; A: `infanteri Alfa 20 5`, `artileri Bravo 10 6`; B: `penembak Elang 12 4`, `infanteri Garuda 8 3` →\n\n```\nR1 Alfa -> Elang: 5, sisa 7\nR1 Elang -> Bravo: 4, sisa 6\nR1 Garuda -> Alfa: 3, sisa 17\nR2 Alfa -> Elang: 5, sisa 2\nR2 Elang -> Bravo: 4, sisa 2\nR2 Garuda -> Alfa: 3, sisa 14\nR3 Alfa -> Elang: 5, sisa 0\nElang gugur\nR3 Bravo -> Garuda: 12, sisa 0\nGaruda gugur\nPemenang: A\n```" + W_ID,
         "Baris pertama: nA, nB, batas ronde. Lalu nA baris unit regu A dan nB baris unit regu B.", "Baris-baris seperti contoh.", "1 ≤ nA, nB ≤ 4; 1 ≤ batas ronde ≤ 9; 10 ≤ hp ≤ 40; 3 ≤ kuat ≤ 12; semua nama berbeda"),
     en=("A Battle of Two Squads", "Two squads, A and B, fight. The course of the battle knows only the abstract type `Unit`. Each kind of unit answers two things: **how strong** its attack is this round, and **whom** it chooses as its target.\n\n"
         "**`Unit`** (abstract) — `protected` attributes `string nama`, `int hp`, `int kuat` (strength); `getNama()`, `getHp()`, `bool hidup() const` (alive: hp > 0), `void terima(int kerusakan)` (take damage: hp decreases, never below 0);\n- `virtual int kekuatan(int ronde) const = 0;` (attack strength in a round)\n- `virtual int pilihSasaran(Unit *lawan[], int n) const = 0;` (choose target) — the index of the enemy attacked (a living enemy is guaranteed to exist);\n- an ordinary method `void serang(Unit *lawan[], int n, int ronde) const` (attack): take `kekuatan(ronde)`; if it is 0, nothing happens and nothing is printed; otherwise the target from `pilihSasaran` takes that damage, print `R<round> <nama> -> <target>: <damage>, sisa <target's hp>`, and if the target is down also print `<target> gugur` (fallen).\n\n"
         "| class | kekuatan | target (living enemies only) |\n|---|---|---|\n| `Infanteri` | kuat | the foremost (smallest index) |\n| `Penembak` (sniper) | kuat | the one with the lowest hp; on a tie the one further in front |\n| `Artileri` | 2 × kuat in rounds that are multiples of 3, otherwise 0 | the one with the highest hp; on a tie the one further in front |\n\n"
         "Input: the number of units of squad A, of squad B, and the round limit; then the units of A, then the units of B, each `<kind> <name> <hp> <kuat>`. Keep them in `Unit *a[4]` and `Unit *b[4]`.\n\n"
         "Each round 1, 2, …: for k = 1, 2, 3, 4 in turn, the k-th unit of squad A attacks (if it exists and is alive), then the k-th unit of squad B attacks (if it exists and is alive). The battle stops **immediately** when all units of one squad have fallen. At the end print `Pemenang: A`, `Pemenang: B` (winner), or — when the round limit is reached — `Seri: A <living units of A>, B <living units of B>` (draw).\n\n"
         "Example: `2 2 3`; A: `infanteri Alfa 20 5`, `artileri Bravo 10 6`; B: `penembak Elang 12 4`, `infanteri Garuda 8 3` →\n\n```\nR1 Alfa -> Elang: 5, sisa 7\nR1 Elang -> Bravo: 4, sisa 6\nR1 Garuda -> Alfa: 3, sisa 17\nR2 Alfa -> Elang: 5, sisa 2\nR2 Elang -> Bravo: 4, sisa 2\nR2 Garuda -> Alfa: 3, sisa 14\nR3 Alfa -> Elang: 5, sisa 0\nElang gugur\nR3 Bravo -> Garuda: 12, sisa 0\nGaruda gugur\nPemenang: A\n```" + W_EN,
         "First line: nA, nB, the round limit. Then nA lines for squad A and nB lines for squad B.", "Lines as in the example.", "1 ≤ nA, nB ≤ 4; 1 ≤ round limit ≤ 9; 10 ≤ hp ≤ 40; 3 ≤ kuat ≤ 12; all names differ"),
     ar=("معركة بين فرقتين", "فرقتان A و B تتقاتلان. مجرى المعركة لا يعرف إلا النوع المجرّد `Unit`. كل نوع من الوحدات يجيب عن أمرين: **ما قوة** هجومه في هذه الجولة، و**مَن** يختاره هدفًا.\n\n"
         "**`Unit`** (وحدة، مجرّد) — الخصائص المحمية `string nama` و `int hp` و `int kuat` (القوة)؛ و `getNama()` و `getHp()` و `bool hidup() const` (حيّ: hp > 0) و `void terima(int kerusakan)` (تلقّي الضرر: تنقص hp ولا تنزل عن 0)؛\n- `virtual int kekuatan(int ronde) const = 0;` (قوة الهجوم في جولة)\n- `virtual int pilihSasaran(Unit *lawan[], int n) const = 0;` (اختيار الهدف) — فهرس العدو المهاجَم (ووجود عدو حيّ مضمون)؛\n- طريقة عادية `void serang(Unit *lawan[], int n, int ronde) const` (هاجِم): خذ `kekuatan(ronde)`؛ إذا كانت 0 فلا يحدث شيء ولا يُطبع شيء؛ وإلا فالهدف الذي تعيده `pilihSasaran` يتلقى ذلك الضرر، واطبع `R<الجولة> <nama> -> <الهدف>: <الضرر>, sisa <hp الهدف>`، وإذا سقط الهدف فاطبع أيضًا `<الهدف> gugur` (سقط).\n\n"
         "| class | kekuatan | الهدف (من الأعداء الأحياء فقط) |\n|---|---|---|\n| `Infanteri` (مشاة) | kuat | الأول (أصغر فهرس) |\n| `Penembak` (قنّاص) | kuat | صاحب أقل hp؛ وعند التساوي الأسبق |\n| `Artileri` (مدفعية) | 2 × kuat في الجولات من مضاعفات 3 وإلا 0 | صاحب أكبر hp؛ وعند التساوي الأسبق |\n\n"
         "المدخل: عدد وحدات الفرقة A وعدد وحدات الفرقة B وحدّ الجولات؛ ثم وحدات A ثم وحدات B، كلٌّ منها `<النوع> <الاسم> <hp> <kuat>`. احفظها في `Unit *a[4]` و `Unit *b[4]`.\n\n"
         "في كل جولة 1 و 2 …: لكل k = 1 ثم 2 ثم 3 ثم 4، تهاجم الوحدة رقم k من الفرقة A (إن وُجدت وكانت حيّة) ثم تهاجم الوحدة رقم k من الفرقة B (إن وُجدت وكانت حيّة). تتوقف المعركة **فورًا** عند سقوط كل وحدات إحدى الفرقتين. في النهاية اطبع `Pemenang: A` أو `Pemenang: B` (الفائز) أو — عند بلوغ حدّ الجولات — `Seri: A <الأحياء من A>, B <الأحياء من B>` (تعادل).\n\n"
         "مثال: `2 2 3`؛ A: `infanteri Alfa 20 5` و `artileri Bravo 10 6`؛ B: `penembak Elang 12 4` و `infanteri Garuda 8 3` ←\n\n```\nR1 Alfa -> Elang: 5, sisa 7\nR1 Elang -> Bravo: 4, sisa 6\nR1 Garuda -> Alfa: 3, sisa 17\nR2 Alfa -> Elang: 5, sisa 2\nR2 Elang -> Bravo: 4, sisa 2\nR2 Garuda -> Alfa: 3, sisa 14\nR3 Alfa -> Elang: 5, sisa 0\nElang gugur\nR3 Bravo -> Garuda: 12, sisa 0\nGaruda gugur\nPemenang: A\n```" + W_AR,
         "السطر الأول: nA و nB وحدّ الجولات. ثم nA سطر للفرقة A و nB سطر للفرقة B.", "أسطر كما في المثال.", "1 ≤ nA, nB ≤ 4؛ 1 ≤ حدّ الجولات ≤ 9؛ 10 ≤ hp ≤ 40؛ 3 ≤ kuat ≤ 12؛ وكل الأسماء مختلفة"))

soal("sewa-kendaraan", "sulit", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 5))\nprint(n)\nfor k in range(n):\n    j = r.choice(['mobil', 'motor', 'sepeda', 'bus'])\n    if j == 'bus':\n        print(j, 'K%d' % (k + 1), r.randint(2, 5) * 10)\n    else:\n        print(j, 'K%d' % (k + 1))\nm = {2: 3}.get(i, r.randint(5, 14))\nfor _ in range(m):\n    x = r.random()\n    kode = 'K%d' % r.choice(list(range(1, n + 1)) * 5 + [9])\n    if x < 0.4:\n        print('sewa', kode, r.randint(1, 7))\n    elif x < 0.85:\n        print('kembali', kode, r.randint(1, 10))\n    else:\n        print('daftar')\nprint('selesai')\n",
     program(r'''
class Kendaraan {
private:
    string kode;
    bool disewa;
    int janji;

public:
    Kendaraan(const string &k) : kode(k), disewa(false), janji(0) {
    }

    virtual ~Kendaraan() {
    }

    string getKode() const {
        return kode;
    }

    bool sedangDisewa() const {
        return disewa;
    }

    virtual string jenis() const = 0;
    virtual int tarif() const = 0;
    virtual int denda(int telat) const = 0;

    void sewa(int hari) {
        disewa = true;
        janji = hari;
    }

    int kembali(int pakai) {
        disewa = false;
        int telat = max(0, pakai - janji);
        return tarif() * pakai + denda(telat);
    }
};

class Mobil : public Kendaraan {
public:
    Mobil(const string &k) : Kendaraan(k) {
    }

    string jenis() const override {
        return "mobil";
    }

    int tarif() const override {
        return 300000;
    }

    int denda(int telat) const override {
        return 100000 * telat;
    }
};

class Motor : public Kendaraan {
public:
    Motor(const string &k) : Kendaraan(k) {
    }

    string jenis() const override {
        return "motor";
    }

    int tarif() const override {
        return 75000;
    }

    int denda(int telat) const override {
        return min(100000, 25000 * telat);
    }
};

class Sepeda : public Kendaraan {
public:
    Sepeda(const string &k) : Kendaraan(k) {
    }

    string jenis() const override {
        return "sepeda";
    }

    int tarif() const override {
        return 20000;
    }

    int denda(int) const override {
        return 0;
    }
};

class Bus : public Kendaraan {
private:
    int kursi;

public:
    Bus(const string &k, int s) : Kendaraan(k), kursi(s) {
    }

    string jenis() const override {
        return "bus";
    }

    int tarif() const override {
        return 500000 + 10000 * kursi;
    }

    int denda(int telat) const override {
        return 2 * tarif() * telat;
    }
};

Kendaraan *bacaKendaraan() {
    string jenis, kode;
    cin >> jenis >> kode;
    if (jenis == "mobil") {
        return new Mobil(kode);
    }
    if (jenis == "motor") {
        return new Motor(kode);
    }
    if (jenis == "sepeda") {
        return new Sepeda(kode);
    }
    int kursi;
    cin >> kursi;
    return new Bus(kode, kursi);
}

Kendaraan *cari(Kendaraan *armada[], int n, const string &kode) {
    for (int k = 0; k < n; k++) {
        if (armada[k]->getKode() == kode) {
            return armada[k];
        }
    }
    return nullptr;
}''', r'''    int n;
    cin >> n;
    Kendaraan *armada[5];
    for (int k = 0; k < n; k++) {
        armada[k] = bacaKendaraan();
    }
    int pendapatan = 0;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "daftar") {
            int tersedia = 0;
            for (int k = 0; k < n; k++) {
                if (!armada[k]->sedangDisewa()) {
                    cout << armada[k]->getKode() << " " << armada[k]->jenis() << " " << armada[k]->tarif() << endl;
                    tersedia++;
                }
            }
            if (tersedia == 0) {
                cout << "Semua disewa" << endl;
            }
            continue;
        }
        string kode;
        int hari;
        cin >> kode >> hari;
        Kendaraan *kendaraan = cari(armada, n, kode);
        if (kendaraan == nullptr) {
            cout << kode << " tidak ada" << endl;
        } else if (perintah == "sewa") {
            if (kendaraan->sedangDisewa()) {
                cout << kode << " sedang disewa" << endl;
            } else {
                kendaraan->sewa(hari);
                cout << kode << " disewa " << hari << " hari" << endl;
            }
        } else if (!kendaraan->sedangDisewa()) {
            cout << kode << " tidak sedang disewa" << endl;
        } else {
            int bayar = kendaraan->kembali(hari);
            pendapatan += bayar;
            cout << kode << " kembali: " << bayar << endl;
        }
    }
    int masih = 0;
    for (int k = 0; k < n; k++) {
        if (armada[k]->sedangDisewa()) {
            masih++;
        }
        delete armada[k];
    }
    cout << "Pendapatan: " << pendapatan << endl;
    cout << "Masih disewa: " << masih << endl;''', "string"), wajib=W,
     id=("Sewa Kendaraan", "Sebuah tempat persewaan mengelola armadanya lewat tipe abstrak `Kendaraan`. Status sewa dan cara menghitung tagihan sama untuk semua kendaraan dan disimpan di class abstrak; tarif dan denda dijawab tiap jenis.\n\n"
         "**`Kendaraan`** (abstrak) — atribut `private` `string kode`, `bool disewa` (mula-mula `false`), `int janji` (lama sewa yang dijanjikan); `getKode()`; `bool sedangDisewa() const`;\n- `virtual string jenis() const = 0;`\n- `virtual int tarif() const = 0;` — per hari;\n- `virtual int denda(int telat) const = 0;` — untuk `telat` hari keterlambatan;\n- `void sewa(int hari)`: tandai disewa dan catat `janji = hari`;\n- `int kembali(int pakai)`: tandai tidak disewa; telat = pakai − janji (paling kecil 0); kembalikan `tarif() × pakai + denda(telat)`.\n\n"
         "| class | jenis | tarif | denda(telat) |\n|---|---|---|---|\n| `Mobil` | `mobil` | 300000 | 100000 × telat |\n| `Motor` | `motor` | 75000 | 25000 × telat, paling besar 100000 |\n| `Sepeda` | `sepeda` | 20000 | 0 |\n| `Bus` (banyak kursi s) | `bus` | 500000 + 10000 × s | 2 × tarif × telat |\n\n"
         "Masukan: n, lalu n kendaraan (`mobil <kode>`, `motor <kode>`, `sepeda <kode>`, `bus <kode> <s>`) ke `Kendaraan *armada[5]`, lalu perintah sampai `selesai`:\n\n- `sewa <kode> <hari>` — `<kode> sedang disewa` bila sedang disewa; selain itu `<kode> disewa <hari> hari`;\n- `kembali <kode> <pakai>` — `<kode> tidak sedang disewa` bila tidak sedang disewa; selain itu `<kode> kembali: <tagihan>`;\n- `daftar` — tiap kendaraan yang **tidak** sedang disewa, menurut urutan armada: `<kode> <jenis> <tarif>`; bila tidak ada: `Semua disewa`.\n\nUntuk `sewa` dan `kembali`, bila kode tidak ada di armada: `<kode> tidak ada`.\n\nDi akhir cetak `Pendapatan: <jumlah semua tagihan>` dan `Masih disewa: <banyak kendaraan yang belum kembali>`.\n\n"
         "Contoh: armada `mobil K1`, `motor K2`, `bus K3 30`; perintah `sewa K1 2`, `sewa K1 3`, `sewa K2 1`, `daftar`, `kembali K1 4`, `kembali K2 9`, `kembali K2 1`, `sewa K9 1`, `sewa K3 2`, `selesai` →\n\n```\nK1 disewa 2 hari\nK1 sedang disewa\nK2 disewa 1 hari\nK3 bus 800000\nK1 kembali: 1400000\nK2 kembali: 775000\nK2 tidak sedang disewa\nK9 tidak ada\nK3 disewa 2 hari\nPendapatan: 2175000\nMasih disewa: 1\n```" + W_ID,
         "Baris pertama: n. Lalu n baris kendaraan. Lalu baris-baris perintah, diakhiri `selesai`.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 5; kode berbeda-beda; paling banyak 14 perintah; 1 ≤ hari ≤ 7; 1 ≤ pakai ≤ 10; 20 ≤ s ≤ 50"),
     en=("Vehicle Rental", "A rental business manages its fleet through the abstract type `Kendaraan`. The rental status and the way a bill is computed are the same for all vehicles and live in the abstract class; the rate and the fine are answered by each kind.\n\n"
         "**`Kendaraan`** (vehicle, abstract) — `private` attributes `string kode` (code), `bool disewa` (rented; initially `false`), `int janji` (the promised number of days); `getKode()`; `bool sedangDisewa() const` (is it rented now);\n- `virtual string jenis() const = 0;` (kind)\n- `virtual int tarif() const = 0;` — rate per day;\n- `virtual int denda(int telat) const = 0;` — fine for `telat` days late;\n- `void sewa(int hari)` (rent): mark as rented and record `janji = hari`;\n- `int kembali(int pakai)` (return after `pakai` days of use): mark as not rented; telat = pakai − janji (at least 0); return `tarif() × pakai + denda(telat)`.\n\n"
         "| class | jenis | tarif | denda(telat) |\n|---|---|---|---|\n| `Mobil` (car) | `mobil` | 300000 | 100000 × telat |\n| `Motor` (motorcycle) | `motor` | 75000 | 25000 × telat, at most 100000 |\n| `Sepeda` (bicycle) | `sepeda` | 20000 | 0 |\n| `Bus` (s seats) | `bus` | 500000 + 10000 × s | 2 × tarif × telat |\n\n"
         "Input: n, then n vehicles (`mobil <code>`, `motor <code>`, `sepeda <code>`, `bus <code> <s>`) into `Kendaraan *armada[5]` (the fleet), then commands until `selesai`:\n\n- `sewa <code> <days>` — `<code> sedang disewa` if it is rented now; otherwise `<code> disewa <days> hari`;\n- `kembali <code> <used>` — `<code> tidak sedang disewa` if it is not rented now; otherwise `<code> kembali: <bill>`;\n- `daftar` (list) — every vehicle that is **not** rented, in fleet order: `<code> <jenis> <tarif>`; if there is none: `Semua disewa` (all rented).\n\nFor `sewa` and `kembali`, if the code is not in the fleet: `<code> tidak ada`.\n\nAt the end print `Pendapatan: <sum of all bills>` (income) and `Masih disewa: <number of vehicles not yet returned>`.\n\n"
         "Example: fleet `mobil K1`, `motor K2`, `bus K3 30`; commands `sewa K1 2`, `sewa K1 3`, `sewa K2 1`, `daftar`, `kembali K1 4`, `kembali K2 9`, `kembali K2 1`, `sewa K9 1`, `sewa K3 2`, `selesai` →\n\n```\nK1 disewa 2 hari\nK1 sedang disewa\nK2 disewa 1 hari\nK3 bus 800000\nK1 kembali: 1400000\nK2 kembali: 775000\nK2 tidak sedang disewa\nK9 tidak ada\nK3 disewa 2 hari\nPendapatan: 2175000\nMasih disewa: 1\n```" + W_EN,
         "First line: n. Then n vehicle lines. Then command lines, ended by `selesai`.", "Lines as in the example.", "1 ≤ n ≤ 5; all codes differ; at most 14 commands; 1 ≤ days ≤ 7; 1 ≤ used ≤ 10; 20 ≤ s ≤ 50"),
     ar=("تأجير المركبات", "مكتب تأجير يدير أسطوله عبر النوع المجرّد `Kendaraan`. حالة التأجير وطريقة حساب الفاتورة واحدة لكل المركبات وتُحفظ في الصنف المجرّد؛ أما الأجرة والغرامة فيجيب عنهما كل نوع.\n\n"
         "**`Kendaraan`** (مركبة، مجرّد) — الخصائص الخاصة `string kode` (الرمز) و `bool disewa` (مؤجَّرة؛ ابتداءً `false`) و `int janji` (عدد الأيام المتفق عليه)؛ و `getKode()`؛ و `bool sedangDisewa() const` (هل هي مؤجَّرة الآن)؛\n- `virtual string jenis() const = 0;` (النوع)\n- `virtual int tarif() const = 0;` — الأجرة اليومية؛\n- `virtual int denda(int telat) const = 0;` — غرامة `telat` يوم تأخير؛\n- `void sewa(int hari)` (تأجير): علِّمها مؤجَّرة وسجِّل `janji = hari`؛\n- `int kembali(int pakai)` (إرجاع بعد `pakai` يوم استعمال): علِّمها غير مؤجَّرة؛ telat = pakai − janji (وأدناه 0)؛ وأرجع `tarif() × pakai + denda(telat)`.\n\n"
         "| class | jenis | tarif | denda(telat) |\n|---|---|---|---|\n| `Mobil` (سيارة) | `mobil` | 300000 | 100000 × telat |\n| `Motor` (دراجة نارية) | `motor` | 75000 | 25000 × telat وأقصاها 100000 |\n| `Sepeda` (دراجة) | `sepeda` | 20000 | 0 |\n| `Bus` (حافلة بـ s مقعدًا) | `bus` | 500000 + 10000 × s | 2 × tarif × telat |\n\n"
         "المدخل: n ثم n مركبة (`mobil <الرمز>` أو `motor <الرمز>` أو `sepeda <الرمز>` أو `bus <الرمز> <s>`) في `Kendaraan *armada[5]` (الأسطول)، ثم أوامر حتى `selesai`:\n\n- `sewa <الرمز> <الأيام>` — `<الرمز> sedang disewa` إذا كانت مؤجَّرة الآن؛ وإلا `<الرمز> disewa <الأيام> hari`؛\n- `kembali <الرمز> <الاستعمال>` — `<الرمز> tidak sedang disewa` إذا لم تكن مؤجَّرة الآن؛ وإلا `<الرمز> kembali: <الفاتورة>`؛\n- `daftar` (قائمة) — كل مركبة **غير** مؤجَّرة بترتيب الأسطول: `<الرمز> <jenis> <tarif>`؛ وإذا لم توجد: `Semua disewa` (كلها مؤجَّرة).\n\nفي `sewa` و `kembali`، إذا لم يكن الرمز في الأسطول: `<الرمز> tidak ada`.\n\nفي النهاية اطبع `Pendapatan: <مجموع كل الفواتير>` (الدخل) و `Masih disewa: <عدد المركبات التي لم تُرجَع>`.\n\n"
         "مثال: الأسطول `mobil K1` و `motor K2` و `bus K3 30`؛ والأوامر `sewa K1 2` و `sewa K1 3` و `sewa K2 1` و `daftar` و `kembali K1 4` و `kembali K2 9` و `kembali K2 1` و `sewa K9 1` و `sewa K3 2` و `selesai` ←\n\n```\nK1 disewa 2 hari\nK1 sedang disewa\nK2 disewa 1 hari\nK3 bus 800000\nK1 kembali: 1400000\nK2 kembali: 775000\nK2 tidak sedang disewa\nK9 tidak ada\nK3 disewa 2 hari\nPendapatan: 2175000\nMasih disewa: 1\n```" + W_AR,
         "السطر الأول: n. ثم n سطر مركبات. ثم أسطر الأوامر وتنتهي بـ `selesai`.", "أسطر كما في المثال.", "1 ≤ n ≤ 5؛ الرموز مختلفة؛ 14 أمرًا على الأكثر؛ 1 ≤ الأيام ≤ 7؛ 1 ≤ الاستعمال ≤ 10؛ 20 ≤ s ≤ 50"))

tulis(__file__, "PBO301", 9, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
