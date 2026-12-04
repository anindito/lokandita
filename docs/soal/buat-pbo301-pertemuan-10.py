#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-10.json.

PBO301 pertemuan 10 — Abstraction bagian 2: Interface, Realization, dan desain
polimorfik. Konsep yang diizinkan di produksi: 21 konsep dasar, MODERN_CPP,
CLASS_OBJECT, CONSTRUCTOR_DESTRUCTOR, COPY_SEMANTICS, ENCAPSULATION,
KOMPOSISI_AGREGASI, INHERITANCE, POLYMORPHISM, ABSTRACT_CLASS, INTERFACE.

Yang BELUM diizinkan dan tidak dipakai solusi referensi: operator overloading
(pertemuan 11), template (pertemuan 12), kontainer / algoritma STL dan smart
pointer (pertemuan 13) — objek disimpan di larik pointer interface dengan
`new` / `delete`; exception (pertemuan 14).

Yang dibuat terlihat di keluaran: fungsi yang hanya mengenal tipe interface;
satu class yang merealisasikan dua atau tiga interface dan dipakai lewat
masing-masing; `delete` lewat pointer interface (destruktor virtual); class
abstrak yang mengisi sebagian interface; `dynamic_cast` dari satu interface ke
interface lain ("apakah objek ini juga bisa X?"); pemisahan interface kecil;
pencatat yang disuntikkan ke layanan dan bisa ditukar; ADT (tumpukan, antrean,
iterator) yang dirumuskan sebagai interface; pola strategi, pengamat, keadaan,
dekorator dan plug-in yang seluruhnya bertumpu pada interface; rekaman gaya
silabus (`IPersistable` / `ISerializable` / `ILoggable` menjadi `ISimpan` /
`ISerial` / `ICatat`, `SoldierRecord` / `WeaponInventory` menjadi
`DataPrajurit` / `GudangSenjata`).

Setiap soal mensyaratkan CLASS_OBJECT, INHERITANCE dan INTERFACE di kode
mahasiswa. Pemeriksaannya: ada class yang semua method-nya virtual murni tanpa
anggota data, dan ada class dengan daftar induk. Apakah class turunan itu
benar-benar mengimplementasikan interface tersebut, dan apakah pemanggilannya
lewat tipe interface, tidak diperiksa judge.

Dilewati dari silabus pertemuan 10 (tidak bisa dinilai dari keluaran): notasi
UML `<<interface>>` / lollipop dan garis realization; perbedaan visual
generalization dan realization; kasus "tidak terkompilasi" (membuat objek dari
interface, lupa mengimplementasikan satu method).

    python3 docs/soal/buat-pbo301-pertemuan-10.py
"""
from bangun import program, soal, tulis

W = ("CLASS_OBJECT", "INHERITANCE", "INTERFACE")
W_ID = "\n\n**Kode harus memuat sebuah interface (class yang semua method-nya virtual murni, tanpa atribut) dan class yang mengimplementasikannya**: keluaran yang benar tanpa itu hanya mendapat setengah nilai."
W_EN = "\n\n**The code must contain an interface (a class whose methods are all pure virtual, with no attribute) and a class that implements it**: correct output without them gets only half the marks."
W_AR = "\n\n**يجب أن يحتوي الكود على واجهة (صنف كل طرائقه افتراضية خالصة وبلا خصائص) وصنف ينفّذها**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط."

NAMA = "NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']\n"
HEWAN = "HEWAN = ['Belang', 'Oyen', 'Hitam', 'Putih', 'Bruno', 'Molly', 'Rex', 'Kopi', 'Kiki', 'Momo', 'Cemong', 'Gembul']\n"
JUDUL = "JUDUL = ['Laskar', 'Bumi', 'Negeri', 'Pulang', 'Hujan', 'Senja', 'Rindu', 'Tempo', 'Bobo', 'Gadis', 'Intisari', 'Trubus']\n"
TUGAS = "TUGAS = ['cadangan', 'kirim', 'unduh', 'cetak', 'pindai', 'arsip', 'salin', 'hapus', 'periksa', 'unggah', 'susun', 'hitung']\n"
BARANG = "BARANG = ['pensil', 'buku', 'tas', 'pulpen', 'penggaris', 'map', 'spidol', 'kertas', 'lem', 'gunting', 'stapler', 'amplop']\n"
PANGKAT = "PANGKAT = ['prada', 'kopral', 'sersan', 'letnan', 'kapten', 'mayor']\n"
SENJATA = "SENJATA = ['senapan', 'pistol', 'granat', 'mortir', 'belati', 'peluru']\n"

# ============================== MUDAH SEKALI (8) ==============================

soal("antarmuka-pertama", "mudah_sekali", "trimmed", JUDUL + "print(['buku', 'majalah'][i % 2], r.choice(JUDUL))\n",
     program(r'''
class ICetak {
public:
    virtual ~ICetak() {
    }

    virtual void cetak() const = 0;
};

class Buku : public ICetak {
private:
    string judul;

public:
    Buku(const string &j) : judul(j) {
    }

    void cetak() const override {
        cout << "Buku: " << judul << endl;
    }
};

class Majalah : public ICetak {
private:
    string judul;

public:
    Majalah(const string &j) : judul(j) {
    }

    void cetak() const override {
        cout << "Majalah: " << judul << endl;
    }
};

void tampilkan(const ICetak &c) {
    c.cetak();
}''', r'''    string jenis, judul;
    cin >> jenis >> judul;
    if (jenis == "buku") {
        Buku b(judul);
        tampilkan(b);
    } else {
        Majalah m(judul);
        tampilkan(m);
    }''', "string"), wajib=W,
     id=("Interface Pertama", "Sebuah **interface** di C++ adalah class yang **semua** method-nya virtual murni (`= 0`), tidak punya atribut, dan punya destruktor virtual. Ia hanya menyatakan *apa* yang bisa dilakukan sebuah objek, bukan *bagaimana*. Namanya biasa diawali huruf `I`.\n\n"
         "Buat interface `ICetak` dengan satu method `virtual void cetak() const = 0` dan destruktor virtual.\n\n"
         "Buat dua class yang mengimplementasikannya, masing-masing dengan atribut `string judul`: `Buku` mencetak `Buku: <judul>` dan `Majalah` mencetak `Majalah: <judul>`.\n\n"
         "Tulis **satu** fungsi `void tampilkan(const ICetak &c)` yang memanggil `c.cetak()`. Baca jenis (`buku` atau `majalah`) dan judul, buat objeknya, lalu kirim ke `tampilkan`.\n\nContoh: `buku Laskar` → `Buku: Laskar`; `majalah Tempo` → `Majalah: Tempo`." + W_ID,
         "Satu baris berisi jenis dan judul.", "Satu baris.", "Jenis `buku` atau `majalah`; judul satu kata."),
     en=("A First Interface", "An **interface** in C++ is a class whose methods are **all** pure virtual (`= 0`), that has no attribute, and that has a virtual destructor. It only states *what* an object can do, not *how*. Its name usually starts with the letter `I`.\n\n"
         "Make an interface `ICetak` (printable) with one method `virtual void cetak() const = 0` and a virtual destructor.\n\n"
         "Make two classes that implement it, each with an attribute `string judul` (title): `Buku` (book) prints `Buku: <title>` and `Majalah` (magazine) prints `Majalah: <title>`.\n\n"
         "Write **one** function `void tampilkan(const ICetak &c)` that calls `c.cetak()`. Read the kind (`buku` or `majalah`) and the title, create the object and pass it to `tampilkan`.\n\nExamples: `buku Laskar` → `Buku: Laskar`; `majalah Tempo` → `Majalah: Tempo`." + W_EN,
         "One line with the kind and the title.", "One line.", "The kind is `buku` or `majalah`; the title is one word."),
     ar=("أول واجهة", "**الواجهة** في ++C صنف **كل** طرائقه افتراضية خالصة (`= 0`)، وليس له خصائص، وله هادم افتراضي. وهي تذكر *ماذا* يستطيع الكائن أن يفعل لا *كيف* يفعله. ويبدأ اسمها عادةً بالحرف `I`.\n\n"
         "أنشئ واجهة `ICetak` (قابل للطباعة) فيها طريقة واحدة `virtual void cetak() const = 0` وهادم افتراضي.\n\n"
         "أنشئ صنفين ينفّذانها، في كلٍّ منهما الخاصية `string judul` (العنوان): `Buku` (كتاب) يطبع `Buku: <العنوان>` و `Majalah` (مجلة) يطبع `Majalah: <العنوان>`.\n\n"
         "اكتب دالة **واحدة** `void tampilkan(const ICetak &c)` تستدعي `c.cetak()`. اقرأ النوع (`buku` أو `majalah`) والعنوان، وأنشئ الكائن ومرِّره إلى `tampilkan`.\n\nأمثلة: `buku Laskar` ← `Buku: Laskar`؛ `majalah Tempo` ← `Majalah: Tempo`." + W_AR,
         "سطر واحد فيه النوع والعنوان.", "سطر واحد.", "النوع `buku` أو `majalah`؛ والعنوان كلمة واحدة."))

soal("suara-berulang", "mudah_sekali", "trimmed", "print(['kucing', 'anjing', 'ayam'][i % 3], {0: 3, 1: 1}.get(i, r.randint(1, 6)) + (r.randint(0, 1) if i < 2 else 0))\n",
     program(r'''
class IBersuara {
public:
    virtual ~IBersuara() {
    }

    virtual string suara() const = 0;
};

class Kucing : public IBersuara {
public:
    string suara() const override {
        return "meong";
    }
};

class Anjing : public IBersuara {
public:
    string suara() const override {
        return "guk";
    }
};

class Ayam : public IBersuara {
public:
    string suara() const override {
        return "kukuruyuk";
    }
};''', r'''    string jenis;
    int n;
    cin >> jenis >> n;
    IBersuara *hewan = nullptr;
    if (jenis == "kucing") {
        hewan = new Kucing;
    } else if (jenis == "anjing") {
        hewan = new Anjing;
    } else {
        hewan = new Ayam;
    }
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << " ";
        }
        cout << hewan->suara();
    }
    cout << endl;
    delete hewan;''', "string"), wajib=W,
     id=("Suara Berulang", "Pointer bertipe interface boleh menunjuk objek class mana pun yang mengimplementasikan interface itu.\n\n"
         "Buat interface `IBersuara` dengan `virtual string suara() const = 0` dan destruktor virtual. Buat tiga class yang mengimplementasikannya: `Kucing` (`meong`), `Anjing` (`guk`), dan `Ayam` (`kukuruyuk`).\n\n"
         "Baca jenis hewan dan bilangan n. Sediakan **satu** variabel `IBersuara *hewan`, isi dengan `new` sesuai jenisnya, cetak `hewan->suara()` sebanyak n kali dalam satu baris dipisah satu spasi, lalu `delete hewan`.\n\nContoh: `kucing 3` → `meong meong meong`; `ayam 1` → `kukuruyuk`." + W_ID,
         "Satu baris: jenis (`kucing`, `anjing`, atau `ayam`) dan n.", "Satu baris berisi n kata.", "1 ≤ n ≤ 7"),
     en=("Repeated Sounds", "A pointer of an interface type may point to an object of any class that implements that interface.\n\n"
         "Make an interface `IBersuara` (can make a sound) with `virtual string suara() const = 0` and a virtual destructor. Make three classes that implement it: `Kucing` (cat, `meong`), `Anjing` (dog, `guk`) and `Ayam` (chicken, `kukuruyuk`).\n\n"
         "Read the kind of animal and a number n. Keep **one** variable `IBersuara *hewan`, fill it with `new` according to the kind, print `hewan->suara()` n times on one line separated by single spaces, then `delete hewan`.\n\nExamples: `kucing 3` → `meong meong meong`; `ayam 1` → `kukuruyuk`." + W_EN,
         "One line: the kind (`kucing`, `anjing` or `ayam`) and n.", "One line with n words.", "1 ≤ n ≤ 7"),
     ar=("أصوات متكررة", "المؤشر من نوع الواجهة يجوز أن يشير إلى كائن من أي صنف ينفّذ تلك الواجهة.\n\n"
         "أنشئ واجهة `IBersuara` (له صوت) فيها `virtual string suara() const = 0` وهادم افتراضي. أنشئ ثلاثة أصناف تنفّذها: `Kucing` (قطة، `meong`) و `Anjing` (كلب، `guk`) و `Ayam` (دجاجة، `kukuruyuk`).\n\n"
         "اقرأ نوع الحيوان وعددًا n. اجعل متغيرًا **واحدًا** `IBersuara *hewan` واملأه بـ `new` بحسب النوع، واطبع `hewan->suara()` n مرة في سطر واحد تفصل بينها مسافة واحدة، ثم `delete hewan`.\n\nأمثلة: `kucing 3` ← `meong meong meong`؛ `ayam 1` ← `kukuruyuk`." + W_AR,
         "سطر واحد: النوع (`kucing` أو `anjing` أو `ayam`) و n.", "سطر واحد فيه n كلمة.", "1 ≤ n ≤ 7"))

soal("luas-dan-keliling", "mudah_sekali", "trimmed", "if i % 2 == 0:\n    print('persegi', r.randint(1, 100))\nelse:\n    print('panjang', r.randint(1, 100), r.randint(1, 100))\n",
     program(r'''
class IBentuk {
public:
    virtual ~IBentuk() {
    }

    virtual int luas() const = 0;
    virtual int keliling() const = 0;
};

class Persegi : public IBentuk {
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

class PersegiPanjang : public IBentuk {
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

void laporkan(const IBentuk &b) {
    cout << "Luas: " << b.luas() << endl;
    cout << "Keliling: " << b.keliling() << endl;
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "persegi") {
        int s;
        cin >> s;
        Persegi p(s);
        laporkan(p);
    } else {
        int p, l;
        cin >> p >> l;
        PersegiPanjang pp(p, l);
        laporkan(pp);
    }''', "string"), wajib=W,
     id=("Luas dan Keliling", "Sebuah interface boleh menuntut lebih dari satu method; class yang mengimplementasikannya wajib menyediakan **semuanya**.\n\n"
         "Buat interface `IBentuk` dengan `virtual int luas() const = 0` dan `virtual int keliling() const = 0`. Buat `Persegi` (atribut `sisi`) dan `PersegiPanjang` (atribut `panjang`, `lebar`) yang mengimplementasikannya.\n\n"
         "Tulis **satu** fungsi `void laporkan(const IBentuk &b)` yang mencetak `Luas: <luas>` lalu `Keliling: <keliling>`. Baca bentuknya, buat objeknya, dan kirim ke `laporkan`.\n\nUntuk `persegi 5`:\n\n```\nLuas: 25\nKeliling: 20\n```\n\nUntuk `panjang 3 4`: luas 12, keliling 14." + W_ID,
         "Satu baris: `persegi <sisi>` atau `panjang <panjang> <lebar>`.", "Dua baris seperti contoh.", "Tiap ukuran antara 1 dan 100"),
     en=("Area and Perimeter", "An interface may demand more than one method; a class that implements it must provide **all** of them.\n\n"
         "Make an interface `IBentuk` (shape) with `virtual int luas() const = 0` (area) and `virtual int keliling() const = 0` (perimeter). Make `Persegi` (square; attribute `sisi`) and `PersegiPanjang` (rectangle; attributes `panjang`, `lebar`) that implement it.\n\n"
         "Write **one** function `void laporkan(const IBentuk &b)` that prints `Luas: <area>` and then `Keliling: <perimeter>`. Read the shape, create the object and pass it to `laporkan`.\n\nFor `persegi 5`:\n\n```\nLuas: 25\nKeliling: 20\n```\n\nFor `panjang 3 4`: area 12, perimeter 14." + W_EN,
         "One line: `persegi <side>` or `panjang <length> <width>`.", "Two lines as in the example.", "Each size is between 1 and 100"),
     ar=("المساحة والمحيط", "يجوز أن تطلب الواجهة أكثر من طريقة؛ والصنف الذي ينفّذها ملزَم بتوفيرها **كلها**.\n\n"
         "أنشئ واجهة `IBentuk` (شكل) فيها `virtual int luas() const = 0` (المساحة) و `virtual int keliling() const = 0` (المحيط). أنشئ `Persegi` (مربع؛ الخاصية `sisi`) و `PersegiPanjang` (مستطيل؛ الخاصيتان `panjang` و `lebar`) ينفّذانها.\n\n"
         "اكتب دالة **واحدة** `void laporkan(const IBentuk &b)` تطبع `Luas: <المساحة>` ثم `Keliling: <المحيط>`. اقرأ الشكل وأنشئ الكائن ومرِّره إلى `laporkan`.\n\nعند `persegi 5`:\n\n```\nLuas: 25\nKeliling: 20\n```\n\nوعند `panjang 3 4`: المساحة 12 والمحيط 14." + W_AR,
         "سطر واحد: `persegi <الضلع>` أو `panjang <الطول> <العرض>`.", "سطران كما في المثال.", "كل قياس بين 1 و 100"))

soal("terbang-dan-berenang", "mudah_sekali", "trimmed", HEWAN + "print(['bebek', 'elang', 'ikan'][i % 3], r.choice(HEWAN))\n",
     program(r'''
class IBisaTerbang {
public:
    virtual ~IBisaTerbang() {
    }

    virtual string terbang() const = 0;
};

class IBisaBerenang {
public:
    virtual ~IBisaBerenang() {
    }

    virtual string berenang() const = 0;
};

class Elang : public IBisaTerbang {
public:
    string terbang() const override {
        return "terbang tinggi";
    }
};

class Ikan : public IBisaBerenang {
public:
    string berenang() const override {
        return "berenang di laut";
    }
};

class Bebek : public IBisaTerbang, public IBisaBerenang {
public:
    string terbang() const override {
        return "terbang rendah";
    }

    string berenang() const override {
        return "berenang di kolam";
    }
};

void terbangkan(const string &nama, const IBisaTerbang &t) {
    cout << nama << " " << t.terbang() << endl;
}

void renangkan(const string &nama, const IBisaBerenang &b) {
    cout << nama << " " << b.berenang() << endl;
}''', r'''    string jenis, nama;
    cin >> jenis >> nama;
    if (jenis == "elang") {
        Elang e;
        terbangkan(nama, e);
    } else if (jenis == "ikan") {
        Ikan k;
        renangkan(nama, k);
    } else {
        Bebek b;
        terbangkan(nama, b);
        renangkan(nama, b);
    }''', "string"), wajib=W,
     id=("Terbang dan Berenang", "Satu class boleh mengimplementasikan **beberapa interface sekaligus**. Objeknya lalu bisa dikirim ke fungsi mana pun yang meminta salah satu interface itu.\n\n"
         "Buat interface `IBisaTerbang` (`virtual string terbang() const = 0`) dan `IBisaBerenang` (`virtual string berenang() const = 0`).\n\n"
         "- `Elang` hanya `IBisaTerbang`: `terbang tinggi`;\n- `Ikan` hanya `IBisaBerenang`: `berenang di laut`;\n- `Bebek` **keduanya**: `terbang rendah` dan `berenang di kolam`.\n\n"
         "Tulis `void terbangkan(const string &nama, const IBisaTerbang &t)` yang mencetak `<nama> <t.terbang()>` dan `void renangkan(const string &nama, const IBisaBerenang &b)` yang mencetak `<nama> <b.berenang()>`.\n\n"
         "Baca jenis dan nama. Elang dikirim ke `terbangkan`, ikan ke `renangkan`, bebek ke `terbangkan` lalu `renangkan`.\n\nUntuk `bebek Donal`:\n\n```\nDonal terbang rendah\nDonal berenang di kolam\n```\n\nUntuk `ikan Nemo`: `Nemo berenang di laut`." + W_ID,
         "Satu baris berisi jenis (`bebek`, `elang`, `ikan`) dan nama.", "Satu atau dua baris.", "Nama satu kata."),
     en=("Flying and Swimming", "One class may implement **several interfaces at once**. Its objects can then be passed to any function that asks for one of those interfaces.\n\n"
         "Make the interfaces `IBisaTerbang` (can fly; `virtual string terbang() const = 0`) and `IBisaBerenang` (can swim; `virtual string berenang() const = 0`).\n\n"
         "- `Elang` (eagle) is only `IBisaTerbang`: `terbang tinggi`;\n- `Ikan` (fish) is only `IBisaBerenang`: `berenang di laut`;\n- `Bebek` (duck) is **both**: `terbang rendah` and `berenang di kolam`.\n\n"
         "Write `void terbangkan(const string &nama, const IBisaTerbang &t)` printing `<name> <t.terbang()>` and `void renangkan(const string &nama, const IBisaBerenang &b)` printing `<name> <b.berenang()>`.\n\n"
         "Read the kind and a name. An eagle is passed to `terbangkan`, a fish to `renangkan`, a duck to `terbangkan` and then `renangkan`.\n\nFor `bebek Donal`:\n\n```\nDonal terbang rendah\nDonal berenang di kolam\n```\n\nFor `ikan Nemo`: `Nemo berenang di laut`." + W_EN,
         "One line with the kind (`bebek`, `elang`, `ikan`) and the name.", "One or two lines.", "The name is one word."),
     ar=("الطيران والسباحة", "يجوز لصنف واحد أن ينفّذ **عدة واجهات معًا**. وعندئذ يمكن تمرير كائناته إلى أي دالة تطلب إحدى تلك الواجهات.\n\n"
         "أنشئ الواجهتين `IBisaTerbang` (يستطيع الطيران؛ `virtual string terbang() const = 0`) و `IBisaBerenang` (يستطيع السباحة؛ `virtual string berenang() const = 0`).\n\n"
         "- `Elang` (نسر) ينفّذ `IBisaTerbang` فقط: `terbang tinggi`؛\n- `Ikan` (سمكة) ينفّذ `IBisaBerenang` فقط: `berenang di laut`؛\n- `Bebek` (بطة) ينفّذ **الاثنتين**: `terbang rendah` و `berenang di kolam`.\n\n"
         "اكتب `void terbangkan(const string &nama, const IBisaTerbang &t)` تطبع `<الاسم> <t.terbang()>` و `void renangkan(const string &nama, const IBisaBerenang &b)` تطبع `<الاسم> <b.berenang()>`.\n\n"
         "اقرأ النوع واسمًا. النسر يُمرَّر إلى `terbangkan`، والسمكة إلى `renangkan`، والبطة إلى `terbangkan` ثم `renangkan`.\n\nعند `bebek Donal`:\n\n```\nDonal terbang rendah\nDonal berenang di kolam\n```\n\nوعند `ikan Nemo`: `Nemo berenang di laut`." + W_AR,
         "سطر واحد فيه النوع (`bebek` أو `elang` أو `ikan`) والاسم.", "سطر أو سطران.", "الاسم كلمة واحدة."))

soal("kontrak-tarif", "mudah_sekali", "trimmed", "print(['ojek', 'taksi', 'bus'][i % 3], {0: 3, 1: 10}.get(i, r.randint(1, 40)) + (r.randint(0, 2) if i < 2 else 0))\n",
     program(r'''
class ITarif {
public:
    virtual ~ITarif() {
    }

    virtual int ongkos(int km) const = 0;
};

class Ojek : public ITarif {
public:
    int ongkos(int km) const override {
        return max(10000, 2500 * km);
    }
};

class Taksi : public ITarif {
public:
    int ongkos(int km) const override {
        return 7000 + 4500 * km;
    }
};

class Bus : public ITarif {
public:
    int ongkos(int km) const override {
        return 5000;
    }
};

void cetakOngkos(const ITarif &t, int km) {
    cout << "Ongkos " << km << " km: " << t.ongkos(km) << endl;
}''', r'''    string jenis;
    int km;
    cin >> jenis >> km;
    if (jenis == "ojek") {
        Ojek o;
        cetakOngkos(o, km);
    } else if (jenis == "taksi") {
        Taksi t;
        cetakOngkos(t, km);
    } else {
        Bus b;
        cetakOngkos(b, km);
    }''', "string", "algorithm"), wajib=W,
     id=("Kontrak Tarif", "Interface adalah **kontrak**: pemakai hanya tahu bahwa ada `ongkos(km)`, penyedia bebas menghitungnya dengan cara apa pun.\n\n"
         "Buat interface `ITarif` dengan `virtual int ongkos(int km) const = 0`. Tiga penyedianya:\n\n- `Ojek`: Rp2.500 per km, paling sedikit Rp10.000;\n- `Taksi`: Rp7.000 ditambah Rp4.500 per km;\n- `Bus`: selalu Rp5.000.\n\n"
         "Tulis **satu** fungsi `void cetakOngkos(const ITarif &t, int km)` yang mencetak `Ongkos <km> km: <ongkos>`. Baca jenis dan jarak, buat objeknya, kirim ke fungsi itu.\n\nContoh: `ojek 3` → `Ongkos 3 km: 10000`; `taksi 10` → `Ongkos 10 km: 52000`; `bus 25` → `Ongkos 25 km: 5000`." + W_ID,
         "Satu baris: jenis (`ojek`, `taksi`, `bus`) dan jarak dalam km.", "Satu baris.", "1 ≤ km ≤ 42"),
     en=("A Fare Contract", "An interface is a **contract**: the user only knows that `ongkos(km)` exists, the provider is free to compute it in any way.\n\n"
         "Make an interface `ITarif` (fare) with `virtual int ongkos(int km) const = 0` (cost). Its three providers:\n\n- `Ojek` (motorcycle taxi): Rp2,500 per km, at least Rp10,000;\n- `Taksi`: Rp7,000 plus Rp4,500 per km;\n- `Bus`: always Rp5,000.\n\n"
         "Write **one** function `void cetakOngkos(const ITarif &t, int km)` that prints `Ongkos <km> km: <cost>`. Read the kind and the distance, create the object, pass it to that function.\n\nExamples: `ojek 3` → `Ongkos 3 km: 10000`; `taksi 10` → `Ongkos 10 km: 52000`; `bus 25` → `Ongkos 25 km: 5000`." + W_EN,
         "One line: the kind (`ojek`, `taksi`, `bus`) and the distance in km.", "One line.", "1 ≤ km ≤ 42"),
     ar=("عقد التعرفة", "الواجهة **عقد**: المستخدِم يعرف فقط أن `ongkos(km)` موجودة، والمزوِّد حرّ في طريقة حسابها.\n\n"
         "أنشئ واجهة `ITarif` (تعرفة) فيها `virtual int ongkos(int km) const = 0` (الأجرة). ومزوِّدوها ثلاثة:\n\n- `Ojek` (دراجة أجرة): 2500 روبية لكل كم، و10000 على الأقل؛\n- `Taksi`: 7000 روبية زائد 4500 لكل كم؛\n- `Bus`: 5000 روبية دائمًا.\n\n"
         "اكتب دالة **واحدة** `void cetakOngkos(const ITarif &t, int km)` تطبع `Ongkos <km> km: <الأجرة>`. اقرأ النوع والمسافة وأنشئ الكائن ومرِّره إلى تلك الدالة.\n\nأمثلة: `ojek 3` ← `Ongkos 3 km: 10000`؛ `taksi 10` ← `Ongkos 10 km: 52000`؛ `bus 25` ← `Ongkos 25 km: 5000`." + W_AR,
         "سطر واحد: النوع (`ojek` أو `taksi` أو `bus`) والمسافة بالكيلومتر.", "سطر واحد.", "1 ≤ km ≤ 42"))

soal("destruktor-antarmuka", "mudah_sekali", "trimmed", BARANG + "print(['senter', 'radio'][i % 2], r.choice(BARANG).capitalize())\n",
     program(r'''
class IAlat {
public:
    virtual ~IAlat() {
    }

    virtual void pakai() const = 0;
};

class Senter : public IAlat {
private:
    string nama;

public:
    Senter(const string &n) : nama(n) {
        cout << "+Senter " << nama << endl;
    }

    ~Senter() override {
        cout << "-Senter " << nama << endl;
    }

    void pakai() const override {
        cout << nama << " menyala" << endl;
    }
};

class Radio : public IAlat {
private:
    string nama;

public:
    Radio(const string &n) : nama(n) {
        cout << "+Radio " << nama << endl;
    }

    ~Radio() override {
        cout << "-Radio " << nama << endl;
    }

    void pakai() const override {
        cout << nama << " berbunyi" << endl;
    }
};''', r'''    string jenis, nama;
    cin >> jenis >> nama;
    IAlat *alat = nullptr;
    if (jenis == "senter") {
        alat = new Senter(nama);
    } else {
        alat = new Radio(nama);
    }
    alat->pakai();
    delete alat;''', "string"), wajib=W,
     id=("Destruktor di Interface", "Interface tidak punya atribut, tetapi tetap perlu **destruktor virtual**. Tanpanya, `delete alat;` dengan `alat` bertipe `IAlat *` tidak menjalankan destruktor class yang mengimplementasikannya.\n\n"
         "Buat interface `IAlat` dengan `virtual ~IAlat() {}` dan `virtual void pakai() const = 0`.\n\n"
         "- `Senter` (atribut `nama`): konstruktor mencetak `+Senter <nama>`, `pakai()` mencetak `<nama> menyala`, destruktor mencetak `-Senter <nama>`;\n- `Radio`: `+Radio <nama>`, `<nama> berbunyi`, `-Radio <nama>`.\n\n"
         "Baca jenis (`senter` atau `radio`) dan nama. Buat objeknya dengan `new`, simpan di `IAlat *alat`, panggil `alat->pakai()`, lalu `delete alat`.\n\nUntuk `senter Kecil`:\n\n```\n+Senter Kecil\nKecil menyala\n-Senter Kecil\n```" + W_ID,
         "Satu baris berisi jenis dan nama.", "Tiga baris seperti contoh.", "Nama satu kata."),
     en=("The Destructor of an Interface", "An interface has no attributes, but it still needs a **virtual destructor**. Without it, `delete alat;` with `alat` of type `IAlat *` does not run the destructor of the implementing class.\n\n"
         "Make an interface `IAlat` (tool) with `virtual ~IAlat() {}` and `virtual void pakai() const = 0` (use).\n\n"
         "- `Senter` (torch; attribute `nama`): the constructor prints `+Senter <name>`, `pakai()` prints `<name> menyala`, the destructor prints `-Senter <name>`;\n- `Radio`: `+Radio <name>`, `<name> berbunyi`, `-Radio <name>`.\n\n"
         "Read the kind (`senter` or `radio`) and a name. Create the object with `new`, keep it in `IAlat *alat`, call `alat->pakai()`, then `delete alat`.\n\nFor `senter Kecil`:\n\n```\n+Senter Kecil\nKecil menyala\n-Senter Kecil\n```" + W_EN,
         "One line with the kind and the name.", "Three lines as in the example.", "The name is one word."),
     ar=("هادم الواجهة", "الواجهة بلا خصائص، لكنها تحتاج مع ذلك إلى **هادم افتراضي**. فبدونه لا ينفّذ `delete alat;` — و `alat` من النوع `IAlat *` — هادم الصنف المنفِّذ.\n\n"
         "أنشئ واجهة `IAlat` (أداة) فيها `virtual ~IAlat() {}` و `virtual void pakai() const = 0` (استعمال).\n\n"
         "- `Senter` (مصباح يدوي؛ الخاصية `nama`): الباني يطبع `+Senter <الاسم>`، و `pakai()` تطبع `<الاسم> menyala`، والهادم يطبع `-Senter <الاسم>`؛\n- `Radio`: `+Radio <الاسم>` و `<الاسم> berbunyi` و `-Radio <الاسم>`.\n\n"
         "اقرأ النوع (`senter` أو `radio`) واسمًا. أنشئ الكائن بـ `new` واحفظه في `IAlat *alat` واستدعِ `alat->pakai()` ثم `delete alat`.\n\nعند `senter Kecil`:\n\n```\n+Senter Kecil\nKecil menyala\n-Senter Kecil\n```" + W_AR,
         "سطر واحد فيه النوع والاسم.", "ثلاثة أسطر كما في المثال.", "الاسم كلمة واحدة."))

soal("aturan-lolos", "mudah_sekali", "trimmed", "print(['genap', 'positif', 'kecil'][i % 3], r.choice([0, 100, 99, -1, 1]) if i in (5, 6, 7) else r.randint(-200, 200))\n",
     program(r'''
class IAturan {
public:
    virtual ~IAturan() {
    }

    virtual bool lolos(int x) const = 0;
};

class Genap : public IAturan {
public:
    bool lolos(int x) const override {
        return x % 2 == 0;
    }
};

class Positif : public IAturan {
public:
    bool lolos(int x) const override {
        return x > 0;
    }
};

class Kecil : public IAturan {
public:
    bool lolos(int x) const override {
        return x < 100;
    }
};

void periksa(const IAturan &a, int x) {
    if (a.lolos(x)) {
        cout << x << " lolos" << endl;
    } else {
        cout << x << " ditolak" << endl;
    }
}''', r'''    string nama;
    int x;
    cin >> nama >> x;
    if (nama == "genap") {
        Genap a;
        periksa(a, x);
    } else if (nama == "positif") {
        Positif a;
        periksa(a, x);
    } else {
        Kecil a;
        periksa(a, x);
    }''', "string"), wajib=W,
     id=("Aturan Lolos", "Buat interface `IAturan` dengan `virtual bool lolos(int x) const = 0`. Tiga aturan mengimplementasikannya:\n\n- `Genap`: lolos bila x genap;\n- `Positif`: lolos bila x > 0;\n- `Kecil`: lolos bila x < 100.\n\n"
         "Tulis **satu** fungsi `void periksa(const IAturan &a, int x)` yang mencetak `<x> lolos` atau `<x> ditolak`. Fungsi itu tidak tahu aturan mana yang diterimanya.\n\n"
         "Baca nama aturan (`genap`, `positif`, `kecil`) dan x.\n\nContoh: `genap 14` → `14 lolos`; `positif -3` → `-3 ditolak`; `kecil 100` → `100 ditolak`." + W_ID,
         "Satu baris: nama aturan dan bilangan bulat x.", "Satu baris.", "−200 ≤ x ≤ 200"),
     en=("Passing a Rule", "Make an interface `IAturan` (rule) with `virtual bool lolos(int x) const = 0` (passes). Three rules implement it:\n\n- `Genap` (even): passes if x is even;\n- `Positif`: passes if x > 0;\n- `Kecil` (small): passes if x < 100.\n\n"
         "Write **one** function `void periksa(const IAturan &a, int x)` that prints `<x> lolos` or `<x> ditolak` (rejected). The function does not know which rule it receives.\n\n"
         "Read the name of the rule (`genap`, `positif`, `kecil`) and x.\n\nExamples: `genap 14` → `14 lolos`; `positif -3` → `-3 ditolak`; `kecil 100` → `100 ditolak`." + W_EN,
         "One line: the name of the rule and an integer x.", "One line.", "−200 ≤ x ≤ 200"),
     ar=("اجتياز القاعدة", "أنشئ واجهة `IAturan` (قاعدة) فيها `virtual bool lolos(int x) const = 0` (يجتاز). تنفّذها ثلاث قواعد:\n\n- `Genap` (زوجي): يجتاز إذا كان x زوجيًا؛\n- `Positif`: يجتاز إذا كان x > 0؛\n- `Kecil` (صغير): يجتاز إذا كان x < 100.\n\n"
         "اكتب دالة **واحدة** `void periksa(const IAturan &a, int x)` تطبع `<x> lolos` أو `<x> ditolak` (مرفوض). الدالة لا تعرف أي قاعدة تستقبل.\n\n"
         "اقرأ اسم القاعدة (`genap` أو `positif` أو `kecil`) و x.\n\nأمثلة: `genap 14` ← `14 lolos`؛ `positif -3` ← `-3 ditolak`؛ `kecil 100` ← `100 ditolak`." + W_AR,
         "سطر واحد: اسم القاعدة وعدد صحيح x.", "سطر واحد.", "−200 ≤ x ≤ 200"))

soal("dua-pencatat", "mudah_sekali", "trimmed", TUGAS + "print(['biasa', 'bintang'][i % 2], r.choice(TUGAS))\n",
     program(r'''
class IPencatat {
public:
    virtual ~IPencatat() {
    }

    virtual void catat(const string &pesan) = 0;
};

class PencatatBiasa : public IPencatat {
public:
    void catat(const string &pesan) override {
        cout << "LOG: " << pesan << endl;
    }
};

class PencatatBintang : public IPencatat {
public:
    void catat(const string &pesan) override {
        cout << "*** " << pesan << " ***" << endl;
    }
};

void kerjakan(IPencatat &p, const string &tugas) {
    p.catat("mulai " + tugas);
    p.catat("selesai " + tugas);
}''', r'''    string jenis, tugas;
    cin >> jenis >> tugas;
    if (jenis == "biasa") {
        PencatatBiasa p;
        kerjakan(p, tugas);
    } else {
        PencatatBintang p;
        kerjakan(p, tugas);
    }''', "string"), wajib=W,
     id=("Dua Pencatat", "Kode yang *memakai* pencatat (logger) tidak perlu tahu ke mana dan bagaimana catatan ditulis; cukup tahu interface-nya.\n\n"
         "Buat interface `IPencatat` dengan `virtual void catat(const string &pesan) = 0`.\n\n- `PencatatBiasa` mencetak `LOG: <pesan>`;\n- `PencatatBintang` mencetak `*** <pesan> ***`.\n\n"
         "Tulis fungsi `void kerjakan(IPencatat &p, const string &tugas)` yang memanggil `p.catat(\"mulai \" + tugas)` lalu `p.catat(\"selesai \" + tugas)`.\n\n"
         "Baca jenis pencatat (`biasa` atau `bintang`) dan nama tugas.\n\nUntuk `biasa cadangan`:\n\n```\nLOG: mulai cadangan\nLOG: selesai cadangan\n```\n\nUntuk `bintang kirim`:\n\n```\n*** mulai kirim ***\n*** selesai kirim ***\n```" + W_ID,
         "Satu baris berisi jenis pencatat dan nama tugas.", "Dua baris seperti contoh.", "Nama tugas satu kata."),
     en=("Two Loggers", "Code that *uses* a logger need not know where and how the log is written; knowing the interface is enough.\n\n"
         "Make an interface `IPencatat` (logger) with `virtual void catat(const string &pesan) = 0` (log a message).\n\n- `PencatatBiasa` (plain) prints `LOG: <message>`;\n- `PencatatBintang` (starred) prints `*** <message> ***`.\n\n"
         "Write a function `void kerjakan(IPencatat &p, const string &tugas)` that calls `p.catat(\"mulai \" + tugas)` and then `p.catat(\"selesai \" + tugas)` (`mulai` = start, `selesai` = done).\n\n"
         "Read the kind of logger (`biasa` or `bintang`) and the name of a task.\n\nFor `biasa cadangan`:\n\n```\nLOG: mulai cadangan\nLOG: selesai cadangan\n```\n\nFor `bintang kirim`:\n\n```\n*** mulai kirim ***\n*** selesai kirim ***\n```" + W_EN,
         "One line with the kind of logger and the name of the task.", "Two lines as in the example.", "The task name is one word."),
     ar=("مسجِّلان", "الكود الذي *يستعمل* المسجِّل (logger) لا يحتاج أن يعرف أين وكيف يُكتب السجل؛ يكفيه أن يعرف الواجهة.\n\n"
         "أنشئ واجهة `IPencatat` (مسجِّل) فيها `virtual void catat(const string &pesan) = 0` (تسجيل رسالة).\n\n- `PencatatBiasa` (عادي) يطبع `LOG: <الرسالة>`؛\n- `PencatatBintang` (بنجوم) يطبع `*** <الرسالة> ***`.\n\n"
         "اكتب دالة `void kerjakan(IPencatat &p, const string &tugas)` تستدعي `p.catat(\"mulai \" + tugas)` ثم `p.catat(\"selesai \" + tugas)` (`mulai` = بدء، `selesai` = انتهاء).\n\n"
         "اقرأ نوع المسجِّل (`biasa` أو `bintang`) واسم مهمة.\n\nعند `biasa cadangan`:\n\n```\nLOG: mulai cadangan\nLOG: selesai cadangan\n```\n\nوعند `bintang kirim`:\n\n```\n*** mulai kirim ***\n*** selesai kirim ***\n```" + W_AR,
         "سطر واحد فيه نوع المسجِّل واسم المهمة.", "سطران كما في المثال.", "اسم المهمة كلمة واحدة."))

# ================================= MUDAH (8) =================================

soal("daftar-bayar", "mudah", "trimmed", NAMA + '''n = {2: 1}.get(i, r.randint(2, 7))
nama = r.sample(NAMA, n)
print(n)
for k in range(n):
    j = r.choice(['tetap', 'harian', 'faktur'])
    if j == 'tetap':
        print(j, nama[k], r.randint(30, 90) * 100000)
    elif j == 'harian':
        print(j, nama[k], r.randint(1, 26), r.randint(8, 20) * 10000)
    else:
        print(j, 'F%02d' % (k + 1), r.randint(1, 9), r.randint(1, 50) * 10000)
''',
     program(r'''
class IDibayar {
public:
    virtual ~IDibayar() {
    }

    virtual string nama() const = 0;
    virtual int bayaran() const = 0;
};

class PegawaiTetap : public IDibayar {
private:
    string namaPegawai;
    int gaji;

public:
    PegawaiTetap(const string &n, int g) : namaPegawai(n), gaji(g) {
    }

    string nama() const override {
        return namaPegawai;
    }

    int bayaran() const override {
        return gaji;
    }
};

class PegawaiHarian : public IDibayar {
private:
    string namaPegawai;
    int hari;
    int upah;

public:
    PegawaiHarian(const string &n, int h, int u) : namaPegawai(n), hari(h), upah(u) {
    }

    string nama() const override {
        return namaPegawai;
    }

    int bayaran() const override {
        return hari * upah;
    }
};

class Faktur : public IDibayar {
private:
    string nomor;
    int jumlah;
    int harga;

public:
    Faktur(const string &no, int j, int h) : nomor(no), jumlah(j), harga(h) {
    }

    string nama() const override {
        return nomor;
    }

    int bayaran() const override {
        return jumlah * harga;
    }
};''', r'''    int n;
    cin >> n;
    IDibayar *daftar[8];
    for (int k = 0; k < n; k++) {
        string jenis, nama;
        cin >> jenis >> nama;
        if (jenis == "tetap") {
            int gaji;
            cin >> gaji;
            daftar[k] = new PegawaiTetap(nama, gaji);
        } else {
            int a, b;
            cin >> a >> b;
            if (jenis == "harian") {
                daftar[k] = new PegawaiHarian(nama, a, b);
            } else {
                daftar[k] = new Faktur(nama, a, b);
            }
        }
    }
    int total = 0;
    for (int k = 0; k < n; k++) {
        cout << daftar[k]->nama() << ": " << daftar[k]->bayaran() << endl;
        total += daftar[k]->bayaran();
    }
    cout << "Total: " << total << endl;
    for (int k = 0; k < n; k++) {
        delete daftar[k];
    }''', "string"), wajib=W,
     id=("Daftar Bayar", "Bagian keuangan harus membayar pegawai **dan** faktur pemasok. Pegawai dan faktur bukan \"sejenis\" — tidak wajar menurunkannya dari satu class induk — tetapi keduanya **bisa dibayar**. Kesamaan kemampuan seperti itu dinyatakan dengan interface.\n\n"
         "Buat interface `IDibayar` dengan `virtual string nama() const = 0` dan `virtual int bayaran() const = 0`. Yang mengimplementasikannya:\n\n"
         "- `PegawaiTetap` (nama, gaji): bayaran = gaji;\n- `PegawaiHarian` (nama, hari kerja, upah per hari): bayaran = hari × upah;\n- `Faktur` (nomor, jumlah barang, harga satuan): `nama()` mengembalikan nomor faktur; bayaran = jumlah × harga.\n\n"
         "Baca n baris: `tetap <nama> <gaji>`, `harian <nama> <hari> <upah>`, atau `faktur <nomor> <jumlah> <harga>`. Simpan semuanya di `IDibayar *daftar[8]`. Cetak `<nama>: <bayaran>` untuk tiap isi menurut urutan masukan, lalu `Total: <jumlah seluruh bayaran>`. Hapus semua objek.\n\n"
         "Contoh: `tetap Andi 5000000`, `harian Budi 20 150000`, `faktur F03 3 250000` →\n\n```\nAndi: 5000000\nBudi: 3000000\nF03: 750000\nTotal: 8750000\n```" + W_ID,
         "Baris pertama: n. Lalu n baris seperti di atas.", "n baris, lalu baris total.", "1 ≤ n ≤ 8; setiap bayaran paling besar 9.000.000"),
     en=("The Payment List", "The finance office has to pay employees **and** supplier invoices. An employee and an invoice are not \"the same kind of thing\" — deriving them from one base class would be unnatural — but both **can be paid**. A shared ability like that is expressed with an interface.\n\n"
         "Make an interface `IDibayar` (payable) with `virtual string nama() const = 0` and `virtual int bayaran() const = 0` (the payment). Its implementers:\n\n"
         "- `PegawaiTetap` (permanent employee; name, salary): payment = salary;\n- `PegawaiHarian` (day labourer; name, days worked, wage per day): payment = days × wage;\n- `Faktur` (invoice; number, quantity, unit price): `nama()` returns the invoice number; payment = quantity × price.\n\n"
         "Read n lines: `tetap <name> <salary>`, `harian <name> <days> <wage>`, or `faktur <number> <quantity> <price>`. Keep all of them in `IDibayar *daftar[8]`. Print `<nama>: <bayaran>` for each entry in input order, then `Total: <sum of all payments>`. Delete all objects.\n\n"
         "Example: `tetap Andi 5000000`, `harian Budi 20 150000`, `faktur F03 3 250000` →\n\n```\nAndi: 5000000\nBudi: 3000000\nF03: 750000\nTotal: 8750000\n```" + W_EN,
         "First line: n. Then n lines as above.", "n lines, then the total line.", "1 ≤ n ≤ 8; each payment is at most 9,000,000"),
     ar=("قائمة المدفوعات", "على قسم المالية أن يدفع للموظفين **و** لفواتير المورّدين. الموظف والفاتورة ليسا \"من نوع واحد\" — واشتقاقهما من صنف أساس واحد غير طبيعي — لكن كليهما **قابل للدفع**. مثل هذه القدرة المشتركة يُعبَّر عنها بواجهة.\n\n"
         "أنشئ واجهة `IDibayar` (قابل للدفع) فيها `virtual string nama() const = 0` و `virtual int bayaran() const = 0` (المبلغ). ومنفّذوها:\n\n"
         "- `PegawaiTetap` (موظف دائم؛ الاسم والراتب): المبلغ = الراتب؛\n- `PegawaiHarian` (عامل يومي؛ الاسم وأيام العمل وأجر اليوم): المبلغ = الأيام × الأجر؛\n- `Faktur` (فاتورة؛ الرقم والكمية وسعر الوحدة): `nama()` تُرجع رقم الفاتورة؛ المبلغ = الكمية × السعر.\n\n"
         "اقرأ n سطرًا: `tetap <الاسم> <الراتب>` أو `harian <الاسم> <الأيام> <الأجر>` أو `faktur <الرقم> <الكمية> <السعر>`. احفظها كلها في `IDibayar *daftar[8]`. اطبع `<nama>: <bayaran>` لكل عنصر بترتيب المدخل، ثم `Total: <مجموع المبالغ>`. احذف كل الكائنات.\n\n"
         "مثال: `tetap Andi 5000000` و `harian Budi 20 150000` و `faktur F03 3 250000` ←\n\n```\nAndi: 5000000\nBudi: 3000000\nF03: 750000\nTotal: 8750000\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا كما سبق.", "n سطرًا ثم سطر المجموع.", "1 ≤ n ≤ 8؛ وكل مبلغ 9000000 على الأكثر"))

soal("kendaraan-amfibi", "mudah", "trimmed", '''KENDARAAN = ['Elang', 'Hiu', 'Badak', 'Paus', 'Kijang', 'Camar', 'Penyu', 'Rusa', 'Lumba', 'Kuda']
n = {2: 1}.get(i, r.randint(2, 7))
nama = r.sample(KENDARAAN, n)
pilihan = {3: ['mobil'], 4: ['kapal'], 5: ['amfibi']}.get(i, ['mobil', 'kapal', 'amfibi'])
print(n)
for k in range(n):
    print(r.choice(pilihan), nama[k])
''',
     program(r'''
class IDarat {
public:
    virtual ~IDarat() {
    }

    virtual string melaju() const = 0;
};

class IAir {
public:
    virtual ~IAir() {
    }

    virtual string berlayar() const = 0;
};

class Mobil : public IDarat {
private:
    string nama;

public:
    Mobil(const string &n) : nama(n) {
    }

    string melaju() const override {
        return nama + " melaju di jalan raya";
    }
};

class Kapal : public IAir {
private:
    string nama;

public:
    Kapal(const string &n) : nama(n) {
    }

    string berlayar() const override {
        return nama + " berlayar di laut";
    }
};

class Amfibi : public IDarat, public IAir {
private:
    string nama;

public:
    Amfibi(const string &n) : nama(n) {
    }

    string melaju() const override {
        return nama + " melaju di pantai";
    }

    string berlayar() const override {
        return nama + " berlayar di rawa";
    }
};''', r'''    int n;
    cin >> n;
    IDarat *darat[8];
    IAir *air[8];
    bool airSaja[8];
    int banyakDarat = 0;
    int banyakAir = 0;
    for (int k = 0; k < n; k++) {
        string jenis, nama;
        cin >> jenis >> nama;
        if (jenis == "mobil") {
            darat[banyakDarat] = new Mobil(nama);
            banyakDarat++;
        } else if (jenis == "kapal") {
            air[banyakAir] = new Kapal(nama);
            airSaja[banyakAir] = true;
            banyakAir++;
        } else {
            Amfibi *a = new Amfibi(nama);
            darat[banyakDarat] = a;
            banyakDarat++;
            air[banyakAir] = a;
            airSaja[banyakAir] = false;
            banyakAir++;
        }
    }
    cout << "Darat: " << banyakDarat << endl;
    for (int k = 0; k < banyakDarat; k++) {
        cout << darat[k]->melaju() << endl;
    }
    cout << "Air: " << banyakAir << endl;
    for (int k = 0; k < banyakAir; k++) {
        cout << air[k]->berlayar() << endl;
    }
    for (int k = 0; k < banyakAir; k++) {
        if (airSaja[k]) {
            delete air[k];
        }
    }
    for (int k = 0; k < banyakDarat; k++) {
        delete darat[k];
    }''', "string"), wajib=W,
     id=("Kendaraan Amfibi", "Objek dari class yang mengimplementasikan dua interface boleh ditunjuk oleh pointer **kedua** tipe interface itu — objeknya tetap satu.\n\n"
         "Buat interface `IDarat` (`virtual string melaju() const = 0`) dan `IAir` (`virtual string berlayar() const = 0`). Setiap class menyimpan `nama`:\n\n"
         "- `Mobil` (`IDarat`): `<nama> melaju di jalan raya`;\n- `Kapal` (`IAir`): `<nama> berlayar di laut`;\n- `Amfibi` (**keduanya**): `<nama> melaju di pantai` dan `<nama> berlayar di rawa`.\n\n"
         "Baca n kendaraan (`mobil <nama>`, `kapal <nama>`, `amfibi <nama>`). Sediakan dua larik: `IDarat *darat[8]` dan `IAir *air[8]`. Mobil masuk ke `darat`, kapal ke `air`, dan **satu** objek amfibi masuk ke **kedua** larik.\n\n"
         "Cetak `Darat: <banyak isi larik darat>` diikuti hasil `melaju()` tiap isinya, lalu `Air: <banyak isi larik air>` diikuti hasil `berlayar()` tiap isinya; urutan mengikuti masukan. Hapus setiap objek tepat satu kali.\n\n"
         "Contoh: `mobil Kijang`, `amfibi Penyu`, `kapal Hiu` →\n\n```\nDarat: 2\nKijang melaju di jalan raya\nPenyu melaju di pantai\nAir: 2\nPenyu berlayar di rawa\nHiu berlayar di laut\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi jenis dan nama.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 8; nama berbeda-beda"),
     en=("Amphibious Vehicles", "An object of a class that implements two interfaces may be pointed to by pointers of **both** interface types — it is still one object.\n\n"
         "Make the interfaces `IDarat` (land; `virtual string melaju() const = 0`, drive) and `IAir` (water; `virtual string berlayar() const = 0`, sail). Every class keeps a `nama`:\n\n"
         "- `Mobil` (car; `IDarat`): `<name> melaju di jalan raya`;\n- `Kapal` (ship; `IAir`): `<name> berlayar di laut`;\n- `Amfibi` (**both**): `<name> melaju di pantai` and `<name> berlayar di rawa`.\n\n"
         "Read n vehicles (`mobil <name>`, `kapal <name>`, `amfibi <name>`). Keep two arrays: `IDarat *darat[8]` and `IAir *air[8]`. A car goes into `darat`, a ship into `air`, and **one** amphibious object goes into **both** arrays.\n\n"
         "Print `Darat: <number of entries in darat>` followed by `melaju()` of each entry, then `Air: <number of entries in air>` followed by `berlayar()` of each entry; the order follows the input. Delete every object exactly once.\n\n"
         "Example: `mobil Kijang`, `amfibi Penyu`, `kapal Hiu` →\n\n```\nDarat: 2\nKijang melaju di jalan raya\nPenyu melaju di pantai\nAir: 2\nPenyu berlayar di rawa\nHiu berlayar di laut\n```" + W_EN,
         "First line: n. Then n lines with the kind and the name.", "Lines as in the example.", "1 ≤ n ≤ 8; all names differ"),
     ar=("مركبات برمائية", "الكائن من صنف ينفّذ واجهتين يجوز أن تشير إليه مؤشرات من نوعَي الواجهتين **كلتيهما** — وهو يبقى كائنًا واحدًا.\n\n"
         "أنشئ الواجهتين `IDarat` (برّ؛ `virtual string melaju() const = 0`، يسير) و `IAir` (ماء؛ `virtual string berlayar() const = 0`، يبحر). وكل صنف يحفظ `nama`:\n\n"
         "- `Mobil` (سيارة؛ `IDarat`): `<الاسم> melaju di jalan raya`؛\n- `Kapal` (سفينة؛ `IAir`): `<الاسم> berlayar di laut`؛\n- `Amfibi` (**الاثنتان**): `<الاسم> melaju di pantai` و `<الاسم> berlayar di rawa`.\n\n"
         "اقرأ n مركبة (`mobil <الاسم>` أو `kapal <الاسم>` أو `amfibi <الاسم>`). اجعل مصفوفتين: `IDarat *darat[8]` و `IAir *air[8]`. السيارة تدخل `darat`، والسفينة تدخل `air`، وكائن برمائي **واحد** يدخل المصفوفتين **كلتيهما**.\n\n"
         "اطبع `Darat: <عدد عناصر darat>` ثم ناتج `melaju()` لكل عنصر، ثم `Air: <عدد عناصر air>` ثم ناتج `berlayar()` لكل عنصر؛ والترتيب يتبع المدخل. احذف كل كائن مرة واحدة بالضبط.\n\n"
         "مثال: `mobil Kijang` و `amfibi Penyu` و `kapal Hiu` ←\n\n```\nDarat: 2\nKijang melaju di jalan raya\nPenyu melaju di pantai\nAir: 2\nPenyu berlayar di rawa\nHiu berlayar di laut\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها النوع والاسم.", "أسطر كما في المثال.", "1 ≤ n ≤ 8؛ والأسماء مختلفة"))

soal("tanya-kemampuan", "mudah", "trimmed", HEWAN + '''n = {2: 1}.get(i, r.randint(2, 8))
nama = r.sample(HEWAN, n)
pilihan = {3: ['kucing'], 4: ['bebek', 'kucing']}.get(i, ['burung', 'ikan', 'bebek', 'kucing'])
print(n)
for k in range(n):
    print(r.choice(pilihan), nama[k])
''',
     program(r'''
class IHewan {
public:
    virtual ~IHewan() {
    }

    virtual string nama() const = 0;
};

class IBisaTerbang {
public:
    virtual ~IBisaTerbang() {
    }

    virtual string terbang() const = 0;
};

class IBisaBerenang {
public:
    virtual ~IBisaBerenang() {
    }

    virtual string berenang() const = 0;
};

class Burung : public IHewan, public IBisaTerbang {
private:
    string namaHewan;

public:
    Burung(const string &n) : namaHewan(n) {
    }

    string nama() const override {
        return namaHewan;
    }

    string terbang() const override {
        return "terbang";
    }
};

class Ikan : public IHewan, public IBisaBerenang {
private:
    string namaHewan;

public:
    Ikan(const string &n) : namaHewan(n) {
    }

    string nama() const override {
        return namaHewan;
    }

    string berenang() const override {
        return "berenang";
    }
};

class Bebek : public IHewan, public IBisaTerbang, public IBisaBerenang {
private:
    string namaHewan;

public:
    Bebek(const string &n) : namaHewan(n) {
    }

    string nama() const override {
        return namaHewan;
    }

    string terbang() const override {
        return "terbang";
    }

    string berenang() const override {
        return "berenang";
    }
};

class Kucing : public IHewan {
private:
    string namaHewan;

public:
    Kucing(const string &n) : namaHewan(n) {
    }

    string nama() const override {
        return namaHewan;
    }
};''', r'''    int n;
    cin >> n;
    IHewan *hewan[8];
    for (int k = 0; k < n; k++) {
        string jenis, nama;
        cin >> jenis >> nama;
        if (jenis == "burung") {
            hewan[k] = new Burung(nama);
        } else if (jenis == "ikan") {
            hewan[k] = new Ikan(nama);
        } else if (jenis == "bebek") {
            hewan[k] = new Bebek(nama);
        } else {
            hewan[k] = new Kucing(nama);
        }
    }
    int banyakTerbang = 0;
    int banyakBerenang = 0;
    for (int k = 0; k < n; k++) {
        string kemampuan = "";
        IBisaTerbang *t = dynamic_cast<IBisaTerbang *>(hewan[k]);
        if (t != nullptr) {
            kemampuan += " " + t->terbang();
            banyakTerbang++;
        }
        IBisaBerenang *b = dynamic_cast<IBisaBerenang *>(hewan[k]);
        if (b != nullptr) {
            kemampuan += " " + b->berenang();
            banyakBerenang++;
        }
        if (kemampuan == "") {
            kemampuan = " -";
        }
        cout << hewan[k]->nama() << ":" << kemampuan << endl;
    }
    cout << "Terbang: " << banyakTerbang << ", berenang: " << banyakBerenang << endl;
    for (int k = 0; k < n; k++) {
        delete hewan[k];
    }''', "string"), wajib=W,
     id=("Tanya Kemampuan", "Dari sebuah pointer `IHewan *` kita bisa bertanya: \"apakah objek ini **juga** mengimplementasikan `IBisaTerbang`?\" dengan `dynamic_cast<IBisaTerbang *>(p)`. Hasilnya `nullptr` bila tidak.\n\n"
         "Buat tiga interface: `IHewan` (`virtual string nama() const = 0`), `IBisaTerbang` (`virtual string terbang() const = 0`), dan `IBisaBerenang` (`virtual string berenang() const = 0`). `terbang()` selalu mengembalikan `terbang`, `berenang()` selalu mengembalikan `berenang`.\n\n"
         "- `Burung`: `IHewan`, `IBisaTerbang`;\n- `Ikan`: `IHewan`, `IBisaBerenang`;\n- `Bebek`: ketiganya;\n- `Kucing`: hanya `IHewan`.\n\n"
         "Baca n hewan (`<jenis> <nama>`) ke `IHewan *hewan[8]`. Untuk tiap hewan cetak `<nama>:` diikuti hasil `terbang()` bila ia bisa terbang, lalu hasil `berenang()` bila ia bisa berenang, masing-masing didahului satu spasi; bila tidak bisa keduanya cetak `<nama>: -`. Di akhir cetak `Terbang: <banyak>, berenang: <banyak>`.\n\n"
         "Contoh: `burung Kiki`, `bebek Momo`, `kucing Oyen`, `ikan Kopi` →\n\n```\nKiki: terbang\nMomo: terbang berenang\nOyen: -\nKopi: berenang\nTerbang: 2, berenang: 2\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi jenis (`burung`, `ikan`, `bebek`, `kucing`) dan nama.", "n baris, lalu satu baris ringkasan.", "1 ≤ n ≤ 8"),
     en=("Asking for Abilities", "From a pointer `IHewan *` we can ask: \"does this object **also** implement `IBisaTerbang`?\" with `dynamic_cast<IBisaTerbang *>(p)`. The result is `nullptr` if it does not.\n\n"
         "Make three interfaces: `IHewan` (animal; `virtual string nama() const = 0`), `IBisaTerbang` (can fly; `virtual string terbang() const = 0`) and `IBisaBerenang` (can swim; `virtual string berenang() const = 0`). `terbang()` always returns `terbang`, `berenang()` always returns `berenang`.\n\n"
         "- `Burung` (bird): `IHewan`, `IBisaTerbang`;\n- `Ikan` (fish): `IHewan`, `IBisaBerenang`;\n- `Bebek` (duck): all three;\n- `Kucing` (cat): only `IHewan`.\n\n"
         "Read n animals (`<kind> <name>`) into `IHewan *hewan[8]`. For each animal print `<name>:` followed by the result of `terbang()` if it can fly, then the result of `berenang()` if it can swim, each preceded by one space; if it can do neither print `<name>: -`. At the end print `Terbang: <count>, berenang: <count>`.\n\n"
         "Example: `burung Kiki`, `bebek Momo`, `kucing Oyen`, `ikan Kopi` →\n\n```\nKiki: terbang\nMomo: terbang berenang\nOyen: -\nKopi: berenang\nTerbang: 2, berenang: 2\n```" + W_EN,
         "First line: n. Then n lines with the kind (`burung`, `ikan`, `bebek`, `kucing`) and the name.", "n lines, then one summary line.", "1 ≤ n ≤ 8"),
     ar=("السؤال عن القدرات", "من مؤشر `IHewan *` نستطيع أن نسأل: \"هل ينفّذ هذا الكائن `IBisaTerbang` **أيضًا**؟\" بـ `dynamic_cast<IBisaTerbang *>(p)`. والنتيجة `nullptr` إن لم يكن.\n\n"
         "أنشئ ثلاث واجهات: `IHewan` (حيوان؛ `virtual string nama() const = 0`) و `IBisaTerbang` (يطير؛ `virtual string terbang() const = 0`) و `IBisaBerenang` (يسبح؛ `virtual string berenang() const = 0`). `terbang()` تُرجع `terbang` دائمًا و `berenang()` تُرجع `berenang` دائمًا.\n\n"
         "- `Burung` (طائر): `IHewan` و `IBisaTerbang`؛\n- `Ikan` (سمكة): `IHewan` و `IBisaBerenang`؛\n- `Bebek` (بطة): الثلاث كلها؛\n- `Kucing` (قطة): `IHewan` فقط.\n\n"
         "اقرأ n حيوانًا (`<النوع> <الاسم>`) إلى `IHewan *hewan[8]`. لكل حيوان اطبع `<الاسم>:` ثم ناتج `terbang()` إن كان يطير، ثم ناتج `berenang()` إن كان يسبح، وقبل كلٍّ منهما مسافة واحدة؛ وإن لم يستطع أيًّا منهما فاطبع `<الاسم>: -`. في النهاية اطبع `Terbang: <العدد>, berenang: <العدد>`.\n\n"
         "مثال: `burung Kiki` و `bebek Momo` و `kucing Oyen` و `ikan Kopi` ←\n\n```\nKiki: terbang\nMomo: terbang berenang\nOyen: -\nKopi: berenang\nTerbang: 2, berenang: 2\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها النوع (`burung` أو `ikan` أو `bebek` أو `kucing`) والاسم.", "n سطرًا ثم سطر ملخص.", "1 ≤ n ≤ 8"))

soal("abstrak-di-tengah", "mudah", "trimmed", HEWAN + '''n = {2: 1}.get(i, r.randint(2, 7))
nama = r.sample(HEWAN, n)
print(n)
for k in range(n):
    print(r.choice(['kucing', 'sapi', 'kambing']), nama[k])
''',
     program(r'''
class IHewan {
public:
    virtual ~IHewan() {
    }

    virtual string nama() const = 0;
    virtual string suara() const = 0;
};

class HewanDasar : public IHewan {
private:
    string namaHewan;

public:
    HewanDasar(const string &n) : namaHewan(n) {
    }

    string nama() const override {
        return namaHewan;
    }
};

class Kucing : public HewanDasar {
public:
    Kucing(const string &n) : HewanDasar(n) {
    }

    string suara() const override {
        return "meong";
    }
};

class Sapi : public HewanDasar {
public:
    Sapi(const string &n) : HewanDasar(n) {
    }

    string suara() const override {
        return "moo";
    }
};

class Kambing : public HewanDasar {
public:
    Kambing(const string &n) : HewanDasar(n) {
    }

    string suara() const override {
        return "mbek";
    }
};

void kenalkan(const IHewan &h) {
    cout << h.nama() << " bersuara " << h.suara() << endl;
}''', r'''    int n;
    cin >> n;
    IHewan *hewan[8];
    for (int k = 0; k < n; k++) {
        string jenis, nama;
        cin >> jenis >> nama;
        if (jenis == "kucing") {
            hewan[k] = new Kucing(nama);
        } else if (jenis == "sapi") {
            hewan[k] = new Sapi(nama);
        } else {
            hewan[k] = new Kambing(nama);
        }
    }
    for (int k = 0; k < n; k++) {
        kenalkan(*hewan[k]);
    }
    for (int k = 0; k < n; k++) {
        delete hewan[k];
    }''', "string"), wajib=W,
     id=("Class Abstrak di Tengah", "**Interface** tidak punya atribut dan tidak punya isi method. **Class abstrak biasa** boleh punya keduanya. Keduanya sering dipakai bersama: interface menyatakan kontrak, class abstrak mengisi bagian yang sama untuk semua turunan dan membiarkan sisanya tetap virtual murni.\n\n"
         "- Interface `IHewan`: `virtual string nama() const = 0` dan `virtual string suara() const = 0`.\n"
         "- Class abstrak `HewanDasar : public IHewan`: menyimpan atribut `private` `string namaHewan`, punya konstruktor `HewanDasar(const string &n)`, dan mengimplementasikan **hanya** `nama()`. Karena `suara()` belum diisi, `HewanDasar` masih abstrak.\n"
         "- `Kucing`, `Sapi`, `Kambing` turunan `HewanDasar`: masing-masing hanya mengisi `suara()` — `meong`, `moo`, `mbek`.\n\n"
         "Tulis `void kenalkan(const IHewan &h)` yang mencetak `<nama> bersuara <suara>`. Baca n hewan (`<jenis> <nama>`) ke `IHewan *hewan[8]`, lalu kirim tiap hewan ke `kenalkan`.\n\nContoh: `kucing Oyen`, `sapi Bruno` →\n\n```\nOyen bersuara meong\nBruno bersuara moo\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi jenis (`kucing`, `sapi`, `kambing`) dan nama.", "n baris.", "1 ≤ n ≤ 8"),
     en=("An Abstract Class in the Middle", "An **interface** has no attributes and no method bodies. An **ordinary abstract class** may have both. They are often used together: the interface states the contract, the abstract class fills in the part that is the same for all derived classes and leaves the rest pure virtual.\n\n"
         "- Interface `IHewan` (animal): `virtual string nama() const = 0` and `virtual string suara() const = 0` (sound).\n"
         "- Abstract class `HewanDasar : public IHewan` (base animal): keeps a `private` attribute `string namaHewan`, has a constructor `HewanDasar(const string &n)`, and implements **only** `nama()`. Because `suara()` is not filled in yet, `HewanDasar` is still abstract.\n"
         "- `Kucing` (cat), `Sapi` (cow), `Kambing` (goat) derive from `HewanDasar`: each fills in only `suara()` — `meong`, `moo`, `mbek`.\n\n"
         "Write `void kenalkan(const IHewan &h)` that prints `<nama> bersuara <suara>`. Read n animals (`<kind> <name>`) into `IHewan *hewan[8]`, then pass each animal to `kenalkan`.\n\nExample: `kucing Oyen`, `sapi Bruno` →\n\n```\nOyen bersuara meong\nBruno bersuara moo\n```" + W_EN,
         "First line: n. Then n lines with the kind (`kucing`, `sapi`, `kambing`) and the name.", "n lines.", "1 ≤ n ≤ 8"),
     ar=("صنف مجرد في الوسط", "**الواجهة** بلا خصائص وبلا أجسام طرائق. و**الصنف المجرد العادي** يجوز أن يكون له كلاهما. وكثيرًا ما يُستعملان معًا: الواجهة تذكر العقد، والصنف المجرد يملأ الجزء المشترك بين كل المشتقات ويترك الباقي افتراضيًا خالصًا.\n\n"
         "- الواجهة `IHewan` (حيوان): `virtual string nama() const = 0` و `virtual string suara() const = 0` (الصوت).\n"
         "- الصنف المجرد `HewanDasar : public IHewan` (حيوان أساسي): يحفظ الخاصية الخاصة `string namaHewan`، وله الباني `HewanDasar(const string &n)`، وينفّذ `nama()` **فقط**. ولأن `suara()` لم تُملأ بعد يبقى `HewanDasar` مجردًا.\n"
         "- `Kucing` (قطة) و `Sapi` (بقرة) و `Kambing` (ماعز) مشتقة من `HewanDasar`: كلٌّ منها يملأ `suara()` فقط — `meong` و `moo` و `mbek`.\n\n"
         "اكتب `void kenalkan(const IHewan &h)` تطبع `<nama> bersuara <suara>`. اقرأ n حيوانًا (`<النوع> <الاسم>`) إلى `IHewan *hewan[8]` ثم مرِّر كل حيوان إلى `kenalkan`.\n\nمثال: `kucing Oyen` و `sapi Bruno` ←\n\n```\nOyen bersuara meong\nBruno bersuara moo\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها النوع (`kucing` أو `sapi` أو `kambing`) والاسم.", "n سطرًا.", "1 ≤ n ≤ 8"))

soal("kasir-pencatat", "mudah", "trimmed", BARANG + '''n = {2: 1}.get(i, r.randint(2, 6))
print(['layar', 'senyap'][i % 2], n)
for b in r.sample(BARANG, n):
    print(b, r.randint(1, 60) * 500)
''',
     program(r'''
class IPencatat {
public:
    virtual ~IPencatat() {
    }

    virtual void catat(const string &pesan) = 0;
    virtual int banyak() const = 0;
};

class PencatatLayar : public IPencatat {
private:
    int jumlah;

public:
    PencatatLayar() : jumlah(0) {
    }

    void catat(const string &pesan) override {
        cout << "[catat] " << pesan << endl;
        jumlah++;
    }

    int banyak() const override {
        return jumlah;
    }
};

class PencatatSenyap : public IPencatat {
private:
    int jumlah;

public:
    PencatatSenyap() : jumlah(0) {
    }

    void catat(const string &pesan) override {
        jumlah++;
    }

    int banyak() const override {
        return jumlah;
    }
};

class Kasir {
private:
    IPencatat *pencatat;
    int total;

public:
    Kasir(IPencatat *p) : pencatat(p), total(0) {
    }

    void jual(const string &barang, int harga) {
        total += harga;
        pencatat->catat("jual " + barang + " " + to_string(harga));
    }

    int getTotal() const {
        return total;
    }
};''', r'''    string mode;
    int n;
    cin >> mode >> n;
    IPencatat *pencatat = nullptr;
    if (mode == "layar") {
        pencatat = new PencatatLayar;
    } else {
        pencatat = new PencatatSenyap;
    }
    Kasir kasir(pencatat);
    for (int k = 0; k < n; k++) {
        string barang;
        int harga;
        cin >> barang >> harga;
        kasir.jual(barang, harga);
    }
    cout << "Total: " << kasir.getTotal() << endl;
    cout << "Catatan: " << pencatat->banyak() << endl;
    delete pencatat;''', "string"), wajib=W,
     id=("Kasir dan Pencatatnya", "Class `Kasir` perlu mencatat setiap penjualan, tetapi tidak boleh bergantung pada satu cara mencatat. Ia hanya memegang sebuah `IPencatat *` yang **diberikan dari luar** lewat konstruktor; siapa pun boleh memberinya pencatat jenis apa saja.\n\n"
         "Interface `IPencatat`: `virtual void catat(const string &pesan) = 0` dan `virtual int banyak() const = 0` (banyak pesan yang sudah dicatat).\n\n"
         "- `PencatatLayar`: mencetak `[catat] <pesan>` dan menghitungnya;\n- `PencatatSenyap`: tidak mencetak apa-apa, hanya menghitung.\n\n"
         "Class `Kasir`: atribut `IPencatat *pencatat` dan `int total`; konstruktor `Kasir(IPencatat *p)`; `void jual(const string &barang, int harga)` menambah total lalu memanggil `catat` dengan pesan `jual <barang> <harga>`; `int getTotal() const`. `Kasir` tidak menghapus pencatatnya.\n\n"
         "Baca mode (`layar` atau `senyap`) dan n, lalu n penjualan (`<barang> <harga>`). Di akhir cetak `Total: <total>` dan `Catatan: <banyak()>`.\n\n"
         "Contoh: `layar 2`, `pensil 3000`, `buku 12000` →\n\n```\n[catat] jual pensil 3000\n[catat] jual buku 12000\nTotal: 15000\nCatatan: 2\n```\n\nDengan `senyap 2` dan penjualan yang sama, hanya dua baris terakhir yang tercetak." + W_ID,
         "Baris pertama: mode dan n. Lalu n baris berisi nama barang dan harga.", "Baris catatan (bila mode `layar`), lalu dua baris ringkasan.", "1 ≤ n ≤ 6; harga 500 sampai 30.000"),
     en=("The Cashier and Its Logger", "The class `Kasir` (cashier) has to log every sale, but must not depend on one way of logging. It only holds an `IPencatat *` that is **given from outside** through the constructor; anyone may give it any kind of logger.\n\n"
         "Interface `IPencatat` (logger): `virtual void catat(const string &pesan) = 0` and `virtual int banyak() const = 0` (how many messages have been logged).\n\n"
         "- `PencatatLayar` (screen logger): prints `[catat] <message>` and counts it;\n- `PencatatSenyap` (silent logger): prints nothing, only counts.\n\n"
         "Class `Kasir`: attributes `IPencatat *pencatat` and `int total`; constructor `Kasir(IPencatat *p)`; `void jual(const string &barang, int harga)` (sell an item at a price) adds to the total and then calls `catat` with the message `jual <item> <price>`; `int getTotal() const`. `Kasir` does not delete its logger.\n\n"
         "Read the mode (`layar` or `senyap`) and n, then n sales (`<item> <price>`). At the end print `Total: <total>` and `Catatan: <banyak()>`.\n\n"
         "Example: `layar 2`, `pensil 3000`, `buku 12000` →\n\n```\n[catat] jual pensil 3000\n[catat] jual buku 12000\nTotal: 15000\nCatatan: 2\n```\n\nWith `senyap 2` and the same sales, only the last two lines are printed." + W_EN,
         "First line: the mode and n. Then n lines with the item name and the price.", "The log lines (in mode `layar`), then two summary lines.", "1 ≤ n ≤ 6; prices from 500 to 30,000"),
     ar=("أمين الصندوق ومسجِّله", "الصنف `Kasir` (أمين الصندوق) يحتاج إلى تسجيل كل عملية بيع، لكنه لا يجوز أن يعتمد على طريقة تسجيل واحدة. فهو يمسك فقط `IPencatat *` **يُعطى له من الخارج** عبر الباني؛ ولأي أحد أن يعطيه أي نوع من المسجِّلات.\n\n"
         "الواجهة `IPencatat` (مسجِّل): `virtual void catat(const string &pesan) = 0` و `virtual int banyak() const = 0` (عدد الرسائل المسجَّلة).\n\n"
         "- `PencatatLayar` (مسجِّل الشاشة): يطبع `[catat] <الرسالة>` ويعدّها؛\n- `PencatatSenyap` (مسجِّل صامت): لا يطبع شيئًا ويعدّ فقط.\n\n"
         "الصنف `Kasir`: الخاصيتان `IPencatat *pencatat` و `int total`؛ الباني `Kasir(IPencatat *p)`؛ و `void jual(const string &barang, int harga)` (بيع سلعة بسعر) تزيد المجموع ثم تستدعي `catat` بالرسالة `jual <السلعة> <السعر>`؛ و `int getTotal() const`. و `Kasir` لا يحذف مسجِّله.\n\n"
         "اقرأ الوضع (`layar` أو `senyap`) و n، ثم n عملية بيع (`<السلعة> <السعر>`). في النهاية اطبع `Total: <المجموع>` و `Catatan: <banyak()>`.\n\n"
         "مثال: `layar 2` و `pensil 3000` و `buku 12000` ←\n\n```\n[catat] jual pensil 3000\n[catat] jual buku 12000\nTotal: 15000\nCatatan: 2\n```\n\nومع `senyap 2` والمبيعات نفسها يُطبع السطران الأخيران فقط." + W_AR,
         "السطر الأول: الوضع و n. ثم n سطرًا فيها اسم السلعة والسعر.", "أسطر السجل (في الوضع `layar`) ثم سطرا الملخص.", "1 ≤ n ≤ 6؛ والأسعار من 500 إلى 30000"))

soal("strategi-diskon", "mudah", "trimmed", '''j = ['tanpa', 'persen', 'tetap'][i % 3]
if j == 'tanpa':
    print(j)
elif j == 'persen':
    print(j, r.choice([5, 10, 15, 20, 25, 50]))
else:
    print(j, r.randint(1, 50) * 1000)
n = {3: 1}.get(i, r.randint(2, 6))
print(n)
print(*[r.randint(1, 200) * 1000 for _ in range(n)])
''',
     program(r'''
class IDiskon {
public:
    virtual ~IDiskon() {
    }

    virtual int potongan(int harga) const = 0;
};

class TanpaDiskon : public IDiskon {
public:
    int potongan(int harga) const override {
        return 0;
    }
};

class DiskonPersen : public IDiskon {
private:
    int persen;

public:
    DiskonPersen(int p) : persen(p) {
    }

    int potongan(int harga) const override {
        return harga * persen / 100;
    }
};

class DiskonTetap : public IDiskon {
private:
    int rupiah;

public:
    DiskonTetap(int r) : rupiah(r) {
    }

    int potongan(int harga) const override {
        return min(rupiah, harga);
    }
};

int bayar(const IDiskon &d, int harga) {
    return harga - d.potongan(harga);
}''', r'''    string jenis;
    cin >> jenis;
    IDiskon *diskon = nullptr;
    if (jenis == "tanpa") {
        diskon = new TanpaDiskon;
    } else {
        int nilai;
        cin >> nilai;
        if (jenis == "persen") {
            diskon = new DiskonPersen(nilai);
        } else {
            diskon = new DiskonTetap(nilai);
        }
    }
    int n;
    cin >> n;
    int total = 0;
    for (int k = 0; k < n; k++) {
        int harga;
        cin >> harga;
        int akhir = bayar(*diskon, harga);
        cout << harga << " -> " << akhir << endl;
        total += akhir;
    }
    cout << "Total: " << total << endl;
    delete diskon;''', "string", "algorithm"), wajib=W,
     id=("Strategi Diskon", "Cara menghitung diskon bisa ditukar-tukar tanpa mengubah kode yang memakainya, asal semua cara itu memenuhi satu interface. Inilah pola **strategi**.\n\n"
         "Interface `IDiskon`: `virtual int potongan(int harga) const = 0`.\n\n"
         "- `TanpaDiskon`: potongan 0;\n- `DiskonPersen(p)`: potongan = harga × p / 100;\n- `DiskonTetap(r)`: potongan r rupiah, tetapi tidak melebihi harganya.\n\n"
         "Tulis `int bayar(const IDiskon &d, int harga)` yang mengembalikan harga dikurangi potongan.\n\n"
         "Baris pertama masukan memilih strategi: `tanpa`, `persen <p>`, atau `tetap <r>`. Buat objeknya dengan `new` dan simpan di `IDiskon *diskon`. Lalu baca n harga; untuk tiap harga cetak `<harga> -> <yang dibayar>`, dan di akhir `Total: <jumlah yang dibayar>`.\n\n"
         "Contoh: `persen 10`, harga `20000 5000` →\n\n```\n20000 -> 18000\n5000 -> 4500\nTotal: 22500\n```\n\nDengan `tetap 8000` dan harga yang sama: `20000 -> 12000`, `5000 -> 0`, `Total: 12000`." + W_ID,
         "Baris pertama: strategi. Baris kedua: n. Baris ketiga: n harga.", "n baris, lalu baris total.", "1 ≤ n ≤ 6; harga kelipatan 1000, paling besar 200.000; p salah satu dari 5, 10, 15, 20, 25, 50"),
     en=("Discount Strategies", "The way a discount is computed can be swapped without changing the code that uses it, as long as all the ways satisfy one interface. This is the **strategy** pattern.\n\n"
         "Interface `IDiskon` (discount): `virtual int potongan(int harga) const = 0` (the reduction for a price).\n\n"
         "- `TanpaDiskon` (no discount): reduction 0;\n- `DiskonPersen(p)`: reduction = price × p / 100;\n- `DiskonTetap(r)` (fixed): reduction r rupiah, but not more than the price.\n\n"
         "Write `int bayar(const IDiskon &d, int harga)` that returns the price minus the reduction.\n\n"
         "The first input line chooses the strategy: `tanpa`, `persen <p>`, or `tetap <r>`. Create the object with `new` and keep it in `IDiskon *diskon`. Then read n prices; for each price print `<price> -> <amount paid>`, and at the end `Total: <sum paid>`.\n\n"
         "Example: `persen 10`, prices `20000 5000` →\n\n```\n20000 -> 18000\n5000 -> 4500\nTotal: 22500\n```\n\nWith `tetap 8000` and the same prices: `20000 -> 12000`, `5000 -> 0`, `Total: 12000`." + W_EN,
         "First line: the strategy. Second line: n. Third line: n prices.", "n lines, then the total line.", "1 ≤ n ≤ 6; prices are multiples of 1000, at most 200,000; p is one of 5, 10, 15, 20, 25, 50"),
     ar=("استراتيجيات الخصم", "طريقة حساب الخصم يمكن تبديلها دون تغيير الكود الذي يستعملها، ما دامت كل الطرق تحقق واجهة واحدة. هذا هو نمط **الاستراتيجية**.\n\n"
         "الواجهة `IDiskon` (خصم): `virtual int potongan(int harga) const = 0` (مقدار التخفيض لسعر ما).\n\n"
         "- `TanpaDiskon` (بلا خصم): التخفيض 0؛\n- `DiskonPersen(p)`: التخفيض = السعر × p / 100؛\n- `DiskonTetap(r)` (ثابت): التخفيض r روبية لكن لا يزيد على السعر.\n\n"
         "اكتب `int bayar(const IDiskon &d, int harga)` تُرجع السعر ناقص التخفيض.\n\n"
         "السطر الأول من المدخل يختار الاستراتيجية: `tanpa` أو `persen <p>` أو `tetap <r>`. أنشئ الكائن بـ `new` واحفظه في `IDiskon *diskon`. ثم اقرأ n سعرًا؛ ولكل سعر اطبع `<السعر> -> <المدفوع>`، وفي النهاية `Total: <مجموع المدفوع>`.\n\n"
         "مثال: `persen 10` والأسعار `20000 5000` ←\n\n```\n20000 -> 18000\n5000 -> 4500\nTotal: 22500\n```\n\nومع `tetap 8000` والأسعار نفسها: `20000 -> 12000` و `5000 -> 0` و `Total: 12000`." + W_AR,
         "السطر الأول: الاستراتيجية. السطر الثاني: n. السطر الثالث: n سعرًا.", "n سطرًا ثم سطر المجموع.", "1 ≤ n ≤ 6؛ الأسعار من مضاعفات 1000 و200000 على الأكثر؛ و p أحد 5 و 10 و 15 و 20 و 25 و 50"))

soal("data-prajurit", "mudah", "trimmed", NAMA + PANGKAT + SENJATA + '''if i % 2 == 0:
    print('prajurit', r.choice(NAMA), r.choice(PANGKAT), r.randint(19, 55))
else:
    print('gudang', r.choice(SENJATA), r.randint(1, 500))
''',
     program(r'''
class ISimpan {
public:
    virtual ~ISimpan() {
    }

    virtual string namaBerkas() const = 0;
};

class ISerial {
public:
    virtual ~ISerial() {
    }

    virtual string keTeks() const = 0;
};

class ICatat {
public:
    virtual ~ICatat() {
    }

    virtual string ringkas() const = 0;
};

class DataPrajurit : public ISimpan, public ISerial, public ICatat {
private:
    string nama;
    string pangkat;
    int umur;

public:
    DataPrajurit(const string &n, const string &p, int u) : nama(n), pangkat(p), umur(u) {
    }

    string namaBerkas() const override {
        return "prajurit_" + nama + ".dat";
    }

    string keTeks() const override {
        return "nama=" + nama + ";pangkat=" + pangkat + ";umur=" + to_string(umur);
    }

    string ringkas() const override {
        return "[PRAJURIT] " + pangkat + " " + nama;
    }
};

class GudangSenjata : public ISimpan, public ISerial, public ICatat {
private:
    string jenis;
    int jumlah;

public:
    GudangSenjata(const string &j, int n) : jenis(j), jumlah(n) {
    }

    string namaBerkas() const override {
        return "gudang_" + jenis + ".dat";
    }

    string keTeks() const override {
        return "jenis=" + jenis + ";jumlah=" + to_string(jumlah);
    }

    string ringkas() const override {
        return "[GUDANG] " + to_string(jumlah) + " " + jenis;
    }
};

void simpan(const ISimpan &s) {
    cout << "Simpan: " << s.namaBerkas() << endl;
}

void kirim(const ISerial &s) {
    cout << "Kirim: " << s.keTeks() << endl;
}

void catat(const ICatat &c) {
    cout << "Catat: " << c.ringkas() << endl;
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "prajurit") {
        string nama, pangkat;
        int umur;
        cin >> nama >> pangkat >> umur;
        DataPrajurit d(nama, pangkat, umur);
        simpan(d);
        kirim(d);
        catat(d);
    } else {
        string senjata;
        int jumlah;
        cin >> senjata >> jumlah;
        GudangSenjata g(senjata, jumlah);
        simpan(g);
        kirim(g);
        catat(g);
    }''', "string"), wajib=W,
     id=("Data Prajurit", "Tiga bagian sistem membutuhkan hal yang berbeda dari sebuah rekaman: bagian penyimpanan perlu nama berkasnya, bagian jaringan perlu bentuk teksnya, bagian log perlu ringkasannya. Tiap kebutuhan menjadi satu interface kecil, dan satu class rekaman merealisasikan **ketiganya**.\n\n"
         "- `ISimpan`: `virtual string namaBerkas() const = 0`;\n- `ISerial`: `virtual string keTeks() const = 0`;\n- `ICatat`: `virtual string ringkas() const = 0`.\n\n"
         "`DataPrajurit` (nama, pangkat, umur) mengimplementasikan ketiganya: `prajurit_<nama>.dat`; `nama=<nama>;pangkat=<pangkat>;umur=<umur>`; `[PRAJURIT] <pangkat> <nama>`.\n\n"
         "`GudangSenjata` (jenis, jumlah) juga ketiganya: `gudang_<jenis>.dat`; `jenis=<jenis>;jumlah=<jumlah>`; `[GUDANG] <jumlah> <jenis>`.\n\n"
         "Tulis tiga fungsi yang masing-masing hanya mengenal **satu** interface: `void simpan(const ISimpan &s)` mencetak `Simpan: <namaBerkas()>`; `void kirim(const ISerial &s)` mencetak `Kirim: <keTeks()>`; `void catat(const ICatat &c)` mencetak `Catat: <ringkas()>`.\n\n"
         "Baca `prajurit <nama> <pangkat> <umur>` atau `gudang <jenis> <jumlah>`, buat objeknya, lalu kirim objek yang sama ke `simpan`, `kirim`, dan `catat`.\n\n"
         "Untuk `prajurit Budi sersan 25`:\n\n```\nSimpan: prajurit_Budi.dat\nKirim: nama=Budi;pangkat=sersan;umur=25\nCatat: [PRAJURIT] sersan Budi\n```\n\n"
         "Untuk `gudang senapan 40`:\n\n```\nSimpan: gudang_senapan.dat\nKirim: jenis=senapan;jumlah=40\nCatat: [GUDANG] 40 senapan\n```" + W_ID,
         "Satu baris seperti di atas.", "Tiga baris.", "Nama, pangkat, dan jenis masing-masing satu kata; umur dan jumlah bilangan bulat positif."),
     en=("Soldier Records", "Three parts of a system need different things from a record: storage needs its file name, the network needs its text form, the log needs its summary. Each need becomes one small interface, and one record class realises **all three**.\n\n"
         "- `ISimpan` (storable): `virtual string namaBerkas() const = 0` (file name);\n- `ISerial` (serialisable): `virtual string keTeks() const = 0` (to text);\n- `ICatat` (loggable): `virtual string ringkas() const = 0` (summary).\n\n"
         "`DataPrajurit` (soldier record; name, rank `pangkat`, age `umur`) implements all three: `prajurit_<name>.dat`; `nama=<name>;pangkat=<rank>;umur=<age>`; `[PRAJURIT] <rank> <name>`.\n\n"
         "`GudangSenjata` (weapon store; kind `jenis`, quantity `jumlah`) also all three: `gudang_<kind>.dat`; `jenis=<kind>;jumlah=<quantity>`; `[GUDANG] <quantity> <kind>`.\n\n"
         "Write three functions that each know only **one** interface: `void simpan(const ISimpan &s)` prints `Simpan: <namaBerkas()>`; `void kirim(const ISerial &s)` prints `Kirim: <keTeks()>`; `void catat(const ICatat &c)` prints `Catat: <ringkas()>`.\n\n"
         "Read `prajurit <name> <rank> <age>` or `gudang <kind> <quantity>`, create the object, then pass the same object to `simpan`, `kirim` and `catat`.\n\n"
         "For `prajurit Budi sersan 25`:\n\n```\nSimpan: prajurit_Budi.dat\nKirim: nama=Budi;pangkat=sersan;umur=25\nCatat: [PRAJURIT] sersan Budi\n```\n\n"
         "For `gudang senapan 40`:\n\n```\nSimpan: gudang_senapan.dat\nKirim: jenis=senapan;jumlah=40\nCatat: [GUDANG] 40 senapan\n```" + W_EN,
         "One line as above.", "Three lines.", "Name, rank and kind are one word each; age and quantity are positive integers."),
     ar=("بيانات الجندي", "ثلاثة أجزاء من النظام تحتاج أشياء مختلفة من السجل: التخزين يحتاج اسم ملفه، والشبكة تحتاج صورته النصية، والسجلّ يحتاج ملخصه. كل حاجة تصير واجهة صغيرة، وصنف سجل واحد يحقق **الثلاث كلها**.\n\n"
         "- `ISimpan` (قابل للتخزين): `virtual string namaBerkas() const = 0` (اسم الملف)؛\n- `ISerial` (قابل للتسلسل): `virtual string keTeks() const = 0` (إلى نص)؛\n- `ICatat` (قابل للتسجيل): `virtual string ringkas() const = 0` (ملخص).\n\n"
         "`DataPrajurit` (سجل جندي؛ الاسم والرتبة `pangkat` والعمر `umur`) ينفّذ الثلاث: `prajurit_<الاسم>.dat`؛ و `nama=<الاسم>;pangkat=<الرتبة>;umur=<العمر>`؛ و `[PRAJURIT] <الرتبة> <الاسم>`.\n\n"
         "`GudangSenjata` (مخزن أسلحة؛ النوع `jenis` والكمية `jumlah`) ينفّذ الثلاث أيضًا: `gudang_<النوع>.dat`؛ و `jenis=<النوع>;jumlah=<الكمية>`؛ و `[GUDANG] <الكمية> <النوع>`.\n\n"
         "اكتب ثلاث دوال كلٌّ منها تعرف واجهة **واحدة** فقط: `void simpan(const ISimpan &s)` تطبع `Simpan: <namaBerkas()>`؛ و `void kirim(const ISerial &s)` تطبع `Kirim: <keTeks()>`؛ و `void catat(const ICatat &c)` تطبع `Catat: <ringkas()>`.\n\n"
         "اقرأ `prajurit <الاسم> <الرتبة> <العمر>` أو `gudang <النوع> <الكمية>`، وأنشئ الكائن ثم مرِّر الكائن نفسه إلى `simpan` و `kirim` و `catat`.\n\n"
         "عند `prajurit Budi sersan 25`:\n\n```\nSimpan: prajurit_Budi.dat\nKirim: nama=Budi;pangkat=sersan;umur=25\nCatat: [PRAJURIT] sersan Budi\n```\n\n"
         "وعند `gudang senapan 40`:\n\n```\nSimpan: gudang_senapan.dat\nKirim: jenis=senapan;jumlah=40\nCatat: [GUDANG] 40 senapan\n```" + W_AR,
         "سطر واحد كما سبق.", "ثلاثة أسطر.", "الاسم والرتبة والنوع كلٌّ منها كلمة واحدة؛ والعمر والكمية عددان صحيحان موجبان."))

soal("urut-dengan-pembanding", "mudah", "trimmed", '''n = {2: 1, 3: 2}.get(i, r.randint(3, 9))
print(['naik', 'turun', 'genap'][i % 3], n)
print(*[r.randint(0, 20 if i % 2 == 0 else 99) for _ in range(n)])
''',
     program(r'''
class IPembanding {
public:
    virtual ~IPembanding() {
    }

    virtual bool dahulu(int a, int b) const = 0;
};

class Menaik : public IPembanding {
public:
    bool dahulu(int a, int b) const override {
        return a < b;
    }
};

class Menurun : public IPembanding {
public:
    bool dahulu(int a, int b) const override {
        return a > b;
    }
};

class GenapDulu : public IPembanding {
public:
    bool dahulu(int a, int b) const override {
        if (a % 2 != b % 2) {
            return a % 2 == 0;
        }
        return a < b;
    }
};

void urutkan(int data[], int n, const IPembanding &p) {
    for (int a = 0; a < n - 1; a++) {
        for (int b = 0; b < n - 1 - a; b++) {
            if (p.dahulu(data[b + 1], data[b])) {
                swap(data[b], data[b + 1]);
            }
        }
    }
}''', r'''    string mode;
    int n;
    cin >> mode >> n;
    int data[10];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    IPembanding *pembanding = nullptr;
    if (mode == "naik") {
        pembanding = new Menaik;
    } else if (mode == "turun") {
        pembanding = new Menurun;
    } else {
        pembanding = new GenapDulu;
    }
    urutkan(data, n, *pembanding);
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << " ";
        }
        cout << data[k];
    }
    cout << endl;
    delete pembanding;''', "string", "algorithm"), wajib=W,
     id=("Urut dengan Pembanding", "Satu fungsi pengurutan bisa menghasilkan urutan apa pun bila aturan \"siapa lebih dahulu\" diserahkan kepada sebuah objek pembanding.\n\n"
         "Interface `IPembanding`: `virtual bool dahulu(int a, int b) const = 0` — benar bila a harus berada **sebelum** b.\n\n"
         "- `Menaik`: a < b;\n- `Menurun`: a > b;\n- `GenapDulu`: bilangan genap sebelum bilangan ganjil; di antara yang sama-sama genap atau sama-sama ganjil, yang lebih kecil dahulu.\n\n"
         "Tulis **satu** fungsi `void urutkan(int data[], int n, const IPembanding &p)` (algoritma pengurutan apa pun, ditulis sendiri) yang hanya memakai `p.dahulu(...)` untuk membandingkan.\n\n"
         "Baca mode (`naik`, `turun`, `genap`), n, lalu n bilangan. Cetak hasil pengurutannya dalam satu baris.\n\nContoh: bilangan `5 2 8 3 6` → `naik`: `2 3 5 6 8`; `turun`: `8 6 5 3 2`; `genap`: `2 6 8 3 5`." + W_ID,
         "Baris pertama: mode dan n. Baris kedua: n bilangan bulat.", "Satu baris berisi n bilangan dipisah spasi.", "1 ≤ n ≤ 10; tiap bilangan antara 0 dan 99"),
     en=("Sorting with a Comparator", "One sorting function can produce any order if the rule \"who comes first\" is handed to a comparator object.\n\n"
         "Interface `IPembanding` (comparator): `virtual bool dahulu(int a, int b) const = 0` — true if a must come **before** b.\n\n"
         "- `Menaik` (ascending): a < b;\n- `Menurun` (descending): a > b;\n- `GenapDulu` (even first): even numbers before odd numbers; among numbers of the same parity, the smaller first.\n\n"
         "Write **one** function `void urutkan(int data[], int n, const IPembanding &p)` (any sorting algorithm, written by hand) that uses only `p.dahulu(...)` to compare.\n\n"
         "Read the mode (`naik`, `turun`, `genap`), n, then n numbers. Print the sorted result on one line.\n\nExample: numbers `5 2 8 3 6` → `naik`: `2 3 5 6 8`; `turun`: `8 6 5 3 2`; `genap`: `2 6 8 3 5`." + W_EN,
         "First line: the mode and n. Second line: n integers.", "One line with n numbers separated by spaces.", "1 ≤ n ≤ 10; each number is between 0 and 99"),
     ar=("الترتيب بمقارِن", "دالة ترتيب واحدة تستطيع أن تنتج أي ترتيب إذا أُسندت قاعدة \"من يأتي أولًا\" إلى كائن مقارِن.\n\n"
         "الواجهة `IPembanding` (مقارِن): `virtual bool dahulu(int a, int b) const = 0` — صحيحة إذا وجب أن يأتي a **قبل** b.\n\n"
         "- `Menaik` (تصاعدي): a < b؛\n- `Menurun` (تنازلي): a > b؛\n- `GenapDulu` (الزوجي أولًا): الأعداد الزوجية قبل الفردية؛ وبين عددين من الزوجية نفسها يأتي الأصغر أولًا.\n\n"
         "اكتب دالة **واحدة** `void urutkan(int data[], int n, const IPembanding &p)` (أي خوارزمية ترتيب تكتبها بنفسك) لا تستعمل للمقارنة إلا `p.dahulu(...)`.\n\n"
         "اقرأ الوضع (`naik` أو `turun` أو `genap`) و n ثم n عددًا. اطبع نتيجة الترتيب في سطر واحد.\n\nمثال: الأعداد `5 2 8 3 6` ← `naik`: `2 3 5 6 8`؛ `turun`: `8 6 5 3 2`؛ `genap`: `2 6 8 3 5`." + W_AR,
         "السطر الأول: الوضع و n. السطر الثاني: n عددًا صحيحًا.", "سطر واحد فيه n عددًا تفصل بينها مسافات.", "1 ≤ n ≤ 10؛ وكل عدد بين 0 و 99"))

# ============================== MUDAH SEDANG (6) ==============================

soal("tumpukan-atau-antrean", "mudah_sedang", "trimmed", '''q = {2: 3}.get(i, r.randint(4, 12))
print(['tumpukan', 'antrean'][i % 2], q)
isi = 0
for _ in range(q):
    if r.random() < (0.65 if isi < 3 else 0.35):
        print('masuk', r.randint(1, 99))
        isi += 1
    else:
        print('keluar')
        isi = max(0, isi - 1)
''',
     program(r'''
class IWadah {
public:
    virtual ~IWadah() {
    }

    virtual void masuk(int x) = 0;
    virtual int keluar() = 0;
    virtual bool kosong() const = 0;
    virtual int banyak() const = 0;
};

class Tumpukan : public IWadah {
private:
    int data[20];
    int isi;

public:
    Tumpukan() : isi(0) {
    }

    void masuk(int x) override {
        data[isi] = x;
        isi++;
    }

    int keluar() override {
        isi--;
        return data[isi];
    }

    bool kosong() const override {
        return isi == 0;
    }

    int banyak() const override {
        return isi;
    }
};

class Antrean : public IWadah {
private:
    int data[20];
    int depan;
    int belakang;

public:
    Antrean() : depan(0), belakang(0) {
    }

    void masuk(int x) override {
        data[belakang] = x;
        belakang++;
    }

    int keluar() override {
        depan++;
        return data[depan - 1];
    }

    bool kosong() const override {
        return depan == belakang;
    }

    int banyak() const override {
        return belakang - depan;
    }
};

void layani(IWadah &w, int q) {
    for (int k = 0; k < q; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "masuk") {
            int x;
            cin >> x;
            w.masuk(x);
        } else if (w.kosong()) {
            cout << "Kosong" << endl;
        } else {
            cout << w.keluar() << endl;
        }
    }
    cout << "Sisa: " << w.banyak() << endl;
}''', r'''    string jenis;
    int q;
    cin >> jenis >> q;
    if (jenis == "tumpukan") {
        Tumpukan t;
        layani(t, q);
    } else {
        Antrean a;
        layani(a, q);
    }''', "string"), wajib=W,
     id=("Tumpukan atau Antrean", "Di mata kuliah Struktur Data, sebuah ADT dirumuskan sebagai daftar operasi tanpa menyebut cara menyimpannya. Di C++, rumusan itu menjadi sebuah **interface**, dan tiap struktur data adalah satu implementasinya.\n\n"
         "Interface `IWadah`:\n- `virtual void masuk(int x) = 0`;\n- `virtual int keluar() = 0` — mengeluarkan dan mengembalikan satu isi (hanya dipanggil bila tidak kosong);\n- `virtual bool kosong() const = 0`;\n- `virtual int banyak() const = 0`.\n\n"
         "`Tumpukan` mengeluarkan isi yang **terakhir** masuk; `Antrean` mengeluarkan isi yang **pertama** masuk. Keduanya menyimpan isinya di larik `int` biasa.\n\n"
         "Tulis **satu** fungsi `void layani(IWadah &w, int q)` yang membaca q perintah: `masuk <x>` (tanpa keluaran) atau `keluar` — cetak isi yang keluar, atau `Kosong` bila wadah kosong. Sesudah semua perintah, cetak `Sisa: <banyak()>`.\n\n"
         "Baca jenis wadah (`tumpukan` atau `antrean`) dan q, buat wadahnya, dan serahkan ke `layani`.\n\n"
         "Contoh: perintah `masuk 3`, `masuk 7`, `keluar`, `masuk 5`, `keluar`, `keluar`, `keluar`. Dengan `tumpukan 7`:\n\n```\n7\n5\n3\nKosong\nSisa: 0\n```\n\nDengan `antrean 7`: `3`, `7`, `5`, `Kosong`, `Sisa: 0`." + W_ID,
         "Baris pertama: jenis wadah dan q. Lalu q baris perintah.", "Satu baris untuk tiap perintah `keluar`, lalu baris `Sisa`.", "1 ≤ q ≤ 12; 1 ≤ x ≤ 99"),
     en=("Stack or Queue", "In the Data Structures course an ADT is stated as a list of operations without saying how the data is stored. In C++ that statement becomes an **interface**, and each data structure is one implementation of it.\n\n"
         "Interface `IWadah` (container):\n- `virtual void masuk(int x) = 0` (put in);\n- `virtual int keluar() = 0` — removes and returns one item (called only when not empty);\n- `virtual bool kosong() const = 0` (is empty);\n- `virtual int banyak() const = 0` (number of items).\n\n"
         "`Tumpukan` (stack) removes the item that came in **last**; `Antrean` (queue) removes the item that came in **first**. Both keep their items in a plain `int` array.\n\n"
         "Write **one** function `void layani(IWadah &w, int q)` that reads q commands: `masuk <x>` (no output) or `keluar` — print the item removed, or `Kosong` if the container is empty. After all commands print `Sisa: <banyak()>` (remaining).\n\n"
         "Read the kind of container (`tumpukan` or `antrean`) and q, create the container and hand it to `layani`.\n\n"
         "Example: commands `masuk 3`, `masuk 7`, `keluar`, `masuk 5`, `keluar`, `keluar`, `keluar`. With `tumpukan 7`:\n\n```\n7\n5\n3\nKosong\nSisa: 0\n```\n\nWith `antrean 7`: `3`, `7`, `5`, `Kosong`, `Sisa: 0`." + W_EN,
         "First line: the kind of container and q. Then q command lines.", "One line for each `keluar` command, then the `Sisa` line.", "1 ≤ q ≤ 12; 1 ≤ x ≤ 99"),
     ar=("مكدّس أم طابور", "في مقرر هياكل البيانات يُصاغ نوع البيانات المجرد (ADT) قائمةَ عمليات دون ذكر طريقة التخزين. وفي ++C تصير تلك الصياغة **واجهة**، وكل هيكل بيانات هو تنفيذ لها.\n\n"
         "الواجهة `IWadah` (وعاء):\n- `virtual void masuk(int x) = 0` (إدخال)؛\n- `virtual int keluar() = 0` — تُخرج عنصرًا وتُرجعه (لا تُستدعى إلا إذا لم يكن فارغًا)؛\n- `virtual bool kosong() const = 0` (فارغ؟)؛\n- `virtual int banyak() const = 0` (عدد العناصر).\n\n"
         "`Tumpukan` (مكدّس) يُخرج العنصر الذي دخل **أخيرًا**؛ و `Antrean` (طابور) يُخرج العنصر الذي دخل **أولًا**. وكلاهما يحفظ عناصره في مصفوفة `int` عادية.\n\n"
         "اكتب دالة **واحدة** `void layani(IWadah &w, int q)` تقرأ q أمرًا: `masuk <x>` (بلا مخرج) أو `keluar` — اطبع العنصر الخارج، أو `Kosong` إذا كان الوعاء فارغًا. بعد كل الأوامر اطبع `Sisa: <banyak()>` (الباقي).\n\n"
         "اقرأ نوع الوعاء (`tumpukan` أو `antrean`) و q، وأنشئ الوعاء وسلِّمه إلى `layani`.\n\n"
         "مثال: الأوامر `masuk 3` و `masuk 7` و `keluar` و `masuk 5` و `keluar` و `keluar` و `keluar`. مع `tumpukan 7`:\n\n```\n7\n5\n3\nKosong\nSisa: 0\n```\n\nومع `antrean 7`: `3` و `7` و `5` و `Kosong` و `Sisa: 0`." + W_AR,
         "السطر الأول: نوع الوعاء و q. ثم q سطر أوامر.", "سطر لكل أمر `keluar` ثم سطر `Sisa`.", "1 ≤ q ≤ 12؛ 1 ≤ x ≤ 99"))

soal("pengamat-suhu", "mudah_sedang", "trimmed", '''k = {2: 1}.get(i, r.randint(1, 4))
pilihan = {3: ['alarm']}.get(i, ['layar', 'alarm', 'puncak'])
print(k)
for _ in range(k):
    j = r.choice(pilihan)
    if j == 'alarm':
        print(j, r.randint(25, 38))
    else:
        print(j)
m = r.randint(2, 6)
print(m)
print(*[r.randint(20, 42) for _ in range(m)])
''',
     program(r'''
class IPengamat {
public:
    virtual ~IPengamat() {
    }

    virtual void kabar(int suhu) = 0;
};

class Layar : public IPengamat {
public:
    void kabar(int suhu) override {
        cout << "Layar: " << suhu << endl;
    }
};

class Alarm : public IPengamat {
private:
    int batas;

public:
    Alarm(int b) : batas(b) {
    }

    void kabar(int suhu) override {
        if (suhu > batas) {
            cout << "Alarm: " << suhu << " di atas " << batas << endl;
        }
    }
};

class Puncak : public IPengamat {
private:
    bool ada;
    int tertinggi;

public:
    Puncak() : ada(false), tertinggi(0) {
    }

    void kabar(int suhu) override {
        if (!ada || suhu > tertinggi) {
            ada = true;
            tertinggi = suhu;
            cout << "Puncak baru: " << suhu << endl;
        }
    }
};

class StasiunCuaca {
private:
    IPengamat *pengamat[6];
    int banyak;

public:
    StasiunCuaca() : banyak(0) {
    }

    ~StasiunCuaca() {
        for (int k = 0; k < banyak; k++) {
            delete pengamat[k];
        }
    }

    void pasang(IPengamat *p) {
        pengamat[banyak] = p;
        banyak++;
    }

    void ukur(int suhu) {
        for (int k = 0; k < banyak; k++) {
            pengamat[k]->kabar(suhu);
        }
    }
};''', r'''    StasiunCuaca stasiun;
    int k;
    cin >> k;
    for (int a = 0; a < k; a++) {
        string jenis;
        cin >> jenis;
        if (jenis == "layar") {
            stasiun.pasang(new Layar);
        } else if (jenis == "alarm") {
            int batas;
            cin >> batas;
            stasiun.pasang(new Alarm(batas));
        } else {
            stasiun.pasang(new Puncak);
        }
    }
    int m;
    cin >> m;
    for (int a = 0; a < m; a++) {
        int suhu;
        cin >> suhu;
        stasiun.ukur(suhu);
    }
    cout << "Selesai: " << m << " pengukuran" << endl;''', "string"), wajib=W,
     id=("Pengamat Suhu", "Stasiun cuaca tidak tahu siapa saja yang tertarik pada hasil ukurnya. Ia hanya menyimpan daftar **pengamat** dan mengabari mereka semua setiap ada suhu baru. Pengamat jenis baru bisa ditambahkan tanpa mengubah class stasiun.\n\n"
         "Interface `IPengamat`: `virtual void kabar(int suhu) = 0`.\n\n"
         "- `Layar`: mencetak `Layar: <suhu>`;\n- `Alarm(batas)`: bila suhu > batas, mencetak `Alarm: <suhu> di atas <batas>`; selain itu diam;\n- `Puncak`: mengingat suhu tertinggi yang pernah diterimanya; mencetak `Puncak baru: <suhu>` untuk suhu pertama dan setiap kali suhu **melebihi** yang tertinggi.\n\n"
         "Class `StasiunCuaca`: menyimpan `IPengamat *pengamat[6]`; `void pasang(IPengamat *p)`; `void ukur(int suhu)` memanggil `kabar(suhu)` pada semua pengamat **menurut urutan pemasangan**; destruktornya menghapus semua pengamat.\n\n"
         "Masukan: k, lalu k pengamat (`layar`, `alarm <batas>`, atau `puncak`), lalu m dan m suhu. Sesudah semua suhu, cetak `Selesai: <m> pengukuran`.\n\n"
         "Contoh: pengamat `layar`, `alarm 30`, `puncak`; suhu `28 33 31` →\n\n```\nLayar: 28\nPuncak baru: 28\nLayar: 33\nAlarm: 33 di atas 30\nPuncak baru: 33\nLayar: 31\nAlarm: 31 di atas 30\nSelesai: 3 pengukuran\n```" + W_ID,
         "Baris pertama: k. Lalu k baris pengamat. Lalu m, dan satu baris berisi m suhu.", "Baris-baris seperti contoh.", "1 ≤ k ≤ 6; 1 ≤ m ≤ 6; suhu 20 sampai 42"),
     en=("Temperature Observers", "A weather station does not know who is interested in its readings. It only keeps a list of **observers** and notifies all of them whenever there is a new temperature. A new kind of observer can be added without changing the station class.\n\n"
         "Interface `IPengamat` (observer): `virtual void kabar(int suhu) = 0` (notify of a temperature).\n\n"
         "- `Layar` (display): prints `Layar: <temperature>`;\n- `Alarm(batas)`: if the temperature > the limit `batas`, prints `Alarm: <temperature> di atas <limit>`; otherwise silent;\n- `Puncak` (peak): remembers the highest temperature it has received; prints `Puncak baru: <temperature>` for the first temperature and every time a temperature **exceeds** the highest.\n\n"
         "Class `StasiunCuaca` (weather station): keeps `IPengamat *pengamat[6]`; `void pasang(IPengamat *p)` (attach); `void ukur(int suhu)` (measure) calls `kabar(suhu)` on all observers **in the order they were attached**; its destructor deletes all observers.\n\n"
         "Input: k, then k observers (`layar`, `alarm <limit>`, or `puncak`), then m and m temperatures. After all temperatures print `Selesai: <m> pengukuran`.\n\n"
         "Example: observers `layar`, `alarm 30`, `puncak`; temperatures `28 33 31` →\n\n```\nLayar: 28\nPuncak baru: 28\nLayar: 33\nAlarm: 33 di atas 30\nPuncak baru: 33\nLayar: 31\nAlarm: 31 di atas 30\nSelesai: 3 pengukuran\n```" + W_EN,
         "First line: k. Then k observer lines. Then m, and one line with m temperatures.", "Lines as in the example.", "1 ≤ k ≤ 6; 1 ≤ m ≤ 6; temperatures from 20 to 42"),
     ar=("مراقبو الحرارة", "محطة الطقس لا تعرف من يهتم بقراءاتها. فهي تحفظ فقط قائمة **مراقبين** وتُخبرهم جميعًا كلما وردت درجة حرارة جديدة. ويمكن إضافة نوع جديد من المراقبين دون تغيير صنف المحطة.\n\n"
         "الواجهة `IPengamat` (مراقب): `virtual void kabar(int suhu) = 0` (إخبار بدرجة حرارة).\n\n"
         "- `Layar` (شاشة): يطبع `Layar: <الحرارة>`؛\n- `Alarm(batas)`: إذا كانت الحرارة > الحد `batas` يطبع `Alarm: <الحرارة> di atas <الحد>`؛ وإلا يسكت؛\n- `Puncak` (القمة): يتذكر أعلى حرارة تلقّاها؛ ويطبع `Puncak baru: <الحرارة>` لأول حرارة وكلما **تجاوزت** حرارةٌ الأعلى.\n\n"
         "الصنف `StasiunCuaca` (محطة الطقس): يحفظ `IPengamat *pengamat[6]`؛ و `void pasang(IPengamat *p)` (تركيب)؛ و `void ukur(int suhu)` (قياس) تستدعي `kabar(suhu)` على كل المراقبين **بترتيب تركيبهم**؛ وهادمه يحذف كل المراقبين.\n\n"
         "المدخل: k ثم k مراقبًا (`layar` أو `alarm <الحد>` أو `puncak`) ثم m و m درجة حرارة. بعد كل الدرجات اطبع `Selesai: <m> pengukuran`.\n\n"
         "مثال: المراقبون `layar` و `alarm 30` و `puncak`؛ والدرجات `28 33 31` ←\n\n```\nLayar: 28\nPuncak baru: 28\nLayar: 33\nAlarm: 33 di atas 30\nPuncak baru: 33\nLayar: 31\nAlarm: 31 di atas 30\nSelesai: 3 pengukuran\n```" + W_AR,
         "السطر الأول: k. ثم k سطر مراقبين. ثم m وسطر فيه m درجة حرارة.", "أسطر كما في المثال.", "1 ≤ k ≤ 6؛ 1 ≤ m ≤ 6؛ والحرارة من 20 إلى 42"))

soal("plugin-teks", "mudah_sedang", "trimmed", '''KATA = ['lokandita', 'kampus', 'program', 'antarmuka', 'prajurit', 'senja', 'data', 'kode']
print(r.choice(KATA))
n = {2: 1}.get(i, r.randint(2, 5))
print(n)
for _ in range(n):
    j = r.choice(['kapital', 'balik', 'ganda', 'potong'])
    if j == 'potong':
        print(j, r.randint(1, 12))
    else:
        print(j)
''',
     program(r'''
class IPengolah {
public:
    virtual ~IPengolah() {
    }

    virtual string nama() const = 0;
    virtual string olah(const string &s) const = 0;
};

class Kapital : public IPengolah {
public:
    string nama() const override {
        return "kapital";
    }

    string olah(const string &s) const override {
        string hasil = s;
        for (int k = 0; k < (int)hasil.length(); k++) {
            if (hasil[k] >= 'a' && hasil[k] <= 'z') {
                hasil[k] = (char)(hasil[k] - 'a' + 'A');
            }
        }
        return hasil;
    }
};

class Balik : public IPengolah {
public:
    string nama() const override {
        return "balik";
    }

    string olah(const string &s) const override {
        string hasil = "";
        for (int k = (int)s.length() - 1; k >= 0; k--) {
            hasil += s[k];
        }
        return hasil;
    }
};

class Ganda : public IPengolah {
public:
    string nama() const override {
        return "ganda";
    }

    string olah(const string &s) const override {
        return s + s;
    }
};

class Potong : public IPengolah {
private:
    int panjang;

public:
    Potong(int p) : panjang(p) {
    }

    string nama() const override {
        return "potong";
    }

    string olah(const string &s) const override {
        if (panjang >= (int)s.length()) {
            return s;
        }
        return s.substr(0, panjang);
    }
};''', r'''    string teks;
    int n;
    cin >> teks >> n;
    IPengolah *plugin[6];
    for (int k = 0; k < n; k++) {
        string jenis;
        cin >> jenis;
        if (jenis == "kapital") {
            plugin[k] = new Kapital;
        } else if (jenis == "balik") {
            plugin[k] = new Balik;
        } else if (jenis == "ganda") {
            plugin[k] = new Ganda;
        } else {
            int p;
            cin >> p;
            plugin[k] = new Potong(p);
        }
    }
    for (int k = 0; k < n; k++) {
        teks = plugin[k]->olah(teks);
        cout << plugin[k]->nama() << ": " << teks << endl;
    }
    cout << "Akhir: " << teks << endl;
    for (int k = 0; k < n; k++) {
        delete plugin[k];
    }''', "string"), wajib=W,
     id=("Plug-in Pengolah Teks", "Sebuah editor teks menerima **plug-in**. Editor tidak tahu apa yang dikerjakan tiap plug-in; ia hanya tahu bahwa setiap plug-in memenuhi interface `IPengolah`.\n\n"
         "Interface `IPengolah`: `virtual string nama() const = 0` dan `virtual string olah(const string &s) const = 0`.\n\n"
         "- `Kapital` (`kapital`): semua huruf kecil menjadi huruf besar;\n- `Balik` (`balik`): urutan huruf dibalik;\n- `Ganda` (`ganda`): teks diulang dua kali (`ab` → `abab`);\n- `Potong(p)` (`potong`): hanya p huruf pertama; bila teks tidak lebih panjang dari p, tidak berubah.\n\n"
         "Baca sebuah kata, lalu n dan n baris plug-in (`kapital`, `balik`, `ganda`, atau `potong <p>`). Buat semuanya ke `IPengolah *plugin[6]` **lebih dahulu**, baru kemudian jalankan berurutan: hasil plug-in yang satu menjadi masukan plug-in berikutnya. Sesudah tiap plug-in cetak `<nama()>: <hasil>`; di akhir cetak `Akhir: <hasil terakhir>`.\n\n"
         "Contoh: kata `lokandita`; plug-in `balik`, `potong 4`, `kapital`, `ganda` →\n\n```\nbalik: atidnakol\npotong: atid\nkapital: ATID\nganda: ATIDATID\nAkhir: ATIDATID\n```" + W_ID,
         "Baris pertama: sebuah kata huruf kecil. Baris kedua: n. Lalu n baris plug-in.", "n baris, lalu baris `Akhir`.", "1 ≤ n ≤ 5; kata 4 sampai 9 huruf; 1 ≤ p ≤ 12"),
     en=("Text-Processing Plug-ins", "A text editor accepts **plug-ins**. The editor does not know what each plug-in does; it only knows that every plug-in satisfies the interface `IPengolah`.\n\n"
         "Interface `IPengolah` (processor): `virtual string nama() const = 0` and `virtual string olah(const string &s) const = 0` (process).\n\n"
         "- `Kapital` (`kapital`): all lowercase letters become uppercase;\n- `Balik` (`balik`): the order of the letters is reversed;\n- `Ganda` (`ganda`): the text is repeated twice (`ab` → `abab`);\n- `Potong(p)` (`potong`): only the first p letters; if the text is not longer than p it is unchanged.\n\n"
         "Read a word, then n and n plug-in lines (`kapital`, `balik`, `ganda`, or `potong <p>`). Create all of them into `IPengolah *plugin[6]` **first**, and only then run them in order: the result of one plug-in is the input of the next. After each plug-in print `<nama()>: <result>`; at the end print `Akhir: <last result>`.\n\n"
         "Example: word `lokandita`; plug-ins `balik`, `potong 4`, `kapital`, `ganda` →\n\n```\nbalik: atidnakol\npotong: atid\nkapital: ATID\nganda: ATIDATID\nAkhir: ATIDATID\n```" + W_EN,
         "First line: a lowercase word. Second line: n. Then n plug-in lines.", "n lines, then the `Akhir` line.", "1 ≤ n ≤ 5; the word has 4 to 9 letters; 1 ≤ p ≤ 12"),
     ar=("إضافات معالجة النص", "محرر نصوص يقبل **إضافات** (plug-in). المحرر لا يعرف ما تفعله كل إضافة؛ يعرف فقط أن كل إضافة تحقق الواجهة `IPengolah`.\n\n"
         "الواجهة `IPengolah` (معالِج): `virtual string nama() const = 0` و `virtual string olah(const string &s) const = 0` (معالجة).\n\n"
         "- `Kapital` (`kapital`): كل الحروف الصغيرة تصير كبيرة؛\n- `Balik` (`balik`): يُعكس ترتيب الحروف؛\n- `Ganda` (`ganda`): يُكرَّر النص مرتين (`ab` ← `abab`)؛\n- `Potong(p)` (`potong`): أول p حرفًا فقط؛ وإذا لم يكن النص أطول من p فلا يتغير.\n\n"
         "اقرأ كلمة، ثم n و n سطر إضافات (`kapital` أو `balik` أو `ganda` أو `potong <p>`). أنشئها كلها في `IPengolah *plugin[6]` **أولًا**، ثم شغِّلها بالترتيب: ناتج الإضافة يصير مدخل التي تليها. بعد كل إضافة اطبع `<nama()>: <الناتج>`؛ وفي النهاية اطبع `Akhir: <الناتج الأخير>`.\n\n"
         "مثال: الكلمة `lokandita`؛ والإضافات `balik` و `potong 4` و `kapital` و `ganda` ←\n\n```\nbalik: atidnakol\npotong: atid\nkapital: ATID\nganda: ATIDATID\nAkhir: ATIDATID\n```" + W_AR,
         "السطر الأول: كلمة بحروف صغيرة. السطر الثاني: n. ثم n سطر إضافات.", "n سطرًا ثم سطر `Akhir`.", "1 ≤ n ≤ 5؛ الكلمة من 4 إلى 9 أحرف؛ 1 ≤ p ≤ 12"))

soal("penulis-dan-rekaman", "mudah_sedang", "trimmed", NAMA + PANGKAT + SENJATA + '''n = {2: 1}.get(i, r.randint(2, 5))
print(['csv', 'kunci', 'kurung'][i % 3], n)
for _ in range(n):
    if r.random() < 0.5:
        print('prajurit', r.choice(NAMA), r.choice(PANGKAT), r.randint(19, 55))
    else:
        print('senjata', r.choice(SENJATA), r.randint(1, 500))
''',
     program(r'''
class IRekaman {
public:
    virtual ~IRekaman() {
    }

    virtual int banyakKolom() const = 0;
    virtual string namaKolom(int k) const = 0;
    virtual string nilaiKolom(int k) const = 0;
};

class IPenulis {
public:
    virtual ~IPenulis() {
    }

    virtual string tulis(const IRekaman &r) const = 0;
};

class Prajurit : public IRekaman {
private:
    string nama;
    string pangkat;
    int umur;

public:
    Prajurit(const string &n, const string &p, int u) : nama(n), pangkat(p), umur(u) {
    }

    int banyakKolom() const override {
        return 3;
    }

    string namaKolom(int k) const override {
        if (k == 0) {
            return "nama";
        }
        if (k == 1) {
            return "pangkat";
        }
        return "umur";
    }

    string nilaiKolom(int k) const override {
        if (k == 0) {
            return nama;
        }
        if (k == 1) {
            return pangkat;
        }
        return to_string(umur);
    }
};

class Senjata : public IRekaman {
private:
    string jenis;
    int jumlah;

public:
    Senjata(const string &j, int n) : jenis(j), jumlah(n) {
    }

    int banyakKolom() const override {
        return 2;
    }

    string namaKolom(int k) const override {
        if (k == 0) {
            return "jenis";
        }
        return "jumlah";
    }

    string nilaiKolom(int k) const override {
        if (k == 0) {
            return jenis;
        }
        return to_string(jumlah);
    }
};

class PenulisCsv : public IPenulis {
public:
    string tulis(const IRekaman &r) const override {
        string hasil = "";
        for (int k = 0; k < r.banyakKolom(); k++) {
            if (k > 0) {
                hasil += ",";
            }
            hasil += r.nilaiKolom(k);
        }
        return hasil;
    }
};

class PenulisKunci : public IPenulis {
public:
    string tulis(const IRekaman &r) const override {
        string hasil = "";
        for (int k = 0; k < r.banyakKolom(); k++) {
            if (k > 0) {
                hasil += ";";
            }
            hasil += r.namaKolom(k) + "=" + r.nilaiKolom(k);
        }
        return hasil;
    }
};

class PenulisKurung : public IPenulis {
public:
    string tulis(const IRekaman &r) const override {
        string hasil = "";
        for (int k = 0; k < r.banyakKolom(); k++) {
            hasil += "[" + r.nilaiKolom(k) + "]";
        }
        return hasil;
    }
};''', r'''    string format;
    int n;
    cin >> format >> n;
    IPenulis *penulis = nullptr;
    if (format == "csv") {
        penulis = new PenulisCsv;
    } else if (format == "kunci") {
        penulis = new PenulisKunci;
    } else {
        penulis = new PenulisKurung;
    }
    for (int a = 0; a < n; a++) {
        string jenis;
        cin >> jenis;
        IRekaman *rekaman = nullptr;
        if (jenis == "prajurit") {
            string nama, pangkat;
            int umur;
            cin >> nama >> pangkat >> umur;
            rekaman = new Prajurit(nama, pangkat, umur);
        } else {
            string senjata;
            int jumlah;
            cin >> senjata >> jumlah;
            rekaman = new Senjata(senjata, jumlah);
        }
        cout << penulis->tulis(*rekaman) << endl;
        delete rekaman;
    }
    delete penulis;''', "string"), wajib=W,
     id=("Penulis dan Rekaman", "Ada beberapa jenis rekaman dan beberapa format tulisan. Kalau tiap rekaman menulis sendiri tiap format, banyaknya kode adalah rekaman × format. Dengan **dua interface** — satu untuk rekaman, satu untuk penulis — penulis mana pun bisa menulis rekaman mana pun, dan menambah satu jenis di sisi mana pun tidak mengubah sisi lainnya.\n\n"
         "Interface `IRekaman`: `virtual int banyakKolom() const = 0`, `virtual string namaKolom(int k) const = 0`, `virtual string nilaiKolom(int k) const = 0` (k mulai dari 0).\n\n"
         "- `Prajurit` (nama, pangkat, umur): kolom `nama`, `pangkat`, `umur`;\n- `Senjata` (jenis, jumlah): kolom `jenis`, `jumlah`.\n\n"
         "Interface `IPenulis`: `virtual string tulis(const IRekaman &r) const = 0`. Penulis hanya memakai tiga method `IRekaman`:\n\n"
         "- `PenulisCsv`: nilai-nilai dipisah koma — `Budi,sersan,25`;\n- `PenulisKunci`: `nama=Budi;pangkat=sersan;umur=25`;\n- `PenulisKurung`: `[Budi][sersan][25]`.\n\n"
         "Baca format (`csv`, `kunci`, `kurung`) dan n, lalu n rekaman: `prajurit <nama> <pangkat> <umur>` atau `senjata <jenis> <jumlah>`. Untuk tiap rekaman cetak hasil `tulis`.\n\n"
         "Contoh: `kunci 2`, `prajurit Budi sersan 25`, `senjata senapan 40` →\n\n```\nnama=Budi;pangkat=sersan;umur=25\njenis=senapan;jumlah=40\n```\n\nDengan `csv`: `Budi,sersan,25` dan `senapan,40`. Dengan `kurung`: `[Budi][sersan][25]` dan `[senapan][40]`." + W_ID,
         "Baris pertama: format dan n. Lalu n baris rekaman.", "n baris.", "1 ≤ n ≤ 5"),
     en=("Writers and Records", "There are several kinds of record and several output formats. If each record wrote each format itself, the amount of code would be records × formats. With **two interfaces** — one for records, one for writers — any writer can write any record, and adding one kind on either side does not change the other side.\n\n"
         "Interface `IRekaman` (record): `virtual int banyakKolom() const = 0` (number of columns), `virtual string namaKolom(int k) const = 0` (column name), `virtual string nilaiKolom(int k) const = 0` (column value); k starts at 0.\n\n"
         "- `Prajurit` (soldier; name, rank, age): columns `nama`, `pangkat`, `umur`;\n- `Senjata` (weapon; kind, quantity): columns `jenis`, `jumlah`.\n\n"
         "Interface `IPenulis` (writer): `virtual string tulis(const IRekaman &r) const = 0`. A writer uses only the three methods of `IRekaman`:\n\n"
         "- `PenulisCsv`: the values separated by commas — `Budi,sersan,25`;\n- `PenulisKunci` (key-value): `nama=Budi;pangkat=sersan;umur=25`;\n- `PenulisKurung` (brackets): `[Budi][sersan][25]`.\n\n"
         "Read the format (`csv`, `kunci`, `kurung`) and n, then n records: `prajurit <name> <rank> <age>` or `senjata <kind> <quantity>`. For each record print the result of `tulis`.\n\n"
         "Example: `kunci 2`, `prajurit Budi sersan 25`, `senjata senapan 40` →\n\n```\nnama=Budi;pangkat=sersan;umur=25\njenis=senapan;jumlah=40\n```\n\nWith `csv`: `Budi,sersan,25` and `senapan,40`. With `kurung`: `[Budi][sersan][25]` and `[senapan][40]`." + W_EN,
         "First line: the format and n. Then n record lines.", "n lines.", "1 ≤ n ≤ 5"),
     ar=("الكاتبون والسجلات", "هناك عدة أنواع من السجلات وعدة صيغ للكتابة. لو كتب كل سجل كل صيغة بنفسه لكان مقدار الكود سجلات × صيغ. وبـ **واجهتين** — واحدة للسجلات وواحدة للكاتبين — يستطيع أي كاتب أن يكتب أي سجل، وإضافة نوع في أحد الجانبين لا تغيّر الجانب الآخر.\n\n"
         "الواجهة `IRekaman` (سجل): `virtual int banyakKolom() const = 0` (عدد الأعمدة) و `virtual string namaKolom(int k) const = 0` (اسم العمود) و `virtual string nilaiKolom(int k) const = 0` (قيمة العمود)؛ و k يبدأ من 0.\n\n"
         "- `Prajurit` (جندي؛ الاسم والرتبة والعمر): الأعمدة `nama` و `pangkat` و `umur`؛\n- `Senjata` (سلاح؛ النوع والكمية): العمودان `jenis` و `jumlah`.\n\n"
         "الواجهة `IPenulis` (كاتب): `virtual string tulis(const IRekaman &r) const = 0`. والكاتب لا يستعمل إلا طرائق `IRekaman` الثلاث:\n\n"
         "- `PenulisCsv`: القيم تفصل بينها فواصل — `Budi,sersan,25`؛\n- `PenulisKunci` (مفتاح وقيمة): `nama=Budi;pangkat=sersan;umur=25`؛\n- `PenulisKurung` (أقواس): `[Budi][sersan][25]`.\n\n"
         "اقرأ الصيغة (`csv` أو `kunci` أو `kurung`) و n، ثم n سجلًا: `prajurit <الاسم> <الرتبة> <العمر>` أو `senjata <النوع> <الكمية>`. ولكل سجل اطبع ناتج `tulis`.\n\n"
         "مثال: `kunci 2` و `prajurit Budi sersan 25` و `senjata senapan 40` ←\n\n```\nnama=Budi;pangkat=sersan;umur=25\njenis=senapan;jumlah=40\n```\n\nومع `csv`: `Budi,sersan,25` و `senapan,40`. ومع `kurung`: `[Budi][sersan][25]` و `[senapan][40]`." + W_AR,
         "السطر الأول: الصيغة و n. ثم n سطر سجلات.", "n سطرًا.", "1 ≤ n ≤ 5"))

soal("segregasi-perangkat", "mudah_sedang", "trimmed", '''DOK = ['laporan', 'surat', 'foto', 'nota', 'peta', 'ijazah']
k = {2: 1}.get(i, r.randint(2, 5))
nama = ['A%d' % (a + 1) for a in range(k)]
print(k)
for a in range(k):
    print(r.choice(['printer', 'pemindai', 'multi', 'kantor']), nama[a])
q = r.randint(3, 8)
print(q)
for _ in range(q):
    print(r.choice(['cetak', 'pindai', 'faks']), r.choice(nama), r.choice(DOK))
''',
     program(r'''
class IPerangkat {
public:
    virtual ~IPerangkat() {
    }

    virtual string nama() const = 0;
};

class ICetak {
public:
    virtual ~ICetak() {
    }

    virtual void cetak(const string &dok) const = 0;
};

class IPindai {
public:
    virtual ~IPindai() {
    }

    virtual void pindai(const string &dok) const = 0;
};

class IFaks {
public:
    virtual ~IFaks() {
    }

    virtual void faks(const string &dok) const = 0;
};

class Printer : public IPerangkat, public ICetak {
private:
    string label;

public:
    Printer(const string &l) : label(l) {
    }

    string nama() const override {
        return label;
    }

    void cetak(const string &dok) const override {
        cout << label << " mencetak " << dok << endl;
    }
};

class Pemindai : public IPerangkat, public IPindai {
private:
    string label;

public:
    Pemindai(const string &l) : label(l) {
    }

    string nama() const override {
        return label;
    }

    void pindai(const string &dok) const override {
        cout << label << " memindai " << dok << endl;
    }
};

class Multifungsi : public IPerangkat, public ICetak, public IPindai {
private:
    string label;

public:
    Multifungsi(const string &l) : label(l) {
    }

    string nama() const override {
        return label;
    }

    void cetak(const string &dok) const override {
        cout << label << " mencetak " << dok << endl;
    }

    void pindai(const string &dok) const override {
        cout << label << " memindai " << dok << endl;
    }
};

class MesinKantor : public IPerangkat, public ICetak, public IPindai, public IFaks {
private:
    string label;

public:
    MesinKantor(const string &l) : label(l) {
    }

    string nama() const override {
        return label;
    }

    void cetak(const string &dok) const override {
        cout << label << " mencetak " << dok << endl;
    }

    void pindai(const string &dok) const override {
        cout << label << " memindai " << dok << endl;
    }

    void faks(const string &dok) const override {
        cout << label << " mengirim faks " << dok << endl;
    }
};''', r'''    int banyak;
    cin >> banyak;
    IPerangkat *alat[6];
    for (int a = 0; a < banyak; a++) {
        string jenis, nama;
        cin >> jenis >> nama;
        if (jenis == "printer") {
            alat[a] = new Printer(nama);
        } else if (jenis == "pemindai") {
            alat[a] = new Pemindai(nama);
        } else if (jenis == "multi") {
            alat[a] = new Multifungsi(nama);
        } else {
            alat[a] = new MesinKantor(nama);
        }
    }
    int q;
    cin >> q;
    int berhasil = 0;
    int ditolak = 0;
    for (int t = 0; t < q; t++) {
        string aksi, nama, dok;
        cin >> aksi >> nama >> dok;
        IPerangkat *p = nullptr;
        for (int a = 0; a < banyak; a++) {
            if (alat[a]->nama() == nama) {
                p = alat[a];
            }
        }
        bool bisa = false;
        if (aksi == "cetak") {
            ICetak *c = dynamic_cast<ICetak *>(p);
            if (c != nullptr) {
                c->cetak(dok);
                bisa = true;
            } else {
                cout << nama << " tidak bisa mencetak" << endl;
            }
        } else if (aksi == "pindai") {
            IPindai *s = dynamic_cast<IPindai *>(p);
            if (s != nullptr) {
                s->pindai(dok);
                bisa = true;
            } else {
                cout << nama << " tidak bisa memindai" << endl;
            }
        } else {
            IFaks *f = dynamic_cast<IFaks *>(p);
            if (f != nullptr) {
                f->faks(dok);
                bisa = true;
            } else {
                cout << nama << " tidak bisa mengirim faks" << endl;
            }
        }
        if (bisa) {
            berhasil++;
        } else {
            ditolak++;
        }
    }
    cout << "Berhasil: " << berhasil << ", ditolak: " << ditolak << endl;
    for (int a = 0; a < banyak; a++) {
        delete alat[a];
    }''', "string"), wajib=W,
     id=("Pemisahan Interface Perangkat", "Satu interface besar `IMesin` berisi `cetak`, `pindai`, dan `faks` akan memaksa printer sederhana mengimplementasikan `faks` yang tidak dimilikinya. Lebih baik **beberapa interface kecil**; tiap perangkat mengambil hanya yang ia mampu (*interface segregation*).\n\n"
         "- `IPerangkat`: `virtual string nama() const = 0`;\n- `ICetak`: `virtual void cetak(const string &dok) const = 0` — mencetak `<nama> mencetak <dok>`;\n- `IPindai`: `virtual void pindai(const string &dok) const = 0` — `<nama> memindai <dok>`;\n- `IFaks`: `virtual void faks(const string &dok) const = 0` — `<nama> mengirim faks <dok>`.\n\n"
         "Perangkat (semuanya `IPerangkat`):\n\n- `Printer`: `ICetak`;\n- `Pemindai`: `IPindai`;\n- `Multifungsi`: `ICetak`, `IPindai`;\n- `MesinKantor`: `ICetak`, `IPindai`, `IFaks`.\n\n"
         "Baca k perangkat (`printer <nama>`, `pemindai <nama>`, `multi <nama>`, `kantor <nama>`) ke `IPerangkat *alat[6]`. Lalu baca q perintah `<aksi> <nama> <dok>` dengan aksi `cetak`, `pindai`, atau `faks`. Cari perangkatnya menurut nama, lalu tanyakan dengan `dynamic_cast` apakah ia punya interface yang diperlukan. Bila punya, panggil method-nya; bila tidak, cetak `<nama> tidak bisa mencetak` / `<nama> tidak bisa memindai` / `<nama> tidak bisa mengirim faks`.\n\n"
         "Di akhir cetak `Berhasil: <banyak>, ditolak: <banyak>`.\n\n"
         "Contoh: perangkat `printer A1`, `kantor A2`; perintah `cetak A1 surat`, `pindai A1 foto`, `faks A2 nota` →\n\n```\nA1 mencetak surat\nA1 tidak bisa memindai\nA2 mengirim faks nota\nBerhasil: 2, ditolak: 1\n```" + W_ID,
         "Baris pertama: k. Lalu k baris perangkat. Lalu q, dan q baris perintah.", "q baris, lalu satu baris ringkasan.", "1 ≤ k ≤ 5; 1 ≤ q ≤ 8; nama perangkat berbeda-beda; perintah selalu menyebut perangkat yang ada"),
     en=("Segregated Device Interfaces", "One big interface `IMesin` containing `cetak`, `pindai` and `faks` would force a simple printer to implement a `faks` it does not have. **Several small interfaces** are better; each device takes only what it can do (*interface segregation*).\n\n"
         "- `IPerangkat` (device): `virtual string nama() const = 0`;\n- `ICetak` (print): `virtual void cetak(const string &dok) const = 0` — prints `<name> mencetak <doc>`;\n- `IPindai` (scan): `virtual void pindai(const string &dok) const = 0` — `<name> memindai <doc>`;\n- `IFaks` (fax): `virtual void faks(const string &dok) const = 0` — `<name> mengirim faks <doc>`.\n\n"
         "Devices (all of them `IPerangkat`):\n\n- `Printer`: `ICetak`;\n- `Pemindai` (scanner): `IPindai`;\n- `Multifungsi`: `ICetak`, `IPindai`;\n- `MesinKantor` (office machine): `ICetak`, `IPindai`, `IFaks`.\n\n"
         "Read k devices (`printer <name>`, `pemindai <name>`, `multi <name>`, `kantor <name>`) into `IPerangkat *alat[6]`. Then read q commands `<action> <name> <doc>` with action `cetak`, `pindai` or `faks`. Find the device by name, then ask with `dynamic_cast` whether it has the interface needed. If it has, call the method; if not, print `<name> tidak bisa mencetak` / `<name> tidak bisa memindai` / `<name> tidak bisa mengirim faks` (cannot print / scan / send a fax).\n\n"
         "At the end print `Berhasil: <count>, ditolak: <count>` (succeeded, rejected).\n\n"
         "Example: devices `printer A1`, `kantor A2`; commands `cetak A1 surat`, `pindai A1 foto`, `faks A2 nota` →\n\n```\nA1 mencetak surat\nA1 tidak bisa memindai\nA2 mengirim faks nota\nBerhasil: 2, ditolak: 1\n```" + W_EN,
         "First line: k. Then k device lines. Then q, and q command lines.", "q lines, then one summary line.", "1 ≤ k ≤ 5; 1 ≤ q ≤ 8; all device names differ; a command always names an existing device"),
     ar=("فصل واجهات الأجهزة", "واجهة كبيرة واحدة `IMesin` فيها `cetak` و `pindai` و `faks` تُجبر الطابعة البسيطة على تنفيذ `faks` لا تملكه. والأفضل **عدة واجهات صغيرة**؛ وكل جهاز يأخذ ما يقدر عليه فقط (*فصل الواجهات*).\n\n"
         "- `IPerangkat` (جهاز): `virtual string nama() const = 0`؛\n- `ICetak` (طباعة): `virtual void cetak(const string &dok) const = 0` — تطبع `<الاسم> mencetak <المستند>`؛\n- `IPindai` (مسح): `virtual void pindai(const string &dok) const = 0` — `<الاسم> memindai <المستند>`؛\n- `IFaks` (فاكس): `virtual void faks(const string &dok) const = 0` — `<الاسم> mengirim faks <المستند>`.\n\n"
         "الأجهزة (وكلها `IPerangkat`):\n\n- `Printer`: `ICetak`؛\n- `Pemindai` (ماسح): `IPindai`؛\n- `Multifungsi`: `ICetak` و `IPindai`؛\n- `MesinKantor` (آلة مكتبية): `ICetak` و `IPindai` و `IFaks`.\n\n"
         "اقرأ k جهازًا (`printer <الاسم>` أو `pemindai <الاسم>` أو `multi <الاسم>` أو `kantor <الاسم>`) إلى `IPerangkat *alat[6]`. ثم اقرأ q أمرًا `<الإجراء> <الاسم> <المستند>` والإجراء `cetak` أو `pindai` أو `faks`. ابحث عن الجهاز باسمه ثم اسأل بـ `dynamic_cast` هل له الواجهة المطلوبة. إن كانت له فاستدعِ الطريقة؛ وإلا فاطبع `<الاسم> tidak bisa mencetak` / `<الاسم> tidak bisa memindai` / `<الاسم> tidak bisa mengirim faks` (لا يستطيع الطباعة / المسح / إرسال الفاكس).\n\n"
         "في النهاية اطبع `Berhasil: <العدد>, ditolak: <العدد>` (نجح، رُفض).\n\n"
         "مثال: الجهازان `printer A1` و `kantor A2`؛ والأوامر `cetak A1 surat` و `pindai A1 foto` و `faks A2 nota` ←\n\n```\nA1 mencetak surat\nA1 tidak bisa memindai\nA2 mengirim faks nota\nBerhasil: 2, ditolak: 1\n```" + W_AR,
         "السطر الأول: k. ثم k سطر أجهزة. ثم q و q سطر أوامر.", "q سطرًا ثم سطر ملخص.", "1 ≤ k ≤ 5؛ 1 ≤ q ≤ 8؛ أسماء الأجهزة مختلفة؛ والأمر يذكر دائمًا جهازًا موجودًا"))

soal("urut-apa-saja", "mudah_sedang", "trimmed", NAMA + '''n = {2: 1}.get(i, r.randint(2, 8))
nama = r.sample(NAMA, n)
atas = 5 if i % 2 == 1 else 100
print(n)
for k in range(n):
    if r.random() < 0.5:
        print('mahasiswa', nama[k], r.randint(1, atas))
    else:
        print('paket', 'P%02d' % (k + 1), r.randint(1, atas))
''',
     program(r'''
class ITerurut {
public:
    virtual ~ITerurut() {
    }

    virtual int kunci() const = 0;
    virtual string label() const = 0;
};

class Mahasiswa : public ITerurut {
private:
    string nama;
    int nilai;

public:
    Mahasiswa(const string &n, int v) : nama(n), nilai(v) {
    }

    int kunci() const override {
        return nilai;
    }

    string label() const override {
        return nama + " (" + to_string(nilai) + ")";
    }
};

class Paket : public ITerurut {
private:
    string kode;
    int berat;

public:
    Paket(const string &k, int b) : kode(k), berat(b) {
    }

    int kunci() const override {
        return berat;
    }

    string label() const override {
        return kode + " [" + to_string(berat) + " kg]";
    }
};

void urutkan(ITerurut *data[], int n) {
    for (int a = 1; a < n; a++) {
        ITerurut *x = data[a];
        int b = a - 1;
        while (b >= 0 && data[b]->kunci() > x->kunci()) {
            data[b + 1] = data[b];
            b--;
        }
        data[b + 1] = x;
    }
}''', r'''    int n;
    cin >> n;
    ITerurut *data[8];
    for (int k = 0; k < n; k++) {
        string jenis, nama;
        int angka;
        cin >> jenis >> nama >> angka;
        if (jenis == "mahasiswa") {
            data[k] = new Mahasiswa(nama, angka);
        } else {
            data[k] = new Paket(nama, angka);
        }
    }
    urutkan(data, n);
    for (int k = 0; k < n; k++) {
        cout << data[k]->label() << endl;
    }
    for (int k = 0; k < n; k++) {
        delete data[k];
    }''', "string"), wajib=W,
     id=("Mengurutkan Apa Saja", "Fungsi pengurutan tidak perlu tahu *apa* yang diurutkannya. Cukup setiap objek bisa menjawab satu pertanyaan: \"berapa kuncimu?\"\n\n"
         "Interface `ITerurut`: `virtual int kunci() const = 0` dan `virtual string label() const = 0`.\n\n"
         "- `Mahasiswa` (nama, nilai): kunci = nilai; label `<nama> (<nilai>)`;\n- `Paket` (kode, berat): kunci = berat; label `<kode> [<berat> kg]`.\n\n"
         "Tulis `void urutkan(ITerurut *data[], int n)` yang mengurutkan larik pointer itu menurut `kunci()` dari kecil ke besar. Objek yang kuncinya **sama** harus tetap dalam urutan masukan (pengurutan stabil, misalnya *insertion sort*).\n\n"
         "Baca n baris `mahasiswa <nama> <nilai>` atau `paket <kode> <berat>` — boleh bercampur — ke `ITerurut *data[8]`, urutkan, lalu cetak `label()` tiap isinya.\n\n"
         "Contoh: `mahasiswa Budi 80`, `paket P02 3`, `mahasiswa Citra 3`, `paket P04 95` →\n\n```\nP02 [3 kg]\nCitra (3)\nBudi (80)\nP04 [95 kg]\n```" + W_ID,
         "Baris pertama: n. Lalu n baris seperti di atas.", "n baris.", "1 ≤ n ≤ 8; nilai dan berat antara 1 dan 100"),
     en=("Sorting Anything", "A sorting function need not know *what* it sorts. It is enough that every object can answer one question: \"what is your key?\"\n\n"
         "Interface `ITerurut` (sortable): `virtual int kunci() const = 0` (key) and `virtual string label() const = 0`.\n\n"
         "- `Mahasiswa` (student; name, mark `nilai`): key = mark; label `<name> (<mark>)`;\n- `Paket` (parcel; code, weight `berat`): key = weight; label `<code> [<weight> kg]`.\n\n"
         "Write `void urutkan(ITerurut *data[], int n)` that sorts the array of pointers by `kunci()` from small to large. Objects with the **same** key must stay in input order (a stable sort, for example insertion sort).\n\n"
         "Read n lines `mahasiswa <name> <mark>` or `paket <code> <weight>` — they may be mixed — into `ITerurut *data[8]`, sort, then print `label()` of each entry.\n\n"
         "Example: `mahasiswa Budi 80`, `paket P02 3`, `mahasiswa Citra 3`, `paket P04 95` →\n\n```\nP02 [3 kg]\nCitra (3)\nBudi (80)\nP04 [95 kg]\n```" + W_EN,
         "First line: n. Then n lines as above.", "n lines.", "1 ≤ n ≤ 8; marks and weights are between 1 and 100"),
     ar=("ترتيب أي شيء", "دالة الترتيب لا تحتاج أن تعرف *ماذا* ترتّب. يكفي أن يستطيع كل كائن الإجابة عن سؤال واحد: \"ما مفتاحك؟\"\n\n"
         "الواجهة `ITerurut` (قابل للترتيب): `virtual int kunci() const = 0` (المفتاح) و `virtual string label() const = 0`.\n\n"
         "- `Mahasiswa` (طالب؛ الاسم والدرجة `nilai`): المفتاح = الدرجة؛ والتسمية `<الاسم> (<الدرجة>)`؛\n- `Paket` (طرد؛ الرمز والوزن `berat`): المفتاح = الوزن؛ والتسمية `<الرمز> [<الوزن> kg]`.\n\n"
         "اكتب `void urutkan(ITerurut *data[], int n)` ترتّب مصفوفة المؤشرات بحسب `kunci()` من الأصغر إلى الأكبر. والكائنات ذات المفتاح **نفسه** يجب أن تبقى بترتيب المدخل (ترتيب مستقر، مثل الترتيب بالإدراج).\n\n"
         "اقرأ n سطرًا `mahasiswa <الاسم> <الدرجة>` أو `paket <الرمز> <الوزن>` — ويجوز أن تختلط — إلى `ITerurut *data[8]`، ورتِّبها ثم اطبع `label()` لكل عنصر.\n\n"
         "مثال: `mahasiswa Budi 80` و `paket P02 3` و `mahasiswa Citra 3` و `paket P04 95` ←\n\n```\nP02 [3 kg]\nCitra (3)\nBudi (80)\nP04 [95 kg]\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا كما سبق.", "n سطرًا.", "1 ≤ n ≤ 8؛ والدرجات والأوزان بين 1 و 100"))

# ================================ SEDANG (6) ================================

soal("pelanggan-kabar", "sedang", "trimmed", NAMA + '''KATA = ['banjir', 'libur', 'ujian', 'rapat', 'gempa', 'diskon', 'hujan', 'macet']
semua = r.sample(NAMA, 8)
aktif = []
dipakai = 0
q = {2: 3}.get(i, r.randint(5, 12))
for t in range(q):
    x = r.random()
    lain = [n for n in semua if n not in aktif]
    if (t == 0 or x < 0.3) and dipakai < 8:
        aktif.append(semua[dipakai])
        print('langgan', semua[dipakai], r.choice(['semua', 'penting', 'diam']))
        dipakai += 1
    elif x < 0.45 and aktif and (r.random() < 0.7 or not lain):
        nama = r.choice(aktif)
        aktif.remove(nama)
        print('berhenti', nama)
    elif x < 0.45 and lain:
        print('berhenti', r.choice(lain))
    else:
        print('kabar', r.randint(1, 5), r.choice(KATA))
print('selesai')
''',
     program(r'''
class IPelanggan {
public:
    virtual ~IPelanggan() {
    }

    virtual string nama() const = 0;
    virtual void terima(int prioritas, const string &isi) = 0;
    virtual int diterima() const = 0;
};

class PelangganSemua : public IPelanggan {
private:
    string namaPelanggan;
    int jumlah;

public:
    PelangganSemua(const string &n) : namaPelanggan(n), jumlah(0) {
    }

    string nama() const override {
        return namaPelanggan;
    }

    void terima(int prioritas, const string &isi) override {
        cout << namaPelanggan << " <- " << isi << endl;
        jumlah++;
    }

    int diterima() const override {
        return jumlah;
    }
};

class PelangganPenting : public IPelanggan {
private:
    string namaPelanggan;
    int jumlah;

public:
    PelangganPenting(const string &n) : namaPelanggan(n), jumlah(0) {
    }

    string nama() const override {
        return namaPelanggan;
    }

    void terima(int prioritas, const string &isi) override {
        if (prioritas >= 3) {
            cout << namaPelanggan << " <- " << isi << "!" << endl;
            jumlah++;
        }
    }

    int diterima() const override {
        return jumlah;
    }
};

class PelangganDiam : public IPelanggan {
private:
    string namaPelanggan;
    int jumlah;

public:
    PelangganDiam(const string &n) : namaPelanggan(n), jumlah(0) {
    }

    string nama() const override {
        return namaPelanggan;
    }

    void terima(int prioritas, const string &isi) override {
        jumlah++;
    }

    int diterima() const override {
        return jumlah;
    }
};

class Penerbit {
private:
    IPelanggan *daftar[8];
    int banyak;

public:
    Penerbit() : banyak(0) {
    }

    ~Penerbit() {
        for (int k = 0; k < banyak; k++) {
            delete daftar[k];
        }
    }

    void langgan(IPelanggan *p) {
        daftar[banyak] = p;
        banyak++;
    }

    void berhenti(const string &nama) {
        for (int k = 0; k < banyak; k++) {
            if (daftar[k]->nama() == nama) {
                cout << nama << " berhenti setelah " << daftar[k]->diterima() << " kabar" << endl;
                delete daftar[k];
                for (int j = k; j < banyak - 1; j++) {
                    daftar[j] = daftar[j + 1];
                }
                banyak--;
                return;
            }
        }
        cout << "Tidak ada " << nama << endl;
    }

    void kabar(int prioritas, const string &isi) {
        for (int k = 0; k < banyak; k++) {
            daftar[k]->terima(prioritas, isi);
        }
    }

    void ringkasan() const {
        for (int k = 0; k < banyak; k++) {
            cout << daftar[k]->nama() << ": " << daftar[k]->diterima() << endl;
        }
        cout << "Pelanggan: " << banyak << endl;
    }
};''', r'''    Penerbit penerbit;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "langgan") {
            string nama, jenis;
            cin >> nama >> jenis;
            if (jenis == "semua") {
                penerbit.langgan(new PelangganSemua(nama));
            } else if (jenis == "penting") {
                penerbit.langgan(new PelangganPenting(nama));
            } else {
                penerbit.langgan(new PelangganDiam(nama));
            }
        } else if (perintah == "berhenti") {
            string nama;
            cin >> nama;
            penerbit.berhenti(nama);
        } else {
            int prioritas;
            string isi;
            cin >> prioritas >> isi;
            penerbit.kabar(prioritas, isi);
        }
    }
    penerbit.ringkasan();''', "string"), wajib=W,
     id=("Pelanggan Kabar", "Sebuah penerbit kabar punya pelanggan yang datang dan pergi. Penerbit hanya mengenal interface `IPelanggan`; tiap pelanggan memutuskan sendiri apa yang dilakukannya dengan sebuah kabar.\n\n"
         "Interface `IPelanggan`: `virtual string nama() const = 0`; `virtual void terima(int prioritas, const string &isi) = 0`; `virtual int diterima() const = 0` (banyak kabar yang sudah diterimanya).\n\n"
         "- `PelangganSemua`: menerima setiap kabar dan mencetak `<nama> <- <isi>`;\n- `PelangganPenting`: hanya menerima kabar berprioritas 3 ke atas dan mencetak `<nama> <- <isi>!`; kabar lain diabaikan dan **tidak dihitung**;\n- `PelangganDiam`: menerima setiap kabar tanpa mencetak apa-apa (tetap dihitung).\n\n"
         "Class `Penerbit` menyimpan `IPelanggan *daftar[8]` dan memilikinya (menghapus yang tersisa di destruktor):\n\n"
         "- `void langgan(IPelanggan *p)` — menambah di akhir daftar;\n- `void berhenti(const string &nama)` — bila ada, cetak `<nama> berhenti setelah <diterima()> kabar`, hapus objeknya, dan rapatkan daftar tanpa mengubah urutan; bila tidak ada, cetak `Tidak ada <nama>`;\n- `void kabar(int prioritas, const string &isi)` — memanggil `terima` pada semua pelanggan menurut urutan daftar;\n- `void ringkasan() const` — untuk tiap pelanggan cetak `<nama>: <diterima()>`, lalu `Pelanggan: <banyak>`.\n\n"
         "Perintah sampai `selesai`: `langgan <nama> <jenis>` (jenis `semua`, `penting`, `diam`; tanpa keluaran), `berhenti <nama>`, `kabar <prioritas> <isi>`. Sesudah `selesai` panggil `ringkasan()`.\n\n"
         "Contoh: `langgan Andi semua`, `langgan Budi penting`, `kabar 2 hujan`, `kabar 4 banjir`, `berhenti Andi`, `berhenti Citra`, `langgan Dewi diam`, `kabar 5 gempa`, `selesai` →\n\n```\nAndi <- hujan\nAndi <- banjir\nBudi <- banjir!\nAndi berhenti setelah 2 kabar\nTidak ada Citra\nBudi <- gempa!\nBudi: 2\nDewi: 1\nPelanggan: 2\n```" + W_ID,
         "Baris-baris perintah, diakhiri `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 12 perintah dan paling banyak 8 perintah `langgan`; nama pada `langgan` tidak pernah berulang; prioritas 1 sampai 5; isi kabar satu kata"),
     en=("News Subscribers", "A news publisher has subscribers that come and go. The publisher knows only the interface `IPelanggan`; each subscriber decides for itself what to do with a piece of news.\n\n"
         "Interface `IPelanggan` (subscriber): `virtual string nama() const = 0`; `virtual void terima(int prioritas, const string &isi) = 0` (receive a message with a priority); `virtual int diterima() const = 0` (how many messages it has received).\n\n"
         "- `PelangganSemua` (all): receives every message and prints `<name> <- <text>`;\n- `PelangganPenting` (important): receives only messages of priority 3 or higher and prints `<name> <- <text>!`; other messages are ignored and **not counted**;\n- `PelangganDiam` (silent): receives every message without printing anything (it is still counted).\n\n"
         "Class `Penerbit` (publisher) keeps `IPelanggan *daftar[8]` and owns the subscribers (deletes those left in its destructor):\n\n"
         "- `void langgan(IPelanggan *p)` — appends to the list;\n- `void berhenti(const string &nama)` — if present, print `<name> berhenti setelah <diterima()> kabar`, delete the object and close the gap without changing the order; if absent, print `Tidak ada <name>`;\n- `void kabar(int prioritas, const string &isi)` — calls `terima` on all subscribers in list order;\n- `void ringkasan() const` — for each subscriber print `<name>: <diterima()>`, then `Pelanggan: <count>`.\n\n"
         "Commands until `selesai`: `langgan <name> <kind>` (subscribe; kind `semua`, `penting`, `diam`; no output), `berhenti <name>` (unsubscribe), `kabar <priority> <text>` (news). After `selesai` call `ringkasan()`.\n\n"
         "Example: `langgan Andi semua`, `langgan Budi penting`, `kabar 2 hujan`, `kabar 4 banjir`, `berhenti Andi`, `berhenti Citra`, `langgan Dewi diam`, `kabar 5 gempa`, `selesai` →\n\n```\nAndi <- hujan\nAndi <- banjir\nBudi <- banjir!\nAndi berhenti setelah 2 kabar\nTidak ada Citra\nBudi <- gempa!\nBudi: 2\nDewi: 1\nPelanggan: 2\n```" + W_EN,
         "Command lines, ending with `selesai`.", "Lines as in the example.", "At most 12 commands and at most 8 `langgan` commands; a name is never used twice in `langgan`; priorities 1 to 5; the text is one word"),
     ar=("مشتركو الأخبار", "ناشر أخبار له مشتركون يأتون ويذهبون. الناشر لا يعرف إلا الواجهة `IPelanggan`؛ وكل مشترك يقرر بنفسه ما يفعله بالخبر.\n\n"
         "الواجهة `IPelanggan` (مشترك): `virtual string nama() const = 0`؛ و `virtual void terima(int prioritas, const string &isi) = 0` (استلام خبر بأولوية)؛ و `virtual int diterima() const = 0` (عدد الأخبار التي استلمها).\n\n"
         "- `PelangganSemua` (الكل): يستلم كل خبر ويطبع `<الاسم> <- <النص>`؛\n- `PelangganPenting` (المهم): يستلم فقط الأخبار ذات الأولوية 3 فأعلى ويطبع `<الاسم> <- <النص>!`؛ والأخبار الأخرى تُهمل و**لا تُعدّ**؛\n- `PelangganDiam` (صامت): يستلم كل خبر دون أن يطبع شيئًا (ويُعدّ مع ذلك).\n\n"
         "الصنف `Penerbit` (ناشر) يحفظ `IPelanggan *daftar[8]` ويملك المشتركين (يحذف الباقين في هادمه):\n\n"
         "- `void langgan(IPelanggan *p)` — تضيف في آخر القائمة؛\n- `void berhenti(const string &nama)` — إن وُجد فاطبع `<الاسم> berhenti setelah <diterima()> kabar` واحذف الكائن وسدّ الفراغ دون تغيير الترتيب؛ وإن لم يوجد فاطبع `Tidak ada <الاسم>`؛\n- `void kabar(int prioritas, const string &isi)` — تستدعي `terima` على كل المشتركين بترتيب القائمة؛\n- `void ringkasan() const` — لكل مشترك اطبع `<الاسم>: <diterima()>` ثم `Pelanggan: <العدد>`.\n\n"
         "الأوامر حتى `selesai`: `langgan <الاسم> <النوع>` (اشتراك؛ النوع `semua` أو `penting` أو `diam`؛ بلا مخرج) و `berhenti <الاسم>` (إلغاء الاشتراك) و `kabar <الأولوية> <النص>` (خبر). بعد `selesai` استدعِ `ringkasan()`.\n\n"
         "مثال: `langgan Andi semua` و `langgan Budi penting` و `kabar 2 hujan` و `kabar 4 banjir` و `berhenti Andi` و `berhenti Citra` و `langgan Dewi diam` و `kabar 5 gempa` و `selesai` ←\n\n```\nAndi <- hujan\nAndi <- banjir\nBudi <- banjir!\nAndi berhenti setelah 2 kabar\nTidak ada Citra\nBudi <- gempa!\nBudi: 2\nDewi: 1\nPelanggan: 2\n```" + W_AR,
         "أسطر أوامر تنتهي بـ `selesai`.", "أسطر كما في المثال.", "12 أمرًا على الأكثر و8 أوامر `langgan` على الأكثر؛ الاسم لا يتكرر في `langgan`؛ الأولويات من 1 إلى 5؛ والنص كلمة واحدة"))

soal("validator-sandi", "sedang", "trimmed", '''SANDI = ['rahasia', 'Rahasia1', 'aku', 'Lokandita2026', 'pass11word', 'ABC', 'kopi7', 'Buku', 'x9', 'Aa1', 'bookkeeper', 'Mayor77', 'sersan5', 'QWERTY12', 'halo', 'Senja9']
jenis = r.sample(['panjang', 'angka', 'besar', 'ulang'], {2: 1}.get(i, r.randint(1, 4)))
print(len(jenis))
for j in jenis:
    if j == 'panjang':
        print(j, r.randint(3, 9))
    else:
        print(j)
m = r.randint(2, 6)
print(m)
for s in r.sample(SANDI, m):
    print(s)
''',
     program(r'''
class IValidator {
public:
    virtual ~IValidator() {
    }

    virtual string nama() const = 0;
    virtual bool sah(const string &s) const = 0;
};

class PanjangMinimal : public IValidator {
private:
    int minimal;

public:
    PanjangMinimal(int m) : minimal(m) {
    }

    string nama() const override {
        return "panjang";
    }

    bool sah(const string &s) const override {
        return (int)s.length() >= minimal;
    }
};

class AdaAngka : public IValidator {
public:
    string nama() const override {
        return "angka";
    }

    bool sah(const string &s) const override {
        for (int k = 0; k < (int)s.length(); k++) {
            if (s[k] >= '0' && s[k] <= '9') {
                return true;
            }
        }
        return false;
    }
};

class AdaHurufBesar : public IValidator {
public:
    string nama() const override {
        return "besar";
    }

    bool sah(const string &s) const override {
        for (int k = 0; k < (int)s.length(); k++) {
            if (s[k] >= 'A' && s[k] <= 'Z') {
                return true;
            }
        }
        return false;
    }
};

class TanpaUlang : public IValidator {
public:
    string nama() const override {
        return "ulang";
    }

    bool sah(const string &s) const override {
        for (int k = 1; k < (int)s.length(); k++) {
            if (s[k] == s[k - 1]) {
                return false;
            }
        }
        return true;
    }
};''', r'''    int banyak;
    cin >> banyak;
    IValidator *aturan[4];
    for (int a = 0; a < banyak; a++) {
        string jenis;
        cin >> jenis;
        if (jenis == "panjang") {
            int minimal;
            cin >> minimal;
            aturan[a] = new PanjangMinimal(minimal);
        } else if (jenis == "angka") {
            aturan[a] = new AdaAngka;
        } else if (jenis == "besar") {
            aturan[a] = new AdaHurufBesar;
        } else {
            aturan[a] = new TanpaUlang;
        }
    }
    int m;
    cin >> m;
    int banyakSah = 0;
    for (int t = 0; t < m; t++) {
        string sandi;
        cin >> sandi;
        string gagal = "";
        for (int a = 0; a < banyak; a++) {
            if (!aturan[a]->sah(sandi)) {
                gagal += " " + aturan[a]->nama();
            }
        }
        if (gagal == "") {
            cout << sandi << ": sah" << endl;
            banyakSah++;
        } else {
            cout << sandi << ": gagal" << gagal << endl;
        }
    }
    cout << "Sah: " << banyakSah << " dari " << m << endl;
    for (int a = 0; a < banyak; a++) {
        delete aturan[a];
    }''', "string"), wajib=W,
     id=("Validator Kata Sandi", "Aturan kata sandi tiap sistem berbeda. Pemeriksa kata sandi di sini tidak memuat aturan apa pun; ia hanya menjalankan daftar **validator** yang dipasang kepadanya, dan tiap validator memenuhi satu interface.\n\n"
         "Interface `IValidator`: `virtual string nama() const = 0` dan `virtual bool sah(const string &s) const = 0`.\n\n"
         "- `PanjangMinimal(m)` — nama `panjang`: sah bila panjangnya paling sedikit m;\n- `AdaAngka` — nama `angka`: sah bila memuat paling sedikit satu angka `0`–`9`;\n- `AdaHurufBesar` — nama `besar`: sah bila memuat paling sedikit satu huruf `A`–`Z`;\n- `TanpaUlang` — nama `ulang`: sah bila tidak ada dua karakter **bersebelahan** yang sama.\n\n"
         "Masukan: k, lalu k baris validator (`panjang <m>`, `angka`, `besar`, `ulang`), disimpan di `IValidator *aturan[4]`; lalu m dan m kata sandi.\n\n"
         "Untuk tiap kata sandi, jalankan **semua** validator menurut urutan pemasangan. Bila semuanya sah cetak `<sandi>: sah`; bila tidak, cetak `<sandi>: gagal` diikuti nama setiap validator yang gagal, dipisah spasi. Di akhir cetak `Sah: <banyak yang sah> dari <m>`.\n\n"
         "Contoh: validator `panjang 6`, `angka`, `ulang`; kata sandi `kopi7`, `pass11word`, `Senja9`, `halo` →\n\n```\nkopi7: gagal panjang\npass11word: gagal ulang\nSenja9: sah\nhalo: gagal panjang angka\nSah: 1 dari 4\n```" + W_ID,
         "Baris pertama: k. Lalu k baris validator. Lalu m, dan m baris kata sandi.", "m baris, lalu satu baris ringkasan.", "1 ≤ k ≤ 4, tiap jenis validator paling banyak sekali; 1 ≤ m ≤ 6; kata sandi hanya huruf dan angka, 2 sampai 13 karakter"),
     en=("Password Validators", "Every system has different password rules. The password checker here contains no rule at all; it only runs the list of **validators** installed in it, and each validator satisfies one interface.\n\n"
         "Interface `IValidator`: `virtual string nama() const = 0` and `virtual bool sah(const string &s) const = 0` (is valid).\n\n"
         "- `PanjangMinimal(m)` — name `panjang`: valid if the length is at least m;\n- `AdaAngka` — name `angka`: valid if it contains at least one digit `0`–`9`;\n- `AdaHurufBesar` — name `besar`: valid if it contains at least one letter `A`–`Z`;\n- `TanpaUlang` — name `ulang`: valid if no two **adjacent** characters are equal.\n\n"
         "Input: k, then k validator lines (`panjang <m>`, `angka`, `besar`, `ulang`), kept in `IValidator *aturan[4]`; then m and m passwords.\n\n"
         "For each password run **all** validators in the order they were installed. If all are satisfied print `<password>: sah`; otherwise print `<password>: gagal` (failed) followed by the name of every validator that failed, separated by spaces. At the end print `Sah: <number valid> dari <m>`.\n\n"
         "Example: validators `panjang 6`, `angka`, `ulang`; passwords `kopi7`, `pass11word`, `Senja9`, `halo` →\n\n```\nkopi7: gagal panjang\npass11word: gagal ulang\nSenja9: sah\nhalo: gagal panjang angka\nSah: 1 dari 4\n```" + W_EN,
         "First line: k. Then k validator lines. Then m, and m password lines.", "m lines, then one summary line.", "1 ≤ k ≤ 4, each kind of validator at most once; 1 ≤ m ≤ 6; passwords contain only letters and digits, 2 to 13 characters"),
     ar=("مدقِّقو كلمة المرور", "قواعد كلمة المرور تختلف من نظام إلى آخر. فاحص كلمات المرور هنا لا يحتوي أي قاعدة؛ بل يشغّل فقط قائمة **المدقِّقين** المركَّبين فيه، وكل مدقِّق يحقق واجهة واحدة.\n\n"
         "الواجهة `IValidator`: `virtual string nama() const = 0` و `virtual bool sah(const string &s) const = 0` (صالح؟).\n\n"
         "- `PanjangMinimal(m)` — الاسم `panjang`: صالحة إذا كان طولها m على الأقل؛\n- `AdaAngka` — الاسم `angka`: صالحة إذا احتوت رقمًا واحدًا على الأقل `0`–`9`؛\n- `AdaHurufBesar` — الاسم `besar`: صالحة إذا احتوت حرفًا واحدًا على الأقل `A`–`Z`؛\n- `TanpaUlang` — الاسم `ulang`: صالحة إذا لم يتساوَ حرفان **متجاوران**.\n\n"
         "المدخل: k ثم k سطر مدقِّقين (`panjang <m>` أو `angka` أو `besar` أو `ulang`) تُحفظ في `IValidator *aturan[4]`؛ ثم m و m كلمة مرور.\n\n"
         "لكل كلمة مرور شغِّل **كل** المدقِّقين بترتيب تركيبهم. إذا تحققت كلها فاطبع `<الكلمة>: sah`؛ وإلا فاطبع `<الكلمة>: gagal` (فشل) ثم اسم كل مدقِّق فشل، تفصل بينها مسافات. في النهاية اطبع `Sah: <عدد الصالحة> dari <m>`.\n\n"
         "مثال: المدقِّقون `panjang 6` و `angka` و `ulang`؛ وكلمات المرور `kopi7` و `pass11word` و `Senja9` و `halo` ←\n\n```\nkopi7: gagal panjang\npass11word: gagal ulang\nSenja9: sah\nhalo: gagal panjang angka\nSah: 1 dari 4\n```" + W_AR,
         "السطر الأول: k. ثم k سطر مدقِّقين. ثم m و m سطر كلمات مرور.", "m سطرًا ثم سطر ملخص.", "1 ≤ k ≤ 4 وكل نوع مدقِّق مرة على الأكثر؛ 1 ≤ m ≤ 6؛ كلمات المرور حروف وأرقام فقط، من 2 إلى 13 حرفًا"))

soal("tiga-wadah", "sedang", "trimmed", '''q = {2: 4}.get(i, r.randint(5, 14))
print(q)
for t in range(q):
    if t < q - 1 and r.random() < 0.6:
        print('masuk', r.randint(1, 99))
    else:
        print('keluar')
''',
     program(r'''
class IWadah {
public:
    virtual ~IWadah() {
    }

    virtual void masuk(int x) = 0;
    virtual int keluar() = 0;
    virtual bool kosong() const = 0;
};

class Tumpukan : public IWadah {
private:
    int data[20];
    int isi;

public:
    Tumpukan() : isi(0) {
    }

    void masuk(int x) override {
        data[isi] = x;
        isi++;
    }

    int keluar() override {
        isi--;
        return data[isi];
    }

    bool kosong() const override {
        return isi == 0;
    }
};

class Antrean : public IWadah {
private:
    int data[20];
    int depan;
    int belakang;

public:
    Antrean() : depan(0), belakang(0) {
    }

    void masuk(int x) override {
        data[belakang] = x;
        belakang++;
    }

    int keluar() override {
        depan++;
        return data[depan - 1];
    }

    bool kosong() const override {
        return depan == belakang;
    }
};

class AntreanPrioritas : public IWadah {
private:
    int data[20];
    int isi;

public:
    AntreanPrioritas() : isi(0) {
    }

    void masuk(int x) override {
        data[isi] = x;
        isi++;
    }

    int keluar() override {
        int terbesar = 0;
        for (int k = 1; k < isi; k++) {
            if (data[k] > data[terbesar]) {
                terbesar = k;
            }
        }
        int hasil = data[terbesar];
        data[terbesar] = data[isi - 1];
        isi--;
        return hasil;
    }

    bool kosong() const override {
        return isi == 0;
    }
};

void jalankan(const string &label, IWadah &w, const int kode[], const int nilai[], int q) {
    cout << label << ":";
    for (int k = 0; k < q; k++) {
        if (kode[k] == 1) {
            w.masuk(nilai[k]);
        } else if (w.kosong()) {
            cout << " -";
        } else {
            cout << " " << w.keluar();
        }
    }
    int sisa = 0;
    while (!w.kosong()) {
        w.keluar();
        sisa++;
    }
    cout << " | sisa " << sisa << endl;
}''', r'''    int q;
    cin >> q;
    int kode[20];
    int nilai[20];
    for (int k = 0; k < q; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "masuk") {
            kode[k] = 1;
            cin >> nilai[k];
        } else {
            kode[k] = 0;
            nilai[k] = 0;
        }
    }
    Tumpukan tumpukan;
    Antrean antrean;
    AntreanPrioritas prioritas;
    jalankan("Tumpukan", tumpukan, kode, nilai, q);
    jalankan("Antrean", antrean, kode, nilai, q);
    jalankan("Prioritas", prioritas, kode, nilai, q);''', "string"), wajib=W,
     id=("Tiga Wadah, Satu Kontrak", "Urutan perintah yang **sama** dijalankan pada tiga struktur data yang berbeda. Fungsi yang menjalankannya hanya mengenal kontrak `IWadah`, jadi ia ditulis sekali saja.\n\n"
         "Interface `IWadah` — **hanya** tiga method: `virtual void masuk(int x) = 0`; `virtual int keluar() = 0` (hanya dipanggil bila tidak kosong); `virtual bool kosong() const = 0`.\n\n"
         "- `Tumpukan`: `keluar()` mengembalikan isi yang terakhir masuk;\n- `Antrean`: yang pertama masuk;\n- `AntreanPrioritas`: yang **nilainya terbesar**.\n\n"
         "Baca q perintah (`masuk <x>` atau `keluar`) dan simpan dahulu di larik. Tulis fungsi\n\n`void jalankan(const string &label, IWadah &w, const int kode[], const int nilai[], int q)`\n\n(cara menyimpan perintah di `kode` / `nilai` bebas) yang mencetak **satu baris**: `<label>:`, lalu untuk tiap perintah `keluar` satu spasi dan nilai yang keluar — atau ` -` bila wadah sedang kosong —, lalu ` | sisa <s>`. Nilai s adalah banyak isi yang masih tertinggal; karena kontraknya tidak punya method penghitung, hitunglah dengan mengeluarkan isi satu per satu sampai `kosong()`.\n\n"
         "Panggil `jalankan` tiga kali dengan label `Tumpukan`, `Antrean`, `Prioritas`, masing-masing dengan wadah baru.\n\n"
         "Contoh: `masuk 5`, `masuk 9`, `masuk 2`, `keluar`, `keluar`, `masuk 7`, `keluar`, `keluar`, `keluar` →\n\n```\nTumpukan: 2 9 7 5 - | sisa 0\nAntrean: 5 9 2 7 - | sisa 0\nPrioritas: 9 5 7 2 - | sisa 0\n```\n\nUntuk `masuk 4`, `masuk 8`, `keluar`: `Tumpukan: 8 | sisa 1`, `Antrean: 4 | sisa 1`, `Prioritas: 8 | sisa 1`." + W_ID,
         "Baris pertama: q. Lalu q baris perintah.", "Tiga baris.", "1 ≤ q ≤ 14; 1 ≤ x ≤ 99; perintah terakhir selalu `keluar`"),
     en=("Three Containers, One Contract", "The **same** sequence of commands is run on three different data structures. The function that runs it knows only the contract `IWadah`, so it is written just once.\n\n"
         "Interface `IWadah` (container) — **only** three methods: `virtual void masuk(int x) = 0` (put in); `virtual int keluar() = 0` (take out; called only when not empty); `virtual bool kosong() const = 0` (is empty).\n\n"
         "- `Tumpukan` (stack): `keluar()` returns the item that came in last;\n- `Antrean` (queue): the one that came in first;\n- `AntreanPrioritas` (priority queue): the one with the **largest value**.\n\n"
         "Read q commands (`masuk <x>` or `keluar`) and store them in arrays first. Write a function\n\n`void jalankan(const string &label, IWadah &w, const int kode[], const int nilai[], int q)`\n\n(how you store the commands in `kode` / `nilai` is up to you) that prints **one line**: `<label>:`, then for each `keluar` command one space and the value taken out — or ` -` if the container is empty at that moment —, then ` | sisa <s>`. The value s is the number of items still left; because the contract has no counting method, count them by taking items out one by one until `kosong()`.\n\n"
         "Call `jalankan` three times with the labels `Tumpukan`, `Antrean`, `Prioritas`, each with a fresh container.\n\n"
         "Example: `masuk 5`, `masuk 9`, `masuk 2`, `keluar`, `keluar`, `masuk 7`, `keluar`, `keluar`, `keluar` →\n\n```\nTumpukan: 2 9 7 5 - | sisa 0\nAntrean: 5 9 2 7 - | sisa 0\nPrioritas: 9 5 7 2 - | sisa 0\n```\n\nFor `masuk 4`, `masuk 8`, `keluar`: `Tumpukan: 8 | sisa 1`, `Antrean: 4 | sisa 1`, `Prioritas: 8 | sisa 1`." + W_EN,
         "First line: q. Then q command lines.", "Three lines.", "1 ≤ q ≤ 14; 1 ≤ x ≤ 99; the last command is always `keluar`"),
     ar=("ثلاثة أوعية وعقد واحد", "تسلسل الأوامر **نفسه** يُنفَّذ على ثلاثة هياكل بيانات مختلفة. والدالة التي تنفّذه لا تعرف إلا العقد `IWadah`، فتُكتب مرة واحدة فقط.\n\n"
         "الواجهة `IWadah` (وعاء) — ثلاث طرائق **فقط**: `virtual void masuk(int x) = 0` (إدخال)؛ و `virtual int keluar() = 0` (إخراج؛ لا تُستدعى إلا إذا لم يكن فارغًا)؛ و `virtual bool kosong() const = 0` (فارغ؟).\n\n"
         "- `Tumpukan` (مكدّس): `keluar()` تُرجع العنصر الذي دخل أخيرًا؛\n- `Antrean` (طابور): الذي دخل أولًا؛\n- `AntreanPrioritas` (طابور أولوية): صاحب **أكبر قيمة**.\n\n"
         "اقرأ q أمرًا (`masuk <x>` أو `keluar`) واحفظها أولًا في مصفوفات. اكتب الدالة\n\n`void jalankan(const string &label, IWadah &w, const int kode[], const int nilai[], int q)`\n\n(وطريقة حفظ الأوامر في `kode` / `nilai` متروكة لك) تطبع **سطرًا واحدًا**: `<label>:` ثم لكل أمر `keluar` مسافة والقيمة الخارجة — أو ` -` إذا كان الوعاء فارغًا حينها — ثم ` | sisa <s>`. والقيمة s هي عدد العناصر الباقية؛ ولأن العقد لا يحتوي طريقة عدّ، فاحسبها بإخراج العناصر واحدًا واحدًا حتى `kosong()`.\n\n"
         "استدعِ `jalankan` ثلاث مرات بالتسميات `Tumpukan` و `Antrean` و `Prioritas`، وكل مرة بوعاء جديد.\n\n"
         "مثال: `masuk 5` و `masuk 9` و `masuk 2` و `keluar` و `keluar` و `masuk 7` و `keluar` و `keluar` و `keluar` ←\n\n```\nTumpukan: 2 9 7 5 - | sisa 0\nAntrean: 5 9 2 7 - | sisa 0\nPrioritas: 9 5 7 2 - | sisa 0\n```\n\nوعند `masuk 4` و `masuk 8` و `keluar`: `Tumpukan: 8 | sisa 1` و `Antrean: 4 | sisa 1` و `Prioritas: 8 | sisa 1`." + W_AR,
         "السطر الأول: q. ثم q سطر أوامر.", "ثلاثة أسطر.", "1 ≤ q ≤ 14؛ 1 ≤ x ≤ 99؛ والأمر الأخير دائمًا `keluar`"))

soal("arsip-rekaman", "sedang", "trimmed", NAMA + PANGKAT + SENJATA + TUGAS + '''n = {2: 1}.get(i, r.randint(3, 8))
pilihan = {3: ['catatan']}.get(i, ['prajurit', 'gudang', 'catatan'])
print(n)
for _ in range(n):
    j = r.choice(pilihan)
    if j == 'prajurit':
        print(j, r.choice(NAMA[:4]), r.choice(PANGKAT))
    elif j == 'gudang':
        print(j, r.choice(SENJATA[:3]), r.randint(1, 500))
    else:
        print(j, r.choice(TUGAS))
''',
     program(r'''
class ICatat {
public:
    virtual ~ICatat() {
    }

    virtual string ringkas() const = 0;
};

class ISimpan {
public:
    virtual ~ISimpan() {
    }

    virtual string kunci() const = 0;
    virtual string isi() const = 0;
};

class DataPrajurit : public ICatat, public ISimpan {
private:
    string nama;
    string pangkat;

public:
    DataPrajurit(const string &n, const string &p) : nama(n), pangkat(p) {
    }

    string ringkas() const override {
        return pangkat + " " + nama;
    }

    string kunci() const override {
        return "prajurit/" + nama;
    }

    string isi() const override {
        return "pangkat=" + pangkat;
    }
};

class GudangSenjata : public ICatat, public ISimpan {
private:
    string jenis;
    int jumlah;

public:
    GudangSenjata(const string &j, int n) : jenis(j), jumlah(n) {
    }

    string ringkas() const override {
        return to_string(jumlah) + " " + jenis;
    }

    string kunci() const override {
        return "gudang/" + jenis;
    }

    string isi() const override {
        return "jumlah=" + to_string(jumlah);
    }
};

class CatatanHarian : public ICatat {
private:
    string kata;

public:
    CatatanHarian(const string &k) : kata(k) {
    }

    string ringkas() const override {
        return "catatan: " + kata;
    }
};

class Arsip {
private:
    string kunci[8];
    string isi[8];
    int banyak;

public:
    Arsip() : banyak(0) {
    }

    void simpan(const ISimpan &s) {
        for (int k = 0; k < banyak; k++) {
            if (kunci[k] == s.kunci()) {
                isi[k] = s.isi();
                return;
            }
        }
        kunci[banyak] = s.kunci();
        isi[banyak] = s.isi();
        banyak++;
    }

    int getBanyak() const {
        return banyak;
    }

    void cetak() const {
        for (int k = 0; k < banyak; k++) {
            cout << kunci[k] << " = " << isi[k] << endl;
        }
    }
};''', r'''    int n;
    cin >> n;
    ICatat *semua[8];
    for (int k = 0; k < n; k++) {
        string jenis;
        cin >> jenis;
        if (jenis == "prajurit") {
            string nama, pangkat;
            cin >> nama >> pangkat;
            semua[k] = new DataPrajurit(nama, pangkat);
        } else if (jenis == "gudang") {
            string senjata;
            int jumlah;
            cin >> senjata >> jumlah;
            semua[k] = new GudangSenjata(senjata, jumlah);
        } else {
            string kata;
            cin >> kata;
            semua[k] = new CatatanHarian(kata);
        }
    }
    cout << "Log:" << endl;
    for (int k = 0; k < n; k++) {
        cout << semua[k]->ringkas() << endl;
    }
    Arsip arsip;
    for (int k = 0; k < n; k++) {
        ISimpan *s = dynamic_cast<ISimpan *>(semua[k]);
        if (s != nullptr) {
            arsip.simpan(*s);
        }
    }
    cout << "Arsip:" << endl;
    arsip.cetak();
    cout << "Tersimpan " << arsip.getBanyak() << " entri dari " << n << " objek" << endl;
    for (int k = 0; k < n; k++) {
        delete semua[k];
    }''', "string"), wajib=W,
     id=("Arsip Rekaman", "Semua objek di sistem ini bisa dicatat ke log, tetapi **tidak semuanya** layak disimpan ke arsip. Dua kemampuan itu menjadi dua interface terpisah.\n\n"
         "- `ICatat`: `virtual string ringkas() const = 0`;\n- `ISimpan`: `virtual string kunci() const = 0` dan `virtual string isi() const = 0`.\n\n"
         "Class rekaman:\n\n"
         "- `DataPrajurit` (nama, pangkat) — `ICatat` dan `ISimpan`: ringkas `<pangkat> <nama>`; kunci `prajurit/<nama>`; isi `pangkat=<pangkat>`;\n"
         "- `GudangSenjata` (jenis, jumlah) — `ICatat` dan `ISimpan`: ringkas `<jumlah> <jenis>`; kunci `gudang/<jenis>`; isi `jumlah=<jumlah>`;\n"
         "- `CatatanHarian` (kata) — **hanya** `ICatat`: ringkas `catatan: <kata>`.\n\n"
         "Class `Arsip` menyimpan pasangan kunci–isi (paling banyak 8) dan hanya mengenal `ISimpan`: `void simpan(const ISimpan &s)` — bila kuncinya sudah ada, isinya **ditimpa** (posisinya tetap); bila belum, ditambahkan di akhir. `int getBanyak() const`. `void cetak() const` mencetak `<kunci> = <isi>` per entri menurut urutan pertama kali masuk.\n\n"
         "Baca n objek (`prajurit <nama> <pangkat>`, `gudang <jenis> <jumlah>`, `catatan <kata>`) ke `ICatat *semua[8]`. Cetak `Log:` lalu `ringkas()` setiap objek. Kemudian, menurut urutan masukan, kirim ke arsip setiap objek yang **juga** `ISimpan` (tanyakan dengan `dynamic_cast`). Cetak `Arsip:`, isi arsip, lalu `Tersimpan <banyak entri> entri dari <n> objek`.\n\n"
         "Contoh: `prajurit Budi sersan`, `catatan apel`, `gudang senapan 40`, `prajurit Budi letnan` →\n\n```\nLog:\nsersan Budi\ncatatan: apel\n40 senapan\nletnan Budi\nArsip:\nprajurit/Budi = pangkat=letnan\ngudang/senapan = jumlah=40\nTersimpan 2 entri dari 4 objek\n```" + W_ID,
         "Baris pertama: n. Lalu n baris objek.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 8"),
     en=("The Record Archive", "Every object in this system can be written to the log, but **not all of them** deserve to be stored in the archive. The two abilities become two separate interfaces.\n\n"
         "- `ICatat` (loggable): `virtual string ringkas() const = 0` (summary);\n- `ISimpan` (storable): `virtual string kunci() const = 0` (key) and `virtual string isi() const = 0` (content).\n\n"
         "Record classes:\n\n"
         "- `DataPrajurit` (soldier; name, rank) — `ICatat` and `ISimpan`: summary `<rank> <name>`; key `prajurit/<name>`; content `pangkat=<rank>`;\n"
         "- `GudangSenjata` (weapon store; kind, quantity) — `ICatat` and `ISimpan`: summary `<quantity> <kind>`; key `gudang/<kind>`; content `jumlah=<quantity>`;\n"
         "- `CatatanHarian` (daily note; a word) — **only** `ICatat`: summary `catatan: <word>`.\n\n"
         "Class `Arsip` (archive) keeps key–content pairs (at most 8) and knows only `ISimpan`: `void simpan(const ISimpan &s)` — if the key already exists its content is **overwritten** (its position stays); otherwise the pair is appended. `int getBanyak() const`. `void cetak() const` prints `<key> = <content>` per entry in order of first insertion.\n\n"
         "Read n objects (`prajurit <name> <rank>`, `gudang <kind> <quantity>`, `catatan <word>`) into `ICatat *semua[8]`. Print `Log:` and then `ringkas()` of every object. Then, in input order, send to the archive every object that is **also** an `ISimpan` (ask with `dynamic_cast`). Print `Arsip:`, the archive content, then `Tersimpan <number of entries> entri dari <n> objek`.\n\n"
         "Example: `prajurit Budi sersan`, `catatan apel`, `gudang senapan 40`, `prajurit Budi letnan` →\n\n```\nLog:\nsersan Budi\ncatatan: apel\n40 senapan\nletnan Budi\nArsip:\nprajurit/Budi = pangkat=letnan\ngudang/senapan = jumlah=40\nTersimpan 2 entri dari 4 objek\n```" + W_EN,
         "First line: n. Then n object lines.", "Lines as in the example.", "1 ≤ n ≤ 8"),
     ar=("أرشيف السجلات", "كل كائن في هذا النظام يمكن تسجيله في السجلّ، لكن **ليس كلها** يستحق الحفظ في الأرشيف. فتصير القدرتان واجهتين منفصلتين.\n\n"
         "- `ICatat` (قابل للتسجيل): `virtual string ringkas() const = 0` (ملخص)؛\n- `ISimpan` (قابل للحفظ): `virtual string kunci() const = 0` (المفتاح) و `virtual string isi() const = 0` (المحتوى).\n\n"
         "أصناف السجلات:\n\n"
         "- `DataPrajurit` (جندي؛ الاسم والرتبة) — `ICatat` و `ISimpan`: الملخص `<الرتبة> <الاسم>`؛ المفتاح `prajurit/<الاسم>`؛ المحتوى `pangkat=<الرتبة>`؛\n"
         "- `GudangSenjata` (مخزن أسلحة؛ النوع والكمية) — `ICatat` و `ISimpan`: الملخص `<الكمية> <النوع>`؛ المفتاح `gudang/<النوع>`؛ المحتوى `jumlah=<الكمية>`؛\n"
         "- `CatatanHarian` (ملاحظة يومية؛ كلمة) — `ICatat` **فقط**: الملخص `catatan: <الكلمة>`.\n\n"
         "الصنف `Arsip` (أرشيف) يحفظ أزواج مفتاح–محتوى (8 على الأكثر) ولا يعرف إلا `ISimpan`: `void simpan(const ISimpan &s)` — إذا كان المفتاح موجودًا **يُستبدل** محتواه (ويبقى موضعه)؛ وإلا يُضاف الزوج في الآخر. و `int getBanyak() const`. و `void cetak() const` تطبع `<المفتاح> = <المحتوى>` لكل مدخل بترتيب أول إدخال.\n\n"
         "اقرأ n كائنًا (`prajurit <الاسم> <الرتبة>` أو `gudang <النوع> <الكمية>` أو `catatan <الكلمة>`) إلى `ICatat *semua[8]`. اطبع `Log:` ثم `ringkas()` لكل كائن. ثم، بترتيب المدخل، أرسل إلى الأرشيف كل كائن هو `ISimpan` **أيضًا** (اسأل بـ `dynamic_cast`). اطبع `Arsip:` ومحتوى الأرشيف ثم `Tersimpan <عدد المداخل> entri dari <n> objek`.\n\n"
         "مثال: `prajurit Budi sersan` و `catatan apel` و `gudang senapan 40` و `prajurit Budi letnan` ←\n\n```\nLog:\nsersan Budi\ncatatan: apel\n40 senapan\nletnan Budi\nArsip:\nprajurit/Budi = pangkat=letnan\ngudang/senapan = jumlah=40\nTersimpan 2 entri dari 4 objek\n```" + W_AR,
         "السطر الأول: n. ثم n سطر كائنات.", "أسطر كما في المثال.", "1 ≤ n ≤ 8"))

soal("pemutar-berkeadaan", "sedang", "trimmed", '''n = {2: 1}.get(i, r.randint(3, 10))
print(n)
print(*[r.choice(['putar', 'jeda', 'henti']) for _ in range(n)])
''',
     program(r'''
class IKeadaan {
public:
    virtual ~IKeadaan() {
    }

    virtual string nama() const = 0;
    virtual IKeadaan *tekan(const string &tombol) const = 0;
};

class Diam : public IKeadaan {
public:
    string nama() const override {
        return "Diam";
    }

    IKeadaan *tekan(const string &tombol) const override;
};

class Putar : public IKeadaan {
public:
    string nama() const override {
        return "Putar";
    }

    IKeadaan *tekan(const string &tombol) const override;
};

class Jeda : public IKeadaan {
public:
    string nama() const override {
        return "Jeda";
    }

    IKeadaan *tekan(const string &tombol) const override;
};

IKeadaan *Diam::tekan(const string &tombol) const {
    if (tombol == "putar") {
        return new Putar;
    }
    return nullptr;
}

IKeadaan *Putar::tekan(const string &tombol) const {
    if (tombol == "jeda") {
        return new Jeda;
    }
    if (tombol == "henti") {
        return new Diam;
    }
    return nullptr;
}

IKeadaan *Jeda::tekan(const string &tombol) const {
    if (tombol == "putar") {
        return new Putar;
    }
    if (tombol == "henti") {
        return new Diam;
    }
    return nullptr;
}

class Pemutar {
private:
    IKeadaan *keadaan;
    int pindah;

public:
    Pemutar() : keadaan(new Diam), pindah(0) {
    }

    ~Pemutar() {
        delete keadaan;
    }

    void tekan(const string &tombol) {
        IKeadaan *baru = keadaan->tekan(tombol);
        if (baru == nullptr) {
            cout << tombol << " diabaikan" << endl;
            return;
        }
        cout << keadaan->nama() << " -> " << baru->nama() << endl;
        delete keadaan;
        keadaan = baru;
        pindah++;
    }

    void ringkasan() const {
        cout << "Akhir: " << keadaan->nama() << ", " << pindah << " perpindahan" << endl;
    }
};''', r'''    int n;
    cin >> n;
    Pemutar pemutar;
    for (int k = 0; k < n; k++) {
        string tombol;
        cin >> tombol;
        pemutar.tekan(tombol);
    }
    pemutar.ringkasan();''', "string"), wajib=W,
     id=("Pemutar Musik Berkeadaan", "Perilaku pemutar musik bergantung pada **keadaannya**. Daripada satu `if` besar, tiap keadaan dijadikan satu class yang memenuhi interface `IKeadaan`; pemutar hanya memegang keadaan yang sedang berlaku dan meneruskan setiap tombol kepadanya.\n\n"
         "Interface `IKeadaan`: `virtual string nama() const = 0` dan `virtual IKeadaan *tekan(const string &tombol) const = 0` — mengembalikan objek keadaan **baru** (dibuat dengan `new`), atau `nullptr` bila tombol itu tidak berarti apa-apa di keadaan ini.\n\n"
         "- `Diam` (nama `Diam`): `putar` → `Putar`;\n- `Putar` (nama `Putar`): `jeda` → `Jeda`; `henti` → `Diam`;\n- `Jeda` (nama `Jeda`): `putar` → `Putar`; `henti` → `Diam`.\n\n"
         "Karena ketiga class saling membuat objek satu sama lain, deklarasikan dahulu ketiganya dan tulis isi `tekan` di luar class.\n\n"
         "Class `Pemutar`: atribut `IKeadaan *keadaan` (awalnya `new Diam`) dan penghitung perpindahan. `void tekan(const string &tombol)`: bila keadaan mengembalikan `nullptr`, cetak `<tombol> diabaikan`; bila tidak, cetak `<nama lama> -> <nama baru>`, hapus keadaan lama, dan pakai yang baru. Destruktornya menghapus keadaan terakhir.\n\n"
         "Baca n dan n tombol; di akhir cetak `Akhir: <nama keadaan>, <banyak perpindahan> perpindahan`.\n\n"
         "Contoh: tombol `jeda putar putar jeda henti` →\n\n```\njeda diabaikan\nDiam -> Putar\nputar diabaikan\nPutar -> Jeda\nJeda -> Diam\nAkhir: Diam, 3 perpindahan\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n tombol (`putar`, `jeda`, `henti`).", "n baris, lalu baris `Akhir`.", "1 ≤ n ≤ 10"),
     en=("A Music Player with States", "The behaviour of a music player depends on its **state**. Instead of one big `if`, each state becomes a class satisfying the interface `IKeadaan`; the player only holds the current state and forwards every button to it.\n\n"
         "Interface `IKeadaan` (state): `virtual string nama() const = 0` and `virtual IKeadaan *tekan(const string &tombol) const = 0` (press a button) — returns a **new** state object (made with `new`), or `nullptr` if that button means nothing in this state.\n\n"
         "- `Diam` (stopped; name `Diam`): `putar` → `Putar`;\n- `Putar` (playing; name `Putar`): `jeda` → `Jeda`; `henti` → `Diam`;\n- `Jeda` (paused; name `Jeda`): `putar` → `Putar`; `henti` → `Diam`.\n\n"
         "Because the three classes create objects of each other, declare all three first and write the bodies of `tekan` outside the classes.\n\n"
         "Class `Pemutar` (player): attribute `IKeadaan *keadaan` (initially `new Diam`) and a transition counter. `void tekan(const string &tombol)`: if the state returns `nullptr`, print `<button> diabaikan` (ignored); otherwise print `<old name> -> <new name>`, delete the old state and use the new one. Its destructor deletes the last state.\n\n"
         "Read n and n buttons; at the end print `Akhir: <state name>, <number of transitions> perpindahan`.\n\n"
         "Example: buttons `jeda putar putar jeda henti` →\n\n```\njeda diabaikan\nDiam -> Putar\nputar diabaikan\nPutar -> Jeda\nJeda -> Diam\nAkhir: Diam, 3 perpindahan\n```" + W_EN,
         "First line: n. Second line: n buttons (`putar`, `jeda`, `henti`).", "n lines, then the `Akhir` line.", "1 ≤ n ≤ 10"),
     ar=("مشغّل موسيقى ذو حالات", "سلوك مشغّل الموسيقى يتوقف على **حالته**. وبدل `if` واحدة كبيرة تصير كل حالة صنفًا يحقق الواجهة `IKeadaan`؛ والمشغّل يمسك الحالة الحالية فقط ويحيل إليها كل زر.\n\n"
         "الواجهة `IKeadaan` (حالة): `virtual string nama() const = 0` و `virtual IKeadaan *tekan(const string &tombol) const = 0` (ضغط زر) — تُرجع كائن حالة **جديدًا** (يُنشأ بـ `new`)، أو `nullptr` إذا لم يكن لذلك الزر معنى في هذه الحالة.\n\n"
         "- `Diam` (متوقف؛ الاسم `Diam`): `putar` ← `Putar`؛\n- `Putar` (يعمل؛ الاسم `Putar`): `jeda` ← `Jeda`؛ و `henti` ← `Diam`؛\n- `Jeda` (موقوف مؤقتًا؛ الاسم `Jeda`): `putar` ← `Putar`؛ و `henti` ← `Diam`.\n\n"
         "ولأن الأصناف الثلاثة ينشئ بعضها كائنات بعض، صرِّح بها الثلاثة أولًا واكتب أجسام `tekan` خارج الأصناف.\n\n"
         "الصنف `Pemutar` (مشغّل): الخاصية `IKeadaan *keadaan` (ابتداءً `new Diam`) وعدّاد انتقالات. و `void tekan(const string &tombol)`: إذا أرجعت الحالة `nullptr` فاطبع `<الزر> diabaikan` (أُهمل)؛ وإلا فاطبع `<الاسم القديم> -> <الاسم الجديد>` واحذف الحالة القديمة واستعمل الجديدة. وهادمه يحذف الحالة الأخيرة.\n\n"
         "اقرأ n و n زرًّا؛ وفي النهاية اطبع `Akhir: <اسم الحالة>, <عدد الانتقالات> perpindahan`.\n\n"
         "مثال: الأزرار `jeda putar putar jeda henti` ←\n\n```\njeda diabaikan\nDiam -> Putar\nputar diabaikan\nPutar -> Jeda\nJeda -> Diam\nAkhir: Diam, 3 perpindahan\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n زرًّا (`putar` أو `jeda` أو `henti`).", "n سطرًا ثم سطر `Akhir`.", "1 ≤ n ≤ 10"))

soal("kalkulator-plugin", "sedang", "trimmed", '''KENAL = ['tambah', 'kurang', 'kali', 'maks']
ASING = ['bagi', 'akar', 'pangkat']
q = {2: 3}.get(i, r.randint(5, 12))
for t in range(q):
    x = r.random()
    if t == 0:
        print('pasang', r.choice(KENAL))
    elif x < 0.3:
        print('pasang', r.choice(KENAL + KENAL + ASING))
    elif x < 0.4:
        print('lepas', r.choice(KENAL))
    elif x < 0.5:
        print('daftar')
    else:
        print('hitung', r.choice(KENAL + ASING[:1]), r.randint(-50, 50), r.randint(-50, 50))
print('selesai')
''',
     program(r'''
class IOperasi {
public:
    virtual ~IOperasi() {
    }

    virtual string nama() const = 0;
    virtual int hitung(int a, int b) const = 0;
};

class Tambah : public IOperasi {
public:
    string nama() const override {
        return "tambah";
    }

    int hitung(int a, int b) const override {
        return a + b;
    }
};

class Kurang : public IOperasi {
public:
    string nama() const override {
        return "kurang";
    }

    int hitung(int a, int b) const override {
        return a - b;
    }
};

class Kali : public IOperasi {
public:
    string nama() const override {
        return "kali";
    }

    int hitung(int a, int b) const override {
        return a * b;
    }
};

class Maks : public IOperasi {
public:
    string nama() const override {
        return "maks";
    }

    int hitung(int a, int b) const override {
        return max(a, b);
    }
};

IOperasi *buatOperasi(const string &nama) {
    if (nama == "tambah") {
        return new Tambah;
    }
    if (nama == "kurang") {
        return new Kurang;
    }
    if (nama == "kali") {
        return new Kali;
    }
    if (nama == "maks") {
        return new Maks;
    }
    return nullptr;
}

class Kalkulator {
private:
    IOperasi *terpasang[8];
    int banyak;

    int posisi(const string &nama) const {
        for (int k = 0; k < banyak; k++) {
            if (terpasang[k]->nama() == nama) {
                return k;
            }
        }
        return -1;
    }

public:
    Kalkulator() : banyak(0) {
    }

    ~Kalkulator() {
        for (int k = 0; k < banyak; k++) {
            delete terpasang[k];
        }
    }

    void pasang(IOperasi *op) {
        terpasang[banyak] = op;
        banyak++;
    }

    bool lepas(const string &nama) {
        int p = posisi(nama);
        if (p < 0) {
            return false;
        }
        delete terpasang[p];
        for (int k = p; k < banyak - 1; k++) {
            terpasang[k] = terpasang[k + 1];
        }
        banyak--;
        return true;
    }

    const IOperasi *cari(const string &nama) const {
        int p = posisi(nama);
        if (p < 0) {
            return nullptr;
        }
        return terpasang[p];
    }

    void daftar() const {
        cout << "Terpasang:";
        if (banyak == 0) {
            cout << " -";
        }
        for (int k = 0; k < banyak; k++) {
            cout << " " << terpasang[k]->nama();
        }
        cout << endl;
    }
};''', r'''    Kalkulator kalkulator;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "daftar") {
            kalkulator.daftar();
            continue;
        }
        string nama;
        cin >> nama;
        if (perintah == "pasang") {
            if (kalkulator.cari(nama) != nullptr) {
                cout << nama << " sudah terpasang" << endl;
                continue;
            }
            IOperasi *op = buatOperasi(nama);
            if (op == nullptr) {
                cout << "Plugin " << nama << " tidak dikenal" << endl;
            } else {
                kalkulator.pasang(op);
                cout << nama << " terpasang" << endl;
            }
        } else if (perintah == "lepas") {
            if (kalkulator.lepas(nama)) {
                cout << nama << " dilepas" << endl;
            } else {
                cout << nama << " belum terpasang" << endl;
            }
        } else {
            int a, b;
            cin >> a >> b;
            const IOperasi *op = kalkulator.cari(nama);
            if (op == nullptr) {
                cout << nama << " belum terpasang" << endl;
            } else {
                cout << nama << "(" << a << ", " << b << ") = " << op->hitung(a, b) << endl;
            }
        }
    }''', "string", "algorithm"), wajib=W,
     id=("Kalkulator Plug-in", "Kalkulator ini tidak punya operasi bawaan. Operasi **dipasang dan dilepas** saat program berjalan; kalkulator hanya mengenal interface `IOperasi`, sehingga operasi baru bisa ditambahkan tanpa mengubah class `Kalkulator`.\n\n"
         "Interface `IOperasi`: `virtual string nama() const = 0` dan `virtual int hitung(int a, int b) const = 0`.\n\n"
         "Empat operasi: `Tambah` (`tambah`, a + b), `Kurang` (`kurang`, a − b), `Kali` (`kali`, a × b), `Maks` (`maks`, yang lebih besar).\n\n"
         "Fungsi `IOperasi *buatOperasi(const string &nama)` mengembalikan objek baru untuk empat nama itu dan `nullptr` untuk nama lain.\n\n"
         "Class `Kalkulator` menyimpan `IOperasi *terpasang[8]` dan memilikinya: `void pasang(IOperasi *op)`; `bool lepas(const string &nama)` (menghapus objeknya, merapatkan larik tanpa mengubah urutan); `const IOperasi *cari(const string &nama) const` (`nullptr` bila tidak terpasang); `void daftar() const`; destruktor menghapus yang tersisa.\n\n"
         "Perintah sampai `selesai`:\n\n"
         "- `pasang <nama>` → `<nama> sudah terpasang` bila sudah ada; bila belum dan namanya tidak dikenal `buatOperasi`: `Plugin <nama> tidak dikenal`; selain itu pasang dan cetak `<nama> terpasang`;\n"
         "- `lepas <nama>` → `<nama> dilepas` atau `<nama> belum terpasang`;\n"
         "- `hitung <nama> <a> <b>` → `<nama>(<a>, <b>) = <hasil>` atau `<nama> belum terpasang`;\n"
         "- `daftar` → `Terpasang:` diikuti nama-nama operasi menurut urutan pemasangan, masing-masing didahului spasi; bila tidak ada, `Terpasang: -`.\n\n"
         "Contoh: `pasang kali`, `pasang bagi`, `hitung kali 6 -7`, `hitung tambah 1 2`, `pasang tambah`, `pasang kali`, `daftar`, `lepas kali`, `lepas kali`, `daftar`, `selesai` →\n\n```\nkali terpasang\nPlugin bagi tidak dikenal\nkali(6, -7) = -42\ntambah belum terpasang\ntambah terpasang\nkali sudah terpasang\nTerpasang: kali tambah\nkali dilepas\nkali belum terpasang\nTerpasang: tambah\n```" + W_ID,
         "Baris-baris perintah, diakhiri `selesai`.", "Satu baris untuk tiap perintah.", "Paling banyak 12 perintah; −50 ≤ a, b ≤ 50"),
     en=("A Plug-in Calculator", "This calculator has no built-in operation. Operations are **installed and removed** while the program runs; the calculator knows only the interface `IOperasi`, so a new operation can be added without changing the class `Kalkulator`.\n\n"
         "Interface `IOperasi` (operation): `virtual string nama() const = 0` and `virtual int hitung(int a, int b) const = 0` (compute).\n\n"
         "Four operations: `Tambah` (`tambah`, a + b), `Kurang` (`kurang`, a − b), `Kali` (`kali`, a × b), `Maks` (`maks`, the larger one).\n\n"
         "A function `IOperasi *buatOperasi(const string &nama)` returns a new object for those four names and `nullptr` for any other name.\n\n"
         "Class `Kalkulator` keeps `IOperasi *terpasang[8]` and owns the operations: `void pasang(IOperasi *op)` (install); `bool lepas(const string &nama)` (remove: deletes the object, closes the gap without changing the order); `const IOperasi *cari(const string &nama) const` (find; `nullptr` if not installed); `void daftar() const` (list); the destructor deletes what is left.\n\n"
         "Commands until `selesai`:\n\n"
         "- `pasang <name>` → `<name> sudah terpasang` if already installed; if not and `buatOperasi` does not know the name: `Plugin <name> tidak dikenal`; otherwise install it and print `<name> terpasang`;\n"
         "- `lepas <name>` → `<name> dilepas` or `<name> belum terpasang` (not installed);\n"
         "- `hitung <name> <a> <b>` → `<name>(<a>, <b>) = <result>` or `<name> belum terpasang`;\n"
         "- `daftar` → `Terpasang:` followed by the names of the operations in order of installation, each preceded by a space; if there are none, `Terpasang: -`.\n\n"
         "Example: `pasang kali`, `pasang bagi`, `hitung kali 6 -7`, `hitung tambah 1 2`, `pasang tambah`, `pasang kali`, `daftar`, `lepas kali`, `lepas kali`, `daftar`, `selesai` →\n\n```\nkali terpasang\nPlugin bagi tidak dikenal\nkali(6, -7) = -42\ntambah belum terpasang\ntambah terpasang\nkali sudah terpasang\nTerpasang: kali tambah\nkali dilepas\nkali belum terpasang\nTerpasang: tambah\n```" + W_EN,
         "Command lines, ending with `selesai`.", "One line for each command.", "At most 12 commands; −50 ≤ a, b ≤ 50"),
     ar=("آلة حاسبة بالإضافات", "هذه الآلة الحاسبة ليس فيها عملية مبنية. العمليات **تُركَّب وتُنزَع** أثناء تشغيل البرنامج؛ والآلة لا تعرف إلا الواجهة `IOperasi`، فيمكن إضافة عملية جديدة دون تغيير الصنف `Kalkulator`.\n\n"
         "الواجهة `IOperasi` (عملية): `virtual string nama() const = 0` و `virtual int hitung(int a, int b) const = 0` (حساب).\n\n"
         "أربع عمليات: `Tambah` (`tambah`، a + b) و `Kurang` (`kurang`، a − b) و `Kali` (`kali`، a × b) و `Maks` (`maks`، الأكبر).\n\n"
         "الدالة `IOperasi *buatOperasi(const string &nama)` تُرجع كائنًا جديدًا لتلك الأسماء الأربعة و `nullptr` لأي اسم آخر.\n\n"
         "الصنف `Kalkulator` يحفظ `IOperasi *terpasang[8]` ويملك العمليات: `void pasang(IOperasi *op)` (تركيب)؛ و `bool lepas(const string &nama)` (نزع: تحذف الكائن وتسدّ الفراغ دون تغيير الترتيب)؛ و `const IOperasi *cari(const string &nama) const` (بحث؛ `nullptr` إن لم تكن مركَّبة)؛ و `void daftar() const` (قائمة)؛ والهادم يحذف ما بقي.\n\n"
         "الأوامر حتى `selesai`:\n\n"
         "- `pasang <الاسم>` ← `<الاسم> sudah terpasang` إذا كانت مركَّبة؛ وإن لم تكن والاسم لا تعرفه `buatOperasi`: `Plugin <الاسم> tidak dikenal`؛ وإلا فركِّبها واطبع `<الاسم> terpasang`؛\n"
         "- `lepas <الاسم>` ← `<الاسم> dilepas` أو `<الاسم> belum terpasang` (غير مركَّبة)؛\n"
         "- `hitung <الاسم> <a> <b>` ← `<الاسم>(<a>, <b>) = <الناتج>` أو `<الاسم> belum terpasang`؛\n"
         "- `daftar` ← `Terpasang:` ثم أسماء العمليات بترتيب التركيب وقبل كلٍّ منها مسافة؛ وإن لم توجد فـ `Terpasang: -`.\n\n"
         "مثال: `pasang kali` و `pasang bagi` و `hitung kali 6 -7` و `hitung tambah 1 2` و `pasang tambah` و `pasang kali` و `daftar` و `lepas kali` و `lepas kali` و `daftar` و `selesai` ←\n\n```\nkali terpasang\nPlugin bagi tidak dikenal\nkali(6, -7) = -42\ntambah belum terpasang\ntambah terpasang\nkali sudah terpasang\nTerpasang: kali tambah\nkali dilepas\nkali belum terpasang\nTerpasang: tambah\n```" + W_AR,
         "أسطر أوامر تنتهي بـ `selesai`.", "سطر لكل أمر.", "12 أمرًا على الأكثر؛ −50 ≤ a, b ≤ 50"))

# ================================= SULIT (4) =================================

soal("inventaris-petualang", "sulit", "trimmed", '''NB = ['Naga', 'Merah', 'Kali', 'Bulan', 'Petir', 'Embun', 'Baja', 'Awan', 'Api', 'Salju']
print(r.randint(8, 20))
nama = r.sample(NB, 8)
dipakai = 0
ada = []
q = {2: 4}.get(i, r.randint(8, 16))
for t in range(q):
    x = r.random()
    if (t < 2 or x < 0.3) and dipakai < 8:
        j = r.choice(['batu', 'ramuan', 'pedang', 'jimat'])
        n = nama[dipakai]
        dipakai += 1
        ada.append(n)
        if j == 'batu':
            print('ambil', j, n, r.randint(1, 6))
        elif j == 'ramuan':
            print('ambil', j, n, r.randint(1, 6), r.randint(1, 3))
        else:
            print('ambil', j, n, r.randint(1, 6), r.randint(1, 9))
    else:
        sasaran = r.choice(ada) if r.random() < 0.85 else r.choice(NB)
        print(r.choice(['pakai', 'pakai', 'kenakan', 'kenakan', 'buang']), sasaran)
print('selesai')
''',
     program(r'''
class IBarang {
public:
    virtual ~IBarang() {
    }

    virtual string nama() const = 0;
    virtual int berat() const = 0;
};

class IBisaDipakai {
public:
    virtual ~IBisaDipakai() {
    }

    virtual string pakai() = 0;
    virtual bool habis() const = 0;
};

class IBisaDikenakan {
public:
    virtual ~IBisaDikenakan() {
    }

    virtual int daya() const = 0;
};

class Batu : public IBarang {
private:
    string namaBarang;
    int beratBarang;

public:
    Batu(const string &n, int b) : namaBarang(n), beratBarang(b) {
    }

    string nama() const override {
        return namaBarang;
    }

    int berat() const override {
        return beratBarang;
    }
};

class Ramuan : public IBarang, public IBisaDipakai {
private:
    string namaBarang;
    int beratBarang;
    int isi;

public:
    Ramuan(const string &n, int b, int i) : namaBarang(n), beratBarang(b), isi(i) {
    }

    string nama() const override {
        return namaBarang;
    }

    int berat() const override {
        return beratBarang;
    }

    string pakai() override {
        isi--;
        return "Meminum " + namaBarang + ", sisa " + to_string(isi);
    }

    bool habis() const override {
        return isi == 0;
    }
};

class Pedang : public IBarang, public IBisaDikenakan {
private:
    string namaBarang;
    int beratBarang;
    int kekuatan;

public:
    Pedang(const string &n, int b, int k) : namaBarang(n), beratBarang(b), kekuatan(k) {
    }

    string nama() const override {
        return namaBarang;
    }

    int berat() const override {
        return beratBarang;
    }

    int daya() const override {
        return kekuatan;
    }
};

class Jimat : public IBarang, public IBisaDipakai, public IBisaDikenakan {
private:
    string namaBarang;
    int beratBarang;
    int kekuatan;

public:
    Jimat(const string &n, int b, int k) : namaBarang(n), beratBarang(b), kekuatan(k) {
    }

    string nama() const override {
        return namaBarang;
    }

    int berat() const override {
        return beratBarang;
    }

    string pakai() override {
        kekuatan++;
        return "Menggosok " + namaBarang + ", daya " + to_string(kekuatan);
    }

    bool habis() const override {
        return false;
    }

    int daya() const override {
        return kekuatan;
    }
};

int cari(IBarang *tas[], int banyak, const string &nama) {
    for (int k = 0; k < banyak; k++) {
        if (tas[k]->nama() == nama) {
            return k;
        }
    }
    return -1;
}''', r'''    int kapasitas;
    cin >> kapasitas;
    IBarang *tas[8];
    int banyak = 0;
    int beratTotal = 0;
    IBarang *dikenakan = nullptr;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "ambil") {
            string jenis, nama;
            int berat;
            cin >> jenis >> nama >> berat;
            IBarang *baru = nullptr;
            if (jenis == "batu") {
                baru = new Batu(nama, berat);
            } else {
                int nilai;
                cin >> nilai;
                if (jenis == "ramuan") {
                    baru = new Ramuan(nama, berat, nilai);
                } else if (jenis == "pedang") {
                    baru = new Pedang(nama, berat, nilai);
                } else {
                    baru = new Jimat(nama, berat, nilai);
                }
            }
            if (beratTotal + berat > kapasitas) {
                cout << "Tas penuh: " << nama << endl;
                delete baru;
            } else {
                tas[banyak] = baru;
                banyak++;
                beratTotal += berat;
                cout << "Ambil " << nama << " (" << beratTotal << "/" << kapasitas << ")" << endl;
            }
            continue;
        }
        string nama;
        cin >> nama;
        int p = cari(tas, banyak, nama);
        if (p < 0) {
            cout << "Tidak ada " << nama << endl;
            continue;
        }
        bool hapus = false;
        if (perintah == "pakai") {
            IBisaDipakai *d = dynamic_cast<IBisaDipakai *>(tas[p]);
            if (d == nullptr) {
                cout << nama << " tidak bisa dipakai" << endl;
            } else {
                cout << d->pakai() << endl;
                if (d->habis()) {
                    cout << nama << " habis" << endl;
                    hapus = true;
                }
            }
        } else if (perintah == "kenakan") {
            IBisaDikenakan *e = dynamic_cast<IBisaDikenakan *>(tas[p]);
            if (e == nullptr) {
                cout << nama << " tidak bisa dikenakan" << endl;
            } else {
                dikenakan = tas[p];
                cout << "Mengenakan " << nama << " (daya " << e->daya() << ")" << endl;
            }
        } else {
            cout << "Buang " << nama << endl;
            hapus = true;
        }
        if (hapus) {
            if (dikenakan == tas[p]) {
                dikenakan = nullptr;
            }
            beratTotal -= tas[p]->berat();
            delete tas[p];
            for (int k = p; k < banyak - 1; k++) {
                tas[k] = tas[k + 1];
            }
            banyak--;
        }
    }
    cout << "Tas: " << banyak << " barang, berat " << beratTotal << endl;
    if (dikenakan == nullptr) {
        cout << "Dikenakan: -" << endl;
    } else {
        IBisaDikenakan *e = dynamic_cast<IBisaDikenakan *>(dikenakan);
        cout << "Dikenakan: " << dikenakan->nama() << " (daya " << e->daya() << ")" << endl;
    }
    for (int k = 0; k < banyak; k++) {
        delete tas[k];
    }''', "string"), wajib=W,
     id=("Inventaris Petualang", "Tas seorang petualang berisi barang yang kemampuannya berbeda-beda: ada yang bisa **dipakai**, ada yang bisa **dikenakan**, ada yang keduanya, ada yang tidak keduanya. Tiap kemampuan adalah satu interface; tas hanya menyimpan `IBarang *` dan bertanya dengan `dynamic_cast` saat diperlukan.\n\n"
         "- `IBarang`: `virtual string nama() const = 0`; `virtual int berat() const = 0`;\n- `IBisaDipakai`: `virtual string pakai() = 0` (mengembalikan kalimat yang dicetak); `virtual bool habis() const = 0`;\n- `IBisaDikenakan`: `virtual int daya() const = 0`.\n\n"
         "Barang:\n\n"
         "- `Batu` (nama, berat) — hanya `IBarang`;\n"
         "- `Ramuan` (nama, berat, isi) — `IBarang`, `IBisaDipakai`: `pakai()` mengurangi isi satu dan mengembalikan `Meminum <nama>, sisa <isi>`; habis bila isi 0;\n"
         "- `Pedang` (nama, berat, daya) — `IBarang`, `IBisaDikenakan`;\n"
         "- `Jimat` (nama, berat, daya) — ketiganya: `pakai()` menambah daya satu dan mengembalikan `Menggosok <nama>, daya <daya>`; tidak pernah habis.\n\n"
         "Baris pertama masukan: kapasitas berat tas K. Lalu perintah sampai `selesai`; barang disimpan di `IBarang *tas[8]`:\n\n"
         "- `ambil batu <nama> <berat>`, `ambil ramuan <nama> <berat> <isi>`, `ambil pedang <nama> <berat> <daya>`, `ambil jimat <nama> <berat> <daya>`: bila berat isi tas + berat barang melebihi K, cetak `Tas penuh: <nama>` (barang tidak masuk); bila tidak, masukkan dan cetak `Ambil <nama> (<berat isi tas>/<K>)`;\n"
         "- `pakai <nama>`: bila barang itu bukan `IBisaDipakai`, cetak `<nama> tidak bisa dipakai`; bila ya, cetak hasil `pakai()`, dan bila sesudahnya `habis()`, cetak `<nama> habis` dan keluarkan barang itu dari tas;\n"
         "- `kenakan <nama>`: bila bukan `IBisaDikenakan`, cetak `<nama> tidak bisa dikenakan`; bila ya, barang itu menjadi **satu-satunya** barang yang dikenakan (menggantikan yang sebelumnya) dan cetak `Mengenakan <nama> (daya <daya>)`;\n"
         "- `buang <nama>`: cetak `Buang <nama>` dan keluarkan dari tas; bila barang itu sedang dikenakan, tidak ada lagi yang dikenakan.\n\n"
         "Untuk `pakai`, `kenakan`, `buang`: bila tidak ada barang bernama itu di tas, cetak `Tidak ada <nama>`. Barang yang keluar dari tas di-`delete`.\n\n"
         "Di akhir cetak `Tas: <banyak> barang, berat <berat isi tas>` lalu `Dikenakan: <nama> (daya <daya saat ini>)` atau `Dikenakan: -`.\n\n"
         "Contoh: K = 10; `ambil pedang Naga 4 7`, `ambil ramuan Merah 2 2`, `ambil batu Kali 5`, `ambil jimat Bulan 1 3`, `kenakan Merah`, `kenakan Naga`, `pakai Naga`, `pakai Merah`, `pakai Merah`, `pakai Merah`, `pakai Bulan`, `kenakan Bulan`, `pakai Bulan`, `buang Naga`, `selesai` →\n\n"
         "```\nAmbil Naga (4/10)\nAmbil Merah (6/10)\nTas penuh: Kali\nAmbil Bulan (7/10)\nMerah tidak bisa dikenakan\nMengenakan Naga (daya 7)\nNaga tidak bisa dipakai\nMeminum Merah, sisa 1\nMeminum Merah, sisa 0\nMerah habis\nTidak ada Merah\nMenggosok Bulan, daya 4\nMengenakan Bulan (daya 4)\nMenggosok Bulan, daya 5\nBuang Naga\nTas: 1 barang, berat 1\nDikenakan: Bulan (daya 5)\n```" + W_ID,
         "Baris pertama: K. Lalu baris-baris perintah, diakhiri `selesai`.", "Baris-baris seperti contoh.", "8 ≤ K ≤ 20; paling banyak 16 perintah dan paling banyak 8 perintah `ambil`; nama pada `ambil` tidak pernah berulang; berat 1 sampai 6; isi 1 sampai 3; daya 1 sampai 9"),
     en=("The Adventurer's Inventory", "An adventurer's bag holds items with different abilities: some can be **used**, some can be **worn**, some both, some neither. Each ability is one interface; the bag only stores `IBarang *` and asks with `dynamic_cast` when needed.\n\n"
         "- `IBarang` (item): `virtual string nama() const = 0`; `virtual int berat() const = 0` (weight);\n- `IBisaDipakai` (usable): `virtual string pakai() = 0` (use; returns the sentence to print); `virtual bool habis() const = 0` (used up);\n- `IBisaDikenakan` (wearable): `virtual int daya() const = 0` (power).\n\n"
         "Items:\n\n"
         "- `Batu` (stone; name, weight) — only `IBarang`;\n"
         "- `Ramuan` (potion; name, weight, doses `isi`) — `IBarang`, `IBisaDipakai`: `pakai()` reduces the doses by one and returns `Meminum <name>, sisa <doses>`; used up when the doses reach 0;\n"
         "- `Pedang` (sword; name, weight, power) — `IBarang`, `IBisaDikenakan`;\n"
         "- `Jimat` (amulet; name, weight, power) — all three: `pakai()` increases the power by one and returns `Menggosok <name>, daya <power>`; never used up.\n\n"
         "First input line: the weight capacity K of the bag. Then commands until `selesai`; items are kept in `IBarang *tas[8]`:\n\n"
         "- `ambil batu <name> <weight>`, `ambil ramuan <name> <weight> <doses>`, `ambil pedang <name> <weight> <power>`, `ambil jimat <name> <weight> <power>` (pick up): if the weight in the bag + the item's weight exceeds K, print `Tas penuh: <name>` (the item does not go in); otherwise put it in and print `Ambil <name> (<weight in the bag>/<K>)`;\n"
         "- `pakai <name>`: if the item is not an `IBisaDipakai`, print `<name> tidak bisa dipakai`; if it is, print the result of `pakai()`, and if `habis()` holds afterwards, print `<name> habis` and remove the item from the bag;\n"
         "- `kenakan <name>` (wear): if it is not an `IBisaDikenakan`, print `<name> tidak bisa dikenakan`; if it is, it becomes the **only** item worn (replacing the previous one) and print `Mengenakan <name> (daya <power>)`;\n"
         "- `buang <name>` (drop): print `Buang <name>` and remove it from the bag; if it was being worn, nothing is worn any more.\n\n"
         "For `pakai`, `kenakan`, `buang`: if no item of that name is in the bag, print `Tidak ada <name>`. An item that leaves the bag is `delete`d.\n\n"
         "At the end print `Tas: <count> barang, berat <weight in the bag>` and then `Dikenakan: <name> (daya <current power>)` or `Dikenakan: -`.\n\n"
         "Example: K = 10; `ambil pedang Naga 4 7`, `ambil ramuan Merah 2 2`, `ambil batu Kali 5`, `ambil jimat Bulan 1 3`, `kenakan Merah`, `kenakan Naga`, `pakai Naga`, `pakai Merah`, `pakai Merah`, `pakai Merah`, `pakai Bulan`, `kenakan Bulan`, `pakai Bulan`, `buang Naga`, `selesai` →\n\n"
         "```\nAmbil Naga (4/10)\nAmbil Merah (6/10)\nTas penuh: Kali\nAmbil Bulan (7/10)\nMerah tidak bisa dikenakan\nMengenakan Naga (daya 7)\nNaga tidak bisa dipakai\nMeminum Merah, sisa 1\nMeminum Merah, sisa 0\nMerah habis\nTidak ada Merah\nMenggosok Bulan, daya 4\nMengenakan Bulan (daya 4)\nMenggosok Bulan, daya 5\nBuang Naga\nTas: 1 barang, berat 1\nDikenakan: Bulan (daya 5)\n```" + W_EN,
         "First line: K. Then command lines, ending with `selesai`.", "Lines as in the example.", "8 ≤ K ≤ 20; at most 16 commands and at most 8 `ambil` commands; a name is never used twice in `ambil`; weights 1 to 6; doses 1 to 3; power 1 to 9"),
     ar=("مخزون المغامر", "حقيبة المغامر فيها أغراض تختلف قدراتها: منها ما **يُستعمل**، ومنها ما **يُلبس**، ومنها ما يجمع الاثنين، ومنها ما لا هذا ولا ذاك. كل قدرة واجهة؛ والحقيبة تحفظ `IBarang *` فقط وتسأل بـ `dynamic_cast` عند الحاجة.\n\n"
         "- `IBarang` (غرض): `virtual string nama() const = 0`؛ و `virtual int berat() const = 0` (الوزن)؛\n- `IBisaDipakai` (يُستعمل): `virtual string pakai() = 0` (استعمال؛ تُرجع الجملة التي تُطبع)؛ و `virtual bool habis() const = 0` (نفد)؛\n- `IBisaDikenakan` (يُلبس): `virtual int daya() const = 0` (القوة).\n\n"
         "الأغراض:\n\n"
         "- `Batu` (حجر؛ الاسم والوزن) — `IBarang` فقط؛\n"
         "- `Ramuan` (جرعة؛ الاسم والوزن وعدد الجرعات `isi`) — `IBarang` و `IBisaDipakai`: `pakai()` تنقص الجرعات واحدة وتُرجع `Meminum <الاسم>, sisa <الجرعات>`؛ وتنفد حين تصير الجرعات 0؛\n"
         "- `Pedang` (سيف؛ الاسم والوزن والقوة) — `IBarang` و `IBisaDikenakan`؛\n"
         "- `Jimat` (تميمة؛ الاسم والوزن والقوة) — الثلاث كلها: `pakai()` تزيد القوة واحدًا وتُرجع `Menggosok <الاسم>, daya <القوة>`؛ ولا تنفد أبدًا.\n\n"
         "السطر الأول من المدخل: سعة الحقيبة بالوزن K. ثم أوامر حتى `selesai`؛ والأغراض تُحفظ في `IBarang *tas[8]`:\n\n"
         "- `ambil batu <الاسم> <الوزن>` و `ambil ramuan <الاسم> <الوزن> <الجرعات>` و `ambil pedang <الاسم> <الوزن> <القوة>` و `ambil jimat <الاسم> <الوزن> <القوة>` (التقاط): إذا تجاوز وزن ما في الحقيبة + وزن الغرض K فاطبع `Tas penuh: <الاسم>` (ولا يدخل الغرض)؛ وإلا فأدخله واطبع `Ambil <الاسم> (<وزن ما في الحقيبة>/<K>)`؛\n"
         "- `pakai <الاسم>`: إذا لم يكن الغرض `IBisaDipakai` فاطبع `<الاسم> tidak bisa dipakai`؛ وإن كان فاطبع ناتج `pakai()`، وإذا تحقق `habis()` بعد ذلك فاطبع `<الاسم> habis` وأخرج الغرض من الحقيبة؛\n"
         "- `kenakan <الاسم>` (لبس): إذا لم يكن `IBisaDikenakan` فاطبع `<الاسم> tidak bisa dikenakan`؛ وإن كان فيصير الغرض **الوحيد** الملبوس (بدل السابق) واطبع `Mengenakan <الاسم> (daya <القوة>)`؛\n"
         "- `buang <الاسم>` (رمي): اطبع `Buang <الاسم>` وأخرجه من الحقيبة؛ وإن كان ملبوسًا فلا شيء ملبوس بعد ذلك.\n\n"
         "في `pakai` و `kenakan` و `buang`: إذا لم يكن في الحقيبة غرض بذلك الاسم فاطبع `Tidak ada <الاسم>`. والغرض الذي يخرج من الحقيبة يُحذف بـ `delete`.\n\n"
         "في النهاية اطبع `Tas: <العدد> barang, berat <وزن ما في الحقيبة>` ثم `Dikenakan: <الاسم> (daya <القوة الحالية>)` أو `Dikenakan: -`.\n\n"
         "مثال: K = 10؛ `ambil pedang Naga 4 7` و `ambil ramuan Merah 2 2` و `ambil batu Kali 5` و `ambil jimat Bulan 1 3` و `kenakan Merah` و `kenakan Naga` و `pakai Naga` و `pakai Merah` و `pakai Merah` و `pakai Merah` و `pakai Bulan` و `kenakan Bulan` و `pakai Bulan` و `buang Naga` و `selesai` ←\n\n"
         "```\nAmbil Naga (4/10)\nAmbil Merah (6/10)\nTas penuh: Kali\nAmbil Bulan (7/10)\nMerah tidak bisa dikenakan\nMengenakan Naga (daya 7)\nNaga tidak bisa dipakai\nMeminum Merah, sisa 1\nMeminum Merah, sisa 0\nMerah habis\nTidak ada Merah\nMenggosok Bulan, daya 4\nMengenakan Bulan (daya 4)\nMenggosok Bulan, daya 5\nBuang Naga\nTas: 1 barang, berat 1\nDikenakan: Bulan (daya 5)\n```" + W_AR,
         "السطر الأول: K. ثم أسطر أوامر تنتهي بـ `selesai`.", "أسطر كما في المثال.", "8 ≤ K ≤ 20؛ 16 أمرًا على الأكثر و8 أوامر `ambil` على الأكثر؛ الاسم لا يتكرر في `ambil`؛ الأوزان من 1 إلى 6؛ الجرعات من 1 إلى 3؛ والقوة من 1 إلى 9"))

soal("pencatat-berlapis", "sulit", "trimmed", '''k = {2: 0, 3: 1}.get(i, r.randint(1, 4))
print(k)
for _ in range(k):
    j = r.choice(['nomor', 'tanda', 'saring'])
    if j == 'saring':
        print(j, r.randint(1, 3))
    else:
        print(j)
q = r.randint(3, 9)
print(q)
for t in range(q):
    x = r.random()
    if t == 0 or x < 0.4:
        print('setor', r.randint(1, 3), r.randint(1, 50) * 10)
    elif x < 0.75:
        print('tarik', r.randint(1, 3), r.randint(1, 50) * 10)
    else:
        a, b = r.sample([1, 2, 3], 2)
        print('transfer', a, b, r.randint(1, 50) * 10)
''',
     program(r'''
class IPencatat {
public:
    virtual ~IPencatat() {
    }

    virtual void catat(int tingkat, const string &pesan) = 0;
};

class PencatatLayar : public IPencatat {
public:
    void catat(int tingkat, const string &pesan) override {
        cout << pesan << endl;
    }
};

class PencatatNomor : public IPencatat {
private:
    IPencatat *dalam;
    int nomor;

public:
    PencatatNomor(IPencatat *d) : dalam(d), nomor(0) {
    }

    ~PencatatNomor() override {
        delete dalam;
    }

    void catat(int tingkat, const string &pesan) override {
        nomor++;
        dalam->catat(tingkat, "#" + to_string(nomor) + " " + pesan);
    }
};

class PencatatTanda : public IPencatat {
private:
    IPencatat *dalam;

public:
    PencatatTanda(IPencatat *d) : dalam(d) {
    }

    ~PencatatTanda() override {
        delete dalam;
    }

    void catat(int tingkat, const string &pesan) override {
        string tanda = "[INFO] ";
        if (tingkat == 2) {
            tanda = "[AWAS] ";
        } else if (tingkat == 3) {
            tanda = "[GALAT] ";
        }
        dalam->catat(tingkat, tanda + pesan);
    }
};

class PencatatSaring : public IPencatat {
private:
    IPencatat *dalam;
    int minimal;

public:
    PencatatSaring(IPencatat *d, int m) : dalam(d), minimal(m) {
    }

    ~PencatatSaring() override {
        delete dalam;
    }

    void catat(int tingkat, const string &pesan) override {
        if (tingkat >= minimal) {
            dalam->catat(tingkat, pesan);
        }
    }
};

class Bank {
private:
    int saldo[3];
    IPencatat *pencatat;

    void periksaTipis(int r) {
        if (saldo[r - 1] < 100) {
            pencatat->catat(2, "saldo " + to_string(r) + " menipis");
        }
    }

public:
    Bank(IPencatat *p) : pencatat(p) {
        for (int k = 0; k < 3; k++) {
            saldo[k] = 0;
        }
    }

    void setor(int r, int jumlah) {
        saldo[r - 1] += jumlah;
        pencatat->catat(1, "setor " + to_string(r) + " " + to_string(jumlah));
    }

    void tarik(int r, int jumlah) {
        string pesan = "tarik " + to_string(r) + " " + to_string(jumlah);
        if (jumlah > saldo[r - 1]) {
            pencatat->catat(3, pesan + " ditolak");
            return;
        }
        saldo[r - 1] -= jumlah;
        pencatat->catat(1, pesan);
        periksaTipis(r);
    }

    void transfer(int dari, int ke, int jumlah) {
        string pesan = "transfer " + to_string(dari) + " " + to_string(ke) + " " + to_string(jumlah);
        if (jumlah > saldo[dari - 1]) {
            pencatat->catat(3, pesan + " ditolak");
            return;
        }
        saldo[dari - 1] -= jumlah;
        saldo[ke - 1] += jumlah;
        pencatat->catat(1, pesan);
        periksaTipis(dari);
    }

    void cetakSaldo() const {
        cout << "Saldo: " << saldo[0] << " " << saldo[1] << " " << saldo[2] << endl;
    }
};''', r'''    int banyak;
    cin >> banyak;
    string jenis[4];
    int batas[4];
    for (int a = 0; a < banyak; a++) {
        cin >> jenis[a];
        batas[a] = 0;
        if (jenis[a] == "saring") {
            cin >> batas[a];
        }
    }
    IPencatat *pencatat = new PencatatLayar;
    for (int a = banyak - 1; a >= 0; a--) {
        if (jenis[a] == "nomor") {
            pencatat = new PencatatNomor(pencatat);
        } else if (jenis[a] == "tanda") {
            pencatat = new PencatatTanda(pencatat);
        } else {
            pencatat = new PencatatSaring(pencatat, batas[a]);
        }
    }
    Bank bank(pencatat);
    int q;
    cin >> q;
    for (int t = 0; t < q; t++) {
        string perintah;
        cin >> perintah;
        if (perintah == "setor") {
            int r, jumlah;
            cin >> r >> jumlah;
            bank.setor(r, jumlah);
        } else if (perintah == "tarik") {
            int r, jumlah;
            cin >> r >> jumlah;
            bank.tarik(r, jumlah);
        } else {
            int dari, ke, jumlah;
            cin >> dari >> ke >> jumlah;
            bank.transfer(dari, ke, jumlah);
        }
    }
    bank.cetakSaldo();
    delete pencatat;''', "string"), wajib=W,
     id=("Pencatat Berlapis", "Class `Bank` mencatat setiap kejadian lewat sebuah `IPencatat *` yang diberikan dari luar. Karena bank hanya mengenal interface itu, pencatatnya boleh berupa **lapisan-lapisan**: sebuah pencatat yang membungkus pencatat lain, mengubah atau menyaring pesan, lalu meneruskannya ke dalam. Lapisan itu sendiri juga sebuah `IPencatat`.\n\n"
         "Interface `IPencatat`: `virtual void catat(int tingkat, const string &pesan) = 0` (tingkat 1 = info, 2 = awas, 3 = galat).\n\n"
         "- `PencatatLayar` — paling dalam: mencetak pesan apa adanya;\n"
         "- `PencatatNomor(dalam)` — menghitung pesan yang sampai kepadanya (mulai 1) dan meneruskan `#<nomor> <pesan>`;\n"
         "- `PencatatTanda(dalam)` — meneruskan pesan dengan awalan `[INFO] `, `[AWAS] `, atau `[GALAT] ` menurut tingkatnya;\n"
         "- `PencatatSaring(dalam, m)` — meneruskan pesan tanpa perubahan hanya bila tingkatnya ≥ m; selain itu pesan hilang.\n\n"
         "Tiap lapisan menyimpan `IPencatat *dalam`, meneruskan dengan tingkat yang sama, dan menghapus `dalam` di destruktornya.\n\n"
         "Class `Bank` (tiga rekening bernomor 1–3, saldo awal 0; konstruktor `Bank(IPencatat *p)`):\n\n"
         "- `setor(r, j)`: saldo bertambah; catat tingkat 1 `setor <r> <j>`;\n"
         "- `tarik(r, j)`: bila j melebihi saldo, catat tingkat 3 `tarik <r> <j> ditolak`; bila tidak, saldo berkurang, catat tingkat 1 `tarik <r> <j>`, lalu bila saldo rekening itu kini kurang dari 100 catat tingkat 2 `saldo <r> menipis`;\n"
         "- `transfer(a, b, j)`: bila j melebihi saldo a, catat tingkat 3 `transfer <a> <b> <j> ditolak`; bila tidak, pindahkan, catat tingkat 1 `transfer <a> <b> <j>`, lalu bila saldo a kini kurang dari 100 catat tingkat 2 `saldo <a> menipis`.\n\n"
         "Masukan: k, lalu k baris lapisan **dari yang paling luar** (`nomor`, `tanda`, atau `saring <m>`); yang paling dalam selalu `PencatatLayar`. Bank memanggil lapisan paling luar. Lalu q dan q perintah (`setor <r> <j>`, `tarik <r> <j>`, `transfer <a> <b> <j>`). Di akhir cetak langsung `Saldo: <s1> <s2> <s3>`.\n\n"
         "Contoh: lapisan `nomor`, `saring 2`, `tanda`; perintah `setor 1 500`, `tarik 1 450`, `tarik 2 100`, `transfer 1 3 50` →\n\n```\n[AWAS] #3 saldo 1 menipis\n[GALAT] #4 tarik 2 100 ditolak\n[AWAS] #6 saldo 1 menipis\nSaldo: 0 0 50\n```\n\n"
         "Dengan lapisan `tanda`, `nomor` dan perintah `setor 2 300`, `tarik 2 400`:\n\n```\n#1 [INFO] setor 2 300\n#2 [GALAT] tarik 2 400 ditolak\nSaldo: 0 300 0\n```" + W_ID,
         "Baris pertama: k. Lalu k baris lapisan. Lalu q, dan q baris perintah.", "Baris-baris catatan, lalu baris `Saldo`.", "0 ≤ k ≤ 4; 1 ≤ q ≤ 9; jumlah uang kelipatan 10, dari 10 sampai 500; pada `transfer`, a ≠ b; 1 ≤ m ≤ 3"),
     en=("Layered Loggers", "The class `Bank` logs every event through an `IPencatat *` given from outside. Because the bank knows only that interface, its logger may consist of **layers**: a logger that wraps another logger, changes or filters the message, and passes it inward. A layer is itself an `IPencatat`.\n\n"
         "Interface `IPencatat` (logger): `virtual void catat(int tingkat, const string &pesan) = 0` (level 1 = info, 2 = warning, 3 = error).\n\n"
         "- `PencatatLayar` (screen) — the innermost: prints the message as it is;\n"
         "- `PencatatNomor(dalam)` (numbering) — counts the messages that reach it (from 1) and passes on `#<number> <message>`;\n"
         "- `PencatatTanda(dalam)` (tagging) — passes the message on with the prefix `[INFO] `, `[AWAS] ` or `[GALAT] ` according to its level;\n"
         "- `PencatatSaring(dalam, m)` (filter) — passes the message on unchanged only if its level ≥ m; otherwise the message is dropped.\n\n"
         "Each layer keeps `IPencatat *dalam` (the inner logger), passes messages on with the same level, and deletes `dalam` in its destructor.\n\n"
         "Class `Bank` (three accounts numbered 1–3, initial balance 0; constructor `Bank(IPencatat *p)`):\n\n"
         "- `setor(r, j)` (deposit): the balance grows; log level 1 `setor <r> <j>`;\n"
         "- `tarik(r, j)` (withdraw): if j exceeds the balance, log level 3 `tarik <r> <j> ditolak`; otherwise the balance shrinks, log level 1 `tarik <r> <j>`, then if the balance of that account is now below 100 log level 2 `saldo <r> menipis`;\n"
         "- `transfer(a, b, j)`: if j exceeds the balance of a, log level 3 `transfer <a> <b> <j> ditolak`; otherwise move the money, log level 1 `transfer <a> <b> <j>`, then if the balance of a is now below 100 log level 2 `saldo <a> menipis`.\n\n"
         "Input: k, then k layer lines **from the outermost** (`nomor`, `tanda`, or `saring <m>`); the innermost is always a `PencatatLayar`. The bank calls the outermost layer. Then q and q commands (`setor <r> <j>`, `tarik <r> <j>`, `transfer <a> <b> <j>`). At the end print directly `Saldo: <s1> <s2> <s3>`.\n\n"
         "Example: layers `nomor`, `saring 2`, `tanda`; commands `setor 1 500`, `tarik 1 450`, `tarik 2 100`, `transfer 1 3 50` →\n\n```\n[AWAS] #3 saldo 1 menipis\n[GALAT] #4 tarik 2 100 ditolak\n[AWAS] #6 saldo 1 menipis\nSaldo: 0 0 50\n```\n\n"
         "With layers `tanda`, `nomor` and commands `setor 2 300`, `tarik 2 400`:\n\n```\n#1 [INFO] setor 2 300\n#2 [GALAT] tarik 2 400 ditolak\nSaldo: 0 300 0\n```" + W_EN,
         "First line: k. Then k layer lines. Then q, and q command lines.", "The log lines, then the `Saldo` line.", "0 ≤ k ≤ 4; 1 ≤ q ≤ 9; amounts are multiples of 10, from 10 to 500; in `transfer`, a ≠ b; 1 ≤ m ≤ 3"),
     ar=("مسجِّلات متعددة الطبقات", "الصنف `Bank` يسجّل كل حدث عبر `IPencatat *` يُعطى له من الخارج. ولأن البنك لا يعرف إلا تلك الواجهة، يجوز أن يتكوّن مسجِّله من **طبقات**: مسجِّل يغلّف مسجِّلًا آخر، فيغيّر الرسالة أو يصفّيها ثم يمرّرها إلى الداخل. والطبقة نفسها `IPencatat` أيضًا.\n\n"
         "الواجهة `IPencatat` (مسجِّل): `virtual void catat(int tingkat, const string &pesan) = 0` (المستوى 1 = معلومة، 2 = تحذير، 3 = خطأ).\n\n"
         "- `PencatatLayar` (الشاشة) — الأعمق: يطبع الرسالة كما هي؛\n"
         "- `PencatatNomor(dalam)` (ترقيم) — يعدّ الرسائل التي تصله (من 1) ويمرّر `#<الرقم> <الرسالة>`؛\n"
         "- `PencatatTanda(dalam)` (وسم) — يمرّر الرسالة مسبوقة بـ `[INFO] ` أو `[AWAS] ` أو `[GALAT] ` بحسب مستواها؛\n"
         "- `PencatatSaring(dalam, m)` (تصفية) — يمرّر الرسالة دون تغيير فقط إذا كان مستواها ≥ m؛ وإلا تُهمل.\n\n"
         "كل طبقة تحفظ `IPencatat *dalam` (المسجِّل الداخلي) وتمرّر الرسائل بالمستوى نفسه وتحذف `dalam` في هادمها.\n\n"
         "الصنف `Bank` (ثلاثة حسابات مرقّمة 1–3، والرصيد الابتدائي 0؛ والباني `Bank(IPencatat *p)`):\n\n"
         "- `setor(r, j)` (إيداع): يزيد الرصيد؛ سجِّل بالمستوى 1 `setor <r> <j>`؛\n"
         "- `tarik(r, j)` (سحب): إذا تجاوز j الرصيد فسجِّل بالمستوى 3 `tarik <r> <j> ditolak`؛ وإلا ينقص الرصيد وسجِّل بالمستوى 1 `tarik <r> <j>`، ثم إذا صار رصيد ذلك الحساب أقل من 100 فسجِّل بالمستوى 2 `saldo <r> menipis`؛\n"
         "- `transfer(a, b, j)`: إذا تجاوز j رصيد a فسجِّل بالمستوى 3 `transfer <a> <b> <j> ditolak`؛ وإلا انقل المبلغ وسجِّل بالمستوى 1 `transfer <a> <b> <j>`، ثم إذا صار رصيد a أقل من 100 فسجِّل بالمستوى 2 `saldo <a> menipis`.\n\n"
         "المدخل: k ثم k سطر طبقات **من الأبعد خارجًا** (`nomor` أو `tanda` أو `saring <m>`)؛ والأعمق دائمًا `PencatatLayar`. والبنك يستدعي الطبقة الخارجية. ثم q و q أمرًا (`setor <r> <j>` أو `tarik <r> <j>` أو `transfer <a> <b> <j>`). في النهاية اطبع مباشرة `Saldo: <s1> <s2> <s3>`.\n\n"
         "مثال: الطبقات `nomor` و `saring 2` و `tanda`؛ والأوامر `setor 1 500` و `tarik 1 450` و `tarik 2 100` و `transfer 1 3 50` ←\n\n```\n[AWAS] #3 saldo 1 menipis\n[GALAT] #4 tarik 2 100 ditolak\n[AWAS] #6 saldo 1 menipis\nSaldo: 0 0 50\n```\n\n"
         "ومع الطبقتين `tanda` و `nomor` والأمرين `setor 2 300` و `tarik 2 400`:\n\n```\n#1 [INFO] setor 2 300\n#2 [GALAT] tarik 2 400 ditolak\nSaldo: 0 300 0\n```" + W_AR,
         "السطر الأول: k. ثم k سطر طبقات. ثم q و q سطر أوامر.", "أسطر السجل ثم سطر `Saldo`.", "0 ≤ k ≤ 4؛ 1 ≤ q ≤ 9؛ المبالغ من مضاعفات 10، من 10 إلى 500؛ وفي `transfer` يكون a ≠ b؛ 1 ≤ m ≤ 3"))

soal("adu-strategi-nim", "sulit", "trimmed", '''J = ['serakah', 'hemat', 'cerdas', 'bergilir', 'peniru']
m = {2: 1}.get(i, r.randint(2, 5))
print(m)
for _ in range(m):
    print(r.choice(J), r.choice(J), r.randint(1, 4) if i == 3 else r.randint(1, 30))
''',
     program(r'''
class IPemain {
public:
    virtual ~IPemain() {
    }

    virtual string nama() const = 0;
    virtual int ambil(int sisa) = 0;
    virtual void lihat(int ambilanLawan) = 0;
};

class Serakah : public IPemain {
public:
    string nama() const override {
        return "serakah";
    }

    int ambil(int sisa) override {
        return min(3, sisa);
    }

    void lihat(int ambilanLawan) override {
    }
};

class Hemat : public IPemain {
public:
    string nama() const override {
        return "hemat";
    }

    int ambil(int sisa) override {
        return 1;
    }

    void lihat(int ambilanLawan) override {
    }
};

class Cerdas : public IPemain {
public:
    string nama() const override {
        return "cerdas";
    }

    int ambil(int sisa) override {
        if (sisa % 4 != 0) {
            return sisa % 4;
        }
        return 1;
    }

    void lihat(int ambilanLawan) override {
    }
};

class Bergilir : public IPemain {
private:
    int berikut;

public:
    Bergilir() : berikut(1) {
    }

    string nama() const override {
        return "bergilir";
    }

    int ambil(int sisa) override {
        int hasil = min(berikut, sisa);
        berikut = berikut % 3 + 1;
        return hasil;
    }

    void lihat(int ambilanLawan) override {
    }
};

class Peniru : public IPemain {
private:
    int terakhir;

public:
    Peniru() : terakhir(1) {
    }

    string nama() const override {
        return "peniru";
    }

    int ambil(int sisa) override {
        return min(terakhir, sisa);
    }

    void lihat(int ambilanLawan) override {
        terakhir = ambilanLawan;
    }
};

IPemain *buatPemain(const string &jenis) {
    if (jenis == "serakah") {
        return new Serakah;
    }
    if (jenis == "hemat") {
        return new Hemat;
    }
    if (jenis == "cerdas") {
        return new Cerdas;
    }
    if (jenis == "bergilir") {
        return new Bergilir;
    }
    return new Peniru;
}

int tanding(IPemain &a, IPemain &b, int batu) {
    int giliran = 0;
    int pemenang = 0;
    while (batu > 0) {
        int x;
        if (giliran == 0) {
            x = a.ambil(batu);
            b.lihat(x);
        } else {
            x = b.ambil(batu);
            a.lihat(x);
        }
        cout << x << " ";
        batu -= x;
        if (batu == 0) {
            pemenang = giliran;
        }
        giliran = 1 - giliran;
    }
    return pemenang;
}''', r'''    int m;
    cin >> m;
    int menangA = 0;
    int menangB = 0;
    for (int t = 0; t < m; t++) {
        string jenisA, jenisB;
        int batu;
        cin >> jenisA >> jenisB >> batu;
        IPemain *a = buatPemain(jenisA);
        IPemain *b = buatPemain(jenisB);
        if (tanding(*a, *b, batu) == 0) {
            cout << "-> A " << a->nama() << endl;
            menangA++;
        } else {
            cout << "-> B " << b->nama() << endl;
            menangB++;
        }
        delete a;
        delete b;
    }
    cout << "A menang " << menangA << ", B menang " << menangB << endl;''', "string", "algorithm"), wajib=W,
     id=("Adu Strategi Nim", "Dalam permainan Nim ini ada setumpuk batu. Dua pemain bergantian mengambil 1, 2, atau 3 batu (tidak lebih dari yang tersisa); A selalu mulai. Yang mengambil batu **terakhir** menang.\n\n"
         "Wasit hanya mengenal kontrak `IPemain`; strategi apa pun yang memenuhi kontrak itu bisa diadu.\n\n"
         "Interface `IPemain`:\n- `virtual string nama() const = 0`;\n- `virtual int ambil(int sisa) = 0` — banyak batu yang diambil saat tersisa `sisa` batu;\n- `virtual void lihat(int ambilanLawan) = 0` — dipanggil wasit setiap kali **lawan** selesai mengambil.\n\n"
         "Lima strategi:\n\n"
         "- `Serakah` (`serakah`): mengambil 3, atau semua sisa bila kurang dari 3;\n"
         "- `Hemat` (`hemat`): selalu 1;\n"
         "- `Cerdas` (`cerdas`): mengambil `sisa % 4` bila hasilnya bukan 0, selain itu 1;\n"
         "- `Bergilir` (`bergilir`): ambilan pertamanya 1, kedua 2, ketiga 3, keempat 1 lagi, dan seterusnya; bila sisa kurang dari itu, ia mengambil semua sisa (gilirannya tetap maju);\n"
         "- `Peniru` (`peniru`): mengambil sebanyak ambilan terakhir lawan (1 bila lawan belum pernah mengambil), atau semua sisa bila kurang.\n\n"
         "Hanya `Peniru` yang memakai `lihat`; yang lain mengisinya dengan badan kosong. Tulis `IPemain *buatPemain(const string &jenis)` dan `int tanding(IPemain &a, IPemain &b, int batu)` yang menjalankan satu pertandingan.\n\n"
         "Masukan: m, lalu m pertandingan `<strategi A> <strategi B> <banyak batu>`. Tiap pertandingan memakai dua objek pemain **baru**. Untuk tiap pertandingan cetak satu baris: semua ambilan berurutan dipisah spasi, lalu `-> A <nama>` atau `-> B <nama>` (pemenangnya). Di akhir cetak `A menang <x>, B menang <y>`.\n\n"
         "Contoh: `serakah hemat 10`, `peniru bergilir 9`, `cerdas serakah 8` →\n\n```\n3 1 3 1 2 -> A serakah\n1 1 1 2 2 2 -> B bergilir\n1 3 1 3 -> B serakah\nA menang 1, B menang 2\n```" + W_ID,
         "Baris pertama: m. Lalu m baris pertandingan.", "m baris, lalu satu baris ringkasan.", "1 ≤ m ≤ 5; 1 ≤ banyak batu ≤ 30"),
     en=("A Contest of Nim Strategies", "In this game of Nim there is a pile of stones. Two players take turns removing 1, 2 or 3 stones (never more than are left); A always starts. Whoever takes the **last** stone wins.\n\n"
         "The referee knows only the contract `IPemain`; any strategy that satisfies the contract can compete.\n\n"
         "Interface `IPemain` (player):\n- `virtual string nama() const = 0`;\n- `virtual int ambil(int sisa) = 0` — how many stones to take when `sisa` stones are left;\n- `virtual void lihat(int ambilanLawan) = 0` — called by the referee every time the **opponent** has taken stones (with the number taken).\n\n"
         "Five strategies:\n\n"
         "- `Serakah` (greedy; `serakah`): takes 3, or all that is left if fewer than 3;\n"
         "- `Hemat` (frugal; `hemat`): always 1;\n"
         "- `Cerdas` (clever; `cerdas`): takes `sisa % 4` if that is not 0, otherwise 1;\n"
         "- `Bergilir` (cycling; `bergilir`): its first take is 1, the second 2, the third 3, the fourth 1 again, and so on; if fewer stones are left it takes all of them (its cycle still advances);\n"
         "- `Peniru` (copycat; `peniru`): takes as many as the opponent's last take (1 if the opponent has not taken yet), or all that is left if fewer.\n\n"
         "Only `Peniru` uses `lihat`; the others give it an empty body. Write `IPemain *buatPemain(const string &jenis)` and `int tanding(IPemain &a, IPemain &b, int batu)` that plays one match.\n\n"
         "Input: m, then m matches `<strategy A> <strategy B> <number of stones>`. Each match uses two **new** player objects. For each match print one line: all the takes in order separated by spaces, then `-> A <name>` or `-> B <name>` (the winner). At the end print `A menang <x>, B menang <y>` (A wins x, B wins y).\n\n"
         "Example: `serakah hemat 10`, `peniru bergilir 9`, `cerdas serakah 8` →\n\n```\n3 1 3 1 2 -> A serakah\n1 1 1 2 2 2 -> B bergilir\n1 3 1 3 -> B serakah\nA menang 1, B menang 2\n```" + W_EN,
         "First line: m. Then m match lines.", "m lines, then one summary line.", "1 ≤ m ≤ 5; 1 ≤ number of stones ≤ 30"),
     ar=("مباراة استراتيجيات نيم", "في لعبة نيم هذه كومة من الحجارة. لاعبان يتناوبان على أخذ 1 أو 2 أو 3 حجارة (لا أكثر من الباقي)؛ و A يبدأ دائمًا. ومن يأخذ الحجر **الأخير** يفوز.\n\n"
         "الحَكَم لا يعرف إلا العقد `IPemain`؛ وأي استراتيجية تحقق العقد يمكن أن تتبارى.\n\n"
         "الواجهة `IPemain` (لاعب):\n- `virtual string nama() const = 0`؛\n- `virtual int ambil(int sisa) = 0` — عدد الحجارة المأخوذة حين يبقى `sisa` حجرًا؛\n- `virtual void lihat(int ambilanLawan) = 0` — يستدعيها الحَكَم كلما أخذ **الخصم** (مع العدد المأخوذ).\n\n"
         "خمس استراتيجيات:\n\n"
         "- `Serakah` (طمّاع؛ `serakah`): يأخذ 3، أو كل الباقي إن كان أقل من 3؛\n"
         "- `Hemat` (مقتصد؛ `hemat`): 1 دائمًا؛\n"
         "- `Cerdas` (ذكي؛ `cerdas`): يأخذ `sisa % 4` إن لم يكن 0، وإلا 1؛\n"
         "- `Bergilir` (دوري؛ `bergilir`): أخذته الأولى 1 والثانية 2 والثالثة 3 والرابعة 1 من جديد وهكذا؛ وإن كان الباقي أقل أخذ كل الباقي (ودورته تتقدم مع ذلك)؛\n"
         "- `Peniru` (مقلِّد؛ `peniru`): يأخذ بقدر آخر أخذة للخصم (1 إن لم يأخذ الخصم بعد)، أو كل الباقي إن كان أقل.\n\n"
         "`Peniru` وحده يستعمل `lihat`؛ والبقية تعطيها جسمًا فارغًا. اكتب `IPemain *buatPemain(const string &jenis)` و `int tanding(IPemain &a, IPemain &b, int batu)` التي تلعب مباراة واحدة.\n\n"
         "المدخل: m ثم m مباراة `<استراتيجية A> <استراتيجية B> <عدد الحجارة>`. كل مباراة تستعمل كائنَي لاعبين **جديدين**. لكل مباراة اطبع سطرًا واحدًا: كل الأخذات بالترتيب تفصل بينها مسافات، ثم `-> A <الاسم>` أو `-> B <الاسم>` (الفائز). في النهاية اطبع `A menang <x>, B menang <y>` (فاز A بـ x وفاز B بـ y).\n\n"
         "مثال: `serakah hemat 10` و `peniru bergilir 9` و `cerdas serakah 8` ←\n\n```\n3 1 3 1 2 -> A serakah\n1 1 1 2 2 2 -> B bergilir\n1 3 1 3 -> B serakah\nA menang 1, B menang 2\n```" + W_AR,
         "السطر الأول: m. ثم m سطر مباريات.", "m سطرًا ثم سطر ملخص.", "1 ≤ m ≤ 5؛ 1 ≤ عدد الحجارة ≤ 30"))

soal("iterator-koleksi", "sulit", "trimmed", '''n = {2: 2}.get(i, r.randint(3, 8))
print(n)
for k in range(n):
    x = r.random()
    if k == 0 or x < 0.3:
        m = r.randint(0 if i == 4 else 1, 6)
        print('larik', m, *[r.randint(-20, 20) for _ in range(m)])
    elif x < 0.5:
        a = r.randint(-5, 10)
        print('rentang', a, a + r.randint(-2, 12), r.randint(1, 4))
    elif x < 0.78:
        print('genap', r.randint(1, k))
    else:
        print('gabung', r.randint(1, k), r.randint(1, k))
''',
     program(r'''
class IIterator {
public:
    virtual ~IIterator() {
    }

    virtual bool ada() const = 0;
    virtual int nilai() const = 0;
    virtual void maju() = 0;
};

class IKoleksi {
public:
    virtual ~IKoleksi() {
    }

    virtual IIterator *buatIterator() const = 0;
};

class IteratorLarik : public IIterator {
private:
    const int *data;
    int banyak;
    int posisi;

public:
    IteratorLarik(const int *d, int n) : data(d), banyak(n), posisi(0) {
    }

    bool ada() const override {
        return posisi < banyak;
    }

    int nilai() const override {
        return data[posisi];
    }

    void maju() override {
        posisi++;
    }
};

class KoleksiLarik : public IKoleksi {
private:
    int data[10];
    int banyak;

public:
    KoleksiLarik() : banyak(0) {
    }

    void tambah(int x) {
        data[banyak] = x;
        banyak++;
    }

    IIterator *buatIterator() const override {
        return new IteratorLarik(data, banyak);
    }
};

class IteratorRentang : public IIterator {
private:
    int kini;
    int akhir;
    int langkah;

public:
    IteratorRentang(int a, int b, int s) : kini(a), akhir(b), langkah(s) {
    }

    bool ada() const override {
        return kini <= akhir;
    }

    int nilai() const override {
        return kini;
    }

    void maju() override {
        kini += langkah;
    }
};

class KoleksiRentang : public IKoleksi {
private:
    int awal;
    int akhir;
    int langkah;

public:
    KoleksiRentang(int a, int b, int s) : awal(a), akhir(b), langkah(s) {
    }

    IIterator *buatIterator() const override {
        return new IteratorRentang(awal, akhir, langkah);
    }
};

class IteratorGenap : public IIterator {
private:
    IIterator *dalam;

    void lewati() {
        while (dalam->ada() && dalam->nilai() % 2 != 0) {
            dalam->maju();
        }
    }

public:
    IteratorGenap(IIterator *d) : dalam(d) {
        lewati();
    }

    ~IteratorGenap() override {
        delete dalam;
    }

    bool ada() const override {
        return dalam->ada();
    }

    int nilai() const override {
        return dalam->nilai();
    }

    void maju() override {
        dalam->maju();
        lewati();
    }
};

class KoleksiGenap : public IKoleksi {
private:
    const IKoleksi *sumber;

public:
    KoleksiGenap(const IKoleksi *s) : sumber(s) {
    }

    IIterator *buatIterator() const override {
        return new IteratorGenap(sumber->buatIterator());
    }
};

class IteratorGabung : public IIterator {
private:
    IIterator *kiri;
    IIterator *kanan;

public:
    IteratorGabung(IIterator *a, IIterator *b) : kiri(a), kanan(b) {
    }

    ~IteratorGabung() override {
        delete kiri;
        delete kanan;
    }

    bool ada() const override {
        return kiri->ada() || kanan->ada();
    }

    int nilai() const override {
        if (kiri->ada()) {
            return kiri->nilai();
        }
        return kanan->nilai();
    }

    void maju() override {
        if (kiri->ada()) {
            kiri->maju();
        } else {
            kanan->maju();
        }
    }
};

class KoleksiGabung : public IKoleksi {
private:
    const IKoleksi *kiri;
    const IKoleksi *kanan;

public:
    KoleksiGabung(const IKoleksi *a, const IKoleksi *b) : kiri(a), kanan(b) {
    }

    IIterator *buatIterator() const override {
        return new IteratorGabung(kiri->buatIterator(), kanan->buatIterator());
    }
};

void cetak(const string &label, const IKoleksi &k) {
    IIterator *it = k.buatIterator();
    int banyak = 0;
    int jumlah = 0;
    cout << label << ":";
    while (it->ada()) {
        cout << " " << it->nilai();
        banyak++;
        jumlah += it->nilai();
        it->maju();
    }
    delete it;
    cout << " | banyak " << banyak << ", jumlah " << jumlah << endl;
}''', r'''    int n;
    cin >> n;
    IKoleksi *koleksi[8];
    for (int k = 0; k < n; k++) {
        string jenis;
        cin >> jenis;
        if (jenis == "larik") {
            int m;
            cin >> m;
            KoleksiLarik *larik = new KoleksiLarik;
            for (int a = 0; a < m; a++) {
                int x;
                cin >> x;
                larik->tambah(x);
            }
            koleksi[k] = larik;
        } else if (jenis == "rentang") {
            int a, b, s;
            cin >> a >> b >> s;
            koleksi[k] = new KoleksiRentang(a, b, s);
        } else if (jenis == "genap") {
            int sumber;
            cin >> sumber;
            koleksi[k] = new KoleksiGenap(koleksi[sumber - 1]);
        } else {
            int kiri, kanan;
            cin >> kiri >> kanan;
            koleksi[k] = new KoleksiGabung(koleksi[kiri - 1], koleksi[kanan - 1]);
        }
    }
    for (int k = 0; k < n; k++) {
        cetak("K" + to_string(k + 1), *koleksi[k]);
    }
    for (int k = 0; k < n; k++) {
        delete koleksi[k];
    }''', "string"), wajib=W,
     id=("Iterator Koleksi", "ADT \"koleksi yang bisa ditelusuri\" dirumuskan sebagai **dua interface**. Kode yang menelusuri tidak pernah tahu apakah isinya tersimpan di larik, dihitung saat diminta, atau diambil dari koleksi lain.\n\n"
         "- `IIterator`: `virtual bool ada() const = 0` (masih ada nilai?); `virtual int nilai() const = 0` (nilai saat ini); `virtual void maju() = 0`;\n"
         "- `IKoleksi`: `virtual IIterator *buatIterator() const = 0` — iterator baru di awal koleksi, dibuat dengan `new`; **pemanggil** yang menghapusnya.\n\n"
         "Empat koleksi, masing-masing dengan class iteratornya sendiri:\n\n"
         "- `KoleksiLarik` — menyimpan nilai-nilainya di larik (`void tambah(int x)`);\n"
         "- `KoleksiRentang(a, b, s)` — nilai a, a + s, a + 2s, … selama tidak melebihi b; tidak menyimpan larik apa pun;\n"
         "- `KoleksiGenap(sumber)` — nilai-nilai **genap** dari koleksi `sumber`, dalam urutan yang sama; iteratornya membungkus iterator sumber dan melewati nilai ganjil;\n"
         "- `KoleksiGabung(kiri, kanan)` — semua nilai `kiri` disusul semua nilai `kanan`; iteratornya membungkus dua iterator.\n\n"
         "`KoleksiGenap` dan `KoleksiGabung` hanya menyimpan `const IKoleksi *` (tidak memilikinya) dan tidak menyalin nilai apa pun. Iterator pembungkus menghapus iterator yang dibungkusnya.\n\n"
         "Tulis `void cetak(const string &label, const IKoleksi &k)` yang — hanya lewat kedua interface — mencetak `<label>:`, lalu tiap nilai didahului satu spasi, lalu ` | banyak <n>, jumlah <s>`.\n\n"
         "Masukan: n, lalu n definisi; koleksi ke-i (mulai 1) berlabel `K<i>`: `larik <m> <x1> … <xm>`, `rentang <a> <b> <s>`, `genap <i>`, atau `gabung <i> <j>` — i dan j selalu menunjuk koleksi yang **sudah** didefinisikan. Sesudah semuanya dibuat, cetak setiap koleksi menurut urutan.\n\n"
         "Contoh: `larik 4 3 8 -2 5`, `rentang 1 10 3`, `genap 1`, `gabung 3 2`, `genap 4` →\n\n```\nK1: 3 8 -2 5 | banyak 4, jumlah 14\nK2: 1 4 7 10 | banyak 4, jumlah 22\nK3: 8 -2 | banyak 2, jumlah 6\nK4: 8 -2 1 4 7 10 | banyak 6, jumlah 28\nK5: 8 -2 4 10 | banyak 4, jumlah 20\n```\n\nKoleksi kosong dicetak `K1: | banyak 0, jumlah 0`." + W_ID,
         "Baris pertama: n. Lalu n baris definisi.", "n baris.", "1 ≤ n ≤ 8; 0 ≤ m ≤ 6; nilai larik −20 sampai 20; −5 ≤ a ≤ 10, b paling besar a + 12 (boleh lebih kecil dari a: rentang kosong), 1 ≤ s ≤ 4"),
     en=("Collection Iterators", "The ADT \"a collection that can be traversed\" is stated as **two interfaces**. Code that traverses never knows whether the items are stored in an array, computed on demand, or taken from another collection.\n\n"
         "- `IIterator`: `virtual bool ada() const = 0` (is there still a value?); `virtual int nilai() const = 0` (the current value); `virtual void maju() = 0` (advance);\n"
         "- `IKoleksi` (collection): `virtual IIterator *buatIterator() const = 0` — a new iterator at the start of the collection, made with `new`; the **caller** deletes it.\n\n"
         "Four collections, each with its own iterator class:\n\n"
         "- `KoleksiLarik` (array) — stores its values in an array (`void tambah(int x)`, add);\n"
         "- `KoleksiRentang(a, b, s)` (range) — the values a, a + s, a + 2s, … as long as they do not exceed b; it stores no array at all;\n"
         "- `KoleksiGenap(sumber)` (even) — the **even** values of the collection `sumber` (source), in the same order; its iterator wraps the source's iterator and skips odd values;\n"
         "- `KoleksiGabung(kiri, kanan)` (concatenation) — all values of `kiri` (left) followed by all values of `kanan` (right); its iterator wraps two iterators.\n\n"
         "`KoleksiGenap` and `KoleksiGabung` only keep `const IKoleksi *` (they do not own them) and copy no values. A wrapping iterator deletes the iterator(s) it wraps.\n\n"
         "Write `void cetak(const string &label, const IKoleksi &k)` that — through the two interfaces only — prints `<label>:`, then each value preceded by one space, then ` | banyak <n>, jumlah <s>` (count and sum).\n\n"
         "Input: n, then n definitions; the i-th collection (from 1) has the label `K<i>`: `larik <m> <x1> … <xm>`, `rentang <a> <b> <s>`, `genap <i>`, or `gabung <i> <j>` — i and j always refer to collections **already** defined. After all have been created, print every collection in order.\n\n"
         "Example: `larik 4 3 8 -2 5`, `rentang 1 10 3`, `genap 1`, `gabung 3 2`, `genap 4` →\n\n```\nK1: 3 8 -2 5 | banyak 4, jumlah 14\nK2: 1 4 7 10 | banyak 4, jumlah 22\nK3: 8 -2 | banyak 2, jumlah 6\nK4: 8 -2 1 4 7 10 | banyak 6, jumlah 28\nK5: 8 -2 4 10 | banyak 4, jumlah 20\n```\n\nAn empty collection is printed as `K1: | banyak 0, jumlah 0`." + W_EN,
         "First line: n. Then n definition lines.", "n lines.", "1 ≤ n ≤ 8; 0 ≤ m ≤ 6; array values from −20 to 20; −5 ≤ a ≤ 10, b at most a + 12 (it may be smaller than a: an empty range), 1 ≤ s ≤ 4"),
     ar=("مكرِّرات المجموعات", "نوع البيانات المجرد \"مجموعة يمكن المرور عليها\" يُصاغ **واجهتين**. والكود الذي يمرّ عليها لا يعرف أبدًا هل العناصر مخزَّنة في مصفوفة، أم تُحسب عند الطلب، أم تؤخذ من مجموعة أخرى.\n\n"
         "- `IIterator`: `virtual bool ada() const = 0` (هل بقيت قيمة؟)؛ و `virtual int nilai() const = 0` (القيمة الحالية)؛ و `virtual void maju() = 0` (تقدَّم)؛\n"
         "- `IKoleksi` (مجموعة): `virtual IIterator *buatIterator() const = 0` — مكرِّر جديد في أول المجموعة يُنشأ بـ `new`؛ و**المستدعي** هو من يحذفه.\n\n"
         "أربع مجموعات، لكلٍّ منها صنف مكرِّر خاص بها:\n\n"
         "- `KoleksiLarik` (مصفوفة) — تخزّن قيمها في مصفوفة (`void tambah(int x)`، إضافة)؛\n"
         "- `KoleksiRentang(a, b, s)` (مدى) — القيم a و a + s و a + 2s … ما دامت لا تتجاوز b؛ ولا تخزّن أي مصفوفة؛\n"
         "- `KoleksiGenap(sumber)` (زوجي) — القيم **الزوجية** من المجموعة `sumber` (المصدر) بالترتيب نفسه؛ ومكرِّرها يغلّف مكرِّر المصدر ويتخطى القيم الفردية؛\n"
         "- `KoleksiGabung(kiri, kanan)` (ضمّ) — كل قيم `kiri` (اليسار) ثم كل قيم `kanan` (اليمين)؛ ومكرِّرها يغلّف مكرِّرين.\n\n"
         "`KoleksiGenap` و `KoleksiGabung` تحفظان `const IKoleksi *` فقط (لا تملكانها) ولا تنسخان أي قيمة. والمكرِّر المغلِّف يحذف ما يغلّفه من مكرِّرات.\n\n"
         "اكتب `void cetak(const string &label, const IKoleksi &k)` تطبع — عبر الواجهتين فقط — `<label>:` ثم كل قيمة مسبوقة بمسافة واحدة ثم ` | banyak <n>, jumlah <s>` (العدد والمجموع).\n\n"
         "المدخل: n ثم n تعريفًا؛ والمجموعة رقم i (من 1) تسميتها `K<i>`: `larik <m> <x1> … <xm>` أو `rentang <a> <b> <s>` أو `genap <i>` أو `gabung <i> <j>` — و i و j يشيران دائمًا إلى مجموعات **سبق** تعريفها. بعد إنشائها كلها اطبع كل مجموعة بالترتيب.\n\n"
         "مثال: `larik 4 3 8 -2 5` و `rentang 1 10 3` و `genap 1` و `gabung 3 2` و `genap 4` ←\n\n```\nK1: 3 8 -2 5 | banyak 4, jumlah 14\nK2: 1 4 7 10 | banyak 4, jumlah 22\nK3: 8 -2 | banyak 2, jumlah 6\nK4: 8 -2 1 4 7 10 | banyak 6, jumlah 28\nK5: 8 -2 4 10 | banyak 4, jumlah 20\n```\n\nوالمجموعة الفارغة تُطبع `K1: | banyak 0, jumlah 0`." + W_AR,
         "السطر الأول: n. ثم n سطر تعريفات.", "n سطرًا.", "1 ≤ n ≤ 8؛ 0 ≤ m ≤ 6؛ قيم المصفوفة من −20 إلى 20؛ −5 ≤ a ≤ 10، و b على الأكثر a + 12 (ويجوز أن يكون أصغر من a: مدى فارغ)، 1 ≤ s ≤ 4"))

tulis(__file__, "PBO301", 10, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
