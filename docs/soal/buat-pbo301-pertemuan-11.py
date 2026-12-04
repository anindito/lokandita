#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-11.json.

PBO301 pertemuan 11 — Operator Overloading. Konsep yang diizinkan di produksi:
21 konsep dasar, MODERN_CPP, CLASS_OBJECT, CONSTRUCTOR_DESTRUCTOR,
COPY_SEMANTICS, ENCAPSULATION, KOMPOSISI_AGREGASI, INHERITANCE, POLYMORPHISM,
ABSTRACT_CLASS, INTERFACE, OPERATOR_OVERLOAD.

Yang BELUM diizinkan dan tidak dipakai solusi referensi: template (pertemuan
12); kontainer / algoritma STL dan smart pointer (pertemuan 13) — data disimpan
di larik biasa atau `new[]` / `delete[]`, pengurutan ditulis sendiri; exception
(pertemuan 14) — `operator[]` hanya menerima indeks yang dijamin sah oleh soal,
pembagian dengan nol ditolak lewat `explicit operator bool`.

Yang dibuat terlihat di keluaran: operator aritmetika sebagai anggota dan
sebagai fungsi bebas (`int * Vektor`); `+=` yang mengembalikan referensi dan
dirantai; enam operator pembanding yang dibangun dari `==` dan `<`; beda `++`
/ `--` awalan dan akhiran; minus uner; `operator<<` dan `operator>>` sebagai
`friend`; `operator[]` versi const dan bukan const (dihitung pemakaiannya);
`operator()` (objek fungsi, termasuk yang virtual); operator konversi
(`explicit operator bool`, `operator double`); `operator=` bersama operator
lain pada class teks dengan memori dinamis.

Setiap soal mensyaratkan CLASS_OBJECT dan OPERATOR_OVERLOAD di kode mahasiswa.
Pemeriksaannya: ada class dan ada sedikitnya satu `operator…` selain
`operator=`. Operator MANA yang ditulis, apakah ia anggota atau fungsi bebas,
dan apakah `main` benar-benar memakainya tidak diperiksa judge.

Dilewati dari silabus pertemuan 11 (tidak bisa dinilai dari keluaran): daftar
operator yang tidak dapat di-overload, larangan membuat operator baru atau
mengubah prioritas (hanya tampak sebagai "tidak terkompilasi"); alasan memilih
anggota atau bukan anggota selain kasus `int * objek`; `magnitude` vektor
sebagai bilangan pecahan (diganti kuadrat panjang, bilangan bulat).

    python3 docs/soal/buat-pbo301-pertemuan-11.py
"""
from bangun import program, soal, tulis

W = ("CLASS_OBJECT", "OPERATOR_OVERLOAD")
W_ID = "\n\n**Kode harus memuat class dan sedikitnya satu operator yang di-overload** (`operator=` saja tidak dihitung): keluaran yang benar tanpa itu hanya mendapat setengah nilai."
W_EN = "\n\n**The code must contain a class and at least one overloaded operator** (`operator=` alone does not count): correct output without them gets only half the marks."
W_AR = "\n\n**يجب أن يحتوي الكود على صنف وعلى معامل واحد محمَّل على الأقل** (`operator=` وحده لا يُحتسب): المخرج الصحيح بدونهما ينال نصف الدرجة فقط."

NAMA = "NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']\n"

# ============================== MUDAH SEKALI (8) ==============================

soal("tambah-vektor", "mudah_sekali", "trimmed",
     "x2, y2 = (0, 0) if i == 2 else (r.randint(-50, 50), r.randint(-50, 50))\nprint(r.randint(-50, 50), r.randint(-50, 50), x2, y2)\n",
     program(r'''
class Vektor2D {
private:
    int x;
    int y;

public:
    Vektor2D(int nilaiX, int nilaiY) : x(nilaiX), y(nilaiY) {
    }

    Vektor2D operator+(const Vektor2D &lain) const {
        return Vektor2D(x + lain.x, y + lain.y);
    }

    void cetak() const {
        cout << "(" << x << ", " << y << ")" << endl;
    }
};''', r'''    int x1, y1, x2, y2;
    cin >> x1 >> y1 >> x2 >> y2;
    Vektor2D a(x1, y1);
    Vektor2D b(x2, y2);
    Vektor2D c = a + b;
    c.cetak();'''), wajib=W,
     id=("Menjumlahkan Dua Vektor", "Untuk `int`, kita menulis `a + b`. Dengan **operator overloading**, tulisan yang sama bisa dipakai untuk objek buatan sendiri: `a + b` diterjemahkan kompiler menjadi `a.operator+(b)`.\n\n"
         "Buat class `Vektor2D` dengan atribut privat `int x`, `int y`, konstruktor `Vektor2D(int x, int y)`, dan\n\n- `Vektor2D operator+(const Vektor2D &lain) const` — mengembalikan vektor **baru** hasil penjumlahan tiap komponen;\n- `void cetak() const` — mencetak `(x, y)`.\n\n"
         "Baca dua vektor, hitung `Vektor2D c = a + b;` lalu panggil `c.cetak()`.\n\nContoh: `3 4 1 -6` → `(4, -2)`." + W_ID,
         "Satu baris: x dan y vektor pertama, lalu x dan y vektor kedua.", "Satu baris berbentuk `(x, y)`.", "Tiap komponen antara -50 dan 50"),
     en=("Adding Two Vectors", "For `int` we write `a + b`. With **operator overloading** the same notation works for our own objects: the compiler turns `a + b` into `a.operator+(b)`.\n\n"
         "Make a class `Vektor2D` (2D vector) with private attributes `int x`, `int y`, a constructor `Vektor2D(int x, int y)`, and\n\n- `Vektor2D operator+(const Vektor2D &lain) const` — returns a **new** vector, the component-wise sum (`lain` = the other one);\n- `void cetak() const` (print) — prints `(x, y)`.\n\n"
         "Read two vectors, compute `Vektor2D c = a + b;` and call `c.cetak()`.\n\nExample: `3 4 1 -6` → `(4, -2)`." + W_EN,
         "One line: x and y of the first vector, then x and y of the second.", "One line of the form `(x, y)`.", "Each component is between -50 and 50"),
     ar=("جمع متجهين", "مع `int` نكتب `a + b`. وبـ**تحميل المعاملات** تصلح الكتابة نفسها لكائناتنا: يحوّل المترجم `a + b` إلى `a.operator+(b)`.\n\n"
         "أنشئ صنفًا `Vektor2D` (متجه ثنائي الأبعاد) له الخاصيتان الخاصتان `int x` و `int y` والمشيّد `Vektor2D(int x, int y)`، وفيه\n\n- `Vektor2D operator+(const Vektor2D &lain) const` — تُرجع متجهًا **جديدًا** هو مجموع المركّبات (`lain` = الآخر)؛\n- `void cetak() const` (اطبع) — تطبع `(x, y)`.\n\n"
         "اقرأ متجهين واحسب `Vektor2D c = a + b;` ثم استدعِ `c.cetak()`.\n\nمثال: `3 4 1 -6` ← `(4, -2)`." + W_AR,
         "سطر واحد: x و y للمتجه الأول ثم x و y للثاني.", "سطر واحد بالشكل `(x, y)`.", "كل مركّبة بين -50 و 50"))

soal("titik-sama-atau-beda", "mudah_sekali", "trimmed",
     "x, y = r.randint(-20, 20), r.randint(-20, 20)\nif i % 3 == 0:\n    print(x, y, x, y)\nelif i % 3 == 1:\n    print(x, y, x, y + r.randint(1, 5))\nelse:\n    print(x, y, x + r.randint(1, 5), r.randint(-20, 20))\n",
     program(r'''
class Titik {
private:
    int x;
    int y;

public:
    Titik(int nilaiX, int nilaiY) : x(nilaiX), y(nilaiY) {
    }

    bool operator==(const Titik &lain) const {
        return x == lain.x && y == lain.y;
    }

    bool operator!=(const Titik &lain) const {
        return !(*this == lain);
    }
};''', r'''    int x1, y1, x2, y2;
    cin >> x1 >> y1 >> x2 >> y2;
    Titik a(x1, y1);
    Titik b(x2, y2);
    if (a == b) {
        cout << "a == b: ya" << endl;
    } else {
        cout << "a == b: tidak" << endl;
    }
    if (a != b) {
        cout << "a != b: ya" << endl;
    } else {
        cout << "a != b: tidak" << endl;
    }'''), wajib=W,
     id=("Titik Sama atau Beda", "Dua objek tidak bisa dibandingkan dengan `==` sebelum kita mengajarkan artinya kepada kompiler.\n\n"
         "Buat class `Titik` (atribut privat `int x`, `int y`) dengan\n\n- `bool operator==(const Titik &lain) const` — benar bila x **dan** y keduanya sama;\n- `bool operator!=(const Titik &lain) const` — ditulis **memakai `==`**: `return !(*this == lain);`, supaya keduanya tidak mungkin bertentangan.\n\n"
         "Baca dua titik `a` dan `b`. Cetak `a == b: ya` atau `a == b: tidak`, lalu `a != b: ya` atau `a != b: tidak`.\n\nContoh: `2 5 2 5` →\n\n```\na == b: ya\na != b: tidak\n```\n\n`2 5 2 7` →\n\n```\na == b: tidak\na != b: ya\n```" + W_ID,
         "Satu baris: x dan y titik a, lalu x dan y titik b.", "Dua baris seperti contoh.", "Tiap koordinat antara -30 dan 30"),
     en=("Equal or Different Points", "Two objects cannot be compared with `==` until we teach the compiler what that means.\n\n"
         "Make a class `Titik` (point; private attributes `int x`, `int y`) with\n\n- `bool operator==(const Titik &lain) const` — true when x **and** y are both equal;\n- `bool operator!=(const Titik &lain) const` — written **using `==`**: `return !(*this == lain);`, so the two can never contradict each other.\n\n"
         "Read two points `a` and `b`. Print `a == b: ya` (yes) or `a == b: tidak` (no), then `a != b: ya` or `a != b: tidak`.\n\nExamples: `2 5 2 5` →\n\n```\na == b: ya\na != b: tidak\n```\n\n`2 5 2 7` →\n\n```\na == b: tidak\na != b: ya\n```" + W_EN,
         "One line: x and y of point a, then x and y of point b.", "Two lines as in the examples.", "Each coordinate is between -30 and 30"),
     ar=("نقطتان متساويتان أم مختلفتان", "لا يمكن مقارنة كائنين بـ `==` قبل أن نعلّم المترجم معنى ذلك.\n\n"
         "أنشئ صنفًا `Titik` (نقطة؛ الخاصيتان الخاصتان `int x` و `int y`) فيه\n\n- `bool operator==(const Titik &lain) const` — صحيح إذا تساوى x **و** y معًا؛\n- `bool operator!=(const Titik &lain) const` — تُكتب **باستعمال `==`**: `return !(*this == lain);` حتى لا يتناقضا أبدًا.\n\n"
         "اقرأ نقطتين `a` و `b`. اطبع `a == b: ya` (نعم) أو `a == b: tidak` (لا)، ثم `a != b: ya` أو `a != b: tidak`.\n\nأمثلة: `2 5 2 5` ←\n\n```\na == b: ya\na != b: tidak\n```\n\n`2 5 2 7` ←\n\n```\na == b: tidak\na != b: ya\n```" + W_AR,
         "سطر واحد: x و y للنقطة a ثم x و y للنقطة b.", "سطران كما في الأمثلة.", "كل إحداثي بين -30 و 30"))

soal("cetak-waktu", "mudah_sekali", "trimmed",
     "jam = {2: 0, 3: 23}.get(i, r.randint(0, 23))\nmenit = r.randint(0, 9) if i % 2 == 0 else r.randint(10, 59)\nprint(jam, menit)\n",
     program(r'''
class Waktu {
private:
    int jam;
    int menit;

public:
    Waktu(int j, int m) : jam(j), menit(m) {
    }

    friend ostream &operator<<(ostream &os, const Waktu &w) {
        if (w.jam < 10) {
            os << "0";
        }
        os << w.jam << ":";
        if (w.menit < 10) {
            os << "0";
        }
        os << w.menit;
        return os;
    }
};''', r'''    int jam, menit;
    cin >> jam >> menit;
    Waktu w(jam, menit);
    cout << "Sekarang pukul " << w << endl;'''), wajib=W,
     id=("Mencetak Waktu dengan <<", "`cout << w` untuk objek buatan sendiri membutuhkan `operator<<`. Operan kirinya `cout` (sebuah `ostream`), bukan objek kita, jadi operator ini **tidak bisa** menjadi fungsi anggota; ia ditulis sebagai fungsi bebas yang dijadikan `friend` supaya boleh membaca atribut privat.\n\n"
         "Buat class `Waktu` (atribut privat `int jam`, `int menit`) dengan\n\n```\nfriend ostream &operator<<(ostream &os, const Waktu &w)\n```\n\nyang menulis waktu sebagai `JJ:MM` (dua angka, diberi nol di depan bila perlu) **tanpa** ganti baris, lalu mengembalikan `os` supaya `<<` bisa dirantai.\n\n"
         "Baca jam dan menit, lalu jalankan `cout << \"Sekarang pukul \" << w << endl;`.\n\nContoh: `7 5` → `Sekarang pukul 07:05`; `13 40` → `Sekarang pukul 13:40`." + W_ID,
         "Satu baris: jam dan menit.", "Satu baris.", "0 ≤ jam ≤ 23; 0 ≤ menit ≤ 59"),
     en=("Printing a Time with <<", "`cout << w` for our own object needs `operator<<`. Its left operand is `cout` (an `ostream`), not our object, so this operator **cannot** be a member function; it is written as a free function made a `friend` so that it may read the private attributes.\n\n"
         "Make a class `Waktu` (time; private attributes `int jam` (hour), `int menit` (minute)) with\n\n```\nfriend ostream &operator<<(ostream &os, const Waktu &w)\n```\n\nwhich writes the time as `HH:MM` (two digits each, with a leading zero when needed) **without** a newline and returns `os` so that `<<` can be chained.\n\n"
         "Read the hour and the minute, then run `cout << \"Sekarang pukul \" << w << endl;`.\n\nExamples: `7 5` → `Sekarang pukul 07:05`; `13 40` → `Sekarang pukul 13:40`." + W_EN,
         "One line: hour and minute.", "One line.", "0 ≤ hour ≤ 23; 0 ≤ minute ≤ 59"),
     ar=("طباعة الوقت بـ <<", "`cout << w` لكائن من صنعنا يحتاج إلى `operator<<`. معامَله الأيسر هو `cout` (من النوع `ostream`) لا كائننا، ولذلك **لا يمكن** أن يكون دالة عضوًا؛ بل يُكتب دالة حرة تُجعل `friend` ليُسمح لها بقراءة الخصائص الخاصة.\n\n"
         "أنشئ صنفًا `Waktu` (وقت؛ الخاصيتان الخاصتان `int jam` (الساعة) و `int menit` (الدقيقة)) فيه\n\n```\nfriend ostream &operator<<(ostream &os, const Waktu &w)\n```\n\nتكتب الوقت بالشكل `HH:MM` (رقمان لكلٍّ، مع صفر في البداية عند الحاجة) **بلا** سطر جديد، وتُرجع `os` ليمكن تسلسل `<<`.\n\n"
         "اقرأ الساعة والدقيقة ثم نفّذ `cout << \"Sekarang pukul \" << w << endl;`.\n\nأمثلة: `7 5` ← `Sekarang pukul 07:05`؛ `13 40` ← `Sekarang pukul 13:40`." + W_AR,
         "سطر واحد: الساعة والدقيقة.", "سطر واحد.", "0 ≤ الساعة ≤ 23؛ 0 ≤ الدقيقة ≤ 59"))

soal("setor-uang", "mudah_sekali", "trimmed",
     "print(r.randint(0, 500) * 1000, r.randint(1, 300) * 500)\n",
     program(r'''
class Uang {
private:
    int rupiah;

public:
    Uang(int r) : rupiah(r) {
    }

    Uang &operator+=(const Uang &lain) {
        rupiah += lain.rupiah;
        return *this;
    }

    int getRupiah() const {
        return rupiah;
    }
};''', r'''    int awal, tambahan;
    cin >> awal >> tambahan;
    Uang saldo(awal);
    Uang setoran(tambahan);
    saldo += setoran;
    cout << "Saldo: Rp" << saldo.getRupiah() << endl;'''), wajib=W,
     id=("Menyetor Uang dengan +=", "`a + b` membuat objek baru; `a += b` **mengubah `a` sendiri**. Karena itu `operator+=` bukan method `const`, dan menurut kebiasaan ia mengembalikan `*this` sebagai referensi.\n\n"
         "Buat class `Uang` (atribut privat `int rupiah`) dengan konstruktor `Uang(int rupiah)`, `int getRupiah() const`, dan\n\n```\nUang &operator+=(const Uang &lain)\n```\n\nyang menambahkan `lain` ke objek ini lalu `return *this;`.\n\n"
         "Baca saldo dan setoran, buat dua objek `Uang`, jalankan `saldo += setoran;` lalu cetak `Saldo: Rp<rupiah>`.\n\nContoh: `150000 25000` → `Saldo: Rp175000`." + W_ID,
         "Satu baris: saldo awal dan setoran.", "Satu baris.", "0 ≤ saldo ≤ 500000; 500 ≤ setoran ≤ 150000"),
     en=("Depositing Money with +=", "`a + b` makes a new object; `a += b` **changes `a` itself**. So `operator+=` is not a `const` method, and by convention it returns `*this` by reference.\n\n"
         "Make a class `Uang` (money; private attribute `int rupiah`) with a constructor `Uang(int rupiah)`, `int getRupiah() const`, and\n\n```\nUang &operator+=(const Uang &lain)\n```\n\nwhich adds `lain` to this object and then does `return *this;`.\n\n"
         "Read the balance and the deposit, make two `Uang` objects, run `saldo += setoran;` and print `Saldo: Rp<rupiah>` (saldo = balance, setoran = deposit).\n\nExample: `150000 25000` → `Saldo: Rp175000`." + W_EN,
         "One line: the starting balance and the deposit.", "One line.", "0 ≤ balance ≤ 500000; 500 ≤ deposit ≤ 150000"),
     ar=("إيداع المال بـ +=", "`a + b` تنشئ كائنًا جديدًا؛ أما `a += b` فـ**تغيّر `a` نفسه**. لذلك ليست `operator+=` طريقة `const`، وجرت العادة أن تُرجع `*this` بالمرجع.\n\n"
         "أنشئ صنفًا `Uang` (مال؛ الخاصية الخاصة `int rupiah`) له المشيّد `Uang(int rupiah)` و `int getRupiah() const` و\n\n```\nUang &operator+=(const Uang &lain)\n```\n\nالتي تضيف `lain` إلى هذا الكائن ثم `return *this;`.\n\n"
         "اقرأ الرصيد والإيداع وأنشئ كائنين `Uang` ونفّذ `saldo += setoran;` ثم اطبع `Saldo: Rp<rupiah>` (saldo = الرصيد، setoran = الإيداع).\n\nمثال: `150000 25000` ← `Saldo: Rp175000`." + W_AR,
         "سطر واحد: الرصيد الابتدائي والإيداع.", "سطر واحد.", "0 ≤ الرصيد ≤ 500000؛ 500 ≤ الإيداع ≤ 150000"))

soal("negatif-vektor", "mudah_sekali", "trimmed",
     "x = 0 if i == 2 else r.randint(-99, 99)\nprint(x, r.randint(-99, 99))\n",
     program(r'''
class Vektor2D {
private:
    int x;
    int y;

public:
    Vektor2D(int nilaiX, int nilaiY) : x(nilaiX), y(nilaiY) {
    }

    Vektor2D operator-() const {
        return Vektor2D(-x, -y);
    }

    string teks() const {
        return "(" + to_string(x) + ", " + to_string(y) + ")";
    }
};''', r'''    int x, y;
    cin >> x >> y;
    Vektor2D v(x, y);
    Vektor2D lawan = -v;
    cout << "-" << v.teks() << " = " << lawan.teks() << endl;''', "string"), wajib=W,
     id=("Minus di Depan Vektor", "Tanda `-` punya dua wujud: **biner** (`a - b`, dua operan) dan **uner** (`-a`, satu operan). Sebagai fungsi anggota, versi uner tidak menerima parameter sama sekali: operannya adalah objek itu sendiri.\n\n"
         "Buat class `Vektor2D` (atribut privat `int x`, `int y`) dengan\n\n- `Vektor2D operator-() const` — mengembalikan vektor baru `(-x, -y)`; objek asal tidak berubah;\n- `string teks() const` — mengembalikan `(x, y)`.\n\n"
         "Baca x dan y, buat `v`, hitung `Vektor2D lawan = -v;` lalu cetak `-<v.teks()> = <lawan.teks()>`.\n\nContoh: `3 -4` → `-(3, -4) = (-3, 4)`." + W_ID,
         "Satu baris: x dan y.", "Satu baris.", "-99 ≤ x, y ≤ 99"),
     en=("A Minus in Front of a Vector", "The sign `-` has two forms: **binary** (`a - b`, two operands) and **unary** (`-a`, one operand). As a member function the unary version takes no parameter at all: its operand is the object itself.\n\n"
         "Make a class `Vektor2D` (private attributes `int x`, `int y`) with\n\n- `Vektor2D operator-() const` — returns a new vector `(-x, -y)`; the original object does not change;\n- `string teks() const` (text) — returns `(x, y)`.\n\n"
         "Read x and y, make `v`, compute `Vektor2D lawan = -v;` (lawan = opposite) and print `-<v.teks()> = <lawan.teks()>`.\n\nExample: `3 -4` → `-(3, -4) = (-3, 4)`." + W_EN,
         "One line: x and y.", "One line.", "-99 ≤ x, y ≤ 99"),
     ar=("إشارة السالب أمام متجه", "للإشارة `-` شكلان: **ثنائي** (`a - b` بمعامَلين) و**أحادي** (`-a` بمعامَل واحد). والنسخة الأحادية كدالة عضو لا تأخذ أي وسيط: معامَلها هو الكائن نفسه.\n\n"
         "أنشئ صنفًا `Vektor2D` (الخاصيتان الخاصتان `int x` و `int y`) فيه\n\n- `Vektor2D operator-() const` — تُرجع متجهًا جديدًا `(-x, -y)`؛ والكائن الأصلي لا يتغير؛\n- `string teks() const` (نص) — تُرجع `(x, y)`.\n\n"
         "اقرأ x و y وأنشئ `v` واحسب `Vektor2D lawan = -v;` (lawan = المعاكس) ثم اطبع `-<v.teks()> = <lawan.teks()>`.\n\nمثال: `3 -4` ← `-(3, -4) = (-3, 4)`." + W_AR,
         "سطر واحد: x و y.", "سطر واحد.", "-99 ≤ x, y ≤ 99"))

soal("kali-skalar", "mudah_sekali", "trimmed",
     "k = {2: 0, 3: -1}.get(i, r.randint(-9, 9))\nprint(r.randint(-30, 30), r.randint(-30, 30), k)\n",
     program(r'''
class Vektor2D {
private:
    int x;
    int y;

public:
    Vektor2D(int nilaiX, int nilaiY) : x(nilaiX), y(nilaiY) {
    }

    Vektor2D operator*(int k) const {
        return Vektor2D(x * k, y * k);
    }

    void cetak() const {
        cout << "(" << x << ", " << y << ")" << endl;
    }
};''', r'''    int x, y, k;
    cin >> x >> y >> k;
    Vektor2D v(x, y);
    Vektor2D hasil = v * k;
    hasil.cetak();'''), wajib=W,
     id=("Vektor Kali Bilangan", "Kedua operan sebuah operator tidak harus bertipe sama. `v * k` dengan `v` sebuah vektor dan `k` sebuah `int` menjadi `v.operator*(k)`: parameternya `int`, hasilnya vektor.\n\n"
         "Buat class `Vektor2D` (atribut privat `int x`, `int y`) dengan\n\n- `Vektor2D operator*(int k) const` — mengembalikan vektor baru `(x·k, y·k)`;\n- `void cetak() const` — mencetak `(x, y)`.\n\n"
         "Baca x, y, dan k; hitung `Vektor2D hasil = v * k;` lalu `hasil.cetak()`.\n\nContoh: `2 -3 4` → `(8, -12)`." + W_ID,
         "Satu baris: x, y, dan k.", "Satu baris berbentuk `(x, y)`.", "-30 ≤ x, y ≤ 30; -9 ≤ k ≤ 9"),
     en=("A Vector Times a Number", "The two operands of an operator need not have the same type. `v * k` with `v` a vector and `k` an `int` becomes `v.operator*(k)`: its parameter is an `int`, its result a vector.\n\n"
         "Make a class `Vektor2D` (private attributes `int x`, `int y`) with\n\n- `Vektor2D operator*(int k) const` — returns a new vector `(x·k, y·k)`;\n- `void cetak() const` (print) — prints `(x, y)`.\n\n"
         "Read x, y and k; compute `Vektor2D hasil = v * k;` (hasil = result) and call `hasil.cetak()`.\n\nExample: `2 -3 4` → `(8, -12)`." + W_EN,
         "One line: x, y and k.", "One line of the form `(x, y)`.", "-30 ≤ x, y ≤ 30; -9 ≤ k ≤ 9"),
     ar=("متجه مضروب في عدد", "لا يلزم أن يكون معامَلا المعامل من النوع نفسه. `v * k` حيث `v` متجه و `k` من النوع `int` تصير `v.operator*(k)`: وسيطها `int` وناتجها متجه.\n\n"
         "أنشئ صنفًا `Vektor2D` (الخاصيتان الخاصتان `int x` و `int y`) فيه\n\n- `Vektor2D operator*(int k) const` — تُرجع متجهًا جديدًا `(x·k, y·k)`؛\n- `void cetak() const` (اطبع) — تطبع `(x, y)`.\n\n"
         "اقرأ x و y و k؛ واحسب `Vektor2D hasil = v * k;` (hasil = الناتج) ثم `hasil.cetak()`.\n\nمثال: `2 -3 4` ← `(8, -12)`." + W_AR,
         "سطر واحد: x و y و k.", "سطر واحد بالشكل `(x, y)`.", "-30 ≤ x, y ≤ 30؛ -9 ≤ k ≤ 9"))

soal("siapa-lebih-pendek", "mudah_sekali", "trimmed",
     NAMA + "a, b = r.sample(NAMA, 2)\nt = r.randint(140, 190)\nu = t if i % 4 == 2 else r.randint(140, 190)\nprint(a, t, b, u)\n",
     program(r'''
class Tinggi {
private:
    int cm;

public:
    Tinggi(int c) : cm(c) {
    }

    bool operator<(const Tinggi &lain) const {
        return cm < lain.cm;
    }
};''', r'''    string nama1, nama2;
    int cm1, cm2;
    cin >> nama1 >> cm1 >> nama2 >> cm2;
    Tinggi a(cm1);
    Tinggi b(cm2);
    if (a < b) {
        cout << nama1 << " lebih pendek" << endl;
    } else if (b < a) {
        cout << nama2 << " lebih pendek" << endl;
    } else {
        cout << "Sama tinggi" << endl;
    }''', "string"), wajib=W,
     id=("Siapa Lebih Pendek", "Dari satu operator `<` saja, tiga keadaan bisa dibedakan: `a < b`, `b < a`, atau bukan keduanya (berarti setara).\n\n"
         "Buat class `Tinggi` (atribut privat `int cm`) dengan konstruktor `Tinggi(int cm)` dan **hanya satu** operator: `bool operator<(const Tinggi &lain) const`.\n\n"
         "Baca nama dan tinggi dua orang. Dengan `<` saja, cetak `<nama> lebih pendek` untuk yang lebih pendek, atau `Sama tinggi`.\n\nContoh: `Andi 170 Budi 165` → `Budi lebih pendek`; `Citra 160 Dewi 160` → `Sama tinggi`." + W_ID,
         "Satu baris: nama pertama, tingginya, nama kedua, tingginya.", "Satu baris.", "Nama satu kata dan berbeda; tinggi antara 140 dan 190"),
     en=("Who Is Shorter", "From the single operator `<` three situations can be told apart: `a < b`, `b < a`, or neither (which means equivalent).\n\n"
         "Make a class `Tinggi` (height; private attribute `int cm`) with a constructor `Tinggi(int cm)` and **only one** operator: `bool operator<(const Tinggi &lain) const`.\n\n"
         "Read the names and heights of two people. Using `<` only, print `<name> lebih pendek` (is shorter) for the shorter one, or `Sama tinggi` (same height).\n\nExamples: `Andi 170 Budi 165` → `Budi lebih pendek`; `Citra 160 Dewi 160` → `Sama tinggi`." + W_EN,
         "One line: first name, its height, second name, its height.", "One line.", "Names are one word and differ; heights are between 140 and 190"),
     ar=("من الأقصر", "من المعامل `<` وحده يمكن تمييز ثلاث حالات: `a < b` أو `b < a` أو لا هذا ولا ذاك (أي متكافئان).\n\n"
         "أنشئ صنفًا `Tinggi` (طول القامة؛ الخاصية الخاصة `int cm`) له المشيّد `Tinggi(int cm)` و**معامل واحد فقط**: `bool operator<(const Tinggi &lain) const`.\n\n"
         "اقرأ اسمَي شخصين وطولَيهما. وباستعمال `<` فقط اطبع `<الاسم> lebih pendek` (أقصر) للأقصر، أو `Sama tinggi` (الطول نفسه).\n\nأمثلة: `Andi 170 Budi 165` ← `Budi lebih pendek`؛ `Citra 160 Dewi 160` ← `Sama tinggi`." + W_AR,
         "سطر واحد: الاسم الأول وطوله ثم الاسم الثاني وطوله.", "سطر واحد.", "الاسمان كلمة واحدة ومختلفان؛ والطول بين 140 و 190"))

soal("objek-pengali", "mudah_sekali", "trimmed",
     "f = {2: 1, 3: 0}.get(i, r.randint(-9, 9))\nprint(f, r.randint(-50, 50))\n",
     program(r'''
class Pengali {
private:
    int faktor;

public:
    Pengali(int f) : faktor(f) {
    }

    int operator()(int x) const {
        return x * faktor;
    }
};''', r'''    int faktor, x;
    cin >> faktor >> x;
    Pengali kali(faktor);
    cout << kali(x) << endl;
    cout << kali(kali(x)) << endl;'''), wajib=W,
     id=("Objek yang Dipanggil seperti Fungsi", "Tanda kurung pemanggilan pun sebuah operator: `operator()`. Objek yang memilikinya bisa \"dipanggil\" seperti fungsi, tetapi tetap membawa datanya sendiri. Objek semacam ini disebut **objek fungsi** (functor).\n\n"
         "Buat class `Pengali` (atribut privat `int faktor`) dengan konstruktor `Pengali(int faktor)` dan\n\n```\nint operator()(int x) const\n```\n\nyang mengembalikan `x * faktor`.\n\n"
         "Baca faktor dan x. Buat `Pengali kali(faktor);` lalu cetak `kali(x)` dan, di baris berikutnya, `kali(kali(x))`.\n\nContoh: `3 7` →\n\n```\n21\n63\n```" + W_ID,
         "Satu baris: faktor dan x.", "Dua baris, masing-masing satu bilangan bulat.", "-9 ≤ faktor ≤ 9; -50 ≤ x ≤ 50"),
     en=("An Object Called like a Function", "The call parentheses are an operator too: `operator()`. An object that has it can be \"called\" like a function while still carrying its own data. Such an object is called a **function object** (functor).\n\n"
         "Make a class `Pengali` (multiplier; private attribute `int faktor`) with a constructor `Pengali(int faktor)` and\n\n```\nint operator()(int x) const\n```\n\nwhich returns `x * faktor`.\n\n"
         "Read the factor and x. Make `Pengali kali(faktor);` then print `kali(x)` and, on the next line, `kali(kali(x))`.\n\nExample: `3 7` →\n\n```\n21\n63\n```" + W_EN,
         "One line: the factor and x.", "Two lines, one integer each.", "-9 ≤ factor ≤ 9; -50 ≤ x ≤ 50"),
     ar=("كائن يُستدعى كالدالة", "قوسا الاستدعاء معامل أيضًا: `operator()`. والكائن الذي يملكه يمكن \"استدعاؤه\" كالدالة مع بقائه حاملًا بياناته. يُسمّى مثل هذا الكائن **كائن دالة** (functor).\n\n"
         "أنشئ صنفًا `Pengali` (ضارب؛ الخاصية الخاصة `int faktor`) له المشيّد `Pengali(int faktor)` و\n\n```\nint operator()(int x) const\n```\n\nالتي تُرجع `x * faktor`.\n\n"
         "اقرأ العامل و x. أنشئ `Pengali kali(faktor);` ثم اطبع `kali(x)` وفي السطر التالي `kali(kali(x))`.\n\nمثال: `3 7` ←\n\n```\n21\n63\n```" + W_AR,
         "سطر واحد: العامل و x.", "سطران في كلٍّ منهما عدد صحيح.", "-9 ≤ العامل ≤ 9؛ -50 ≤ x ≤ 50"))

# ================================= MUDAH (8) =================================

soal("awalan-atau-akhiran", "mudah", "trimmed",
     "P = ['++a', 'a++', '--a', 'a--']\nq = r.randint(2, 3) if i < 2 else r.randint(3, 8)\nperintah = [r.choice(P) for _ in range(q)]\nif i < 2:\n    perintah[0] = 'a++'\n    perintah[1] = '++a' if i == 0 else '--a'\nprint(r.randint(-20, 20), q)\nfor p in perintah:\n    print(p)\n",
     program(r'''
class Pencacah {
private:
    int nilai;

public:
    Pencacah(int n) : nilai(n) {
    }

    Pencacah &operator++() {
        nilai++;
        return *this;
    }

    Pencacah operator++(int) {
        Pencacah lama = *this;
        nilai++;
        return lama;
    }

    Pencacah &operator--() {
        nilai--;
        return *this;
    }

    Pencacah operator--(int) {
        Pencacah lama = *this;
        nilai--;
        return lama;
    }

    int getNilai() const {
        return nilai;
    }
};''', r'''    int awal, q;
    cin >> awal >> q;
    Pencacah a(awal);
    for (int k = 0; k < q; k++) {
        string perintah;
        cin >> perintah;
        Pencacah hasil(0);
        if (perintah == "++a") {
            hasil = ++a;
        } else if (perintah == "a++") {
            hasil = a++;
        } else if (perintah == "--a") {
            hasil = --a;
        } else {
            hasil = a--;
        }
        cout << perintah << ": hasil " << hasil.getNilai() << ", a " << a.getNilai() << endl;
    }''', "string"), wajib=W,
     id=("Awalan atau Akhiran", "`++a` dan `a++` sama-sama menaikkan `a`, tetapi **nilai ekspresinya** berbeda: `++a` bernilai `a` yang sudah naik, `a++` bernilai `a` yang lama. Kompiler membedakan keduanya lewat parameter `int` tiruan:\n\n"
         "- `Pencacah &operator++()` — **awalan**: naikkan, lalu `return *this;`\n- `Pencacah operator++(int)` — **akhiran**: simpan salinan, naikkan, kembalikan **salinan lama** itu.\n\n"
         "Buat class `Pencacah` (atribut privat `int nilai`, `int getNilai() const`) dengan keempat operator: `++` awalan dan akhiran, `--` awalan dan akhiran.\n\n"
         "Baca nilai awal `a` dan q, lalu q perintah, masing-masing salah satu dari `++a`, `a++`, `--a`, `a--`. Untuk tiap perintah jalankan `Pencacah hasil = <perintah>;` dan cetak `<perintah>: hasil <nilai hasil>, a <nilai a>`.\n\n"
         "Contoh: nilai awal 5 dengan perintah `a++`, `++a`, `a--`, `--a` →\n\n```\na++: hasil 5, a 6\n++a: hasil 7, a 7\na--: hasil 7, a 6\n--a: hasil 5, a 5\n```" + W_ID,
         "Baris pertama: nilai awal dan q. Lalu q baris, masing-masing satu perintah.", "q baris seperti contoh.", "-20 ≤ nilai awal ≤ 20; 2 ≤ q ≤ 8"),
     en=("Prefix or Postfix", "`++a` and `a++` both increase `a`, but the **value of the expression** differs: `++a` is the increased `a`, `a++` is the old `a`. The compiler tells them apart by a dummy `int` parameter:\n\n"
         "- `Pencacah &operator++()` — **prefix**: increase, then `return *this;`\n- `Pencacah operator++(int)` — **postfix**: keep a copy, increase, return that **old copy**.\n\n"
         "Make a class `Pencacah` (counter; private attribute `int nilai` (value), `int getNilai() const`) with all four operators: prefix and postfix `++`, prefix and postfix `--`.\n\n"
         "Read the starting value of `a` and q, then q commands, each one of `++a`, `a++`, `--a`, `a--`. For each command run `Pencacah hasil = <command>;` and print `<command>: hasil <value of hasil>, a <value of a>` (hasil = result).\n\n"
         "Example: starting value 5 with the commands `a++`, `++a`, `a--`, `--a` →\n\n```\na++: hasil 5, a 6\n++a: hasil 7, a 7\na--: hasil 7, a 6\n--a: hasil 5, a 5\n```" + W_EN,
         "First line: the starting value and q. Then q lines, one command each.", "q lines as in the example.", "-20 ≤ starting value ≤ 20; 2 ≤ q ≤ 8"),
     ar=("سابقة أم لاحقة", "`++a` و `a++` كلتاهما تزيد `a`، لكن **قيمة التعبير** تختلف: `++a` قيمتها `a` بعد الزيادة، و `a++` قيمتها `a` القديمة. ويفرّق المترجم بينهما بوسيط `int` وهمي:\n\n"
         "- `Pencacah &operator++()` — **السابقة**: زِد ثم `return *this;`\n- `Pencacah operator++(int)` — **اللاحقة**: احفظ نسخة، زِد، وأرجِع تلك **النسخة القديمة**.\n\n"
         "أنشئ صنفًا `Pencacah` (عدّاد؛ الخاصية الخاصة `int nilai` (القيمة) و `int getNilai() const`) فيه المعاملات الأربعة: `++` السابقة واللاحقة و `--` السابقة واللاحقة.\n\n"
         "اقرأ القيمة الابتدائية لـ `a` و q، ثم q أمرًا كلٌّ منها أحد `++a` و `a++` و `--a` و `a--`. لكل أمر نفّذ `Pencacah hasil = <الأمر>;` واطبع `<الأمر>: hasil <قيمة hasil>, a <قيمة a>` (hasil = الناتج).\n\n"
         "مثال: القيمة الابتدائية 5 والأوامر `a++` و `++a` و `a--` و `--a` ←\n\n```\na++: hasil 5, a 6\n++a: hasil 7, a 7\na--: hasil 7, a 6\n--a: hasil 5, a 5\n```" + W_AR,
         "السطر الأول: القيمة الابتدائية و q. ثم q سطرًا في كلٍّ منها أمر.", "q سطرًا كما في المثال.", "-20 ≤ القيمة الابتدائية ≤ 20؛ 2 ≤ q ≤ 8"))

soal("baca-tulis-waktu", "mudah", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 6))\nprint(n)\nfor k in range(n):\n    jam = 0 if (i == 3 and k == 0) else r.randint(0, 23)\n    print(f'{jam}:{r.randint(0, 59)}')\n",
     program(r'''
class Waktu {
private:
    int jam;
    int menit;

public:
    Waktu() : jam(0), menit(0) {
    }

    friend istream &operator>>(istream &is, Waktu &w) {
        char pemisah;
        is >> w.jam >> pemisah >> w.menit;
        return is;
    }

    friend ostream &operator<<(ostream &os, const Waktu &w) {
        if (w.jam < 10) {
            os << "0";
        }
        os << w.jam << ":";
        if (w.menit < 10) {
            os << "0";
        }
        os << w.menit;
        return os;
    }
};''', r'''    int n;
    cin >> n;
    for (int k = 1; k <= n; k++) {
        Waktu w;
        cin >> w;
        cout << "Jadwal " << k << ": " << w << endl;
    }'''), wajib=W,
     id=("Membaca dan Menulis Waktu", "Pasangan `operator<<` adalah `operator>>`: dengan itu `cin >> w` mengisi sebuah objek. Bedanya, objek yang dibaca **berubah**, jadi parameternya `Waktu &w` (tanpa `const`), dan alirannya bertipe `istream`.\n\n"
         "Buat class `Waktu` (atribut privat `int jam`, `int menit`; konstruktor bawaan 00:00) dengan dua fungsi `friend`:\n\n"
         "- `friend istream &operator>>(istream &is, Waktu &w)` — membaca bentuk `J:M`, yaitu bilangan, satu karakter `:`, bilangan (misalnya `7:5`);\n- `friend ostream &operator<<(ostream &os, const Waktu &w)` — menulis `JJ:MM` dengan nol di depan bila perlu.\n\n"
         "Baca n, lalu n waktu dengan `cin >> w`. Untuk waktu ke-k (mulai 1) cetak `Jadwal <k>: <w>`.\n\nContoh: n = 2, waktu `7:5` dan `13:40` →\n\n```\nJadwal 1: 07:05\nJadwal 2: 13:40\n```" + W_ID,
         "Baris pertama: n. Lalu n baris, masing-masing satu waktu berbentuk `J:M` tanpa nol di depan.", "n baris seperti contoh.", "1 ≤ n ≤ 6; 0 ≤ jam ≤ 23; 0 ≤ menit ≤ 59"),
     en=("Reading and Writing Times", "The partner of `operator<<` is `operator>>`: with it `cin >> w` fills an object. The difference: the object being read **changes**, so the parameter is `Waktu &w` (no `const`), and the stream has type `istream`.\n\n"
         "Make a class `Waktu` (time; private attributes `int jam` (hour), `int menit` (minute); the default constructor gives 00:00) with two `friend` functions:\n\n"
         "- `friend istream &operator>>(istream &is, Waktu &w)` — reads the form `H:M`, that is a number, one character `:`, a number (for example `7:5`);\n- `friend ostream &operator<<(ostream &os, const Waktu &w)` — writes `HH:MM` with leading zeros when needed.\n\n"
         "Read n, then n times with `cin >> w`. For the k-th time (from 1) print `Jadwal <k>: <w>` (jadwal = schedule).\n\nExample: n = 2, times `7:5` and `13:40` →\n\n```\nJadwal 1: 07:05\nJadwal 2: 13:40\n```" + W_EN,
         "First line: n. Then n lines, each one time of the form `H:M` without leading zeros.", "n lines as in the example.", "1 ≤ n ≤ 6; 0 ≤ hour ≤ 23; 0 ≤ minute ≤ 59"),
     ar=("قراءة الأوقات وكتابتها", "قرين `operator<<` هو `operator>>`: به تملأ `cin >> w` كائنًا. والفرق أن الكائن المقروء **يتغير**، فالوسيط `Waktu &w` (بلا `const`)، والمجرى من النوع `istream`.\n\n"
         "أنشئ صنفًا `Waktu` (وقت؛ الخاصيتان الخاصتان `int jam` (الساعة) و `int menit` (الدقيقة)؛ والمشيّد الافتراضي يعطي 00:00) فيه دالتان `friend`:\n\n"
         "- `friend istream &operator>>(istream &is, Waktu &w)` — تقرأ الشكل `H:M` أي عددًا ثم المحرف `:` ثم عددًا (مثل `7:5`)؛\n- `friend ostream &operator<<(ostream &os, const Waktu &w)` — تكتب `HH:MM` مع أصفار في البداية عند الحاجة.\n\n"
         "اقرأ n ثم n وقتًا بـ `cin >> w`. للوقت رقم k (بدءًا من 1) اطبع `Jadwal <k>: <w>` (jadwal = موعد).\n\nمثال: n = 2 والوقتان `7:5` و `13:40` ←\n\n```\nJadwal 1: 07:05\nJadwal 2: 13:40\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا في كلٍّ منها وقت بالشكل `H:M` بلا أصفار في البداية.", "n سطرًا كما في المثال.", "1 ≤ n ≤ 6؛ 0 ≤ الساعة ≤ 23؛ 0 ≤ الدقيقة ≤ 59"))

soal("skalar-kiri-kanan", "mudah", "trimmed",
     "k, x, y = r.randint(-9, 9), r.randint(-20, 20), r.randint(-20, 20)\nif i % 2 == 0:\n    print('kiri', k, x, y)\nelse:\n    print('kanan', x, y, k)\n",
     program(r'''
class Vektor2D {
private:
    int x;
    int y;

public:
    Vektor2D(int nilaiX, int nilaiY) : x(nilaiX), y(nilaiY) {
    }

    Vektor2D operator*(int k) const {
        return Vektor2D(x * k, y * k);
    }

    friend ostream &operator<<(ostream &os, const Vektor2D &v) {
        os << "(" << v.x << ", " << v.y << ")";
        return os;
    }
};

Vektor2D operator*(int k, const Vektor2D &v) {
    return v * k;
}''', r'''    string sisi;
    cin >> sisi;
    if (sisi == "kiri") {
        int k, x, y;
        cin >> k >> x >> y;
        Vektor2D v(x, y);
        cout << k << " * " << v << " = " << k * v << endl;
    } else {
        int x, y, k;
        cin >> x >> y >> k;
        Vektor2D v(x, y);
        cout << v << " * " << k << " = " << v * k << endl;
    }''', "string"), wajib=W,
     id=("Skalar di Kiri atau di Kanan", "`v * 3` bisa ditangani fungsi anggota: `v.operator*(3)`. Tetapi `3 * v` tidak: operan kirinya `int`, dan `int` tidak punya fungsi anggota. Untuk itu operator harus ditulis sebagai **fungsi bebas** (bukan anggota) dengan dua parameter.\n\n"
         "Buat class `Vektor2D` (atribut privat `int x`, `int y`) dengan\n\n- anggota `Vektor2D operator*(int k) const` — untuk `v * k`;\n- `friend ostream &operator<<(ostream &os, const Vektor2D &v)` — menulis `(x, y)`;\n\n"
         "dan, **di luar class**, fungsi bebas\n\n```\nVektor2D operator*(int k, const Vektor2D &v)\n```\n\nuntuk `k * v`; cukup `return v * k;`.\n\n"
         "Masukan berupa `kiri k x y` (skalar di kiri) atau `kanan x y k` (skalar di kanan). Cetak perkaliannya dalam urutan yang sama dengan masukan, lalu hasilnya.\n\nContoh: `kiri 3 1 2` → `3 * (1, 2) = (3, 6)`; `kanan 1 2 3` → `(1, 2) * 3 = (3, 6)`." + W_ID,
         "Satu baris: `kiri k x y` atau `kanan x y k`.", "Satu baris seperti contoh.", "-9 ≤ k ≤ 9; -20 ≤ x, y ≤ 20"),
     en=("Scalar on the Left or on the Right", "`v * 3` can be handled by a member function: `v.operator*(3)`. But `3 * v` cannot: its left operand is an `int`, and `int` has no member functions. For that the operator must be written as a **free (non-member) function** with two parameters.\n\n"
         "Make a class `Vektor2D` (private attributes `int x`, `int y`) with\n\n- a member `Vektor2D operator*(int k) const` — for `v * k`;\n- `friend ostream &operator<<(ostream &os, const Vektor2D &v)` — writes `(x, y)`;\n\n"
         "and, **outside the class**, the free function\n\n```\nVektor2D operator*(int k, const Vektor2D &v)\n```\n\nfor `k * v`; `return v * k;` is enough.\n\n"
         "The input is `kiri k x y` (kiri = left: scalar on the left) or `kanan x y k` (kanan = right: scalar on the right). Print the multiplication in the same order as the input, then its result.\n\nExamples: `kiri 3 1 2` → `3 * (1, 2) = (3, 6)`; `kanan 1 2 3` → `(1, 2) * 3 = (3, 6)`." + W_EN,
         "One line: `kiri k x y` or `kanan x y k`.", "One line as in the examples.", "-9 ≤ k ≤ 9; -20 ≤ x, y ≤ 20"),
     ar=("العدد على اليسار أم على اليمين", "`v * 3` تعالجها دالة عضو: `v.operator*(3)`. أما `3 * v` فلا: معامَلها الأيسر `int`، وليس لـ `int` دوال أعضاء. لذلك يجب أن يُكتب المعامل **دالة حرة** (غير عضو) بوسيطين.\n\n"
         "أنشئ صنفًا `Vektor2D` (الخاصيتان الخاصتان `int x` و `int y`) فيه\n\n- العضو `Vektor2D operator*(int k) const` — من أجل `v * k`؛\n- `friend ostream &operator<<(ostream &os, const Vektor2D &v)` — تكتب `(x, y)`؛\n\n"
         "و**خارج الصنف** الدالة الحرة\n\n```\nVektor2D operator*(int k, const Vektor2D &v)\n```\n\nمن أجل `k * v`؛ ويكفي فيها `return v * k;`.\n\n"
         "المدخل `kiri k x y` (kiri = يسار: العدد على اليسار) أو `kanan x y k` (kanan = يمين: العدد على اليمين). اطبع عملية الضرب بترتيب المدخل نفسه ثم ناتجها.\n\nأمثلة: `kiri 3 1 2` ← `3 * (1, 2) = (3, 6)`؛ `kanan 1 2 3` ← `(1, 2) * 3 = (3, 6)`." + W_AR,
         "سطر واحد: `kiri k x y` أو `kanan x y k`.", "سطر واحد كما في الأمثلة.", "-9 ≤ k ≤ 9؛ -20 ≤ x, y ≤ 20"))

soal("rantai-setoran", "mudah", "trimmed",
     "s, a, b = r.randint(10, 500) * 1000, r.randint(1, 100) * 1000, r.randint(1, 100) * 1000\nc = r.randint(1, (s + a + b) // 2000) * 1000\nprint(s, a, b, c)\n",
     program(r'''
class Uang {
private:
    int rupiah;

public:
    Uang(int r) : rupiah(r) {
    }

    Uang &operator+=(const Uang &lain) {
        rupiah += lain.rupiah;
        return *this;
    }

    Uang &operator-=(const Uang &lain) {
        rupiah -= lain.rupiah;
        return *this;
    }

    int getRupiah() const {
        return rupiah;
    }
};''', r'''    int awal, a, b, c;
    cin >> awal >> a >> b >> c;
    Uang saldo(awal);
    Uang setoran1(a);
    Uang setoran2(b);
    Uang tarikan(c);
    (saldo += setoran1) += setoran2;
    cout << "Setelah setor: Rp" << saldo.getRupiah() << endl;
    (saldo -= tarikan) -= tarikan;
    cout << "Setelah tarik: Rp" << saldo.getRupiah() << endl;'''), wajib=W,
     id=("Setoran Berantai", "Mengapa `operator+=` mengembalikan `Uang &` dan bukan `Uang`? Lihat `(saldo += a) += b;`. Bila yang dikembalikan **referensi** ke `saldo`, `+= b` yang kedua mengenai `saldo` juga. Bila yang dikembalikan **salinan**, `+= b` hanya mengubah salinan sementara dan `b` hilang begitu saja.\n\n"
         "Buat class `Uang` (atribut privat `int rupiah`, `int getRupiah() const`) dengan `Uang &operator+=(const Uang &lain)` dan `Uang &operator-=(const Uang &lain)`; keduanya `return *this;`.\n\n"
         "Baca saldo awal dan tiga jumlah a, b, c. Jalankan tepat dua pernyataan ini dan cetak saldo sesudah masing-masing:\n\n```\n(saldo += a) += b;      // lalu cetak: Setelah setor: Rp<saldo>\n(saldo -= c) -= c;      // lalu cetak: Setelah tarik: Rp<saldo>\n```\n\n"
         "Contoh: `100000 20000 30000 10000` →\n\n```\nSetelah setor: Rp150000\nSetelah tarik: Rp130000\n```" + W_ID,
         "Satu baris: saldo awal, a, b, c.", "Dua baris seperti contoh.", "Semua jumlah kelipatan 1000; saldo tidak pernah menjadi negatif"),
     en=("Chained Deposits", "Why does `operator+=` return `Uang &` and not `Uang`? Look at `(saldo += a) += b;`. If a **reference** to `saldo` is returned, the second `+= b` hits `saldo` as well. If a **copy** is returned, `+= b` only changes a temporary copy and `b` is simply lost.\n\n"
         "Make a class `Uang` (money; private attribute `int rupiah`, `int getRupiah() const`) with `Uang &operator+=(const Uang &lain)` and `Uang &operator-=(const Uang &lain)`; both `return *this;`.\n\n"
         "Read the starting balance (`saldo`) and three amounts a, b, c. Run exactly these two statements and print the balance after each:\n\n```\n(saldo += a) += b;      // then print: Setelah setor: Rp<saldo>\n(saldo -= c) -= c;      // then print: Setelah tarik: Rp<saldo>\n```\n\n"
         "(`Setelah setor` = after depositing, `Setelah tarik` = after withdrawing.) Example: `100000 20000 30000 10000` →\n\n```\nSetelah setor: Rp150000\nSetelah tarik: Rp130000\n```" + W_EN,
         "One line: the starting balance, a, b, c.", "Two lines as in the example.", "All amounts are multiples of 1000; the balance never becomes negative"),
     ar=("إيداعات متسلسلة", "لماذا تُرجع `operator+=` النوع `Uang &` لا `Uang`؟ انظر إلى `(saldo += a) += b;`. إذا أُرجع **مرجع** إلى `saldo` أصابت `+= b` الثانية `saldo` أيضًا. وإذا أُرجعت **نسخة** غيّرت `+= b` نسخة مؤقتة فقط وضاعت `b`.\n\n"
         "أنشئ صنفًا `Uang` (مال؛ الخاصية الخاصة `int rupiah` و `int getRupiah() const`) فيه `Uang &operator+=(const Uang &lain)` و `Uang &operator-=(const Uang &lain)`؛ وكلتاهما `return *this;`.\n\n"
         "اقرأ الرصيد الابتدائي (`saldo`) وثلاثة مبالغ a و b و c. نفّذ هاتين العبارتين بالضبط واطبع الرصيد بعد كلٍّ منهما:\n\n```\n(saldo += a) += b;      // ثم اطبع: Setelah setor: Rp<saldo>\n(saldo -= c) -= c;      // ثم اطبع: Setelah tarik: Rp<saldo>\n```\n\n"
         "(`Setelah setor` = بعد الإيداع، `Setelah tarik` = بعد السحب.) مثال: `100000 20000 30000 10000` ←\n\n```\nSetelah setor: Rp150000\nSetelah tarik: Rp130000\n```" + W_AR,
         "سطر واحد: الرصيد الابتدائي ثم a و b و c.", "سطران كما في المثال.", "كل المبالغ من مضاعفات 1000؛ والرصيد لا يصير سالبًا أبدًا"))

soal("banding-versi", "mudah", "trimmed",
     "a, b = r.randint(0, 9), r.randint(0, 20)\nif i % 3 == 0:\n    c, d = a, b\nelif i % 3 == 1:\n    c, d = a, r.choice([1, 2, 9, 10, 11, 20])\nelse:\n    c, d = r.randint(0, 9), r.randint(0, 20)\nprint(f'{a}.{b} {c}.{d}')\n",
     program(r'''
class Versi {
private:
    int mayor;
    int minor;

public:
    Versi() : mayor(0), minor(0) {
    }

    bool operator==(const Versi &lain) const {
        return mayor == lain.mayor && minor == lain.minor;
    }

    bool operator<(const Versi &lain) const {
        if (mayor != lain.mayor) {
            return mayor < lain.mayor;
        }
        return minor < lain.minor;
    }

    bool operator!=(const Versi &lain) const {
        return !(*this == lain);
    }

    bool operator>(const Versi &lain) const {
        return lain < *this;
    }

    bool operator<=(const Versi &lain) const {
        return !(lain < *this);
    }

    bool operator>=(const Versi &lain) const {
        return !(*this < lain);
    }

    friend istream &operator>>(istream &is, Versi &v) {
        char titik;
        is >> v.mayor >> titik >> v.minor;
        return is;
    }

    friend ostream &operator<<(ostream &os, const Versi &v) {
        os << v.mayor << "." << v.minor;
        return os;
    }
};

void lapor(const Versi &a, const string &simbol, const Versi &b, bool hasil) {
    cout << a << " " << simbol << " " << b << ": ";
    if (hasil) {
        cout << "benar" << endl;
    } else {
        cout << "salah" << endl;
    }
}''', r'''    Versi a, b;
    cin >> a >> b;
    lapor(a, "==", b, a == b);
    lapor(a, "!=", b, a != b);
    lapor(a, "<", b, a < b);
    lapor(a, ">", b, a > b);
    lapor(a, "<=", b, a <= b);
    lapor(a, ">=", b, a >= b);''', "string"), wajib=W,
     id=("Membandingkan Versi", "Nomor versi `2.10` lebih baru daripada `2.9`: yang dibandingkan bagian mayor dulu, lalu bagian minor, keduanya sebagai bilangan bulat.\n\n"
         "Keenam operator pembanding sebaiknya **konsisten**. Caranya: tulis logika hanya di `==` dan `<`, lalu bangun empat lainnya dari keduanya:\n\n"
         "- `a != b` adalah `!(a == b)`\n- `a > b` adalah `b < a`\n- `a <= b` adalah `!(b < a)`\n- `a >= b` adalah `!(a < b)`\n\n"
         "Buat class `Versi` (atribut privat `int mayor`, `int minor`) dengan keenam operator itu, `operator>>` yang membaca bentuk `mayor.minor`, dan `operator<<` yang menulis bentuk yang sama.\n\n"
         "Baca dua versi `a` dan `b`. Cetak enam baris, berurutan untuk `==`, `!=`, `<`, `>`, `<=`, `>=`: `<a> <operator> <b>: benar` atau `…: salah`.\n\nContoh: `2.10 2.9` →\n\n```\n2.10 == 2.9: salah\n2.10 != 2.9: benar\n2.10 < 2.9: salah\n2.10 > 2.9: benar\n2.10 <= 2.9: salah\n2.10 >= 2.9: benar\n```" + W_ID,
         "Satu baris: dua versi berbentuk `mayor.minor`.", "Enam baris seperti contoh.", "0 ≤ mayor ≤ 9; 0 ≤ minor ≤ 20; minor ditulis tanpa nol di depan"),
     en=("Comparing Versions", "Version number `2.10` is newer than `2.9`: the major part is compared first, then the minor part, both as integers.\n\n"
         "The six comparison operators should be **consistent**. The way to get that: write the logic only in `==` and `<`, and build the other four from them:\n\n"
         "- `a != b` is `!(a == b)`\n- `a > b` is `b < a`\n- `a <= b` is `!(b < a)`\n- `a >= b` is `!(a < b)`\n\n"
         "Make a class `Versi` (version; private attributes `int mayor`, `int minor`) with those six operators, an `operator>>` that reads the form `mayor.minor`, and an `operator<<` that writes the same form.\n\n"
         "Read two versions `a` and `b`. Print six lines, in order for `==`, `!=`, `<`, `>`, `<=`, `>=`: `<a> <operator> <b>: benar` (true) or `…: salah` (false).\n\nExample: `2.10 2.9` →\n\n```\n2.10 == 2.9: salah\n2.10 != 2.9: benar\n2.10 < 2.9: salah\n2.10 > 2.9: benar\n2.10 <= 2.9: salah\n2.10 >= 2.9: benar\n```" + W_EN,
         "One line: two versions of the form `mayor.minor`.", "Six lines as in the example.", "0 ≤ mayor ≤ 9; 0 ≤ minor ≤ 20; minor is written without leading zeros"),
     ar=("مقارنة الإصدارات", "رقم الإصدار `2.10` أحدث من `2.9`: يُقارن الجزء الرئيس أولًا ثم الجزء الفرعي، وكلاهما عدد صحيح.\n\n"
         "ينبغي أن تكون معاملات المقارنة الستة **متّسقة**. والطريقة: اكتب المنطق في `==` و `<` فقط، وابنِ الأربعة الباقية منهما:\n\n"
         "- `a != b` هي `!(a == b)`\n- `a > b` هي `b < a`\n- `a <= b` هي `!(b < a)`\n- `a >= b` هي `!(a < b)`\n\n"
         "أنشئ صنفًا `Versi` (إصدار؛ الخاصيتان الخاصتان `int mayor` و `int minor`) فيه تلك المعاملات الستة و `operator>>` تقرأ الشكل `mayor.minor` و `operator<<` تكتب الشكل نفسه.\n\n"
         "اقرأ إصدارين `a` و `b`. اطبع ستة أسطر بالترتيب لـ `==` و `!=` و `<` و `>` و `<=` و `>=`: `<a> <المعامل> <b>: benar` (صحيح) أو `…: salah` (خطأ).\n\nمثال: `2.10 2.9` ←\n\n```\n2.10 == 2.9: salah\n2.10 != 2.9: benar\n2.10 < 2.9: salah\n2.10 > 2.9: benar\n2.10 <= 2.9: salah\n2.10 >= 2.9: benar\n```" + W_AR,
         "سطر واحد: إصداران بالشكل `mayor.minor`.", "ستة أسطر كما في المثال.", "0 ≤ mayor ≤ 9؛ 0 ≤ minor ≤ 20؛ و minor يُكتب بلا أصفار في البداية"))

soal("indeks-deret", "mudah", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nprint(*[r.randint(-50, 50) for _ in range(n)])\nq = {3: 0}.get(i, r.randint(1, 5))\nprint(q)\nfor _ in range(q):\n    print(r.randint(0, n - 1), r.randint(-50, 50))\n",
     program(r'''
class Deret {
private:
    int isi[10];
    int banyak;

public:
    Deret(int n) : banyak(n) {
        for (int k = 0; k < 10; k++) {
            isi[k] = 0;
        }
    }

    int &operator[](int k) {
        return isi[k];
    }

    int operator[](int k) const {
        return isi[k];
    }

    int ukuran() const {
        return banyak;
    }
};

int jumlah(const Deret &d) {
    int total = 0;
    for (int k = 0; k < d.ukuran(); k++) {
        total += d[k];
    }
    return total;
}''', r'''    int n;
    cin >> n;
    Deret d(n);
    for (int k = 0; k < n; k++) {
        cin >> d[k];
    }
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        int posisi, nilai;
        cin >> posisi >> nilai;
        d[posisi] = nilai;
    }
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << " ";
        }
        cout << d[k];
    }
    cout << endl;
    cout << "Jumlah: " << jumlah(d) << endl;'''), wajib=W,
     id=("Deret dengan Kurung Siku", "Dengan `operator[]`, objek buatan sendiri bisa dipakai seperti larik: `d[2] = 7;` dan `cout << d[2];`. Supaya `d[k] = nilai` benar-benar mengubah isi objek, operator itu harus mengembalikan **referensi** (`int &`). Untuk objek `const` disediakan versi kedua yang hanya membaca.\n\n"
         "Buat class `Deret` berisi paling banyak 10 bilangan (atribut privat `int isi[10]` dan `int banyak`), konstruktor `Deret(int n)` yang mengisi semua elemen dengan 0, `int ukuran() const`, dan\n\n- `int &operator[](int k)` — untuk membaca dan menulis;\n- `int operator[](int k) const` — untuk objek `const`.\n\n"
         "Tulis fungsi bebas `int jumlah(const Deret &d)` yang menjumlahkan semua elemen lewat `d[k]`.\n\n"
         "Baca n dan n bilangan (langsung dengan `cin >> d[k]`). Baca q, lalu q pasangan `posisi nilai` dan jalankan `d[posisi] = nilai;`. Cetak isi deret dipisah satu spasi, lalu `Jumlah: <jumlah(d)>`.\n\n"
         "Contoh: deret `5 1 4 2`, perubahan `0 9` dan `3 7` →\n\n```\n9 1 4 7\nJumlah: 21\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n bilangan. Baris ketiga: q. Lalu q baris `posisi nilai`.", "Dua baris seperti contoh.", "1 ≤ n ≤ 8; 0 ≤ q ≤ 5; 0 ≤ posisi < n (selalu sah); tiap bilangan antara -50 dan 50"),
     en=("A Sequence with Square Brackets", "With `operator[]` our own object can be used like an array: `d[2] = 7;` and `cout << d[2];`. For `d[k] = value` to really change the object, the operator must return a **reference** (`int &`). For `const` objects a second, read-only version is provided.\n\n"
         "Make a class `Deret` (sequence) holding at most 10 numbers (private attributes `int isi[10]` and `int banyak`), a constructor `Deret(int n)` that fills every element with 0, `int ukuran() const` (size), and\n\n- `int &operator[](int k)` — for reading and writing;\n- `int operator[](int k) const` — for `const` objects.\n\n"
         "Write a free function `int jumlah(const Deret &d)` (sum) that adds up all elements through `d[k]`.\n\n"
         "Read n and n numbers (directly with `cin >> d[k]`). Read q, then q pairs `position value` and run `d[position] = value;`. Print the sequence separated by single spaces, then `Jumlah: <jumlah(d)>`.\n\n"
         "Example: sequence `5 1 4 2`, changes `0 9` and `3 7` →\n\n```\n9 1 4 7\nJumlah: 21\n```" + W_EN,
         "First line: n. Second line: n numbers. Third line: q. Then q lines `position value`.", "Two lines as in the example.", "1 ≤ n ≤ 8; 0 ≤ q ≤ 5; 0 ≤ position < n (always valid); each number is between -50 and 50"),
     ar=("متتالية بالأقواس المربعة", "بـ `operator[]` يُستعمل كائننا كالمصفوفة: `d[2] = 7;` و `cout << d[2];`. ولكي تغيّر `d[k] = القيمة` محتوى الكائن فعلًا يجب أن يُرجع المعامل **مرجعًا** (`int &`). وللكائنات `const` نسخة ثانية للقراءة فقط.\n\n"
         "أنشئ صنفًا `Deret` (متتالية) يحوي 10 أعداد على الأكثر (الخاصيتان الخاصتان `int isi[10]` و `int banyak`)، والمشيّد `Deret(int n)` يملأ كل العناصر بـ 0، و `int ukuran() const` (الحجم)، و\n\n- `int &operator[](int k)` — للقراءة والكتابة؛\n- `int operator[](int k) const` — للكائنات `const`.\n\n"
         "اكتب دالة حرة `int jumlah(const Deret &d)` (المجموع) تجمع كل العناصر عبر `d[k]`.\n\n"
         "اقرأ n و n عددًا (مباشرة بـ `cin >> d[k]`). اقرأ q ثم q زوجًا `الموضع القيمة` ونفّذ `d[الموضع] = القيمة;`. اطبع المتتالية مفصولة بمسافة واحدة ثم `Jumlah: <jumlah(d)>`.\n\n"
         "مثال: المتتالية `5 1 4 2` والتغييران `0 9` و `3 7` ←\n\n```\n9 1 4 7\nJumlah: 21\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n عددًا. السطر الثالث: q. ثم q سطرًا `الموضع القيمة`.", "سطران كما في المثال.", "1 ≤ n ≤ 8؛ 0 ≤ q ≤ 5؛ 0 ≤ الموضع < n (صحيح دائمًا)؛ وكل عدد بين -50 و 50"))

soal("saringan-rentang", "mudah", "trimmed",
     "lo = r.randint(-20, 20)\nhi = lo + r.randint(0, 30)\nn = {2: 1}.get(i, r.randint(3, 8))\nprint(lo, hi)\nprint(n)\nprint(*[r.choice([lo, hi, lo - 1, hi + 1, r.randint(-40, 60), r.randint(lo, hi)]) for _ in range(n)])\n",
     program(r'''
class DalamRentang {
private:
    int bawah;
    int atas;

public:
    DalamRentang(int b, int a) : bawah(b), atas(a) {
    }

    bool operator()(int x) const {
        return bawah <= x && x <= atas;
    }
};

int hitung(const int larik[], int n, const DalamRentang &cocok) {
    int banyak = 0;
    for (int k = 0; k < n; k++) {
        if (cocok(larik[k])) {
            banyak++;
        }
    }
    return banyak;
}''', r'''    int bawah, atas, n;
    cin >> bawah >> atas >> n;
    int larik[8];
    for (int k = 0; k < n; k++) {
        cin >> larik[k];
    }
    DalamRentang cocok(bawah, atas);
    for (int k = 0; k < n; k++) {
        if (cocok(larik[k])) {
            cout << larik[k] << ": ya" << endl;
        } else {
            cout << larik[k] << ": tidak" << endl;
        }
    }
    cout << "Banyak: " << hitung(larik, n, cocok) << endl;'''), wajib=W,
     id=("Saringan Rentang", "Objek fungsi berguna sebagai **syarat yang membawa datanya sendiri**: fungsi biasa `bool cocok(int x)` tidak punya tempat menyimpan batas, objek punya.\n\n"
         "Buat class `DalamRentang` (atribut privat `int bawah`, `int atas`) dengan konstruktor `DalamRentang(int bawah, int atas)` dan\n\n```\nbool operator()(int x) const\n```\n\nyang benar bila `bawah ≤ x ≤ atas`.\n\n"
         "Tulis fungsi bebas `int hitung(const int larik[], int n, const DalamRentang &cocok)` yang mengembalikan banyaknya elemen dengan `cocok(larik[k])` benar.\n\n"
         "Baca `bawah atas`, lalu n dan n bilangan. Untuk tiap bilangan cetak `<bilangan>: ya` atau `<bilangan>: tidak`, lalu `Banyak: <hasil hitung>`.\n\n"
         "Contoh: rentang `10 20`, bilangan `5 10 15 20 25` →\n\n```\n5: tidak\n10: ya\n15: ya\n20: ya\n25: tidak\nBanyak: 3\n```" + W_ID,
         "Baris pertama: bawah dan atas. Baris kedua: n. Baris ketiga: n bilangan.", "n + 1 baris seperti contoh.", "bawah ≤ atas; 1 ≤ n ≤ 8; tiap bilangan antara -60 dan 60"),
     en=("A Range Filter", "A function object is useful as a **condition that carries its own data**: an ordinary function `bool cocok(int x)` has nowhere to keep the limits, an object has.\n\n"
         "Make a class `DalamRentang` (in range; private attributes `int bawah` (lower), `int atas` (upper)) with a constructor `DalamRentang(int bawah, int atas)` and\n\n```\nbool operator()(int x) const\n```\n\nwhich is true when `bawah ≤ x ≤ atas`.\n\n"
         "Write a free function `int hitung(const int larik[], int n, const DalamRentang &cocok)` (count) that returns how many elements make `cocok(larik[k])` true.\n\n"
         "Read `bawah atas`, then n and n numbers. For each number print `<number>: ya` (yes) or `<number>: tidak` (no), then `Banyak: <result of hitung>`.\n\n"
         "Example: range `10 20`, numbers `5 10 15 20 25` →\n\n```\n5: tidak\n10: ya\n15: ya\n20: ya\n25: tidak\nBanyak: 3\n```" + W_EN,
         "First line: bawah and atas. Second line: n. Third line: n numbers.", "n + 1 lines as in the example.", "bawah ≤ atas; 1 ≤ n ≤ 8; each number is between -60 and 60"),
     ar=("مرشّح المجال", "كائن الدالة نافع بوصفه **شرطًا يحمل بياناته**: الدالة العادية `bool cocok(int x)` لا مكان فيها لحفظ الحدّين، أما الكائن ففيه.\n\n"
         "أنشئ صنفًا `DalamRentang` (ضمن المجال؛ الخاصيتان الخاصتان `int bawah` (الأدنى) و `int atas` (الأعلى)) له المشيّد `DalamRentang(int bawah, int atas)` و\n\n```\nbool operator()(int x) const\n```\n\nالتي تصح إذا كان `bawah ≤ x ≤ atas`.\n\n"
         "اكتب دالة حرة `int hitung(const int larik[], int n, const DalamRentang &cocok)` (عُدّ) تُرجع عدد العناصر التي يصح فيها `cocok(larik[k])`.\n\n"
         "اقرأ `bawah atas` ثم n و n عددًا. لكل عدد اطبع `<العدد>: ya` (نعم) أو `<العدد>: tidak` (لا)، ثم `Banyak: <ناتج hitung>`.\n\n"
         "مثال: المجال `10 20` والأعداد `5 10 15 20 25` ←\n\n```\n5: tidak\n10: ya\n15: ya\n20: ya\n25: tidak\nBanyak: 3\n```" + W_AR,
         "السطر الأول: bawah و atas. السطر الثاني: n. السطر الثالث: n عددًا.", "n + 1 سطرًا كما في المثال.", "bawah ≤ atas؛ 1 ≤ n ≤ 8؛ وكل عدد بين -60 و 60"))

soal("stok-masih-ada", "mudah", "trimmed",
     "BARANG = ['pensil', 'buku', 'penghapus', 'spidol', 'kertas', 'map', 'lem', 'gunting']\nawal = {2: 0}.get(i, r.randint(1, 20))\nq = r.randint(2, 6)\nprint(r.choice(BARANG), awal)\nprint(q)\nprint(*[r.randint(1, 9) for _ in range(q)])\n",
     program(r'''
class Stok {
private:
    int jumlah;

public:
    Stok(int j) : jumlah(j) {
    }

    explicit operator bool() const {
        return jumlah > 0;
    }

    Stok &operator-=(int k) {
        jumlah -= k;
        return *this;
    }

    int getJumlah() const {
        return jumlah;
    }
};''', r'''    string nama;
    int awal, q;
    cin >> nama >> awal >> q;
    Stok stok(awal);
    for (int k = 0; k < q; k++) {
        int minta;
        cin >> minta;
        if (stok) {
            int terjual = minta;
            if (terjual > stok.getJumlah()) {
                terjual = stok.getJumlah();
            }
            stok -= terjual;
            cout << "Terjual " << terjual << endl;
        } else {
            cout << "Habis" << endl;
        }
    }
    cout << "Sisa " << nama << ": " << stok.getJumlah() << endl;''', "string"), wajib=W,
     id=("Stok Masih Ada?", "Sebuah **operator konversi** mengajarkan cara mengubah objek menjadi tipe lain. `operator bool` membuat objek bisa dipakai langsung sebagai syarat: `if (stok)`. Kata `explicit` di depannya mencegah konversi diam-diam yang tidak diinginkan (misalnya `int x = stok;`), tetapi `if (stok)` dan `!stok` tetap boleh.\n\n"
         "Buat class `Stok` (atribut privat `int jumlah`, `int getJumlah() const`) dengan\n\n- `explicit operator bool() const` — benar bila `jumlah > 0` (perhatikan: operator konversi tidak menuliskan tipe kembalian);\n- `Stok &operator-=(int k)` — mengurangi jumlah sebanyak k.\n\n"
         "Baca nama barang dan stok awal, lalu q permintaan. Untuk tiap permintaan sebanyak m: bila `if (stok)` benar, jual sebanyak m atau seluruh sisa stok bila sisa kurang dari m, kurangi dengan `-=`, dan cetak `Terjual <banyaknya>`; bila tidak, cetak `Habis`. Di akhir cetak `Sisa <nama>: <jumlah>`.\n\n"
         "Contoh: `pensil 5` dengan permintaan `2 4 1` →\n\n```\nTerjual 2\nTerjual 3\nHabis\nSisa pensil: 0\n```" + W_ID,
         "Baris pertama: nama barang dan stok awal. Baris kedua: q. Baris ketiga: q permintaan.", "q + 1 baris seperti contoh.", "0 ≤ stok awal ≤ 20; 2 ≤ q ≤ 6; tiap permintaan 1 sampai 9"),
     en=("Still in Stock?", "A **conversion operator** teaches how to turn an object into another type. `operator bool` lets an object be used directly as a condition: `if (stok)`. The word `explicit` in front of it prevents unwanted silent conversions (such as `int x = stok;`), while `if (stok)` and `!stok` remain allowed.\n\n"
         "Make a class `Stok` (stock; private attribute `int jumlah` (amount), `int getJumlah() const`) with\n\n- `explicit operator bool() const` — true when `jumlah > 0` (note: a conversion operator has no written return type);\n- `Stok &operator-=(int k)` — reduces the amount by k.\n\n"
         "Read the item name and the starting stock, then q requests. For each request of m items: if `if (stok)` is true, sell m items, or all that is left when less than m is left, reduce with `-=`, and print `Terjual <how many>` (sold); otherwise print `Habis` (sold out). At the end print `Sisa <name>: <amount>` (sisa = left).\n\n"
         "Example: `pensil 5` with requests `2 4 1` →\n\n```\nTerjual 2\nTerjual 3\nHabis\nSisa pensil: 0\n```" + W_EN,
         "First line: the item name and the starting stock. Second line: q. Third line: q requests.", "q + 1 lines as in the example.", "0 ≤ starting stock ≤ 20; 2 ≤ q ≤ 6; each request is 1 to 9"),
     ar=("هل بقي مخزون؟", "**معامل التحويل** يعلّم كيف يتحول الكائن إلى نوع آخر. `operator bool` يجعل الكائن صالحًا شرطًا مباشرة: `if (stok)`. والكلمة `explicit` قبله تمنع التحويلات الصامتة غير المرغوبة (مثل `int x = stok;`)، مع بقاء `if (stok)` و `!stok` مسموحين.\n\n"
         "أنشئ صنفًا `Stok` (مخزون؛ الخاصية الخاصة `int jumlah` (الكمية) و `int getJumlah() const`) فيه\n\n- `explicit operator bool() const` — صحيح إذا كان `jumlah > 0` (لاحظ: معامل التحويل لا يُكتب له نوع إرجاع)؛\n- `Stok &operator-=(int k)` — تنقص الكمية بمقدار k.\n\n"
         "اقرأ اسم السلعة والمخزون الابتدائي ثم q طلبًا. لكل طلب مقداره m: إذا صحّ `if (stok)` فبِع m قطعة، أو كل الباقي إن كان الباقي أقل من m، وأنقِص بـ `-=` واطبع `Terjual <العدد>` (بِيع)؛ وإلا فاطبع `Habis` (نفد). في النهاية اطبع `Sisa <الاسم>: <الكمية>` (sisa = الباقي).\n\n"
         "مثال: `pensil 5` والطلبات `2 4 1` ←\n\n```\nTerjual 2\nTerjual 3\nHabis\nSisa pensil: 0\n```" + W_AR,
         "السطر الأول: اسم السلعة والمخزون الابتدائي. السطر الثاني: q. السطر الثالث: q طلبًا.", "q + 1 سطرًا كما في المثال.", "0 ≤ المخزون الابتدائي ≤ 20؛ 2 ≤ q ≤ 6؛ وكل طلب من 1 إلى 9"))

# ============================== MUDAH SEDANG (6) ==============================

soal("hitung-pecahan", "mudah_sedang", "trimmed",
     "op = '+-*/'[i % 4]\na = 0 if i == 4 else r.randint(-20, 20)\nc = r.randint(-20, 20)\nif op == '/' and c == 0:\n    c = r.randint(1, 20)\nprint(f'{a}/{r.randint(1, 12)} {op} {c}/{r.randint(1, 12)}')\n",
     program(r'''
long long fpb(long long a, long long b) {
    if (a < 0) {
        a = -a;
    }
    if (b < 0) {
        b = -b;
    }
    while (b != 0) {
        long long sisa = a % b;
        a = b;
        b = sisa;
    }
    return a;
}

class Pecahan {
private:
    long long pembilang;
    long long penyebut;

public:
    Pecahan(long long p = 0, long long q = 1) : pembilang(p), penyebut(q) {
        if (penyebut < 0) {
            pembilang = -pembilang;
            penyebut = -penyebut;
        }
        long long f = fpb(pembilang, penyebut);
        pembilang /= f;
        penyebut /= f;
    }

    Pecahan operator+(const Pecahan &lain) const {
        return Pecahan(pembilang * lain.penyebut + lain.pembilang * penyebut, penyebut * lain.penyebut);
    }

    Pecahan operator-(const Pecahan &lain) const {
        return Pecahan(pembilang * lain.penyebut - lain.pembilang * penyebut, penyebut * lain.penyebut);
    }

    Pecahan operator*(const Pecahan &lain) const {
        return Pecahan(pembilang * lain.pembilang, penyebut * lain.penyebut);
    }

    Pecahan operator/(const Pecahan &lain) const {
        return Pecahan(pembilang * lain.penyebut, penyebut * lain.pembilang);
    }

    friend istream &operator>>(istream &is, Pecahan &p) {
        long long atas, bawah;
        char garis;
        is >> atas >> garis >> bawah;
        p = Pecahan(atas, bawah);
        return is;
    }

    friend ostream &operator<<(ostream &os, const Pecahan &p) {
        os << p.pembilang;
        if (p.penyebut != 1) {
            os << "/" << p.penyebut;
        }
        return os;
    }
};''', r'''    Pecahan a, b;
    char op;
    cin >> a >> op >> b;
    Pecahan hasil;
    if (op == '+') {
        hasil = a + b;
    } else if (op == '-') {
        hasil = a - b;
    } else if (op == '*') {
        hasil = a * b;
    } else {
        hasil = a / b;
    }
    cout << a << " " << op << " " << b << " = " << hasil << endl;'''), wajib=W,
     id=("Kalkulator Pecahan", "Class `Pecahan` menyimpan pembilang dan penyebut, dan **selalu dalam bentuk paling sederhana**: konstruktornya membagi keduanya dengan FPB dan menjaga penyebut tetap positif (tanda minus pindah ke pembilang). Jadi `2/4` tersimpan sebagai `1/2`, dan `3/-6` sebagai `-1/2`.\n\n"
         "Buat class `Pecahan` dengan konstruktor `Pecahan(long long pembilang = 0, long long penyebut = 1)` dan\n\n- `operator+`, `operator-`, `operator*`, `operator/` — masing-masing menerima `const Pecahan &` dan mengembalikan `Pecahan` baru;\n- `friend istream &operator>>` — membaca bentuk `a/b`;\n- `friend ostream &operator<<` — menulis `pembilang/penyebut`, atau **hanya pembilang** bila penyebutnya 1.\n\n"
         "Baca pecahan, satu karakter operator (`+`, `-`, `*`, `/`), dan pecahan kedua. Cetak `<a> <operator> <b> = <hasil>`; ketiganya dicetak lewat `<<`, jadi sudah sederhana.\n\n"
         "Contoh: `1/2 + 1/3` → `1/2 + 1/3 = 5/6`; `2/4 * 6/3` → `1/2 * 2 = 1`; `1/2 / -1/4` → `1/2 / -1/4 = -2`." + W_ID,
         "Satu baris: pecahan, operator, pecahan, dipisah spasi.", "Satu baris.", "Pembilang antara -20 dan 20; penyebut antara 1 dan 12; pembagi tidak pernah nol"),
     en=("A Fraction Calculator", "The class `Pecahan` (fraction) stores a numerator and a denominator, **always in lowest terms**: its constructor divides both by their GCD and keeps the denominator positive (a minus sign moves to the numerator). So `2/4` is stored as `1/2`, and `3/-6` as `-1/2`.\n\n"
         "Make a class `Pecahan` with a constructor `Pecahan(long long pembilang = 0, long long penyebut = 1)` (numerator, denominator) and\n\n- `operator+`, `operator-`, `operator*`, `operator/` — each takes a `const Pecahan &` and returns a new `Pecahan`;\n- `friend istream &operator>>` — reads the form `a/b`;\n- `friend ostream &operator<<` — writes `numerator/denominator`, or **the numerator only** when the denominator is 1.\n\n"
         "Read a fraction, one operator character (`+`, `-`, `*`, `/`) and a second fraction. Print `<a> <operator> <b> = <result>`; all three are printed through `<<`, so they are already reduced.\n\n"
         "Examples: `1/2 + 1/3` → `1/2 + 1/3 = 5/6`; `2/4 * 6/3` → `1/2 * 2 = 1`; `1/2 / -1/4` → `1/2 / -1/4 = -2`." + W_EN,
         "One line: fraction, operator, fraction, separated by spaces.", "One line.", "Numerators are between -20 and 20; denominators between 1 and 12; the divisor is never zero"),
     ar=("حاسبة الكسور", "الصنف `Pecahan` (كسر) يحفظ بسطًا ومقامًا، **دائمًا في أبسط صورة**: مشيّده يقسمهما على القاسم المشترك الأكبر ويُبقي المقام موجبًا (تنتقل إشارة السالب إلى البسط). فالكسر `2/4` يُحفظ `1/2`، و `3/-6` يُحفظ `-1/2`.\n\n"
         "أنشئ صنفًا `Pecahan` له المشيّد `Pecahan(long long pembilang = 0, long long penyebut = 1)` (البسط، المقام) وفيه\n\n- `operator+` و `operator-` و `operator*` و `operator/` — كلٌّ منها تأخذ `const Pecahan &` وتُرجع `Pecahan` جديدًا؛\n- `friend istream &operator>>` — تقرأ الشكل `a/b`؛\n- `friend ostream &operator<<` — تكتب `البسط/المقام`، أو **البسط فقط** إذا كان المقام 1.\n\n"
         "اقرأ كسرًا ثم محرف العملية (`+` أو `-` أو `*` أو `/`) ثم كسرًا ثانيًا. اطبع `<a> <العملية> <b> = <الناتج>`؛ والثلاثة تُطبع عبر `<<` فهي مبسّطة.\n\n"
         "أمثلة: `1/2 + 1/3` ← `1/2 + 1/3 = 5/6`؛ `2/4 * 6/3` ← `1/2 * 2 = 1`؛ `1/2 / -1/4` ← `1/2 / -1/4 = -2`." + W_AR,
         "سطر واحد: كسر ثم عملية ثم كسر، مفصولة بمسافات.", "سطر واحد.", "البسط بين -20 و 20؛ والمقام بين 1 و 12؛ والمقسوم عليه لا يساوي صفرًا أبدًا"))

soal("jadwal-waktu", "mudah_sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 6))\nprint(n)\nfor k in range(n):\n    jam = 23 if (i == 3 and k == 0) else r.randint(0, 23)\n    print(f'{jam}:{r.randint(0, 59)}')\nprint(r.randint(60, 600) if i == 3 else r.randint(1, 600))\n",
     program(r'''
class Waktu {
private:
    int jam;
    int menit;

    int totalMenit() const {
        return jam * 60 + menit;
    }

public:
    Waktu(int j = 0, int m = 0) : jam(j), menit(m) {
    }

    bool operator<(const Waktu &lain) const {
        return totalMenit() < lain.totalMenit();
    }

    int operator-(const Waktu &lain) const {
        return totalMenit() - lain.totalMenit();
    }

    Waktu operator+(int tambahan) const {
        int total = (totalMenit() + tambahan) % 1440;
        return Waktu(total / 60, total % 60);
    }

    friend istream &operator>>(istream &is, Waktu &w) {
        char pemisah;
        is >> w.jam >> pemisah >> w.menit;
        return is;
    }

    friend ostream &operator<<(ostream &os, const Waktu &w) {
        if (w.jam < 10) {
            os << "0";
        }
        os << w.jam << ":";
        if (w.menit < 10) {
            os << "0";
        }
        os << w.menit;
        return os;
    }
};''', r'''    int n;
    cin >> n;
    Waktu awal, akhir;
    for (int k = 0; k < n; k++) {
        Waktu w;
        cin >> w;
        if (k == 0) {
            awal = w;
            akhir = w;
        }
        if (w < awal) {
            awal = w;
        }
        if (akhir < w) {
            akhir = w;
        }
    }
    int lama;
    cin >> lama;
    cout << "Paling awal: " << awal << endl;
    cout << "Paling akhir: " << akhir << endl;
    cout << "Rentang: " << akhir - awal << " menit" << endl;
    cout << "Selesai: " << akhir + lama << endl;'''), wajib=W,
     id=("Jadwal Sehari", "Hasil sebuah operator tidak harus bertipe sama dengan operannya. Untuk waktu: `Waktu - Waktu` paling wajar menghasilkan **banyak menit** (`int`), sedangkan `Waktu + int` menghasilkan **`Waktu`** lagi.\n\n"
         "Buat class `Waktu` (atribut privat `int jam`, `int menit`) dengan\n\n- `bool operator<(const Waktu &lain) const` — lebih awal;\n- `int operator-(const Waktu &lain) const` — selisih dalam menit (objek ini dikurangi `lain`);\n- `Waktu operator+(int menit) const` — waktu sesudah sekian menit; melewati tengah malam kembali ke 00:00;\n- `friend operator>>` yang membaca bentuk `J:M` dan `friend operator<<` yang menulis `JJ:MM`.\n\n"
         "Baca n waktu kegiatan (semuanya di hari yang sama) dan lama kegiatan terakhir dalam menit. Cetak\n\n```\nPaling awal: <waktu terkecil>\nPaling akhir: <waktu terbesar>\nRentang: <paling akhir - paling awal> menit\nSelesai: <paling akhir + lama>\n```\n\n"
         "Contoh: waktu `9:30`, `7:5`, `16:45` dan lama 50 →\n\n```\nPaling awal: 07:05\nPaling akhir: 16:45\nRentang: 580 menit\nSelesai: 17:35\n```" + W_ID,
         "Baris pertama: n. Lalu n baris waktu `J:M`. Baris terakhir: lama dalam menit.", "Empat baris seperti contoh.", "1 ≤ n ≤ 6; 0 ≤ jam ≤ 23; 0 ≤ menit ≤ 59; 1 ≤ lama ≤ 600"),
     en=("A Day's Schedule", "The result of an operator need not have the type of its operands. For times: `Waktu - Waktu` most naturally gives a **number of minutes** (`int`), while `Waktu + int` gives a **`Waktu`** again.\n\n"
         "Make a class `Waktu` (time; private attributes `int jam` (hour), `int menit` (minute)) with\n\n- `bool operator<(const Waktu &lain) const` — earlier;\n- `int operator-(const Waktu &lain) const` — the difference in minutes (this object minus `lain`);\n- `Waktu operator+(int menit) const` — the time that many minutes later; passing midnight wraps to 00:00;\n- a `friend operator>>` that reads the form `H:M` and a `friend operator<<` that writes `HH:MM`.\n\n"
         "Read n activity times (all on the same day) and the duration of the last activity in minutes. Print\n\n```\nPaling awal: <smallest time>\nPaling akhir: <largest time>\nRentang: <latest - earliest> menit\nSelesai: <latest + duration>\n```\n\n"
         "(`Paling awal` = earliest, `Paling akhir` = latest, `Rentang` = span, `Selesai` = finished.) Example: times `9:30`, `7:5`, `16:45` and duration 50 →\n\n```\nPaling awal: 07:05\nPaling akhir: 16:45\nRentang: 580 menit\nSelesai: 17:35\n```" + W_EN,
         "First line: n. Then n lines with a time `H:M`. Last line: the duration in minutes.", "Four lines as in the example.", "1 ≤ n ≤ 6; 0 ≤ hour ≤ 23; 0 ≤ minute ≤ 59; 1 ≤ duration ≤ 600"),
     ar=("جدول يوم", "لا يلزم أن يكون ناتج المعامل من نوع معامَلَيه. في الأوقات: `Waktu - Waktu` تعطي طبيعيًا **عدد دقائق** (`int`)، أما `Waktu + int` فتعطي **`Waktu`** من جديد.\n\n"
         "أنشئ صنفًا `Waktu` (وقت؛ الخاصيتان الخاصتان `int jam` (الساعة) و `int menit` (الدقيقة)) فيه\n\n- `bool operator<(const Waktu &lain) const` — أبكر؛\n- `int operator-(const Waktu &lain) const` — الفرق بالدقائق (هذا الكائن ناقص `lain`)؛\n- `Waktu operator+(int menit) const` — الوقت بعد ذلك العدد من الدقائق؛ وتجاوز منتصف الليل يعود إلى 00:00؛\n- `friend operator>>` تقرأ الشكل `H:M` و `friend operator<<` تكتب `HH:MM`.\n\n"
         "اقرأ n وقتًا لأنشطة (كلها في اليوم نفسه) ومدة النشاط الأخير بالدقائق. اطبع\n\n```\nPaling awal: <أصغر وقت>\nPaling akhir: <أكبر وقت>\nRentang: <الأخير - الأبكر> menit\nSelesai: <الأخير + المدة>\n```\n\n"
         "(`Paling awal` = الأبكر، `Paling akhir` = الأخير، `Rentang` = المدى، `Selesai` = الانتهاء.) مثال: الأوقات `9:30` و `7:5` و `16:45` والمدة 50 ←\n\n```\nPaling awal: 07:05\nPaling akhir: 16:45\nRentang: 580 menit\nSelesai: 17:35\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها وقت `H:M`. السطر الأخير: المدة بالدقائق.", "أربعة أسطر كما في المثال.", "1 ≤ n ≤ 6؛ 0 ≤ الساعة ≤ 23؛ 0 ≤ الدقيقة ≤ 59؛ 1 ≤ المدة ≤ 600"))

soal("kompleks-bulat", "mudah_sedang", "trimmed",
     "a, b = r.randint(-9, 9), r.randint(-9, 9)\nif i % 4 == 2:\n    print(a, b, a, b)\nelif i == 3:\n    print(a, 0, 0, b)\nelse:\n    print(a, b, r.randint(-9, 9), r.randint(-9, 9))\n",
     program(r'''
class BilanganKompleks {
private:
    int riil;
    int imajiner;

public:
    BilanganKompleks(int r, int im) : riil(r), imajiner(im) {
    }

    BilanganKompleks operator+(const BilanganKompleks &lain) const {
        return BilanganKompleks(riil + lain.riil, imajiner + lain.imajiner);
    }

    BilanganKompleks operator-(const BilanganKompleks &lain) const {
        return BilanganKompleks(riil - lain.riil, imajiner - lain.imajiner);
    }

    BilanganKompleks operator*(const BilanganKompleks &lain) const {
        return BilanganKompleks(riil * lain.riil - imajiner * lain.imajiner,
                                riil * lain.imajiner + imajiner * lain.riil);
    }

    bool operator==(const BilanganKompleks &lain) const {
        return riil == lain.riil && imajiner == lain.imajiner;
    }

    friend ostream &operator<<(ostream &os, const BilanganKompleks &k) {
        os << k.riil;
        if (k.imajiner >= 0) {
            os << "+";
        }
        os << k.imajiner << "i";
        return os;
    }
};''', r'''    int a, b, c, d;
    cin >> a >> b >> c >> d;
    BilanganKompleks p(a, b);
    BilanganKompleks q(c, d);
    cout << "(" << p << ") + (" << q << ") = " << p + q << endl;
    cout << "(" << p << ") - (" << q << ") = " << p - q << endl;
    cout << "(" << p << ") * (" << q << ") = " << p * q << endl;
    if (p == q) {
        cout << "Sama: ya" << endl;
    } else {
        cout << "Sama: tidak" << endl;
    }'''), wajib=W,
     id=("Bilangan Kompleks Bulat", "Bilangan kompleks `a+bi` punya bagian riil a dan bagian imajiner b, dengan i² = -1. Aturannya:\n\n"
         "- (a+bi) + (c+di) = (a+c) + (b+d)i\n- (a+bi) − (c+di) = (a−c) + (b−d)i\n- (a+bi) × (c+di) = (ac − bd) + (ad + bc)i\n\n"
         "Buat class `BilanganKompleks` (atribut privat `int riil`, `int imajiner`) dengan `operator+`, `operator-`, `operator*`, `operator==`, dan `friend operator<<` yang menulis bagian riil, lalu tanda bagian imajiner (`+` bila ≥ 0, `-` bila negatif), nilai mutlaknya, dan huruf `i`: `3+4i`, `1-2i`, `0+0i`.\n\n"
         "Baca a, b, c, d; bentuk p = a+bi dan q = c+di; cetak jumlah, selisih, dan hasil kalinya seperti contoh, lalu `Sama: ya` bila `p == q`, selain itu `Sama: tidak`.\n\n"
         "Contoh: `3 4 1 -2` →\n\n```\n(3+4i) + (1-2i) = 4+2i\n(3+4i) - (1-2i) = 2+6i\n(3+4i) * (1-2i) = 11-2i\nSama: tidak\n```" + W_ID,
         "Satu baris: a, b, c, d.", "Empat baris seperti contoh.", "-9 ≤ a, b, c, d ≤ 9"),
     en=("Integer Complex Numbers", "A complex number `a+bi` has a real part a and an imaginary part b, with i² = -1. The rules:\n\n"
         "- (a+bi) + (c+di) = (a+c) + (b+d)i\n- (a+bi) − (c+di) = (a−c) + (b−d)i\n- (a+bi) × (c+di) = (ac − bd) + (ad + bc)i\n\n"
         "Make a class `BilanganKompleks` (complex number; private attributes `int riil` (real), `int imajiner` (imaginary)) with `operator+`, `operator-`, `operator*`, `operator==`, and a `friend operator<<` that writes the real part, then the sign of the imaginary part (`+` when ≥ 0, `-` when negative), its absolute value and the letter `i`: `3+4i`, `1-2i`, `0+0i`.\n\n"
         "Read a, b, c, d; form p = a+bi and q = c+di; print their sum, difference and product as in the example, then `Sama: ya` (equal: yes) when `p == q`, otherwise `Sama: tidak`.\n\n"
         "Example: `3 4 1 -2` →\n\n```\n(3+4i) + (1-2i) = 4+2i\n(3+4i) - (1-2i) = 2+6i\n(3+4i) * (1-2i) = 11-2i\nSama: tidak\n```" + W_EN,
         "One line: a, b, c, d.", "Four lines as in the example.", "-9 ≤ a, b, c, d ≤ 9"),
     ar=("أعداد مركّبة صحيحة", "العدد المركّب `a+bi` له جزء حقيقي a وجزء تخيلي b، مع i² = -1. القواعد:\n\n"
         "- (a+bi) + (c+di) = (a+c) + (b+d)i\n- (a+bi) − (c+di) = (a−c) + (b−d)i\n- (a+bi) × (c+di) = (ac − bd) + (ad + bc)i\n\n"
         "أنشئ صنفًا `BilanganKompleks` (عدد مركّب؛ الخاصيتان الخاصتان `int riil` (الحقيقي) و `int imajiner` (التخيلي)) فيه `operator+` و `operator-` و `operator*` و `operator==` و `friend operator<<` تكتب الجزء الحقيقي ثم إشارة الجزء التخيلي (`+` إذا كان ≥ 0 و `-` إذا كان سالبًا) ثم قيمته المطلقة ثم الحرف `i`: مثل `3+4i` و `1-2i` و `0+0i`.\n\n"
         "اقرأ a و b و c و d؛ وكوّن p = a+bi و q = c+di؛ واطبع مجموعهما وفرقهما وحاصل ضربهما كما في المثال، ثم `Sama: ya` (متساويان: نعم) إذا كان `p == q` وإلا `Sama: tidak`.\n\n"
         "مثال: `3 4 1 -2` ←\n\n```\n(3+4i) + (1-2i) = 4+2i\n(3+4i) - (1-2i) = 2+6i\n(3+4i) * (1-2i) = 11-2i\nSama: tidak\n```" + W_AR,
         "سطر واحد: a و b و c و d.", "أربعة أسطر كما في المثال.", "-9 ≤ a, b, c, d ≤ 9"))

soal("jarak-ke-meter", "mudah_sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 7))\nprint(n)\nprint(*[r.choice([r.randint(1, 999), r.randint(1, 9) * 100, r.randint(1, 99)]) for _ in range(n)])\n",
     program(r'''
class Jarak {
private:
    int cm;

public:
    Jarak(int c) : cm(c) {
    }

    Jarak operator+(const Jarak &lain) const {
        return Jarak(cm + lain.cm);
    }

    bool operator<(const Jarak &lain) const {
        return cm < lain.cm;
    }

    operator double() const {
        return cm / 100.0;
    }

    int getCm() const {
        return cm;
    }
};''', r'''    int n;
    cin >> n;
    Jarak total(0);
    Jarak terpanjang(0);
    for (int k = 0; k < n; k++) {
        int c;
        cin >> c;
        Jarak j(c);
        total = total + j;
        if (terpanjang < j) {
            terpanjang = j;
        }
    }
    double meterTotal = total;
    double meterTerpanjang = terpanjang;
    cout << fixed << setprecision(2);
    cout << "Total: " << total.getCm() << " cm = " << meterTotal << " m" << endl;
    cout << "Terpanjang: " << terpanjang.getCm() << " cm = " << meterTerpanjang << " m" << endl;''', "iomanip"), wajib=W,
     id=("Jarak ke Meter", "Operator konversi tanpa `explicit` bekerja **diam-diam**: dengan `operator double`, pernyataan `double m = jarak;` langsung sah, tanpa memanggil method apa pun.\n\n"
         "Buat class `Jarak` yang menyimpan panjang dalam sentimeter (atribut privat `int cm`, `int getCm() const`) dengan\n\n- `Jarak operator+(const Jarak &lain) const`;\n- `bool operator<(const Jarak &lain) const`;\n- `operator double() const` — mengembalikan panjang dalam **meter** (`cm / 100.0`).\n\n"
         "Baca n potongan kabel (panjang dalam cm). Jumlahkan semuanya dengan `+` dan cari yang terpanjang dengan `<`. Ubah keduanya ke meter dengan `double m = objek;` lalu cetak, meter dengan tepat dua angka di belakang koma:\n\n```\nTotal: <cm> cm = <meter> m\nTerpanjang: <cm> cm = <meter> m\n```\n\n"
         "Contoh: potongan `150 200 25` →\n\n```\nTotal: 375 cm = 3.75 m\nTerpanjang: 200 cm = 2.00 m\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n panjang dalam cm.", "Dua baris seperti contoh.", "1 ≤ n ≤ 7; tiap panjang antara 1 dan 999 cm"),
     en=("Distance to Metres", "A conversion operator without `explicit` works **silently**: with `operator double`, the statement `double m = jarak;` is valid at once, without calling any method.\n\n"
         "Make a class `Jarak` (distance) that stores a length in centimetres (private attribute `int cm`, `int getCm() const`) with\n\n- `Jarak operator+(const Jarak &lain) const`;\n- `bool operator<(const Jarak &lain) const`;\n- `operator double() const` — returns the length in **metres** (`cm / 100.0`).\n\n"
         "Read n pieces of cable (lengths in cm). Add them all with `+` and find the longest with `<`. Convert both to metres with `double m = object;` and print, metres with exactly two digits after the decimal point:\n\n```\nTotal: <cm> cm = <metres> m\nTerpanjang: <cm> cm = <metres> m\n```\n\n"
         "(`Terpanjang` = longest.) Example: pieces `150 200 25` →\n\n```\nTotal: 375 cm = 3.75 m\nTerpanjang: 200 cm = 2.00 m\n```" + W_EN,
         "First line: n. Second line: n lengths in cm.", "Two lines as in the example.", "1 ≤ n ≤ 7; each length is between 1 and 999 cm"),
     ar=("المسافة بالأمتار", "معامل التحويل بلا `explicit` يعمل **بصمت**: مع `operator double` تصح العبارة `double m = jarak;` فورًا من غير استدعاء أي طريقة.\n\n"
         "أنشئ صنفًا `Jarak` (مسافة) يحفظ طولًا بالسنتيمتر (الخاصية الخاصة `int cm` و `int getCm() const`) فيه\n\n- `Jarak operator+(const Jarak &lain) const`؛\n- `bool operator<(const Jarak &lain) const`؛\n- `operator double() const` — تُرجع الطول بـ**المتر** (`cm / 100.0`).\n\n"
         "اقرأ n قطعة سلك (أطوالها بالسنتيمتر). اجمعها كلها بـ `+` وجِد أطولها بـ `<`. حوّل الاثنين إلى أمتار بـ `double m = الكائن;` ثم اطبع، والأمتار بخانتين عشريتين بالضبط:\n\n```\nTotal: <cm> cm = <الأمتار> m\nTerpanjang: <cm> cm = <الأمتار> m\n```\n\n"
         "(`Terpanjang` = الأطول.) مثال: القطع `150 200 25` ←\n\n```\nTotal: 375 cm = 3.75 m\nTerpanjang: 200 cm = 2.00 m\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n طولًا بالسنتيمتر.", "سطران كما في المثال.", "1 ≤ n ≤ 7؛ وكل طول بين 1 و 999 سم"))

soal("indeks-const-atau-bukan", "mudah_sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(2, 8))\nprint(n)\nprint(*[r.randint(-30, 30) for _ in range(n)])\nq = {3: 0}.get(i, r.randint(1, 6))\nprint(q)\nfor _ in range(q):\n    print(r.randint(0, n - 1), r.randint(-20, 20))\n",
     program(r'''
class Larik {
private:
    int isi[10];
    int banyak;

public:
    static int lewatBiasa;
    static int lewatConst;

    Larik(int n) : banyak(n) {
        for (int k = 0; k < 10; k++) {
            isi[k] = 0;
        }
    }

    int &operator[](int k) {
        lewatBiasa++;
        return isi[k];
    }

    int operator[](int k) const {
        lewatConst++;
        return isi[k];
    }

    int ukuran() const {
        return banyak;
    }
};

int Larik::lewatBiasa = 0;
int Larik::lewatConst = 0;

void tampil(const Larik &l) {
    cout << "Isi:";
    for (int k = 0; k < l.ukuran(); k++) {
        cout << " " << l[k];
    }
    cout << endl;
}

int jumlah(const Larik &l) {
    int total = 0;
    for (int k = 0; k < l.ukuran(); k++) {
        total += l[k];
    }
    return total;
}''', r'''    int n;
    cin >> n;
    Larik l(n);
    for (int k = 0; k < n; k++) {
        cin >> l[k];
    }
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        int posisi, tambahan;
        cin >> posisi >> tambahan;
        l[posisi] += tambahan;
    }
    tampil(l);
    int total = jumlah(l);
    cout << "Jumlah: " << total << endl;
    cout << "operator[] biasa: " << Larik::lewatBiasa << " kali" << endl;
    cout << "operator[] const: " << Larik::lewatConst << " kali" << endl;'''), wajib=W,
     id=("Kurung Siku: const atau Bukan", "Sebuah class boleh punya **dua** `operator[]`. Kompiler memilih menurut objeknya: pada objek biasa dipakai versi yang mengembalikan `int &`; pada objek `const` (misalnya parameter `const Larik &`) dipakai versi `const`. Soal ini membuat pilihan itu terlihat dengan menghitungnya.\n\n"
         "Buat class `Larik` berisi paling banyak 10 bilangan, dengan konstruktor `Larik(int n)`, `int ukuran() const`, dan dua pencacah `static int lewatBiasa`, `static int lewatConst` (keduanya mulai dari 0):\n\n"
         "- `int &operator[](int k)` — menaikkan `lewatBiasa`, lalu mengembalikan referensi ke elemen k;\n- `int operator[](int k) const` — menaikkan `lewatConst`, lalu mengembalikan nilai elemen k.\n\n"
         "Tulis dua fungsi bebas yang menerima **`const Larik &`** dan masing-masing mengakses tiap elemen **tepat satu kali** lewat `[]`: `void tampil(const Larik &l)` mencetak `Isi:` diikuti tiap elemen (masing-masing didahului satu spasi), dan `int jumlah(const Larik &l)`.\n\n"
         "Di `main`: baca n, lalu isi dengan `cin >> l[k]` (satu akses per elemen). Baca q, lalu q pasangan `posisi tambahan` dan jalankan `l[posisi] += tambahan;` (satu akses). Panggil `tampil(l)` sekali dan `jumlah(l)` sekali, lalu cetak jumlahnya dan kedua pencacah.\n\n"
         "Contoh: isi `1 2 3`, perubahan `0 5` dan `2 -1` →\n\n```\nIsi: 6 2 2\nJumlah: 10\noperator[] biasa: 5 kali\noperator[] const: 6 kali\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n bilangan. Baris ketiga: q. Lalu q baris `posisi tambahan`.", "Empat baris seperti contoh.", "1 ≤ n ≤ 8; 0 ≤ q ≤ 6; 0 ≤ posisi < n (selalu sah)"),
     en=("Square Brackets: const or Not", "A class may have **two** `operator[]`. The compiler chooses by the object: on an ordinary object the version returning `int &` is used; on a `const` object (for instance a `const Larik &` parameter) the `const` version is used. This problem makes that choice visible by counting it.\n\n"
         "Make a class `Larik` (array) holding at most 10 numbers, with a constructor `Larik(int n)`, `int ukuran() const` (size), and two counters `static int lewatBiasa`, `static int lewatConst` (both starting at 0):\n\n"
         "- `int &operator[](int k)` — increases `lewatBiasa`, then returns a reference to element k;\n- `int operator[](int k) const` — increases `lewatConst`, then returns the value of element k.\n\n"
         "Write two free functions that take a **`const Larik &`** and each access every element **exactly once** through `[]`: `void tampil(const Larik &l)` (show) prints `Isi:` followed by every element (each preceded by one space), and `int jumlah(const Larik &l)` (sum).\n\n"
         "In `main`: read n, then fill with `cin >> l[k]` (one access per element). Read q, then q pairs `position increment` and run `l[position] += increment;` (one access). Call `tampil(l)` once and `jumlah(l)` once, then print the sum and both counters.\n\n"
         "Example: contents `1 2 3`, changes `0 5` and `2 -1` →\n\n```\nIsi: 6 2 2\nJumlah: 10\noperator[] biasa: 5 kali\noperator[] const: 6 kali\n```\n\n(`biasa` = ordinary, `kali` = times.)" + W_EN,
         "First line: n. Second line: n numbers. Third line: q. Then q lines `position increment`.", "Four lines as in the example.", "1 ≤ n ≤ 8; 0 ≤ q ≤ 6; 0 ≤ position < n (always valid)"),
     ar=("الأقواس المربعة: const أم لا", "يجوز أن يكون للصنف `operator[]` **اثنان**. يختار المترجم بحسب الكائن: مع الكائن العادي تُستعمل النسخة التي تُرجع `int &`؛ ومع الكائن `const` (مثل وسيط `const Larik &`) تُستعمل النسخة `const`. هذه المسألة تُظهر ذلك الاختيار بعدّه.\n\n"
         "أنشئ صنفًا `Larik` (مصفوفة) يحوي 10 أعداد على الأكثر، له المشيّد `Larik(int n)` و `int ukuran() const` (الحجم) وعدّادان `static int lewatBiasa` و `static int lewatConst` (كلاهما يبدأ من 0):\n\n"
         "- `int &operator[](int k)` — تزيد `lewatBiasa` ثم تُرجع مرجعًا إلى العنصر k؛\n- `int operator[](int k) const` — تزيد `lewatConst` ثم تُرجع قيمة العنصر k.\n\n"
         "اكتب دالتين حرتين تأخذان **`const Larik &`** وتصل كلٌّ منهما إلى كل عنصر **مرة واحدة بالضبط** عبر `[]`: `void tampil(const Larik &l)` (اعرض) تطبع `Isi:` ثم كل عنصر (مسبوقًا بمسافة واحدة)، و `int jumlah(const Larik &l)` (المجموع).\n\n"
         "في `main`: اقرأ n ثم املأ بـ `cin >> l[k]` (وصول واحد لكل عنصر). اقرأ q ثم q زوجًا `الموضع الزيادة` ونفّذ `l[الموضع] += الزيادة;` (وصول واحد). استدعِ `tampil(l)` مرة و `jumlah(l)` مرة، ثم اطبع المجموع والعدّادين.\n\n"
         "مثال: المحتوى `1 2 3` والتغييران `0 5` و `2 -1` ←\n\n```\nIsi: 6 2 2\nJumlah: 10\noperator[] biasa: 5 kali\noperator[] const: 6 kali\n```\n\n(`biasa` = عادي، `kali` = مرة.)" + W_AR,
         "السطر الأول: n. السطر الثاني: n عددًا. السطر الثالث: q. ثم q سطرًا `الموضع الزيادة`.", "أربعة أسطر كما في المثال.", "1 ≤ n ≤ 8؛ 0 ≤ q ≤ 6؛ 0 ≤ الموضع < n (صحيح دائمًا)"))

soal("vektor-tiga-dimensi", "mudah_sedang", "trimmed",
     "a = [r.randint(-9, 9) for _ in range(3)]\nb = list(a) if i % 4 == 2 else [r.randint(-9, 9) for _ in range(3)]\nprint(*a)\nprint(*b)\nprint({3: 0}.get(i, r.randint(-5, 5)))\n",
     program(r'''
class Vector3D {
private:
    int x;
    int y;
    int z;

public:
    Vector3D(int nilaiX, int nilaiY, int nilaiZ) : x(nilaiX), y(nilaiY), z(nilaiZ) {
    }

    Vector3D operator+(const Vector3D &lain) const {
        return Vector3D(x + lain.x, y + lain.y, z + lain.z);
    }

    Vector3D operator-(const Vector3D &lain) const {
        return Vector3D(x - lain.x, y - lain.y, z - lain.z);
    }

    Vector3D operator*(int k) const {
        return Vector3D(x * k, y * k, z * k);
    }

    int operator*(const Vector3D &lain) const {
        return x * lain.x + y * lain.y + z * lain.z;
    }

    bool operator==(const Vector3D &lain) const {
        return x == lain.x && y == lain.y && z == lain.z;
    }

    int panjangKuadrat() const {
        return x * x + y * y + z * z;
    }

    friend ostream &operator<<(ostream &os, const Vector3D &v) {
        os << "(" << v.x << ", " << v.y << ", " << v.z << ")";
        return os;
    }
};

Vector3D operator*(int k, const Vector3D &v) {
    return v * k;
}''', r'''    int x, y, z;
    cin >> x >> y >> z;
    Vector3D a(x, y, z);
    cin >> x >> y >> z;
    Vector3D b(x, y, z);
    int k;
    cin >> k;
    cout << "a + b = " << a + b << endl;
    cout << "a - b = " << a - b << endl;
    cout << "a * " << k << " = " << a * k << endl;
    cout << k << " * b = " << k * b << endl;
    cout << "a . b = " << a * b << endl;
    cout << "|a|^2 = " << a.panjangKuadrat() << endl;
    if (a == b) {
        cout << "a == b: ya" << endl;
    } else {
        cout << "a == b: tidak" << endl;
    }'''), wajib=W,
     id=("Vector3D Lengkap", "Lengkapi class `Vector3D` (atribut privat `int x`, `int y`, `int z`) dengan seluruh operator yang wajar untuk sebuah vektor:\n\n"
         "- `Vector3D operator+(const Vector3D &) const` dan `operator-` — tiap komponen;\n- `Vector3D operator*(int k) const` — vektor kali skalar;\n- fungsi bebas `Vector3D operator*(int k, const Vector3D &v)` — skalar kali vektor;\n- `int operator*(const Vector3D &) const` — **hasil kali titik** x₁x₂ + y₁y₂ + z₁z₂ (operator yang sama, parameter berbeda, hasil berbeda tipe);\n- `bool operator==(const Vector3D &) const`;\n- `int panjangKuadrat() const` — x² + y² + z²;\n- `friend operator<<` — menulis `(x, y, z)`.\n\n"
         "Baca vektor a, vektor b, dan skalar k. Cetak tujuh baris seperti contoh.\n\n"
         "Contoh: a = `1 2 3`, b = `4 -5 6`, k = 2 →\n\n```\na + b = (5, -3, 9)\na - b = (-3, 7, -3)\na * 2 = (2, 4, 6)\n2 * b = (8, -10, 12)\na . b = 12\n|a|^2 = 14\na == b: tidak\n```" + W_ID,
         "Baris pertama: x y z vektor a. Baris kedua: x y z vektor b. Baris ketiga: k.", "Tujuh baris seperti contoh; baris terakhir `a == b: ya` atau `a == b: tidak`.", "Tiap komponen antara -9 dan 9; -5 ≤ k ≤ 5"),
     en=("A Complete Vector3D", "Complete the class `Vector3D` (private attributes `int x`, `int y`, `int z`) with every operator that is natural for a vector:\n\n"
         "- `Vector3D operator+(const Vector3D &) const` and `operator-` — component-wise;\n- `Vector3D operator*(int k) const` — vector times scalar;\n- a free function `Vector3D operator*(int k, const Vector3D &v)` — scalar times vector;\n- `int operator*(const Vector3D &) const` — the **dot product** x₁x₂ + y₁y₂ + z₁z₂ (same operator, different parameter, different result type);\n- `bool operator==(const Vector3D &) const`;\n- `int panjangKuadrat() const` (squared length) — x² + y² + z²;\n- a `friend operator<<` — writes `(x, y, z)`.\n\n"
         "Read vector a, vector b and a scalar k. Print seven lines as in the example.\n\n"
         "Example: a = `1 2 3`, b = `4 -5 6`, k = 2 →\n\n```\na + b = (5, -3, 9)\na - b = (-3, 7, -3)\na * 2 = (2, 4, 6)\n2 * b = (8, -10, 12)\na . b = 12\n|a|^2 = 14\na == b: tidak\n```" + W_EN,
         "First line: x y z of vector a. Second line: x y z of vector b. Third line: k.", "Seven lines as in the example; the last line is `a == b: ya` (yes) or `a == b: tidak` (no).", "Each component is between -9 and 9; -5 ≤ k ≤ 5"),
     ar=("Vector3D كامل", "أكمل الصنف `Vector3D` (الخصائص الخاصة `int x` و `int y` و `int z`) بكل المعاملات الطبيعية للمتجه:\n\n"
         "- `Vector3D operator+(const Vector3D &) const` و `operator-` — مركّبة بمركّبة؛\n- `Vector3D operator*(int k) const` — متجه في عدد؛\n- الدالة الحرة `Vector3D operator*(int k, const Vector3D &v)` — عدد في متجه؛\n- `int operator*(const Vector3D &) const` — **الضرب النقطي** x₁x₂ + y₁y₂ + z₁z₂ (المعامل نفسه بوسيط مختلف ونوع ناتج مختلف)؛\n- `bool operator==(const Vector3D &) const`؛\n- `int panjangKuadrat() const` (مربع الطول) — x² + y² + z²؛\n- `friend operator<<` — تكتب `(x, y, z)`.\n\n"
         "اقرأ المتجه a والمتجه b والعدد k. اطبع سبعة أسطر كما في المثال.\n\n"
         "مثال: a = `1 2 3` و b = `4 -5 6` و k = 2 ←\n\n```\na + b = (5, -3, 9)\na - b = (-3, 7, -3)\na * 2 = (2, 4, 6)\n2 * b = (8, -10, 12)\na . b = 12\n|a|^2 = 14\na == b: tidak\n```" + W_AR,
         "السطر الأول: x y z للمتجه a. السطر الثاني: x y z للمتجه b. السطر الثالث: k.", "سبعة أسطر كما في المثال؛ والسطر الأخير `a == b: ya` (نعم) أو `a == b: tidak` (لا).", "كل مركّبة بين -9 و 9؛ -5 ≤ k ≤ 5"))

# ================================= SEDANG (6) =================================

soal("matriks-dua-kali-dua", "sedang", "trimmed",
     "a = [r.randint(-5, 5) for _ in range(4)]\nif i == 2:\n    b = [1, 0, 0, 1]\nelif i == 3:\n    b = list(a)\nelif i == 4:\n    s = r.randint(-4, 4)\n    b = [s, 0, 0, s]\nelse:\n    b = [r.randint(-5, 5) for _ in range(4)]\nprint(*a)\nprint(*b)\nprint({5: 0, 6: 1}.get(i, r.randint(0, 6)))\n",
     program(r'''
class Matriks2x2 {
private:
    long long e[2][2];

public:
    Matriks2x2() {
        e[0][0] = 1;
        e[0][1] = 0;
        e[1][0] = 0;
        e[1][1] = 1;
    }

    long long &operator()(int baris, int kolom) {
        return e[baris][kolom];
    }

    long long operator()(int baris, int kolom) const {
        return e[baris][kolom];
    }

    Matriks2x2 operator+(const Matriks2x2 &lain) const {
        Matriks2x2 hasil;
        for (int b = 0; b < 2; b++) {
            for (int k = 0; k < 2; k++) {
                hasil.e[b][k] = e[b][k] + lain.e[b][k];
            }
        }
        return hasil;
    }

    Matriks2x2 operator*(const Matriks2x2 &lain) const {
        Matriks2x2 hasil;
        for (int b = 0; b < 2; b++) {
            for (int k = 0; k < 2; k++) {
                hasil.e[b][k] = e[b][0] * lain.e[0][k] + e[b][1] * lain.e[1][k];
            }
        }
        return hasil;
    }

    Matriks2x2 &operator*=(const Matriks2x2 &lain) {
        *this = *this * lain;
        return *this;
    }

    bool operator==(const Matriks2x2 &lain) const {
        for (int b = 0; b < 2; b++) {
            for (int k = 0; k < 2; k++) {
                if (e[b][k] != lain.e[b][k]) {
                    return false;
                }
            }
        }
        return true;
    }

    friend ostream &operator<<(ostream &os, const Matriks2x2 &m) {
        os << m.e[0][0] << " " << m.e[0][1] << "\n" << m.e[1][0] << " " << m.e[1][1];
        return os;
    }
};

void baca(Matriks2x2 &m) {
    for (int b = 0; b < 2; b++) {
        for (int k = 0; k < 2; k++) {
            cin >> m(b, k);
        }
    }
}''', r'''    Matriks2x2 a, b;
    baca(a);
    baca(b);
    int n;
    cin >> n;
    cout << "A + B:" << endl << a + b << endl;
    cout << "A * B:" << endl << a * b << endl;
    cout << "B * A:" << endl << b * a << endl;
    if (a * b == b * a) {
        cout << "Komutatif: ya" << endl;
    } else {
        cout << "Komutatif: tidak" << endl;
    }
    Matriks2x2 pangkat;
    for (int k = 0; k < n; k++) {
        pangkat *= a;
    }
    cout << "A^" << n << ":" << endl << pangkat << endl;'''), wajib=W,
     id=("Matriks 2×2", "Perkalian matriks **tidak komutatif**: A × B umumnya berbeda dari B × A. Operator yang di-overload mengikuti urutan operannya, jadi perbedaan itu muncul sendiri.\n\n"
         "Buat class `Matriks2x2` (atribut privat `long long e[2][2]`). Konstruktor bawaannya membuat **matriks identitas** (1 0 / 0 1). Operatornya:\n\n"
         "- `long long &operator()(int baris, int kolom)` dan versi `const`-nya — mengakses satu elemen (`operator[]` hanya boleh menerima satu indeks; `operator()` boleh dua): `m(0, 1) = 5;`\n- `operator+` — tiap elemen;\n- `operator*` — perkalian matriks: elemen (b, k) hasil = e[b][0]·lain[0][k] + e[b][1]·lain[1][k];\n- `Matriks2x2 &operator*=(const Matriks2x2 &)`;\n- `operator==`;\n- `friend operator<<` — dua baris, tiap baris dua bilangan dipisah satu spasi, **tanpa** ganti baris di akhir.\n\n"
         "Baca A (empat bilangan, baris demi baris), B, dan n. Cetak A + B, A × B, B × A, lalu `Komutatif: ya` bila `a * b == b * a` (selain itu `Komutatif: tidak`), lalu Aⁿ yang dihitung dengan mulai dari matriks identitas dan menjalankan `pangkat *= a` sebanyak n kali.\n\n"
         "Contoh: A = `1 2 3 4`, B = `0 1 1 0`, n = 2 →\n\n```\nA + B:\n1 3\n4 4\nA * B:\n2 1\n4 3\nB * A:\n3 4\n1 2\nKomutatif: tidak\nA^2:\n7 10\n15 22\n```" + W_ID,
         "Baris pertama: empat elemen A. Baris kedua: empat elemen B. Baris ketiga: n.", "Empat belas baris seperti contoh.", "Tiap elemen antara -5 dan 5; 0 ≤ n ≤ 6"),
     en=("A 2×2 Matrix", "Matrix multiplication is **not commutative**: A × B generally differs from B × A. An overloaded operator follows the order of its operands, so that difference shows up by itself.\n\n"
         "Make a class `Matriks2x2` (private attribute `long long e[2][2]`). Its default constructor makes the **identity matrix** (1 0 / 0 1). Its operators:\n\n"
         "- `long long &operator()(int baris, int kolom)` (row, column) and its `const` version — access one element (`operator[]` may take only one index; `operator()` may take two): `m(0, 1) = 5;`\n- `operator+` — element-wise;\n- `operator*` — matrix multiplication: element (b, k) of the result = e[b][0]·lain[0][k] + e[b][1]·lain[1][k];\n- `Matriks2x2 &operator*=(const Matriks2x2 &)`;\n- `operator==`;\n- a `friend operator<<` — two lines, two numbers per line separated by one space, **without** a newline at the end.\n\n"
         "Read A (four numbers, row by row), B, and n. Print A + B, A × B, B × A, then `Komutatif: ya` (commutative: yes) when `a * b == b * a` (otherwise `Komutatif: tidak`), then Aⁿ computed by starting from the identity matrix and running `pangkat *= a` n times (pangkat = power).\n\n"
         "Example: A = `1 2 3 4`, B = `0 1 1 0`, n = 2 →\n\n```\nA + B:\n1 3\n4 4\nA * B:\n2 1\n4 3\nB * A:\n3 4\n1 2\nKomutatif: tidak\nA^2:\n7 10\n15 22\n```" + W_EN,
         "First line: the four elements of A. Second line: the four elements of B. Third line: n.", "Fourteen lines as in the example.", "Each element is between -5 and 5; 0 ≤ n ≤ 6"),
     ar=("مصفوفة 2×2", "ضرب المصفوفات **غير إبدالي**: A × B يختلف عمومًا عن B × A. والمعامل المحمَّل يتبع ترتيب معامَلَيه، فيظهر ذلك الفرق من تلقاء نفسه.\n\n"
         "أنشئ صنفًا `Matriks2x2` (الخاصية الخاصة `long long e[2][2]`). مشيّده الافتراضي ينشئ **مصفوفة الوحدة** (1 0 / 0 1). ومعاملاته:\n\n"
         "- `long long &operator()(int baris, int kolom)` (الصف، العمود) ونسختها `const` — للوصول إلى عنصر (`operator[]` لا يقبل إلا فهرسًا واحدًا؛ و `operator()` يقبل اثنين): `m(0, 1) = 5;`\n- `operator+` — عنصرًا بعنصر؛\n- `operator*` — ضرب المصفوفات: العنصر (b, k) من الناتج = e[b][0]·lain[0][k] + e[b][1]·lain[1][k]؛\n- `Matriks2x2 &operator*=(const Matriks2x2 &)`؛\n- `operator==`؛\n- `friend operator<<` — سطران في كلٍّ منهما عددان تفصلهما مسافة، **بلا** سطر جديد في النهاية.\n\n"
         "اقرأ A (أربعة أعداد صفًّا صفًّا) ثم B ثم n. اطبع A + B و A × B و B × A، ثم `Komutatif: ya` (إبدالي: نعم) إذا كان `a * b == b * a` (وإلا `Komutatif: tidak`)، ثم Aⁿ محسوبة بالبدء من مصفوفة الوحدة وتنفيذ `pangkat *= a` عدد n من المرات (pangkat = الأس).\n\n"
         "مثال: A = `1 2 3 4` و B = `0 1 1 0` و n = 2 ←\n\n```\nA + B:\n1 3\n4 4\nA * B:\n2 1\n4 3\nB * A:\n3 4\n1 2\nKomutatif: tidak\nA^2:\n7 10\n15 22\n```" + W_AR,
         "السطر الأول: عناصر A الأربعة. السطر الثاني: عناصر B الأربعة. السطر الثالث: n.", "أربعة عشر سطرًا كما في المثال.", "كل عنصر بين -5 و 5؛ 0 ≤ n ≤ 6"))

soal("polinom", "sedang", "trimmed",
     "def acak(d):\n    return [r.choice([-1, 1]) * r.randint(1, 9)] + [r.randint(-9, 9) if r.random() < 0.8 else 0 for _ in range(d)]\np = acak(0 if i == 3 else r.randint(0, 3))\nq = [-c for c in p] if i == 2 else acak(r.randint(0, 3))\nprint(len(p) - 1, *p)\nprint(len(q) - 1, *q)\nprint(r.randint(-5, 5))\n",
     program(r'''
class Polinom {
private:
    long long koef[7];

public:
    Polinom() {
        for (int p = 0; p < 7; p++) {
            koef[p] = 0;
        }
    }

    long long &operator[](int pangkat) {
        return koef[pangkat];
    }

    long long operator[](int pangkat) const {
        return koef[pangkat];
    }

    Polinom operator+(const Polinom &lain) const {
        Polinom hasil;
        for (int p = 0; p < 7; p++) {
            hasil.koef[p] = koef[p] + lain.koef[p];
        }
        return hasil;
    }

    Polinom operator*(const Polinom &lain) const {
        Polinom hasil;
        for (int p = 0; p < 7; p++) {
            for (int s = 0; p + s < 7; s++) {
                hasil.koef[p + s] += koef[p] * lain.koef[s];
            }
        }
        return hasil;
    }

    long long operator()(long long x) const {
        long long hasil = 0;
        for (int p = 6; p >= 0; p--) {
            hasil = hasil * x + koef[p];
        }
        return hasil;
    }

    friend ostream &operator<<(ostream &os, const Polinom &pol) {
        bool kosong = true;
        for (int p = 6; p >= 0; p--) {
            if (pol.koef[p] != 0) {
                if (!kosong) {
                    os << " + ";
                }
                os << pol.koef[p] << "x^" << p;
                kosong = false;
            }
        }
        if (kosong) {
            os << "0";
        }
        return os;
    }
};

Polinom baca() {
    int derajat;
    cin >> derajat;
    Polinom hasil;
    for (int p = derajat; p >= 0; p--) {
        cin >> hasil[p];
    }
    return hasil;
}''', r'''    Polinom p = baca();
    Polinom q = baca();
    long long x;
    cin >> x;
    cout << "P = " << p << endl;
    cout << "Q = " << q << endl;
    cout << "P + Q = " << p + q << endl;
    cout << "P * Q = " << p * q << endl;
    cout << "P(" << x << ") = " << p(x) << endl;
    cout << "(P * Q)(" << x << ") = " << (p * q)(x) << endl;'''), wajib=W,
     id=("Polinom", "Sebuah polinom berderajat paling tinggi 6 disimpan sebagai tujuh koefisien: `koef[p]` adalah koefisien xᵖ.\n\n"
         "Buat class `Polinom` (atribut privat `long long koef[7]`; konstruktor bawaan mengisi semuanya dengan 0) dengan lima macam operator:\n\n"
         "- `long long &operator[](int pangkat)` dan versi `const`-nya — koefisien x pangkat itu;\n- `Polinom operator+(const Polinom &) const`;\n- `Polinom operator*(const Polinom &) const` — koefisien xᵖ dikali koefisien xˢ menambah koefisien xᵖ⁺ˢ;\n- `long long operator()(long long x) const` — **nilai** polinom di x, sehingga `p(2)` terbaca seperti notasi matematika;\n- `friend operator<<` — menulis suku-suku dari pangkat tertinggi ke terendah, **melewati suku berkoefisien 0**, tiap suku berbentuk `<koefisien>x^<pangkat>`, dipisah ` + `. Koefisien negatif ditulis apa adanya (`-2x^1`), koefisien 1 tetap ditulis (`1x^1`). Polinom nol ditulis `0`.\n\n"
         "Masukan: P dan Q, masing-masing sebagai derajat d diikuti d + 1 koefisien **dari pangkat tertinggi**; lalu x. Cetak P, Q, P + Q, P × Q, P(x), dan (P × Q)(x).\n\n"
         "Contoh: P = `2 3 -2 5`, Q = `1 1 -1`, x = 2 →\n\n```\nP = 3x^2 + -2x^1 + 5x^0\nQ = 1x^1 + -1x^0\nP + Q = 3x^2 + -1x^1 + 4x^0\nP * Q = 3x^3 + -5x^2 + 7x^1 + -5x^0\nP(2) = 13\n(P * Q)(2) = 13\n```" + W_ID,
         "Baris pertama: derajat P dan koefisiennya. Baris kedua: derajat Q dan koefisiennya. Baris ketiga: x.", "Enam baris seperti contoh.", "Derajat 0 sampai 3; koefisien antara -9 dan 9, koefisien pertama tidak nol; -5 ≤ x ≤ 5"),
     en=("Polynomials", "A polynomial of degree at most 6 is stored as seven coefficients: `koef[p]` is the coefficient of xᵖ.\n\n"
         "Make a class `Polinom` (private attribute `long long koef[7]`; the default constructor fills them all with 0) with five kinds of operator:\n\n"
         "- `long long &operator[](int pangkat)` and its `const` version — the coefficient of x to that power (pangkat = power);\n- `Polinom operator+(const Polinom &) const`;\n- `Polinom operator*(const Polinom &) const` — the coefficient of xᵖ times the coefficient of xˢ adds to the coefficient of xᵖ⁺ˢ;\n- `long long operator()(long long x) const` — the **value** of the polynomial at x, so that `p(2)` reads like mathematical notation;\n- a `friend operator<<` — writes the terms from the highest power to the lowest, **skipping terms with coefficient 0**, each term of the form `<coefficient>x^<power>`, separated by ` + `. A negative coefficient is written as it is (`-2x^1`), a coefficient 1 is still written (`1x^1`). The zero polynomial is written `0`.\n\n"
         "Input: P and Q, each as its degree d followed by d + 1 coefficients **from the highest power**; then x. Print P, Q, P + Q, P × Q, P(x) and (P × Q)(x).\n\n"
         "Example: P = `2 3 -2 5`, Q = `1 1 -1`, x = 2 →\n\n```\nP = 3x^2 + -2x^1 + 5x^0\nQ = 1x^1 + -1x^0\nP + Q = 3x^2 + -1x^1 + 4x^0\nP * Q = 3x^3 + -5x^2 + 7x^1 + -5x^0\nP(2) = 13\n(P * Q)(2) = 13\n```" + W_EN,
         "First line: the degree of P and its coefficients. Second line: the degree of Q and its coefficients. Third line: x.", "Six lines as in the example.", "Degrees 0 to 3; coefficients between -9 and 9, the first coefficient non-zero; -5 ≤ x ≤ 5"),
     ar=("كثيرات الحدود", "كثيرة حدود درجتها 6 على الأكثر تُحفظ سبعة معاملات: `koef[p]` هو معامل xᵖ.\n\n"
         "أنشئ صنفًا `Polinom` (الخاصية الخاصة `long long koef[7]`؛ والمشيّد الافتراضي يملؤها كلها بـ 0) فيه خمسة أنواع من المعاملات:\n\n"
         "- `long long &operator[](int pangkat)` ونسختها `const` — معامل x مرفوعًا إلى تلك القوة (pangkat = القوة)؛\n- `Polinom operator+(const Polinom &) const`؛\n- `Polinom operator*(const Polinom &) const` — معامل xᵖ في معامل xˢ يُضاف إلى معامل xᵖ⁺ˢ؛\n- `long long operator()(long long x) const` — **قيمة** كثيرة الحدود عند x، فتُقرأ `p(2)` كالترميز الرياضي؛\n- `friend operator<<` — تكتب الحدود من أعلى قوة إلى أدناها، **متجاوزةً الحدود التي معاملها 0**، وكل حد بالشكل `<المعامل>x^<القوة>`، يفصل بينها ` + `. المعامل السالب يُكتب كما هو (`-2x^1`) والمعامل 1 يُكتب أيضًا (`1x^1`). وكثيرة الحدود الصفرية تُكتب `0`.\n\n"
         "المدخل: P و Q، كلٌّ منهما درجته d ثم d + 1 معاملًا **بدءًا من أعلى قوة**؛ ثم x. اطبع P و Q و P + Q و P × Q و P(x) و (P × Q)(x).\n\n"
         "مثال: P = `2 3 -2 5` و Q = `1 1 -1` و x = 2 ←\n\n```\nP = 3x^2 + -2x^1 + 5x^0\nQ = 1x^1 + -1x^0\nP + Q = 3x^2 + -1x^1 + 4x^0\nP * Q = 3x^3 + -5x^2 + 7x^1 + -5x^0\nP(2) = 13\n(P * Q)(2) = 13\n```" + W_AR,
         "السطر الأول: درجة P ومعاملاتها. السطر الثاني: درجة Q ومعاملاتها. السطر الثالث: x.", "ستة أسطر كما في المثال.", "الدرجات من 0 إلى 3؛ والمعاملات بين -9 و 9 والمعامل الأول غير صفري؛ -5 ≤ x ≤ 5"))

soal("urut-pecahan", "sedang", "trimmed",
     "KOLAM = ['1/2', '2/4', '3/6', '-1/3', '-2/6', '0/5', '0/1', '4/2', '2/1', '6/3']\nn = {2: 1}.get(i, r.randint(3, 8))\nprint(n)\nprint(*[r.choice(KOLAM) if r.random() < 0.4 else f'{r.randint(-9, 9)}/{r.randint(1, 9)}' for _ in range(n)])\n",
     program(r'''
long long fpb(long long a, long long b) {
    if (a < 0) {
        a = -a;
    }
    if (b < 0) {
        b = -b;
    }
    while (b != 0) {
        long long sisa = a % b;
        a = b;
        b = sisa;
    }
    return a;
}

class Pecahan {
private:
    long long pembilang;
    long long penyebut;

public:
    Pecahan(long long p = 0, long long q = 1) : pembilang(p), penyebut(q) {
        if (penyebut < 0) {
            pembilang = -pembilang;
            penyebut = -penyebut;
        }
        long long f = fpb(pembilang, penyebut);
        pembilang /= f;
        penyebut /= f;
    }

    Pecahan &operator+=(const Pecahan &lain) {
        *this = Pecahan(pembilang * lain.penyebut + lain.pembilang * penyebut, penyebut * lain.penyebut);
        return *this;
    }

    bool operator==(const Pecahan &lain) const {
        return pembilang == lain.pembilang && penyebut == lain.penyebut;
    }

    bool operator<(const Pecahan &lain) const {
        return pembilang * lain.penyebut < lain.pembilang * penyebut;
    }

    friend istream &operator>>(istream &is, Pecahan &p) {
        long long atas, bawah;
        char garis;
        is >> atas >> garis >> bawah;
        p = Pecahan(atas, bawah);
        return is;
    }

    friend ostream &operator<<(ostream &os, const Pecahan &p) {
        os << p.pembilang;
        if (p.penyebut != 1) {
            os << "/" << p.penyebut;
        }
        return os;
    }
};''', r'''    int n;
    cin >> n;
    Pecahan daftar[8];
    for (int k = 0; k < n; k++) {
        cin >> daftar[k];
    }
    for (int k = 1; k < n; k++) {
        Pecahan sisip = daftar[k];
        int j = k - 1;
        while (j >= 0 && sisip < daftar[j]) {
            daftar[j + 1] = daftar[j];
            j--;
        }
        daftar[j + 1] = sisip;
    }
    cout << "Urut:";
    Pecahan total;
    int berbeda = 0;
    for (int k = 0; k < n; k++) {
        cout << " " << daftar[k];
        total += daftar[k];
        if (k == 0 || !(daftar[k] == daftar[k - 1])) {
            berbeda++;
        }
    }
    cout << endl;
    cout << "Jumlah: " << total << endl;
    cout << "Nilai berbeda: " << berbeda << endl;'''), wajib=W,
     id=("Mengurutkan Pecahan", "Begitu sebuah class punya `operator<`, algoritma pengurutan yang biasa ditulis untuk `int` bisa dipakai apa adanya untuk objek class itu.\n\n"
         "Buat class `Pecahan` yang selalu sederhana (dibagi FPB, penyebut positif) dengan\n\n"
         "- `bool operator<(const Pecahan &lain) const` — bandingkan **tanpa** bilangan pecahan desimal: a/b < c/d tepat bila a·d < c·b (penyebut positif);\n- `bool operator==(const Pecahan &lain) const`;\n- `Pecahan &operator+=(const Pecahan &lain)`;\n- `friend operator>>` (membaca `a/b`) dan `friend operator<<` (menulis `a/b`, atau `a` saja bila penyebutnya 1).\n\n"
         "Baca n pecahan ke dalam larik `Pecahan daftar[8]`. Urutkan dari yang terkecil dengan pengurutan tulisan sendiri yang memakai `<`. Cetak\n\n```\nUrut: <pecahan-pecahan terurut, dipisah spasi>\nJumlah: <jumlah semuanya, dihitung dengan +=>\nNilai berbeda: <banyaknya nilai yang berlainan, dihitung dengan ==>\n```\n\n"
         "Contoh: `1/2 3/4 2/4 1/3` →\n\n```\nUrut: 1/3 1/2 1/2 3/4\nJumlah: 25/12\nNilai berbeda: 3\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n pecahan berbentuk `a/b`.", "Tiga baris seperti contoh.", "1 ≤ n ≤ 8; pembilang antara -9 dan 9; penyebut antara 1 dan 9"),
     en=("Sorting Fractions", "As soon as a class has `operator<`, a sorting algorithm normally written for `int` can be used as it is for objects of that class.\n\n"
         "Make a class `Pecahan` (fraction) that is always reduced (divided by the GCD, positive denominator) with\n\n"
         "- `bool operator<(const Pecahan &lain) const` — compare **without** decimal numbers: a/b < c/d exactly when a·d < c·b (denominators are positive);\n- `bool operator==(const Pecahan &lain) const`;\n- `Pecahan &operator+=(const Pecahan &lain)`;\n- a `friend operator>>` (reads `a/b`) and a `friend operator<<` (writes `a/b`, or just `a` when the denominator is 1).\n\n"
         "Read n fractions into the array `Pecahan daftar[8]`. Sort them from the smallest with a hand-written sort that uses `<`. Print\n\n```\nUrut: <the sorted fractions, separated by spaces>\nJumlah: <the sum of all, computed with +=>\nNilai berbeda: <the number of distinct values, counted with ==>\n```\n\n"
         "(`Urut` = sorted, `Jumlah` = sum, `Nilai berbeda` = distinct values.) Example: `1/2 3/4 2/4 1/3` →\n\n```\nUrut: 1/3 1/2 1/2 3/4\nJumlah: 25/12\nNilai berbeda: 3\n```" + W_EN,
         "First line: n. Second line: n fractions of the form `a/b`.", "Three lines as in the example.", "1 ≤ n ≤ 8; numerators between -9 and 9; denominators between 1 and 9"),
     ar=("ترتيب الكسور", "ما إن يصير للصنف `operator<` حتى تصلح خوارزمية الترتيب المكتوبة عادة لـ `int` كما هي لكائنات ذلك الصنف.\n\n"
         "أنشئ صنفًا `Pecahan` (كسر) مبسّطًا دائمًا (مقسومًا على القاسم المشترك الأكبر ومقامه موجب) فيه\n\n"
         "- `bool operator<(const Pecahan &lain) const` — قارن **بلا** أعداد عشرية: a/b < c/d تمامًا حين a·d < c·b (المقامات موجبة)؛\n- `bool operator==(const Pecahan &lain) const`؛\n- `Pecahan &operator+=(const Pecahan &lain)`؛\n- `friend operator>>` (تقرأ `a/b`) و `friend operator<<` (تكتب `a/b` أو `a` فقط إذا كان المقام 1).\n\n"
         "اقرأ n كسرًا في المصفوفة `Pecahan daftar[8]`. رتّبها من الأصغر بترتيب تكتبه بنفسك يستعمل `<`. اطبع\n\n```\nUrut: <الكسور مرتبة مفصولة بمسافات>\nJumlah: <مجموعها كلها محسوبًا بـ +=>\nNilai berbeda: <عدد القيم المختلفة معدودًا بـ ==>\n```\n\n"
         "(`Urut` = مرتّبة، `Jumlah` = المجموع، `Nilai berbeda` = القيم المختلفة.) مثال: `1/2 3/4 2/4 1/3` ←\n\n```\nUrut: 1/3 1/2 1/2 3/4\nJumlah: 25/12\nNilai berbeda: 3\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n كسرًا بالشكل `a/b`.", "ثلاثة أسطر كما في المثال.", "1 ≤ n ≤ 8؛ البسط بين -9 و 9؛ والمقام بين 1 و 9"))

soal("operasi-himpunan", "sedang", "trimmed",
     "S = list(range(1, 21))\nb = r.sample(S, r.randint(1, 8))\nif i == 2:\n    a = r.sample(b, r.randint(1, len(b)))\nelif i == 3:\n    a = r.sample(b, len(b))\nelif i == 4:\n    a = []\nelif i == 5:\n    a = r.sample([x for x in S if x not in b], r.randint(1, 6))\nelse:\n    a = r.sample(S, r.randint(1, 8))\nif i % 2 == 1 and a:\n    a.append(a[0])\nprint(len(a), *a)\nprint(len(b), *b)\n",
     program(r'''
class Himpunan {
private:
    bool ada[21];

public:
    Himpunan() {
        for (int x = 0; x <= 20; x++) {
            ada[x] = false;
        }
    }

    Himpunan &operator+=(int x) {
        ada[x] = true;
        return *this;
    }

    bool operator[](int x) const {
        return ada[x];
    }

    Himpunan operator|(const Himpunan &lain) const {
        Himpunan hasil;
        for (int x = 1; x <= 20; x++) {
            hasil.ada[x] = ada[x] || lain.ada[x];
        }
        return hasil;
    }

    Himpunan operator&(const Himpunan &lain) const {
        Himpunan hasil;
        for (int x = 1; x <= 20; x++) {
            hasil.ada[x] = ada[x] && lain.ada[x];
        }
        return hasil;
    }

    Himpunan operator-(const Himpunan &lain) const {
        Himpunan hasil;
        for (int x = 1; x <= 20; x++) {
            hasil.ada[x] = ada[x] && !lain.ada[x];
        }
        return hasil;
    }

    bool operator==(const Himpunan &lain) const {
        for (int x = 1; x <= 20; x++) {
            if (ada[x] != lain.ada[x]) {
                return false;
            }
        }
        return true;
    }

    bool operator<=(const Himpunan &lain) const {
        for (int x = 1; x <= 20; x++) {
            if (ada[x] && !lain.ada[x]) {
                return false;
            }
        }
        return true;
    }

    friend ostream &operator<<(ostream &os, const Himpunan &h) {
        os << "{";
        bool pertama = true;
        for (int x = 1; x <= 20; x++) {
            if (h.ada[x]) {
                if (!pertama) {
                    os << ", ";
                }
                os << x;
                pertama = false;
            }
        }
        os << "}";
        return os;
    }
};

Himpunan baca() {
    int n;
    cin >> n;
    Himpunan hasil;
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        hasil += x;
    }
    return hasil;
}

string yaTidak(bool nilai) {
    if (nilai) {
        return "ya";
    }
    return "tidak";
}''', r'''    Himpunan a = baca();
    Himpunan b = baca();
    cout << "A = " << a << endl;
    cout << "B = " << b << endl;
    cout << "A | B = " << (a | b) << endl;
    cout << "A & B = " << (a & b) << endl;
    cout << "A - B = " << a - b << endl;
    cout << "B - A = " << b - a << endl;
    cout << "A <= B: " << yaTidak(a <= b) << endl;
    cout << "A == B: " << yaTidak(a == b) << endl;
    int terkecil = 0;
    for (int x = 20; x >= 1; x--) {
        if ((a | b)[x]) {
            terkecil = x;
        }
    }
    cout << "Terkecil: " << terkecil << endl;''', "string"), wajib=W,
     id=("Operasi Himpunan", "Operator sebaiknya dipakai dengan makna yang sudah dikenal pembaca. Untuk himpunan, C++ sendiri (`std::bitset`) memakai `|` untuk gabungan dan `&` untuk irisan; kita mengikuti kebiasaan itu.\n\n"
         "Buat class `Himpunan` yang anggotanya bilangan 1 sampai 20 (atribut privat `bool ada[21]`; himpunan baru kosong) dengan\n\n"
         "- `Himpunan &operator+=(int x)` — memasukkan x (memasukkan lagi anggota yang sudah ada tidak mengubah apa-apa);\n- `bool operator[](int x) const` — apakah x anggota;\n- `operator|` gabungan, `operator&` irisan, `operator-` selisih (anggota kiri yang bukan anggota kanan);\n- `bool operator==` — anggotanya sama; `bool operator<=` — himpunan bagian (setiap anggota kiri ada di kanan);\n- `friend operator<<` — anggota **terurut naik** di dalam kurung kurawal, dipisah koma dan spasi: `{1, 3, 5}`; himpunan kosong `{}`.\n\n"
         "Baca A dan B (masing-masing: banyaknya bilangan, lalu bilangan-bilangannya; boleh berulang, urutan bebas). Cetak sembilan baris seperti contoh; `Terkecil` adalah bilangan terkecil yang menjadi anggota `A | B`, dicari lewat `operator[]`.\n\n"
         "Perhatikan: `<<` lebih kuat daripada `|` dan `&`, jadi tulis `cout << (a | b)`.\n\n"
         "Contoh: A = `3 1 3 5`, B = `4 3 4 5 6` →\n\n```\nA = {1, 3, 5}\nB = {3, 4, 5, 6}\nA | B = {1, 3, 4, 5, 6}\nA & B = {3, 5}\nA - B = {1}\nB - A = {4, 6}\nA <= B: tidak\nA == B: tidak\nTerkecil: 1\n```" + W_ID,
         "Baris pertama: banyaknya bilangan A, lalu bilangan-bilangannya. Baris kedua: sama untuk B.", "Sembilan baris seperti contoh.", "Tiap bilangan antara 1 dan 20; A boleh kosong (barisnya hanya `0`); B tidak kosong; paling banyak 9 bilangan per baris"),
     en=("Set Operations", "Operators should be used with a meaning the reader already knows. For sets, C++ itself (`std::bitset`) uses `|` for union and `&` for intersection; we follow that custom.\n\n"
         "Make a class `Himpunan` (set) whose members are numbers from 1 to 20 (private attribute `bool ada[21]`; a new set is empty) with\n\n"
         "- `Himpunan &operator+=(int x)` — inserts x (inserting a member that is already there changes nothing);\n- `bool operator[](int x) const` — whether x is a member;\n- `operator|` union, `operator&` intersection, `operator-` difference (members of the left that are not members of the right);\n- `bool operator==` — same members; `bool operator<=` — subset (every member of the left is in the right);\n- a `friend operator<<` — the members **in increasing order** inside braces, separated by a comma and a space: `{1, 3, 5}`; the empty set is `{}`.\n\n"
         "Read A and B (each: how many numbers, then the numbers; repeats allowed, any order). Print nine lines as in the example; `Terkecil` (smallest) is the smallest number that is a member of `A | B`, found through `operator[]`. `ya` = yes, `tidak` = no.\n\n"
         "Note: `<<` binds tighter than `|` and `&`, so write `cout << (a | b)`.\n\n"
         "Example: A = `3 1 3 5`, B = `4 3 4 5 6` →\n\n```\nA = {1, 3, 5}\nB = {3, 4, 5, 6}\nA | B = {1, 3, 4, 5, 6}\nA & B = {3, 5}\nA - B = {1}\nB - A = {4, 6}\nA <= B: tidak\nA == B: tidak\nTerkecil: 1\n```" + W_EN,
         "First line: how many numbers A has, then the numbers. Second line: the same for B.", "Nine lines as in the example.", "Each number is between 1 and 20; A may be empty (its line is just `0`); B is not empty; at most 9 numbers per line"),
     ar=("عمليات المجموعات", "يحسن استعمال المعاملات بمعنى يعرفه القارئ مسبقًا. في المجموعات تستعمل C++ نفسها (`std::bitset`) المعامل `|` للاتحاد و `&` للتقاطع؛ ونحن نتبع ذلك العرف.\n\n"
         "أنشئ صنفًا `Himpunan` (مجموعة) عناصره أعداد من 1 إلى 20 (الخاصية الخاصة `bool ada[21]`؛ والمجموعة الجديدة فارغة) فيه\n\n"
         "- `Himpunan &operator+=(int x)` — تُدخل x (وإدخال عنصر موجود لا يغيّر شيئًا)؛\n- `bool operator[](int x) const` — هل x عنصر؛\n- `operator|` الاتحاد و `operator&` التقاطع و `operator-` الفرق (عناصر اليسرى التي ليست في اليمنى)؛\n- `bool operator==` — العناصر نفسها؛ `bool operator<=` — مجموعة جزئية (كل عنصر في اليسرى موجود في اليمنى)؛\n- `friend operator<<` — العناصر **مرتبة تصاعديًا** بين قوسين معقوفين تفصل بينها فاصلة ومسافة: `{1, 3, 5}`؛ والمجموعة الفارغة `{}`.\n\n"
         "اقرأ A و B (لكلٍّ: عدد الأعداد ثم الأعداد؛ يجوز التكرار وبأي ترتيب). اطبع تسعة أسطر كما في المثال؛ و `Terkecil` (الأصغر) هو أصغر عدد ينتمي إلى `A | B` ويُبحث عنه عبر `operator[]`. `ya` = نعم و `tidak` = لا.\n\n"
         "تنبيه: `<<` أقوى ربطًا من `|` و `&`، فاكتب `cout << (a | b)`.\n\n"
         "مثال: A = `3 1 3 5` و B = `4 3 4 5 6` ←\n\n```\nA = {1, 3, 5}\nB = {3, 4, 5, 6}\nA | B = {1, 3, 4, 5, 6}\nA & B = {3, 5}\nA - B = {1}\nB - A = {4, 6}\nA <= B: tidak\nA == B: tidak\nTerkecil: 1\n```" + W_AR,
         "السطر الأول: عدد أعداد A ثم الأعداد. السطر الثاني: مثله لـ B.", "تسعة أسطر كما في المثال.", "كل عدد بين 1 و 20؛ و A قد تكون فارغة (سطرها `0` فقط)؛ و B غير فارغة؛ و9 أعداد على الأكثر في السطر"))

soal("dompet-uang", "sedang", "trimmed",
     "awal = r.randint(0, 5000) * 1000\nsaldo = awal\nbaris = []\nif i == 3:\n    x = r.randint(1, 900) * 500\n    baris = [f'setor {x}', f'tarik {x}']\nelse:\n    for k in range(r.randint(3, 8)):\n        j = r.choice(['setor', 'tarik', 'tarik', 'bunga'])\n        if i == 2 and k == 0:\n            j = 'habis'\n        if j == 'setor':\n            x = r.randint(1, 4000) * 500\n            saldo += x\n        elif j == 'habis':\n            j, x = 'tarik', saldo\n            saldo = 0\n        elif j == 'tarik':\n            x = r.randint(1, 4000) * 500 if r.random() < 0.4 else r.randint(0, saldo // 500) * 500 + r.choice([0, 0, 250])\n            if x == 0:\n                x = 500\n            if x <= saldo:\n                saldo -= x\n        else:\n            x = r.randint(1, 20)\n            saldo += saldo * x // 100\n        baris.append(f'{j} {x}')\nprint(awal, len(baris))\nprint('\\n'.join(baris))\n",
     program(r'''
class Uang {
private:
    long long rupiah;

public:
    Uang(long long r = 0) : rupiah(r) {
    }

    Uang operator+(const Uang &lain) const {
        return Uang(rupiah + lain.rupiah);
    }

    Uang operator-(const Uang &lain) const {
        return Uang(rupiah - lain.rupiah);
    }

    Uang operator*(long long k) const {
        return Uang(rupiah * k);
    }

    Uang operator/(long long k) const {
        return Uang(rupiah / k);
    }

    Uang &operator+=(const Uang &lain) {
        rupiah += lain.rupiah;
        return *this;
    }

    Uang &operator-=(const Uang &lain) {
        rupiah -= lain.rupiah;
        return *this;
    }

    bool operator<(const Uang &lain) const {
        return rupiah < lain.rupiah;
    }

    bool operator==(const Uang &lain) const {
        return rupiah == lain.rupiah;
    }

    friend ostream &operator<<(ostream &os, const Uang &u) {
        string angka = to_string(u.rupiah);
        int panjang = angka.length();
        os << "Rp";
        for (int k = 0; k < panjang; k++) {
            if (k > 0 && (panjang - k) % 3 == 0) {
                os << ".";
            }
            os << angka[k];
        }
        return os;
    }
};''', r'''    long long awal;
    int q;
    cin >> awal >> q;
    Uang mula(awal);
    Uang saldo = mula;
    for (int k = 0; k < q; k++) {
        string perintah;
        long long x;
        cin >> perintah >> x;
        if (perintah == "setor") {
            saldo += Uang(x);
            cout << "Saldo: " << saldo << endl;
        } else if (perintah == "tarik") {
            Uang minta(x);
            if (saldo < minta) {
                cout << "Ditolak: saldo " << saldo << endl;
            } else {
                saldo -= minta;
                cout << "Saldo: " << saldo << endl;
            }
        } else {
            saldo += saldo * x / 100;
            cout << "Saldo: " << saldo << endl;
        }
    }
    if (saldo == mula) {
        cout << "Tetap" << endl;
    } else if (mula < saldo) {
        cout << "Naik " << saldo - mula << endl;
    } else {
        cout << "Turun " << mula - saldo << endl;
    }''', "string"), wajib=W,
     id=("Dompet Uang", "Uang paling aman disimpan sebagai bilangan bulat rupiah di dalam class sendiri, sehingga cara mencetaknya ditentukan di **satu** tempat: `operator<<`.\n\n"
         "Buat class `Uang` (atribut privat `long long rupiah`) dengan\n\n"
         "- `operator+`, `operator-` (dengan `Uang` lain), `operator*` dan `operator/` (dengan `long long`; pembagian bulat);\n- `Uang &operator+=`, `Uang &operator-=`;\n- `bool operator<`, `bool operator==`;\n- `friend operator<<` — menulis `Rp` diikuti angka dengan **titik pemisah ribuan**: `Rp0`, `Rp500`, `Rp1.250.000`.\n\n"
         "Baca saldo awal dan q, lalu q perintah:\n\n"
         "- `setor x` — `saldo += Uang(x)`;\n- `tarik x` — bila `saldo < Uang(x)`, tolak; selain itu `saldo -= Uang(x)`;\n- `bunga p` — `saldo += saldo * p / 100` (dikali dulu, lalu dibagi bulat).\n\n"
         "Sesudah tiap perintah cetak `Saldo: <saldo>`, atau `Ditolak: saldo <saldo>` untuk penarikan yang ditolak. Di akhir bandingkan saldo dengan saldo awal: cetak `Naik <selisih>`, `Turun <selisih>`, atau `Tetap`.\n\n"
         "Contoh: saldo awal 1000000; `setor 250000`, `tarik 2000000`, `bunga 10`, `tarik 375500` →\n\n```\nSaldo: Rp1.250.000\nDitolak: saldo Rp1.250.000\nSaldo: Rp1.375.000\nSaldo: Rp999.500\nTurun Rp500\n```" + W_ID,
         "Baris pertama: saldo awal dan q. Lalu q baris perintah.", "q + 1 baris seperti contoh.", "0 ≤ saldo awal ≤ 5000000; 2 ≤ q ≤ 8; 0 ≤ x ≤ 50000000; 1 ≤ p ≤ 20"),
     en=("A Money Wallet", "Money is safest stored as a whole number of rupiah inside its own class, so that the way it is printed is decided in **one** place: `operator<<`.\n\n"
         "Make a class `Uang` (money; private attribute `long long rupiah`) with\n\n"
         "- `operator+`, `operator-` (with another `Uang`), `operator*` and `operator/` (with a `long long`; integer division);\n- `Uang &operator+=`, `Uang &operator-=`;\n- `bool operator<`, `bool operator==`;\n- a `friend operator<<` — writes `Rp` followed by the digits with a **dot as thousands separator**: `Rp0`, `Rp500`, `Rp1.250.000`.\n\n"
         "Read the starting balance (`saldo`) and q, then q commands:\n\n"
         "- `setor x` (deposit) — `saldo += Uang(x)`;\n- `tarik x` (withdraw) — if `saldo < Uang(x)`, refuse; otherwise `saldo -= Uang(x)`;\n- `bunga p` (interest) — `saldo += saldo * p / 100` (multiply first, then integer division).\n\n"
         "After each command print `Saldo: <balance>`, or `Ditolak: saldo <balance>` (refused) for a refused withdrawal. At the end compare the balance with the starting balance: print `Naik <difference>` (up), `Turun <difference>` (down) or `Tetap` (unchanged).\n\n"
         "Example: starting balance 1000000; `setor 250000`, `tarik 2000000`, `bunga 10`, `tarik 375500` →\n\n```\nSaldo: Rp1.250.000\nDitolak: saldo Rp1.250.000\nSaldo: Rp1.375.000\nSaldo: Rp999.500\nTurun Rp500\n```" + W_EN,
         "First line: the starting balance and q. Then q command lines.", "q + 1 lines as in the example.", "0 ≤ starting balance ≤ 5000000; 2 ≤ q ≤ 8; 0 ≤ x ≤ 50000000; 1 ≤ p ≤ 20"),
     ar=("محفظة النقود", "أسلم طريقة لحفظ المال أن يكون عددًا صحيحًا من الروبيات داخل صنف خاص، فتتحدد طريقة طباعته في موضع **واحد**: `operator<<`.\n\n"
         "أنشئ صنفًا `Uang` (مال؛ الخاصية الخاصة `long long rupiah`) فيه\n\n"
         "- `operator+` و `operator-` (مع `Uang` آخر) و `operator*` و `operator/` (مع `long long`؛ قسمة صحيحة)؛\n- `Uang &operator+=` و `Uang &operator-=`؛\n- `bool operator<` و `bool operator==`؛\n- `friend operator<<` — تكتب `Rp` ثم الأرقام مع **نقطة فاصلة للآلاف**: `Rp0` و `Rp500` و `Rp1.250.000`.\n\n"
         "اقرأ الرصيد الابتدائي (`saldo`) و q ثم q أمرًا:\n\n"
         "- `setor x` (إيداع) — `saldo += Uang(x)`؛\n- `tarik x` (سحب) — إذا كان `saldo < Uang(x)` فارفض؛ وإلا `saldo -= Uang(x)`؛\n- `bunga p` (فائدة) — `saldo += saldo * p / 100` (الضرب أولًا ثم القسمة الصحيحة).\n\n"
         "بعد كل أمر اطبع `Saldo: <الرصيد>`، أو `Ditolak: saldo <الرصيد>` (مرفوض) للسحب المرفوض. وفي النهاية قارن الرصيد بالرصيد الابتدائي: اطبع `Naik <الفرق>` (ارتفع) أو `Turun <الفرق>` (انخفض) أو `Tetap` (لم يتغير).\n\n"
         "مثال: الرصيد الابتدائي 1000000؛ `setor 250000` و `tarik 2000000` و `bunga 10` و `tarik 375500` ←\n\n```\nSaldo: Rp1.250.000\nDitolak: saldo Rp1.250.000\nSaldo: Rp1.375.000\nSaldo: Rp999.500\nTurun Rp500\n```" + W_AR,
         "السطر الأول: الرصيد الابتدائي و q. ثم q سطر أوامر.", "q + 1 سطرًا كما في المثال.", "0 ≤ الرصيد الابتدائي ≤ 5000000؛ 2 ≤ q ≤ 8؛ 0 ≤ x ≤ 50000000؛ 1 ≤ p ≤ 20"))

soal("urut-dengan-pembanding", "sedang", "trimmed",
     "n = {2: 1}.get(i, r.randint(3, 10))\nprint(n)\ndata = [r.randint(0, 999) for _ in range(n)]\nif i % 3 == 0 and n > 1:\n    data[-1] = data[0]\nif i == 4:\n    data = [r.randint(0, 9) * 10 + 7 for _ in range(n)]\nprint(*data)\n",
     program(r'''
class Pembanding {
public:
    virtual ~Pembanding() {
    }

    virtual bool operator()(int a, int b) const = 0;
};

class Naik : public Pembanding {
public:
    bool operator()(int a, int b) const override {
        return a < b;
    }
};

class Turun : public Pembanding {
public:
    bool operator()(int a, int b) const override {
        return a > b;
    }
};

class MenurutSatuan : public Pembanding {
public:
    bool operator()(int a, int b) const override {
        if (a % 10 != b % 10) {
            return a % 10 < b % 10;
        }
        return a < b;
    }
};

void urutkan(int larik[], int n, const Pembanding &lebihDulu) {
    for (int k = 1; k < n; k++) {
        int sisip = larik[k];
        int j = k - 1;
        while (j >= 0 && lebihDulu(sisip, larik[j])) {
            larik[j + 1] = larik[j];
            j--;
        }
        larik[j + 1] = sisip;
    }
}

void kerjakan(const string &label, const int asal[], int n, const Pembanding &lebihDulu) {
    int salinan[10];
    for (int k = 0; k < n; k++) {
        salinan[k] = asal[k];
    }
    urutkan(salinan, n, lebihDulu);
    cout << label << ":";
    for (int k = 0; k < n; k++) {
        cout << " " << salinan[k];
    }
    cout << endl;
}''', r'''    int n;
    cin >> n;
    int asal[10];
    for (int k = 0; k < n; k++) {
        cin >> asal[k];
    }
    Naik naik;
    Turun turun;
    MenurutSatuan satuan;
    kerjakan("naik", asal, n, naik);
    kerjakan("turun", asal, n, turun);
    kerjakan("satuan", asal, n, satuan);''', "string"), wajib=W,
     id=("Mengurutkan dengan Objek Pembanding", "`operator()` boleh `virtual` seperti method lain. Dengan begitu **satu** fungsi pengurutan bisa menerima \"cara membandingkan\" sebagai objek, dan objek itulah yang menentukan urutannya.\n\n"
         "Buat class abstrak `Pembanding` dengan `virtual bool operator()(int a, int b) const = 0;` — benar bila a harus berada **sebelum** b — dan destruktor virtual. Turunannya:\n\n"
         "- `Naik` — a sebelum b bila a < b;\n- `Turun` — a sebelum b bila a > b;\n- `MenurutSatuan` — menurut **angka satuan** (a % 10) dari kecil ke besar; bila angka satuannya sama, yang nilainya lebih kecil lebih dulu.\n\n"
         "Tulis **satu** fungsi `void urutkan(int larik[], int n, const Pembanding &lebihDulu)` yang mengurutkan dengan pengurutan tulisan sendiri dan hanya membandingkan lewat `lebihDulu(x, y)`.\n\n"
         "Baca n bilangan. Urutkan salinannya tiga kali, dengan `Naik`, `Turun`, dan `MenurutSatuan`, dan cetak tiap hasil di satu baris dengan label `naik:`, `turun:`, `satuan:`.\n\n"
         "Contoh: `12 7 30 21 9` →\n\n```\nnaik: 7 9 12 21 30\nturun: 30 21 12 9 7\nsatuan: 30 21 12 7 9\n```" + W_ID,
         "Baris pertama: n. Baris kedua: n bilangan.", "Tiga baris seperti contoh.", "1 ≤ n ≤ 10; tiap bilangan antara 0 dan 999"),
     en=("Sorting with a Comparator Object", "`operator()` may be `virtual` like any other method. That way **one** sorting function can receive \"how to compare\" as an object, and that object decides the order.\n\n"
         "Make an abstract class `Pembanding` (comparator) with `virtual bool operator()(int a, int b) const = 0;` — true when a must come **before** b — and a virtual destructor. Its derived classes:\n\n"
         "- `Naik` (ascending) — a before b when a < b;\n- `Turun` (descending) — a before b when a > b;\n- `MenurutSatuan` (by units digit) — by the **units digit** (a % 10) from small to large; when the units digits are equal, the smaller value first.\n\n"
         "Write **one** function `void urutkan(int larik[], int n, const Pembanding &lebihDulu)` (sort) that sorts with a hand-written sort and compares only through `lebihDulu(x, y)`.\n\n"
         "Read n numbers. Sort a copy of them three times, with `Naik`, `Turun` and `MenurutSatuan`, and print each result on one line with the labels `naik:`, `turun:`, `satuan:`.\n\n"
         "Example: `12 7 30 21 9` →\n\n```\nnaik: 7 9 12 21 30\nturun: 30 21 12 9 7\nsatuan: 30 21 12 7 9\n```" + W_EN,
         "First line: n. Second line: n numbers.", "Three lines as in the example.", "1 ≤ n ≤ 10; each number is between 0 and 999"),
     ar=("الترتيب بكائن مقارِن", "يجوز أن يكون `operator()` افتراضيًا (`virtual`) كأي طريقة أخرى. وبذلك تستقبل دالة ترتيب **واحدة** \"طريقة المقارنة\" كائنًا، وذلك الكائن يحدد الترتيب.\n\n"
         "أنشئ صنفًا مجردًا `Pembanding` (مقارِن) فيه `virtual bool operator()(int a, int b) const = 0;` — صحيح إذا وجب أن يأتي a **قبل** b — وهادم افتراضي. ومشتقاته:\n\n"
         "- `Naik` (تصاعدي) — a قبل b إذا كان a < b؛\n- `Turun` (تنازلي) — a قبل b إذا كان a > b؛\n- `MenurutSatuan` (بحسب خانة الآحاد) — بحسب **رقم الآحاد** (a % 10) من الأصغر إلى الأكبر؛ وإذا تساوى رقما الآحاد فالأصغر قيمةً أولًا.\n\n"
         "اكتب دالة **واحدة** `void urutkan(int larik[], int n, const Pembanding &lebihDulu)` (رتّب) ترتّب بترتيب تكتبه بنفسك ولا تقارن إلا عبر `lebihDulu(x, y)`.\n\n"
         "اقرأ n عددًا. رتّب نسخة منها ثلاث مرات بـ `Naik` و `Turun` و `MenurutSatuan`، واطبع كل نتيجة في سطر مع التسميات `naik:` و `turun:` و `satuan:`.\n\n"
         "مثال: `12 7 30 21 9` ←\n\n```\nnaik: 7 9 12 21 30\nturun: 30 21 12 9 7\nsatuan: 30 21 12 7 9\n```" + W_AR,
         "السطر الأول: n. السطر الثاني: n عددًا.", "ثلاثة أسطر كما في المثال.", "1 ≤ n ≤ 10؛ وكل عدد بين 0 و 999"))

# ================================== SULIT (4) ==================================

soal("bilangan-besar", "sulit", "trimmed",
     "def bil(k):\n    return str(r.randint(1, 9)) + ''.join(str(r.randint(0, 9)) for _ in range(k - 1))\nif i == 2:\n    a, b = '9' * r.randint(2, 30), '1'\nelif i == 3:\n    a = bil(r.randint(1, 30))\n    b = a\nelif i == 4:\n    a, b = bil(r.randint(1, 30)), '0'\nelif i == 5:\n    a = bil(r.randint(5, 30))\n    b = a[:-1] + str((int(a[-1]) + r.randint(1, 9)) % 10)\nelif i == 6:\n    a = '1' + '0' * r.randint(3, 29)\n    b = str(r.randint(1, 99))\nelif i < 2:\n    a, b = bil(r.randint(2, 6)), bil(r.randint(1, 4))\nelse:\n    a, b = bil(r.randint(1, 30)), bil(r.randint(1, 30))\nprint(a)\nprint(b)\n",
     program(r'''
class BilanganBesar {
private:
    string angka;

    static string rapikan(const string &s) {
        int panjang = s.length();
        int awal = 0;
        while (awal < panjang - 1 && s[awal] == '0') {
            awal++;
        }
        return s.substr(awal);
    }

public:
    BilanganBesar(const string &s = "0") : angka(rapikan(s)) {
    }

    BilanganBesar operator+(const BilanganBesar &lain) const {
        string hasil = "";
        int p = angka.length() - 1;
        int q = lain.angka.length() - 1;
        int simpan = 0;
        while (p >= 0 || q >= 0 || simpan > 0) {
            int jumlah = simpan;
            if (p >= 0) {
                jumlah += angka[p] - '0';
                p--;
            }
            if (q >= 0) {
                jumlah += lain.angka[q] - '0';
                q--;
            }
            hasil = string(1, static_cast<char>('0' + jumlah % 10)) + hasil;
            simpan = jumlah / 10;
        }
        return BilanganBesar(hasil);
    }

    BilanganBesar operator-(const BilanganBesar &lain) const {
        string hasil = "";
        int q = lain.angka.length() - 1;
        int pinjam = 0;
        for (int p = angka.length() - 1; p >= 0; p--) {
            int digit = angka[p] - '0' - pinjam;
            if (q >= 0) {
                digit -= lain.angka[q] - '0';
                q--;
            }
            if (digit < 0) {
                digit += 10;
                pinjam = 1;
            } else {
                pinjam = 0;
            }
            hasil = string(1, static_cast<char>('0' + digit)) + hasil;
        }
        return BilanganBesar(hasil);
    }

    BilanganBesar operator*(const BilanganBesar &lain) const {
        int la = angka.length();
        int lb = lain.angka.length();
        int kotak[64];
        for (int k = 0; k < la + lb; k++) {
            kotak[k] = 0;
        }
        for (int p = 0; p < la; p++) {
            for (int q = 0; q < lb; q++) {
                kotak[p + q + 1] += (angka[p] - '0') * (lain.angka[q] - '0');
            }
        }
        for (int k = la + lb - 1; k >= 1; k--) {
            kotak[k - 1] += kotak[k] / 10;
            kotak[k] %= 10;
        }
        string hasil = "";
        for (int k = 0; k < la + lb; k++) {
            hasil += static_cast<char>('0' + kotak[k]);
        }
        return BilanganBesar(hasil);
    }

    bool operator==(const BilanganBesar &lain) const {
        return angka == lain.angka;
    }

    bool operator<(const BilanganBesar &lain) const {
        if (angka.length() != lain.angka.length()) {
            return angka.length() < lain.angka.length();
        }
        return angka < lain.angka;
    }

    friend istream &operator>>(istream &is, BilanganBesar &b) {
        string s;
        is >> s;
        b = BilanganBesar(s);
        return is;
    }

    friend ostream &operator<<(ostream &os, const BilanganBesar &b) {
        os << b.angka;
        return os;
    }
};''', r'''    BilanganBesar a, b;
    cin >> a >> b;
    cout << "A + B = " << a + b << endl;
    cout << "A * B = " << a * b << endl;
    if (a < b) {
        cout << "Banding: A < B" << endl;
        cout << "Selisih: " << b - a << endl;
    } else if (a == b) {
        cout << "Banding: A == B" << endl;
        cout << "Selisih: " << a - b << endl;
    } else {
        cout << "Banding: A > B" << endl;
        cout << "Selisih: " << a - b << endl;
    }''', "string"), wajib=W,
     id=("Bilangan Besar", "`long long` hanya memuat sekitar 19 angka. Class `BilanganBesar` menyimpan bilangan bulat tak negatif sebagai **deretan angka** (misalnya dalam sebuah `string`) dan, berkat operator overloading, tetap dipakai seperti bilangan biasa: `a + b`, `a * b`, `a < b`, `cout << a`.\n\n"
         "Buat class `BilanganBesar` dengan\n\n"
         "- `operator+` — penjumlahan bersusun dari angka paling kanan, dengan simpanan;\n- `operator-` — pengurangan bersusun dengan pinjaman; hanya dipanggil bila objek kiri **tidak lebih kecil** dari objek kanan;\n- `operator*` — perkalian bersusun (tiap angka dikali tiap angka);\n- `bool operator<` dan `bool operator==` — bilangan dengan angka lebih sedikit lebih kecil; bila sama panjang, bandingkan angka demi angka dari kiri;\n- `friend operator>>` dan `friend operator<<`.\n\n"
         "Hasil tidak boleh berawalan nol (kecuali bilangan `0` itu sendiri).\n\n"
         "Baca A dan B. Cetak A + B, A × B, lalu `Banding: A < B`, `Banding: A == B`, atau `Banding: A > B`, lalu `Selisih:` yaitu yang lebih besar dikurangi yang lebih kecil.\n\n"
         "Contoh: A = `999`, B = `1` →\n\n```\nA + B = 1000\nA * B = 999\nBanding: A > B\nSelisih: 998\n```\n\nA = `123456789012345678901234567890`, B = `987654321098765432109876543210` →\n\n```\nA + B = 1111111110111111111011111111100\nA * B = 121932631137021795226185032733622923332237463801111263526900\nBanding: A < B\nSelisih: 864197532086419753208641975320\n```" + W_ID,
         "Baris pertama: A. Baris kedua: B.", "Empat baris seperti contoh.", "A dan B bilangan bulat tak negatif, paling banyak 30 angka, tanpa nol di depan"),
     en=("Big Numbers", "A `long long` holds only about 19 digits. The class `BilanganBesar` (big number) stores a non-negative integer as a **sequence of digits** (for instance in a `string`) and, thanks to operator overloading, is still used like an ordinary number: `a + b`, `a * b`, `a < b`, `cout << a`.\n\n"
         "Make a class `BilanganBesar` with\n\n"
         "- `operator+` — column addition from the rightmost digit, with carries;\n- `operator-` — column subtraction with borrowing; it is only called when the left object is **not smaller** than the right one;\n- `operator*` — long multiplication (every digit times every digit);\n- `bool operator<` and `bool operator==` — a number with fewer digits is smaller; with equal length, compare digit by digit from the left;\n- a `friend operator>>` and a `friend operator<<`.\n\n"
         "A result must not start with a zero (except the number `0` itself).\n\n"
         "Read A and B. Print A + B, A × B, then `Banding: A < B`, `Banding: A == B` or `Banding: A > B` (banding = comparison), then `Selisih:` (difference), which is the larger minus the smaller.\n\n"
         "Example: A = `999`, B = `1` →\n\n```\nA + B = 1000\nA * B = 999\nBanding: A > B\nSelisih: 998\n```\n\nA = `123456789012345678901234567890`, B = `987654321098765432109876543210` →\n\n```\nA + B = 1111111110111111111011111111100\nA * B = 121932631137021795226185032733622923332237463801111263526900\nBanding: A < B\nSelisih: 864197532086419753208641975320\n```" + W_EN,
         "First line: A. Second line: B.", "Four lines as in the example.", "A and B are non-negative integers of at most 30 digits, without leading zeros"),
     ar=("الأعداد الكبيرة", "النوع `long long` لا يسع إلا نحو 19 رقمًا. الصنف `BilanganBesar` (عدد كبير) يحفظ عددًا صحيحًا غير سالب **سلسلةَ أرقام** (في `string` مثلًا)، وبفضل تحميل المعاملات يُستعمل كالعدد العادي: `a + b` و `a * b` و `a < b` و `cout << a`.\n\n"
         "أنشئ صنفًا `BilanganBesar` فيه\n\n"
         "- `operator+` — جمع عمودي من الرقم الأيمن مع الحمل؛\n- `operator-` — طرح عمودي مع الاستلاف؛ ولا تُستدعى إلا إذا كان الكائن الأيسر **ليس أصغر** من الأيمن؛\n- `operator*` — ضرب مطوّل (كل رقم في كل رقم)؛\n- `bool operator<` و `bool operator==` — العدد الأقل أرقامًا أصغر؛ وعند تساوي الطول قارن رقمًا رقمًا من اليسار؛\n- `friend operator>>` و `friend operator<<`.\n\n"
         "لا يجوز أن يبدأ الناتج بصفر (إلا العدد `0` نفسه).\n\n"
         "اقرأ A و B. اطبع A + B و A × B، ثم `Banding: A < B` أو `Banding: A == B` أو `Banding: A > B` (banding = مقارنة)، ثم `Selisih:` (الفرق) وهو الأكبر ناقص الأصغر.\n\n"
         "مثال: A = `999` و B = `1` ←\n\n```\nA + B = 1000\nA * B = 999\nBanding: A > B\nSelisih: 998\n```\n\nA = `123456789012345678901234567890` و B = `987654321098765432109876543210` ←\n\n```\nA + B = 1111111110111111111011111111100\nA * B = 121932631137021795226185032733622923332237463801111263526900\nBanding: A < B\nSelisih: 864197532086419753208641975320\n```" + W_AR,
         "السطر الأول: A. السطر الثاني: B.", "أربعة أسطر كما في المثال.", "A و B عددان صحيحان غير سالبين من 30 رقمًا على الأكثر بلا أصفار في البداية"))

soal("kalender-tanggal", "sulit", "trimmed",
     "def tgl():\n    b = r.randint(1, 12)\n    return f'{r.randint(1, 28)}/{b}/{r.randint(1990, 2040)}'\nawal = {2: '28/2/2024', 3: '31/12/1999', 4: '1/1/2001', 5: '28/2/2100', 6: '1/3/2000'}.get(i, tgl())\nq = r.randint(3, 5) if i < 2 else r.randint(5, 10)\nbaris = []\nfor k in range(q):\n    j = r.choice(['besok', 'besok', 'kemarin', 'kemarin', 'catat', 'maju', 'selisih', 'banding'])\n    if 2 <= i <= 6 and k < 2:\n        j = ['besok', 'catat', 'kemarin'][(i + k) % 3] if i != 4 else 'kemarin'\n    if j == 'maju':\n        j += f' {r.choice([1, 30, 365, 366, r.randint(1, 1000)])}'\n    elif j in ('selisih', 'banding'):\n        j += ' ' + tgl()\n    baris.append(j)\nprint(awal, q)\nprint('\\n'.join(baris))\n",
     program(r'''
bool kabisat(int tahun) {
    return (tahun % 4 == 0 && tahun % 100 != 0) || tahun % 400 == 0;
}

int hariDalamBulan(int bulan, int tahun) {
    int tabel[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    if (bulan == 2 && kabisat(tahun)) {
        return 29;
    }
    return tabel[bulan - 1];
}

class Tanggal {
private:
    int hari;
    int bulan;
    int tahun;

    int nomorHari() const {
        int nomor = hari;
        for (int t = 1900; t < tahun; t++) {
            if (kabisat(t)) {
                nomor += 366;
            } else {
                nomor += 365;
            }
        }
        for (int b = 1; b < bulan; b++) {
            nomor += hariDalamBulan(b, tahun);
        }
        return nomor;
    }

public:
    Tanggal() : hari(1), bulan(1), tahun(2000) {
    }

    Tanggal &operator++() {
        hari++;
        if (hari > hariDalamBulan(bulan, tahun)) {
            hari = 1;
            bulan++;
            if (bulan > 12) {
                bulan = 1;
                tahun++;
            }
        }
        return *this;
    }

    Tanggal operator++(int) {
        Tanggal lama = *this;
        ++(*this);
        return lama;
    }

    Tanggal &operator--() {
        hari--;
        if (hari < 1) {
            bulan--;
            if (bulan < 1) {
                bulan = 12;
                tahun--;
            }
            hari = hariDalamBulan(bulan, tahun);
        }
        return *this;
    }

    Tanggal operator+(int n) const {
        Tanggal hasil = *this;
        for (int k = 0; k < n; k++) {
            ++hasil;
        }
        return hasil;
    }

    int operator-(const Tanggal &lain) const {
        return nomorHari() - lain.nomorHari();
    }

    bool operator==(const Tanggal &lain) const {
        return hari == lain.hari && bulan == lain.bulan && tahun == lain.tahun;
    }

    bool operator<(const Tanggal &lain) const {
        if (tahun != lain.tahun) {
            return tahun < lain.tahun;
        }
        if (bulan != lain.bulan) {
            return bulan < lain.bulan;
        }
        return hari < lain.hari;
    }

    friend istream &operator>>(istream &is, Tanggal &t) {
        char garis1, garis2;
        is >> t.hari >> garis1 >> t.bulan >> garis2 >> t.tahun;
        return is;
    }

    friend ostream &operator<<(ostream &os, const Tanggal &t) {
        if (t.hari < 10) {
            os << "0";
        }
        os << t.hari << "/";
        if (t.bulan < 10) {
            os << "0";
        }
        os << t.bulan << "/" << t.tahun;
        return os;
    }
};''', r'''    Tanggal t;
    int q;
    cin >> t >> q;
    for (int k = 0; k < q; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "besok") {
            cout << ++t << endl;
        } else if (perintah == "kemarin") {
            cout << --t << endl;
        } else if (perintah == "catat") {
            cout << "Dicatat: " << t++ << endl;
        } else if (perintah == "maju") {
            int n;
            cin >> n;
            t = t + n;
            cout << t << endl;
        } else {
            Tanggal lain;
            cin >> lain;
            if (perintah == "selisih") {
                cout << "Selisih: " << lain - t << " hari" << endl;
            } else if (t < lain) {
                cout << "Lebih awal" << endl;
            } else if (t == lain) {
                cout << "Sama" << endl;
            } else {
                cout << "Lebih akhir" << endl;
            }
        }
    }''', "string"), wajib=W,
     id=("Kalender", "Class `Tanggal` (hari, bulan, tahun) tahu panjang tiap bulan dan tahun kabisat, sehingga pemakainya cukup menulis `++t` atau `t + 30`.\n\n"
         "Tahun **kabisat**: habis dibagi 4 tetapi tidak habis dibagi 100, atau habis dibagi 400 (2024 dan 2000 kabisat; 1900 dan 2100 tidak). Februari 29 hari di tahun kabisat, selain itu 28; April, Juni, September, November 30 hari; bulan lain 31.\n\n"
         "Operator `Tanggal`:\n\n"
         "- `Tanggal &operator++()` — maju ke hari berikutnya; `Tanggal operator++(int)` — sama, tetapi mengembalikan tanggal **sebelum** maju;\n- `Tanggal &operator--()` — mundur sehari;\n- `Tanggal operator+(int n) const` — tanggal n hari kemudian;\n- `int operator-(const Tanggal &lain) const` — banyak hari dari `lain` sampai tanggal ini (negatif bila tanggal ini lebih awal);\n- `bool operator<`, `bool operator==`;\n- `friend operator>>` membaca `h/b/t` (misalnya `5/3/2024`); `friend operator<<` menulis `HH/BB/TTTT` dengan hari dan bulan dua angka (`05/03/2024`).\n\n"
         "Baca tanggal awal `t` dan q, lalu q perintah:\n\n"
         "- `besok` — cetak `++t`;\n- `kemarin` — cetak `--t`;\n- `catat` — cetak `Dicatat: ` diikuti nilai `t++` (tanggal yang lama; `t` sendiri maju sehari);\n- `maju n` — `t = t + n`, lalu cetak `t`;\n- `selisih h/b/t` — cetak `Selisih: <tanggal itu - t> hari`;\n- `banding h/b/t` — cetak `Lebih awal` bila `t` lebih awal dari tanggal itu, `Sama` bila sama, selain itu `Lebih akhir`.\n\n"
         "Contoh: tanggal awal `28/2/2024`; perintah `besok`, `catat`, `kemarin`, `maju 365`, `selisih 1/1/2025`, `banding 28/2/2025` →\n\n```\n29/02/2024\nDicatat: 29/02/2024\n29/02/2024\n28/02/2025\nSelisih: -58 hari\nSama\n```" + W_ID,
         "Baris pertama: tanggal awal dan q. Lalu q baris perintah.", "Satu baris untuk tiap perintah.", "3 ≤ q ≤ 10; semua tanggal di masukan sah, tahunnya 1990 sampai 2100; 1 ≤ n ≤ 1000"),
     en=("A Calendar", "The class `Tanggal` (date: day, month, year) knows the length of every month and the leap years, so its user only writes `++t` or `t + 30`.\n\n"
         "A **leap** year is divisible by 4 but not by 100, or divisible by 400 (2024 and 2000 are leap years; 1900 and 2100 are not). February has 29 days in a leap year, otherwise 28; April, June, September and November have 30 days; the other months 31.\n\n"
         "Operators of `Tanggal`:\n\n"
         "- `Tanggal &operator++()` — moves to the next day; `Tanggal operator++(int)` — the same, but returns the date **before** moving;\n- `Tanggal &operator--()` — moves back one day;\n- `Tanggal operator+(int n) const` — the date n days later;\n- `int operator-(const Tanggal &lain) const` — the number of days from `lain` to this date (negative when this date is earlier);\n- `bool operator<`, `bool operator==`;\n- a `friend operator>>` reading `d/m/y` (for example `5/3/2024`); a `friend operator<<` writing `DD/MM/YYYY` with two-digit day and month (`05/03/2024`).\n\n"
         "Read the starting date `t` and q, then q commands:\n\n"
         "- `besok` (tomorrow) — print `++t`;\n- `kemarin` (yesterday) — print `--t`;\n- `catat` (record) — print `Dicatat: ` followed by the value of `t++` (the old date; `t` itself moves one day on);\n- `maju n` (advance) — `t = t + n`, then print `t`;\n- `selisih d/m/y` (difference) — print `Selisih: <that date - t> hari`;\n- `banding d/m/y` (compare) — print `Lebih awal` (earlier) when `t` is earlier than that date, `Sama` (same) when equal, otherwise `Lebih akhir` (later).\n\n"
         "Example: starting date `28/2/2024`; commands `besok`, `catat`, `kemarin`, `maju 365`, `selisih 1/1/2025`, `banding 28/2/2025` →\n\n```\n29/02/2024\nDicatat: 29/02/2024\n29/02/2024\n28/02/2025\nSelisih: -58 hari\nSama\n```" + W_EN,
         "First line: the starting date and q. Then q command lines.", "One line per command.", "3 ≤ q ≤ 10; all dates in the input are valid, with years 1990 to 2100; 1 ≤ n ≤ 1000"),
     ar=("التقويم", "الصنف `Tanggal` (تاريخ: يوم وشهر وسنة) يعرف طول كل شهر والسنوات الكبيسة، فيكفي مستعملَه أن يكتب `++t` أو `t + 30`.\n\n"
         "السنة **الكبيسة** تقبل القسمة على 4 ولا تقبلها على 100، أو تقبل القسمة على 400 (2024 و 2000 كبيستان؛ و 1900 و 2100 ليستا كذلك). فبراير 29 يومًا في السنة الكبيسة وإلا 28؛ وأبريل ويونيو وسبتمبر ونوفمبر 30 يومًا؛ وباقي الشهور 31.\n\n"
         "معاملات `Tanggal`:\n\n"
         "- `Tanggal &operator++()` — تنتقل إلى اليوم التالي؛ `Tanggal operator++(int)` — مثلها لكنها تُرجع التاريخ **قبل** الانتقال؛\n- `Tanggal &operator--()` — ترجع يومًا واحدًا؛\n- `Tanggal operator+(int n) const` — التاريخ بعد n يومًا؛\n- `int operator-(const Tanggal &lain) const` — عدد الأيام من `lain` إلى هذا التاريخ (سالب إذا كان هذا التاريخ أبكر)؛\n- `bool operator<` و `bool operator==`؛\n- `friend operator>>` تقرأ `d/m/y` (مثل `5/3/2024`)؛ و `friend operator<<` تكتب `DD/MM/YYYY` بيوم وشهر من رقمين (`05/03/2024`).\n\n"
         "اقرأ التاريخ الابتدائي `t` و q ثم q أمرًا:\n\n"
         "- `besok` (غدًا) — اطبع `++t`؛\n- `kemarin` (أمس) — اطبع `--t`؛\n- `catat` (سجّل) — اطبع `Dicatat: ` ثم قيمة `t++` (التاريخ القديم؛ و `t` نفسه يتقدم يومًا)؛\n- `maju n` (تقدّم) — `t = t + n` ثم اطبع `t`؛\n- `selisih d/m/y` (الفرق) — اطبع `Selisih: <ذلك التاريخ - t> hari`؛\n- `banding d/m/y` (قارن) — اطبع `Lebih awal` (أبكر) إذا كان `t` أبكر من ذلك التاريخ، و `Sama` (نفسه) إذا تساويا، وإلا `Lebih akhir` (أحدث).\n\n"
         "مثال: التاريخ الابتدائي `28/2/2024`؛ والأوامر `besok` و `catat` و `kemarin` و `maju 365` و `selisih 1/1/2025` و `banding 28/2/2025` ←\n\n```\n29/02/2024\nDicatat: 29/02/2024\n29/02/2024\n28/02/2025\nSelisih: -58 hari\nSama\n```" + W_AR,
         "السطر الأول: التاريخ الابتدائي و q. ثم q سطر أوامر.", "سطر لكل أمر.", "3 ≤ q ≤ 10؛ كل التواريخ في المدخل صحيحة وسنواتها من 1990 إلى 2100؛ 1 ≤ n ≤ 1000"))

soal("teks-dinamis", "sulit", "trimmed",
     "KATA = ['lokan', 'dita', 'kode', 'kelas', 'objek', 'operator', 'a', 'ab', 'abc', 'zebra', 'anggur', 'apel']\npanjang = [0, 0, 0]\nq = r.randint(5, 7) if i < 2 else r.randint(8, 12)\nbaris = []\nfor k in range(q):\n    a, b = r.randint(1, 3), r.randint(1, 3)\n    j = r.choice(['isi', 'isi', 'salin', 'tambah', 'tambah', 'gabung', 'banding', 'banding', 'besar'])\n    if k < 2:\n        j, a = 'isi', k + 1\n    if i == 2 and k == 2:\n        j, b = 'tambah', a\n    if i == 3 and k == 2:\n        j, b = 'salin', a\n    if i == 4 and k == 2:\n        j, a = 'besar', 3\n    if j == 'tambah' and panjang[a - 1] + panjang[b - 1] > 200:\n        j = 'banding'\n    if j == 'isi':\n        w = r.choice(KATA)\n        panjang[a - 1] = len(w)\n        baris.append(f'isi {a} {w}')\n    elif j == 'besar':\n        baris.append(f'besar {a}')\n    else:\n        if j == 'salin':\n            panjang[a - 1] = panjang[b - 1]\n        elif j == 'tambah':\n            panjang[a - 1] += panjang[b - 1]\n        baris.append(f'{j} {a} {b}')\nprint(q)\nprint('\\n'.join(baris))\n",
     program(r'''
class Teks {
private:
    char *isi;
    int panjang;

public:
    Teks(const char *awal = "") {
        panjang = strlen(awal);
        isi = new char[panjang + 1];
        strcpy(isi, awal);
    }

    Teks(const Teks &lain) {
        panjang = lain.panjang;
        isi = new char[panjang + 1];
        strcpy(isi, lain.isi);
    }

    ~Teks() {
        delete[] isi;
    }

    Teks &operator=(const Teks &lain) {
        if (this != &lain) {
            char *baru = new char[lain.panjang + 1];
            strcpy(baru, lain.isi);
            delete[] isi;
            isi = baru;
            panjang = lain.panjang;
        }
        return *this;
    }

    Teks &operator+=(const Teks &lain) {
        int total = panjang + lain.panjang;
        char *baru = new char[total + 1];
        strcpy(baru, isi);
        strcpy(baru + panjang, lain.isi);
        delete[] isi;
        isi = baru;
        panjang = total;
        return *this;
    }

    Teks operator+(const Teks &lain) const {
        Teks hasil(*this);
        hasil += lain;
        return hasil;
    }

    bool operator==(const Teks &lain) const {
        return strcmp(isi, lain.isi) == 0;
    }

    bool operator<(const Teks &lain) const {
        return strcmp(isi, lain.isi) < 0;
    }

    char &operator[](int k) {
        return isi[k];
    }

    char operator[](int k) const {
        return isi[k];
    }

    int getPanjang() const {
        return panjang;
    }

    friend ostream &operator<<(ostream &os, const Teks &t) {
        os << t.isi;
        return os;
    }

    friend istream &operator>>(istream &is, Teks &t) {
        char penyangga[64];
        is >> penyangga;
        t = Teks(penyangga);
        return is;
    }
};

void lapor(int nomor, const Teks &t) {
    cout << nomor << ": \"" << t << "\" (" << t.getPanjang() << ")" << endl;
}''', r'''    int q;
    cin >> q;
    Teks t[3];
    for (int langkah = 0; langkah < q; langkah++) {
        string perintah;
        int a;
        cin >> perintah >> a;
        if (perintah == "isi") {
            cin >> t[a - 1];
            lapor(a, t[a - 1]);
        } else if (perintah == "besar") {
            if (t[a - 1].getPanjang() > 0) {
                t[a - 1][0] = static_cast<char>(toupper(t[a - 1][0]));
            }
            lapor(a, t[a - 1]);
        } else {
            int b;
            cin >> b;
            if (perintah == "salin") {
                t[a - 1] = t[b - 1];
                lapor(a, t[a - 1]);
            } else if (perintah == "tambah") {
                t[a - 1] += t[b - 1];
                lapor(a, t[a - 1]);
            } else if (perintah == "gabung") {
                Teks gabungan = t[a - 1] + t[b - 1];
                cout << "\"" << gabungan << "\" (" << gabungan.getPanjang() << ")" << endl;
            } else {
                string simbol = ">";
                if (t[a - 1] < t[b - 1]) {
                    simbol = "<";
                } else if (t[a - 1] == t[b - 1]) {
                    simbol = "==";
                }
                cout << "\"" << t[a - 1] << "\" " << simbol << " \"" << t[b - 1] << "\"" << endl;
            }
        }
    }''', "string", "cstring", "cctype"), wajib=W,
     id=("Teks dengan Memori Dinamis", "Class `SimpleString` dari pertemuan 3 kini dilengkapi operator. Class `Teks` menyimpan karakternya di `char *isi` yang dialokasikan dengan `new[]` (berakhiran `'\\0'`), jadi **konstruktor salin, `operator=`, dan destruktor** wajib ditulis sendiri; **jangan** memakai `std::string` sebagai atribut.\n\n"
         "Anggota `Teks`:\n\n"
         "- `Teks(const char *awal = \"\")`, `Teks(const Teks &)`, `~Teks()`, `int getPanjang() const`;\n- `Teks &operator=(const Teks &)` — harus aman untuk `t = t`;\n- `Teks &operator+=(const Teks &)` — menyambung di belakang; harus aman untuk `t += t`;\n- `Teks operator+(const Teks &) const` — teks baru hasil sambungan;\n- `bool operator==`, `bool operator<` — urutan kamus menurut kode karakter (seperti `strcmp`; huruf besar lebih kecil daripada huruf kecil, dan teks kosong paling kecil);\n- `char &operator[](int k)` dan versi `const`-nya;\n- `friend operator<<` dan `friend operator>>` (membaca satu kata).\n\n"
         "Program menyimpan tiga teks bernomor 1, 2, 3, semuanya kosong pada awalnya. Baca q, lalu q perintah:\n\n"
         "- `isi a kata` — `cin >> t[a]`;\n- `salin a b` — `t[a] = t[b]`;\n- `tambah a b` — `t[a] += t[b]`;\n- `besar a` — bila teks a tidak kosong, huruf pertamanya dijadikan huruf besar lewat `operator[]`;\n- `gabung a b` — cetak `t[a] + t[b]` tanpa mengubah keduanya;\n- `banding a b` — cetak kedua teks dengan `<`, `==`, atau `>` di antaranya.\n\n"
         "Empat perintah pertama mencetak `<a>: \"<teks a>\" (<panjangnya>)`. `gabung` mencetak `\"<hasil>\" (<panjangnya>)`. `banding` mencetak `\"<teks a>\" <simbol> \"<teks b>\"`. Nomor a dan b boleh sama.\n\n"
         "Contoh: `isi 1 lokan`, `isi 2 dita`, `gabung 1 2`, `tambah 1 2`, `tambah 1 1`, `besar 1`, `banding 2 1` →\n\n```\n1: \"lokan\" (5)\n2: \"dita\" (4)\n\"lokandita\" (9)\n1: \"lokandita\" (9)\n1: \"lokanditalokandita\" (18)\n1: \"Lokanditalokandita\" (18)\n\"dita\" > \"Lokanditalokandita\"\n```" + W_ID,
         "Baris pertama: q. Lalu q baris perintah.", "Satu baris untuk tiap perintah.", "5 ≤ q ≤ 12; kata terdiri dari 1 sampai 20 huruf kecil; panjang sebuah teks tidak pernah melebihi 200"),
     en=("Text with Dynamic Memory", "The class `SimpleString` of meeting 3 now gets its operators. The class `Teks` (text) keeps its characters in a `char *isi` allocated with `new[]` (ending in `'\\0'`), so the **copy constructor, `operator=` and destructor** must be written by hand; do **not** use `std::string` as an attribute.\n\n"
         "Members of `Teks`:\n\n"
         "- `Teks(const char *awal = \"\")`, `Teks(const Teks &)`, `~Teks()`, `int getPanjang() const` (length);\n- `Teks &operator=(const Teks &)` — must be safe for `t = t`;\n- `Teks &operator+=(const Teks &)` — appends at the end; must be safe for `t += t`;\n- `Teks operator+(const Teks &) const` — a new, concatenated text;\n- `bool operator==`, `bool operator<` — dictionary order by character code (like `strcmp`; capital letters are smaller than small letters, and the empty text is the smallest);\n- `char &operator[](int k)` and its `const` version;\n- a `friend operator<<` and a `friend operator>>` (reads one word).\n\n"
         "The program keeps three texts numbered 1, 2, 3, all empty at the start. Read q, then q commands:\n\n"
         "- `isi a word` (fill) — `cin >> t[a]`;\n- `salin a b` (copy) — `t[a] = t[b]`;\n- `tambah a b` (append) — `t[a] += t[b]`;\n- `besar a` (capital) — if text a is not empty, its first letter is made a capital through `operator[]`;\n- `gabung a b` (join) — print `t[a] + t[b]` without changing either;\n- `banding a b` (compare) — print both texts with `<`, `==` or `>` between them.\n\n"
         "The first four commands print `<a>: \"<text a>\" (<its length>)`. `gabung` prints `\"<result>\" (<its length>)`. `banding` prints `\"<text a>\" <symbol> \"<text b>\"`. The numbers a and b may be equal.\n\n"
         "Example: `isi 1 lokan`, `isi 2 dita`, `gabung 1 2`, `tambah 1 2`, `tambah 1 1`, `besar 1`, `banding 2 1` →\n\n```\n1: \"lokan\" (5)\n2: \"dita\" (4)\n\"lokandita\" (9)\n1: \"lokandita\" (9)\n1: \"lokanditalokandita\" (18)\n1: \"Lokanditalokandita\" (18)\n\"dita\" > \"Lokanditalokandita\"\n```" + W_EN,
         "First line: q. Then q command lines.", "One line per command.", "5 ≤ q ≤ 12; a word has 1 to 20 small letters; the length of a text never exceeds 200"),
     ar=("نص بذاكرة ديناميكية", "الصنف `SimpleString` من اللقاء 3 يُستكمل الآن بالمعاملات. الصنف `Teks` (نص) يحفظ محارفه في `char *isi` محجوز بـ `new[]` (ينتهي بـ `'\\0'`)، ولذلك يجب أن تكتب بنفسك **مشيّد النسخ و `operator=` والهادم**؛ و**لا** تستعمل `std::string` خاصيةً.\n\n"
         "أعضاء `Teks`:\n\n"
         "- `Teks(const char *awal = \"\")` و `Teks(const Teks &)` و `~Teks()` و `int getPanjang() const` (الطول)؛\n- `Teks &operator=(const Teks &)` — يجب أن تكون آمنة مع `t = t`؛\n- `Teks &operator+=(const Teks &)` — تُلحق في النهاية؛ ويجب أن تكون آمنة مع `t += t`؛\n- `Teks operator+(const Teks &) const` — نص جديد موصول؛\n- `bool operator==` و `bool operator<` — الترتيب المعجمي بحسب رمز المحرف (مثل `strcmp`؛ الحروف الكبيرة أصغر من الصغيرة، والنص الفارغ هو الأصغر)؛\n- `char &operator[](int k)` ونسختها `const`؛\n- `friend operator<<` و `friend operator>>` (تقرأ كلمة واحدة).\n\n"
         "يحفظ البرنامج ثلاثة نصوص مرقّمة 1 و 2 و 3، كلها فارغة في البداية. اقرأ q ثم q أمرًا:\n\n"
         "- `isi a كلمة` (املأ) — `cin >> t[a]`؛\n- `salin a b` (انسخ) — `t[a] = t[b]`؛\n- `tambah a b` (ألحِق) — `t[a] += t[b]`؛\n- `besar a` (حرف كبير) — إذا لم يكن النص a فارغًا يُجعل حرفه الأول كبيرًا عبر `operator[]`؛\n- `gabung a b` (صِل) — اطبع `t[a] + t[b]` من غير تغيير أيٍّ منهما؛\n- `banding a b` (قارن) — اطبع النصين وبينهما `<` أو `==` أو `>`.\n\n"
         "الأوامر الأربعة الأولى تطبع `<a>: \"<النص a>\" (<طوله>)`. و `gabung` يطبع `\"<الناتج>\" (<طوله>)`. و `banding` يطبع `\"<النص a>\" <الرمز> \"<النص b>\"`. ويجوز أن يتساوى الرقمان a و b.\n\n"
         "مثال: `isi 1 lokan` و `isi 2 dita` و `gabung 1 2` و `tambah 1 2` و `tambah 1 1` و `besar 1` و `banding 2 1` ←\n\n```\n1: \"lokan\" (5)\n2: \"dita\" (4)\n\"lokandita\" (9)\n1: \"lokandita\" (9)\n1: \"lokanditalokandita\" (18)\n1: \"Lokanditalokandita\" (18)\n\"dita\" > \"Lokanditalokandita\"\n```" + W_AR,
         "السطر الأول: q. ثم q سطر أوامر.", "سطر لكل أمر.", "5 ≤ q ≤ 12؛ الكلمة من 1 إلى 20 حرفًا صغيرًا؛ وطول النص لا يتجاوز 200 أبدًا"))

soal("kalkulator-pecahan", "sulit", "trimmed",
     "def pec(nol=False):\n    return f'{0 if nol else r.randint(-9, 9)}/{r.randint(1, 9)}'\nq = r.randint(4, 6) if i < 2 else r.randint(7, 10)\nbaris = []\nfor k in range(q):\n    v = r.choice('abc')\n    j = r.choice(['isi', 'tambah', 'kurang', 'kali', 'bagi', 'naik', 'turun', 'negatif', 'banding', 'banding'])\n    if k == 0:\n        j = 'isi'\n    if i in (2, 3) and k == 2:\n        j = 'bagi'\n    if j in ('isi', 'tambah', 'kurang', 'kali', 'bagi'):\n        baris.append(f'{j} {v} {pec(j == \"bagi\" and (i in (2, 3) and k == 2 or r.random() < 0.2))}')\n    elif j == 'banding':\n        baris.append(f'banding {v} {r.choice(\"abc\")}')\n    else:\n        baris.append(f'{j} {v}')\nprint(q)\nprint('\\n'.join(baris))\n",
     program(r'''
long long fpb(long long a, long long b) {
    if (a < 0) {
        a = -a;
    }
    if (b < 0) {
        b = -b;
    }
    while (b != 0) {
        long long sisa = a % b;
        a = b;
        b = sisa;
    }
    return a;
}

class Pecahan {
private:
    long long pembilang;
    long long penyebut;

public:
    Pecahan(long long p = 0, long long q = 1) : pembilang(p), penyebut(q) {
        if (penyebut < 0) {
            pembilang = -pembilang;
            penyebut = -penyebut;
        }
        long long f = fpb(pembilang, penyebut);
        pembilang /= f;
        penyebut /= f;
    }

    explicit operator bool() const {
        return pembilang != 0;
    }

    Pecahan &operator+=(const Pecahan &lain) {
        *this = Pecahan(pembilang * lain.penyebut + lain.pembilang * penyebut, penyebut * lain.penyebut);
        return *this;
    }

    Pecahan &operator-=(const Pecahan &lain) {
        *this = Pecahan(pembilang * lain.penyebut - lain.pembilang * penyebut, penyebut * lain.penyebut);
        return *this;
    }

    Pecahan &operator*=(const Pecahan &lain) {
        *this = Pecahan(pembilang * lain.pembilang, penyebut * lain.penyebut);
        return *this;
    }

    Pecahan &operator/=(const Pecahan &lain) {
        *this = Pecahan(pembilang * lain.penyebut, penyebut * lain.pembilang);
        return *this;
    }

    Pecahan operator-() const {
        return Pecahan(-pembilang, penyebut);
    }

    Pecahan &operator++() {
        pembilang += penyebut;
        return *this;
    }

    Pecahan &operator--() {
        pembilang -= penyebut;
        return *this;
    }

    bool operator==(const Pecahan &lain) const {
        return pembilang == lain.pembilang && penyebut == lain.penyebut;
    }

    bool operator<(const Pecahan &lain) const {
        return pembilang * lain.penyebut < lain.pembilang * penyebut;
    }

    friend istream &operator>>(istream &is, Pecahan &p) {
        long long atas, bawah;
        char garis;
        is >> atas >> garis >> bawah;
        p = Pecahan(atas, bawah);
        return is;
    }

    friend ostream &operator<<(ostream &os, const Pecahan &p) {
        os << p.pembilang;
        if (p.penyebut != 1) {
            os << "/" << p.penyebut;
        }
        return os;
    }
};''', r'''    int q;
    cin >> q;
    Pecahan var[3];
    for (int langkah = 0; langkah < q; langkah++) {
        string perintah;
        char nama;
        cin >> perintah >> nama;
        int k = nama - 'a';
        if (perintah == "banding") {
            char nama2;
            cin >> nama2;
            int j = nama2 - 'a';
            string simbol = ">";
            if (var[k] < var[j]) {
                simbol = "<";
            } else if (var[k] == var[j]) {
                simbol = "==";
            }
            cout << var[k] << " " << simbol << " " << var[j] << endl;
            continue;
        }
        if (perintah == "naik") {
            ++var[k];
        } else if (perintah == "turun") {
            --var[k];
        } else if (perintah == "negatif") {
            var[k] = -var[k];
        } else {
            Pecahan f;
            cin >> f;
            if (perintah == "isi") {
                var[k] = f;
            } else if (perintah == "tambah") {
                var[k] += f;
            } else if (perintah == "kurang") {
                var[k] -= f;
            } else if (perintah == "kali") {
                var[k] *= f;
            } else if (!f) {
                cout << "Tidak bisa dibagi nol" << endl;
                continue;
            } else {
                var[k] /= f;
            }
        }
        cout << nama << " = " << var[k] << endl;
    }''', "string"), wajib=W,
     id=("Kalkulator Pecahan Bervariabel", "Sebuah kalkulator menyimpan tiga pecahan bernama `a`, `b`, `c`, semuanya 0 pada awalnya. Seluruh hitungannya dikerjakan oleh operator class `Pecahan`, yang selalu sederhana (dibagi FPB, penyebut positif; dicetak `p/q`, atau `p` saja bila penyebutnya 1).\n\n"
         "Operator `Pecahan` yang diperlukan:\n\n"
         "- `Pecahan &operator+=`, `-=`, `*=`, `/=` (dengan `const Pecahan &`);\n- `Pecahan operator-() const` — minus uner;\n- `Pecahan &operator++()` dan `Pecahan &operator--()` — menambah / mengurangi **satu**;\n- `bool operator<`, `bool operator==`;\n- `explicit operator bool() const` — benar bila pecahan itu **bukan nol**;\n- `friend operator>>` (membaca `p/q`) dan `friend operator<<`.\n\n"
         "Baca q, lalu q perintah; `v` dan `w` adalah nama variabel:\n\n"
         "- `isi v p/q` — v menjadi p/q;\n- `tambah v p/q`, `kurang v p/q`, `kali v p/q` — `v += f`, `v -= f`, `v *= f`;\n- `bagi v p/q` — bila `!f` (pembaginya nol), cetak `Tidak bisa dibagi nol` dan v tidak berubah; selain itu `v /= f`;\n- `naik v` — `++v`; `turun v` — `--v`; `negatif v` — `v = -v`;\n- `banding v w` — cetak `<nilai v> <simbol> <nilai w>` dengan simbol `<`, `==`, atau `>`.\n\n"
         "Setiap perintah selain `banding` dan pembagian yang gagal mencetak `<v> = <nilai v>`.\n\n"
         "Contoh: `isi a 1/2`, `tambah a 1/3`, `isi b 5/6`, `banding a b`, `bagi a 0/5`, `naik b`, `negatif b` →\n\n```\na = 1/2\na = 5/6\nb = 5/6\n5/6 == 5/6\nTidak bisa dibagi nol\nb = 11/6\nb = -11/6\n```" + W_ID,
         "Baris pertama: q. Lalu q baris perintah.", "Satu baris untuk tiap perintah.", "4 ≤ q ≤ 10; pada tiap pecahan di masukan pembilang antara -9 dan 9 dan penyebut antara 1 dan 9; semua hasil antara muat di `long long`"),
     en=("A Fraction Calculator with Variables", "A calculator keeps three fractions named `a`, `b`, `c`, all 0 at the start. All its arithmetic is done by the operators of the class `Pecahan` (fraction), which is always reduced (divided by the GCD, positive denominator; printed `p/q`, or just `p` when the denominator is 1).\n\n"
         "The operators of `Pecahan` that are needed:\n\n"
         "- `Pecahan &operator+=`, `-=`, `*=`, `/=` (with a `const Pecahan &`);\n- `Pecahan operator-() const` — unary minus;\n- `Pecahan &operator++()` and `Pecahan &operator--()` — add / subtract **one**;\n- `bool operator<`, `bool operator==`;\n- `explicit operator bool() const` — true when the fraction is **not zero**;\n- a `friend operator>>` (reads `p/q`) and a `friend operator<<`.\n\n"
         "Read q, then q commands; `v` and `w` are variable names:\n\n"
         "- `isi v p/q` (set) — v becomes p/q;\n- `tambah v p/q` (add), `kurang v p/q` (subtract), `kali v p/q` (multiply) — `v += f`, `v -= f`, `v *= f`;\n- `bagi v p/q` (divide) — if `!f` (the divisor is zero), print `Tidak bisa dibagi nol` (cannot divide by zero) and v does not change; otherwise `v /= f`;\n- `naik v` (up) — `++v`; `turun v` (down) — `--v`; `negatif v` — `v = -v`;\n- `banding v w` (compare) — print `<value of v> <symbol> <value of w>` with the symbol `<`, `==` or `>`.\n\n"
         "Every command other than `banding` and a failed division prints `<v> = <value of v>`.\n\n"
         "Example: `isi a 1/2`, `tambah a 1/3`, `isi b 5/6`, `banding a b`, `bagi a 0/5`, `naik b`, `negatif b` →\n\n```\na = 1/2\na = 5/6\nb = 5/6\n5/6 == 5/6\nTidak bisa dibagi nol\nb = 11/6\nb = -11/6\n```" + W_EN,
         "First line: q. Then q command lines.", "One line per command.", "4 ≤ q ≤ 10; in every fraction of the input the numerator is between -9 and 9 and the denominator between 1 and 9; all intermediate results fit in a `long long`"),
     ar=("حاسبة كسور بمتغيرات", "حاسبة تحفظ ثلاثة كسور أسماؤها `a` و `b` و `c`، كلها 0 في البداية. كل حسابها تنجزه معاملات الصنف `Pecahan` (كسر) المبسّط دائمًا (مقسوم على القاسم المشترك الأكبر ومقامه موجب؛ يُطبع `p/q` أو `p` فقط إذا كان المقام 1).\n\n"
         "معاملات `Pecahan` المطلوبة:\n\n"
         "- `Pecahan &operator+=` و `-=` و `*=` و `/=` (مع `const Pecahan &`)؛\n- `Pecahan operator-() const` — السالب الأحادي؛\n- `Pecahan &operator++()` و `Pecahan &operator--()` — تزيد / تنقص **واحدًا**؛\n- `bool operator<` و `bool operator==`؛\n- `explicit operator bool() const` — صحيح إذا كان الكسر **غير صفر**؛\n- `friend operator>>` (تقرأ `p/q`) و `friend operator<<`.\n\n"
         "اقرأ q ثم q أمرًا؛ و `v` و `w` اسما متغيرين:\n\n"
         "- `isi v p/q` (عيّن) — يصير v مساويًا p/q؛\n- `tambah v p/q` (اجمع) و `kurang v p/q` (اطرح) و `kali v p/q` (اضرب) — `v += f` و `v -= f` و `v *= f`؛\n- `bagi v p/q` (اقسم) — إذا كان `!f` (المقسوم عليه صفر) فاطبع `Tidak bisa dibagi nol` (لا تمكن القسمة على صفر) ولا يتغير v؛ وإلا `v /= f`؛\n- `naik v` (ارفع) — `++v`؛ `turun v` (اخفض) — `--v`؛ `negatif v` — `v = -v`؛\n- `banding v w` (قارن) — اطبع `<قيمة v> <الرمز> <قيمة w>` والرمز `<` أو `==` أو `>`.\n\n"
         "كل أمر غير `banding` وغير القسمة الفاشلة يطبع `<v> = <قيمة v>`.\n\n"
         "مثال: `isi a 1/2` و `tambah a 1/3` و `isi b 5/6` و `banding a b` و `bagi a 0/5` و `naik b` و `negatif b` ←\n\n```\na = 1/2\na = 5/6\nb = 5/6\n5/6 == 5/6\nTidak bisa dibagi nol\nb = 11/6\nb = -11/6\n```" + W_AR,
         "السطر الأول: q. ثم q سطر أوامر.", "سطر لكل أمر.", "4 ≤ q ≤ 10؛ في كل كسر من المدخل البسط بين -9 و 9 والمقام بين 1 و 9؛ وكل النتائج الوسيطة تسعها `long long`"))

tulis(__file__, "PBO301", 11, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
