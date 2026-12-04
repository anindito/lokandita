#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-12.json.

PBO301 pertemuan 12 — Templates bagian 1: function template dan class template.
Konsep yang diizinkan di produksi: 21 konsep dasar, MODERN_CPP, CLASS_OBJECT,
CONSTRUCTOR_DESTRUCTOR, COPY_SEMANTICS, ENCAPSULATION, KOMPOSISI_AGREGASI,
INHERITANCE, POLYMORPHISM, ABSTRACT_CLASS, INTERFACE, OPERATOR_OVERLOAD,
TEMPLATE_FUNGSI, TEMPLATE_CLASS.

Yang BELUM diizinkan dan tidak dipakai solusi referensi: kontainer, algoritma
dan smart pointer STL (pertemuan 13) — `Pasangan`, `Tumpukan`, `Antrean`,
`LarikDinamis`, `Kamus` dibuat sendiri di atas larik biasa atau `new[]` /
`delete[]`, pengurutan dan pencarian ditulis tangan; exception (pertemuan 14)
— mengambil dari tumpukan kosong ditentukan oleh pernyataan soal (pesan atau
nilai bawaan `T()`); spesialisasi template (pertemuan 13) tidak dijadikan soal.

Yang dibuat terlihat di keluaran: satu function template menggantikan beberapa
overload; deduksi argumen lawan argumen eksplisit `f<int>(…)`; dua parameter
tipe; function template atas larik tipe apa pun (terbesar, tukar, cari, cetak,
urutkan); overload function template; parameter non-tipe (`int N`); argumen
template bawaan; class template `Pasangan<T1, T2>` dan `Tumpukan<T>` pada
`int`, `double`, `string` dan class buatan sendiri (yang lalu wajib punya
`operator<` / `operator<<`); fungsi anggota di luar badan class; fungsi anggota
yang sendirinya template; anggota `static` yang terpisah per instansiasi;
template bersarang (`Antrean<Pasangan<string, int>>`).

Persyaratan di kode mahasiswa: TEMPLATE_FUNGSI untuk soal function template;
CLASS_OBJECT dan TEMPLATE_CLASS untuk soal class template; ketiganya untuk soal
yang meminta keduanya. Pemeriksaannya hanya: ada `template <…>` di depan sebuah
fungsi / sebuah class. Apakah template itu yang benar-benar dipakai, dan dengan
tipe apa, tidak diperiksa judge. Definisi fungsi anggota di luar class template
(`template <typename T> void Tumpukan<T>::dorong(…)`) ikut terhitung
TEMPLATE_FUNGSI.

Dilewati dari silabus pertemuan 12 (tidak bisa dinilai dari keluaran): mengapa
template harus di header file dan model kompilasinya; membaca pesan galat
template; kasus "tidak terkompilasi" (deduksi yang bertentangan seperti
`terbesar(3, 2.5)`, tipe yang tidak punya operator yang diminta template).

Nilai `double` di masukan selalu bersatu angka desimal dan dicetak dengan
`cout` biasa; soal yang menghitung dengan `double` memakai kelipatan 0,5 atau
penjumlahan yang tidak mendekati batas pembulatan.

    python3 docs/soal/buat-pbo301-pertemuan-12.py
"""
from bangun import program, soal, tulis

WF = ("TEMPLATE_FUNGSI",)
WF_ID = "\n\n**Kode harus memuat function template (`template <...>` di depan sebuah fungsi)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai."
WF_EN = "\n\n**The code must contain a function template (`template <...>` in front of a function)**: correct output without it gets only half the marks."
WF_AR = "\n\n**يجب أن يحتوي الكود على قالب دالة (`template <...>` أمام دالة)**: المخرج الصحيح بدونه ينال نصف الدرجة فقط."

WK = ("CLASS_OBJECT", "TEMPLATE_CLASS")
WK_ID = "\n\n**Kode harus memuat class template (`template <...>` di depan sebuah class)**: keluaran yang benar tanpa itu hanya mendapat setengah nilai."
WK_EN = "\n\n**The code must contain a class template (`template <...>` in front of a class)**: correct output without it gets only half the marks."
WK_AR = "\n\n**يجب أن يحتوي الكود على قالب صنف (`template <...>` أمام صنف)**: المخرج الصحيح بدونه ينال نصف الدرجة فقط."

WFK = ("TEMPLATE_FUNGSI", "CLASS_OBJECT", "TEMPLATE_CLASS")
WFK_ID = "\n\n**Kode harus memuat class template dan function template (`template <...>` di depan sebuah class dan di depan sebuah fungsi)**: keluaran yang benar tanpa keduanya hanya mendapat setengah nilai."
WFK_EN = "\n\n**The code must contain a class template and a function template (`template <...>` in front of a class and in front of a function)**: correct output without both gets only half the marks."
WFK_AR = "\n\n**يجب أن يحتوي الكود على قالب صنف وقالب دالة (`template <...>` أمام صنف وأمام دالة)**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط."

# Catatan yang berulang di banyak soal.
D_ID = " Nilai `double` dicetak dengan `cout << x` biasa (tanpa `fixed` / `setprecision`), sehingga `5.0` tampil sebagai `5`."
D_EN = " A `double` is printed with plain `cout << x` (no `fixed` / `setprecision`), so `5.0` appears as `5`."
D_AR = " تُطبع قيمة `double` بـ `cout << x` العادية (بلا `fixed` / `setprecision`)، فتظهر `5.0` على شكل `5`."

P_ID = "\n\nPetunjuk: agar `main` tidak menulis hal yang sama untuk tiap tipe, bungkus bagian baca–proses–cetak dalam function template tanpa parameter fungsi, misalnya `template <typename T> void coba()`, lalu panggil `coba<int>()`, `coba<double>()` atau `coba<string>()` menurut kata tipe di masukan."
P_EN = "\n\nHint: so that `main` does not repeat the same code for every type, wrap the read–process–print part in a function template without function parameters, e.g. `template <typename T> void coba()`, and call `coba<int>()`, `coba<double>()` or `coba<string>()` according to the type word in the input."
P_AR = "\n\nتلميح: لئلا يكرر `main` الكود نفسه لكل نوع، ضع جزء القراءة والمعالجة والطباعة في قالب دالة بلا معاملات، مثل `template <typename T> void coba()`، ثم استدعِ `coba<int>()` أو `coba<double>()` أو `coba<string>()` بحسب كلمة النوع في المدخل."

B_ID = "Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil tanpa spasi"
B_EN = "The type is `int`, `double` or `string`; integers are between -50 and 99; decimals have one decimal digit and lie between -30.0 and 60.0; words are lowercase letters without spaces"
B_AR = "النوع `int` أو `double` أو `string`؛ الأعداد الصحيحة بين -50 و 99؛ الأعداد العشرية بخانة عشرية واحدة بين -30.0 و 60.0؛ والكلمات حروف صغيرة بلا فراغات"

# Pembangkit nilai menurut tipe; `setengah=True` memberi double kelipatan 0,5.
NILAI = '''KATA = ['apel', 'jeruk', 'mangga', 'salak', 'duku', 'pisang', 'nanas', 'melon', 'kelapa', 'durian', 'rambutan', 'sawo']
NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']


def nilai(t, setengah=False):
    if t == 'int':
        return str(r.randint(-50, 99))
    if t == 'double':
        if setengah:
            return '%.1f' % (r.randint(-40, 80) / 2)
        return '%.1f' % (r.randint(-300, 600) / 10)
    return r.choice(KATA)


t = ['int', 'double', 'string'][i % 3]
'''


def tiga(f: str) -> str:
    """Isi main(): baca kata tipe lalu panggil f<int>(), f<double>() atau f<string>()."""
    return f'''    string tipe;
    cin >> tipe;
    if (tipe == "int") {{
        {f}<int>();
    }} else if (tipe == "double") {{
        {f}<double>();
    }} else {{
        {f}<string>();
    }}'''


# Class buatan sendiri yang dipakai untuk menguji template (pertemuan 11: operator).
PRAJURIT = r'''
class Prajurit {
private:
    string nama;
    int kekuatan;

public:
    Prajurit() : nama(""), kekuatan(0) {
    }

    Prajurit(const string &n, int k) : nama(n), kekuatan(k) {
    }

    bool operator<(const Prajurit &lain) const {
        return kekuatan < lain.kekuatan;
    }

    friend ostream &operator<<(ostream &keluar, const Prajurit &p) {
        keluar << p.nama << "(" << p.kekuatan << ")";
        return keluar;
    }

    friend istream &operator>>(istream &masuk, Prajurit &p) {
        masuk >> p.nama >> p.kekuatan;
        return masuk;
    }
};
'''

# ============================== MUDAH SEKALI (8) ==============================

soal("terbesar-dua", "mudah_sekali", "trimmed", NILAI + "print(t, nilai(t), nilai(t))\n",
     program(r'''
template <typename T>
T terbesar(T a, T b) {
    if (a < b) {
        return b;
    }
    return a;
}''', r'''    string tipe;
    cin >> tipe;
    if (tipe == "int") {
        int a, b;
        cin >> a >> b;
        cout << terbesar(a, b) << endl;
    } else if (tipe == "double") {
        double a, b;
        cin >> a >> b;
        cout << terbesar(a, b) << endl;
    } else {
        string a, b;
        cin >> a >> b;
        cout << terbesar(a, b) << endl;
    }''', "string"), wajib=WF,
     id=("Terbesar dari Dua", "Fungsi `int terbesar(int a, int b)` hanya berlaku untuk `int`. Untuk `double` dan `string` kita harus menulis fungsi yang isinya sama persis. **Function template** menulisnya satu kali; kompiler membuat versi untuk tiap tipe yang dipakai.\n\n"
         "Tulis **satu** function template\n\n```\ntemplate <typename T>\nT terbesar(T a, T b)\n```\n\nyang mengembalikan nilai yang lebih besar menurut operator `<` (untuk `string`: urutan abjad).\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`) lalu dua nilai bertipe itu, dan cetak `terbesar(a, b)`." + D_ID + "\n\nContoh: `int 3 9` → `9`; `double 2.5 -1.0` → `2.5`; `string apel jeruk` → `jeruk`." + WF_ID,
         "Satu baris: kata tipe, lalu dua nilai.", "Satu baris: nilai yang lebih besar.", B_ID),
     en=("The Larger of Two", "The function `int terbesar(int a, int b)` works for `int` only. For `double` and `string` we would have to write functions with exactly the same body. A **function template** writes it once; the compiler makes a version for each type that is used.\n\n"
         "Write **one** function template\n\n```\ntemplate <typename T>\nT terbesar(T a, T b)\n```\n\n(`terbesar` = largest) that returns the larger value according to operator `<` (for `string`: alphabetical order).\n\n"
         "Read a type word (`int`, `double` or `string`) and then two values of that type, and print `terbesar(a, b)`." + D_EN + "\n\nExamples: `int 3 9` → `9`; `double 2.5 -1.0` → `2.5`; `string apel jeruk` → `jeruk`." + WF_EN,
         "One line: the type word, then two values.", "One line: the larger value.", B_EN),
     ar=("الأكبر من اثنين", "الدالة `int terbesar(int a, int b)` تصلح لـ `int` فقط. ولـ `double` و `string` نضطر إلى كتابة دوال جسمها مطابق تمامًا. **قالب الدالة** يكتبها مرة واحدة؛ والمترجم ينشئ نسخة لكل نوع مستعمل.\n\n"
         "اكتب قالب دالة **واحدًا**\n\n```\ntemplate <typename T>\nT terbesar(T a, T b)\n```\n\n(`terbesar` = الأكبر) يُرجع القيمة الأكبر بحسب العامل `<` (لـ `string`: الترتيب الأبجدي).\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) ثم قيمتين من ذلك النوع، واطبع `terbesar(a, b)`." + D_AR + "\n\nأمثلة: `int 3 9` ← `9`؛ `double 2.5 -1.0` ← `2.5`؛ `string apel jeruk` ← `jeruk`." + WF_AR,
         "سطر واحد: كلمة النوع ثم قيمتان.", "سطر واحد: القيمة الأكبر.", B_AR))

soal("tukar-nilai", "mudah_sekali", "trimmed", NILAI + "print(t, nilai(t), nilai(t))\n",
     program(r'''
template <typename T>
void tukar(T &a, T &b) {
    T sementara = a;
    a = b;
    b = sementara;
}

template <typename T>
void coba() {
    T a, b;
    cin >> a >> b;
    cout << "Sebelum: " << a << " " << b << endl;
    tukar(a, b);
    cout << "Sesudah: " << a << " " << b << endl;
}''', tiga("coba"), "string"), wajib=WF,
     id=("Tukar Dua Nilai", "Tulis function template\n\n```\ntemplate <typename T>\nvoid tukar(T &a, T &b)\n```\n\nyang menukar isi dua variabel bertipe sama (jangan memakai `std::swap`). Di dalam fungsi, variabel sementaranya bertipe `T`.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`) dan dua nilai. Cetak `Sebelum: <a> <b>`, panggil `tukar(a, b)`, lalu cetak `Sesudah: <a> <b>`." + D_ID + "\n\nUntuk `string kiri kanan`:\n\n```\nSebelum: kiri kanan\nSesudah: kanan kiri\n```" + P_ID + WF_ID,
         "Satu baris: kata tipe, lalu dua nilai.", "Dua baris seperti contoh.", B_ID),
     en=("Swap Two Values", "Write a function template\n\n```\ntemplate <typename T>\nvoid tukar(T &a, T &b)\n```\n\n(`tukar` = swap) that exchanges the contents of two variables of the same type (do not use `std::swap`). Inside the function the temporary variable has type `T`.\n\n"
         "Read a type word (`int`, `double` or `string`) and two values. Print `Sebelum: <a> <b>` (before), call `tukar(a, b)`, then print `Sesudah: <a> <b>` (after)." + D_EN + "\n\nFor `string kiri kanan`:\n\n```\nSebelum: kiri kanan\nSesudah: kanan kiri\n```" + P_EN + WF_EN,
         "One line: the type word, then two values.", "Two lines as in the example.", B_EN),
     ar=("تبديل قيمتين", "اكتب قالب دالة\n\n```\ntemplate <typename T>\nvoid tukar(T &a, T &b)\n```\n\n(`tukar` = بدِّل) يبدّل محتوى متغيرين من النوع نفسه (لا تستعمل `std::swap`). المتغير المؤقت داخل الدالة من النوع `T`.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) وقيمتين. اطبع `Sebelum: <a> <b>` (قبل)، ثم استدعِ `tukar(a, b)`، ثم اطبع `Sesudah: <a> <b>` (بعد)." + D_AR + "\n\nعند `string kiri kanan`:\n\n```\nSebelum: kiri kanan\nSesudah: kanan kiri\n```" + P_AR + WF_AR,
         "سطر واحد: كلمة النوع ثم قيمتان.", "سطران كما في المثال.", B_AR))

soal("cetak-berulang", "mudah_sekali", "trimmed", NILAI + "print(t, nilai(t), 1 if i == 3 else r.randint(2, 6))\n",
     program(r'''
template <typename T>
void cetakUlang(const T &x, int n) {
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << " ";
        }
        cout << x;
    }
    cout << endl;
}''', r'''    string tipe;
    int n;
    cin >> tipe;
    if (tipe == "int") {
        int x;
        cin >> x >> n;
        cetakUlang(x, n);
    } else if (tipe == "double") {
        double x;
        cin >> x >> n;
        cetakUlang(x, n);
    } else {
        string x;
        cin >> x >> n;
        cetakUlang(x, n);
    }''', "string"), wajib=WF,
     id=("Cetak Berulang", "Sebuah function template boleh punya parameter biasa di samping parameter bertipe `T`.\n\n"
         "Tulis function template\n\n```\ntemplate <typename T>\nvoid cetakUlang(const T &x, int n)\n```\n\nyang mencetak `x` sebanyak `n` kali dalam satu baris, dipisahkan satu spasi.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), sebuah nilai bertipe itu, dan n; lalu panggil `cetakUlang`." + D_ID + "\n\nContoh: `string hai 3` → `hai hai hai`; `int 7 2` → `7 7`; `double 1.5 1` → `1.5`." + WF_ID,
         "Satu baris: kata tipe, nilai, dan n.", "Satu baris: nilai itu n kali.", B_ID + "; 1 ≤ n ≤ 6"),
     en=("Print Repeatedly", "A function template may have ordinary parameters next to parameters of type `T`.\n\n"
         "Write a function template\n\n```\ntemplate <typename T>\nvoid cetakUlang(const T &x, int n)\n```\n\n(`cetakUlang` = print repeatedly) that prints `x` `n` times on one line, separated by one space.\n\n"
         "Read a type word (`int`, `double` or `string`), a value of that type and n; then call `cetakUlang`." + D_EN + "\n\nExamples: `string hai 3` → `hai hai hai`; `int 7 2` → `7 7`; `double 1.5 1` → `1.5`." + WF_EN,
         "One line: the type word, the value and n.", "One line: the value n times.", B_EN + "; 1 ≤ n ≤ 6"),
     ar=("طباعة متكررة", "يجوز أن يكون لقالب الدالة معاملات عادية إلى جانب المعاملات من النوع `T`.\n\n"
         "اكتب قالب دالة\n\n```\ntemplate <typename T>\nvoid cetakUlang(const T &x, int n)\n```\n\n(`cetakUlang` = اطبع مكررًا) يطبع `x` عدد `n` من المرات في سطر واحد تفصل بينها مسافة واحدة.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) وقيمة من ذلك النوع و n؛ ثم استدعِ `cetakUlang`." + D_AR + "\n\nأمثلة: `string hai 3` ← `hai hai hai`؛ `int 7 2` ← `7 7`؛ `double 1.5 1` ← `1.5`." + WF_AR,
         "سطر واحد: كلمة النوع والقيمة و n.", "سطر واحد: القيمة n مرة.", B_AR + "؛ 1 ≤ n ≤ 6"))

soal("kotak-sederhana", "mudah_sekali", "trimmed", NILAI + "print(t, nilai(t), nilai(t))\n",
     program(r'''
template <typename T>
class Kotak {
private:
    T isi;

public:
    Kotak(const T &awal) : isi(awal) {
    }

    T ambil() const {
        return isi;
    }

    void ganti(const T &baru) {
        isi = baru;
    }
};

template <typename T>
void coba() {
    T a, b;
    cin >> a >> b;
    Kotak<T> kotak(a);
    cout << "Isi awal: " << kotak.ambil() << endl;
    kotak.ganti(b);
    cout << "Isi baru: " << kotak.ambil() << endl;
}''', tiga("coba"), "string"), wajib=WK,
     id=("Kotak Serbaguna", "**Class template** adalah cetakan class: `Kotak<int>` menyimpan sebuah `int`, `Kotak<string>` menyimpan sebuah `string`, padahal class-nya ditulis satu kali.\n\n"
         "Buat class template\n\n```\ntemplate <typename T>\nclass Kotak\n```\n\ndengan atribut privat `T isi`, konstruktor `Kotak(const T &awal)`, `T ambil() const`, dan `void ganti(const T &baru)`.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`) dan dua nilai a dan b. Buat `Kotak<tipe>` berisi a dan cetak `Isi awal: <ambil()>`; panggil `ganti(b)` dan cetak `Isi baru: <ambil()>`. Berbeda dengan function template, tipe pada class template ditulis terang: `Kotak<int> kotak(a);`." + D_ID + "\n\nUntuk `int 4 -7`:\n\n```\nIsi awal: 4\nIsi baru: -7\n```" + P_ID + WK_ID,
         "Satu baris: kata tipe, lalu dua nilai.", "Dua baris seperti contoh.", B_ID),
     en=("An All-Purpose Box", "A **class template** is a mould for classes: `Kotak<int>` holds an `int`, `Kotak<string>` holds a `string`, although the class is written once.\n\n"
         "Make a class template\n\n```\ntemplate <typename T>\nclass Kotak\n```\n\n(`Kotak` = box) with a private attribute `T isi` (content), a constructor `Kotak(const T &awal)`, `T ambil() const` (get) and `void ganti(const T &baru)` (replace).\n\n"
         "Read a type word (`int`, `double` or `string`) and two values a and b. Create a `Kotak<type>` holding a and print `Isi awal: <ambil()>`; call `ganti(b)` and print `Isi baru: <ambil()>`. Unlike a function template, the type of a class template is written out: `Kotak<int> kotak(a);`." + D_EN + "\n\nFor `int 4 -7`:\n\n```\nIsi awal: 4\nIsi baru: -7\n```" + P_EN + WK_EN,
         "One line: the type word, then two values.", "Two lines as in the example.", B_EN),
     ar=("صندوق لكل الأنواع", "**قالب الصنف** قالبٌ لصنع الأصناف: `Kotak<int>` يحفظ `int` و `Kotak<string>` يحفظ `string` مع أن الصنف مكتوب مرة واحدة.\n\n"
         "أنشئ قالب صنف\n\n```\ntemplate <typename T>\nclass Kotak\n```\n\n(`Kotak` = صندوق) فيه الخاصية الخاصة `T isi` (المحتوى) والباني `Kotak(const T &awal)` و `T ambil() const` (خذ) و `void ganti(const T &baru)` (استبدل).\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) وقيمتين a و b. أنشئ `Kotak<النوع>` يحوي a واطبع `Isi awal: <ambil()>`؛ ثم استدعِ `ganti(b)` واطبع `Isi baru: <ambil()>`. بخلاف قالب الدالة، يُكتب نوع قالب الصنف صريحًا: `Kotak<int> kotak(a);`." + D_AR + "\n\nعند `int 4 -7`:\n\n```\nIsi awal: 4\nIsi baru: -7\n```" + P_AR + WK_AR,
         "سطر واحد: كلمة النوع ثم قيمتان.", "سطران كما في المثال.", B_AR))

soal("deduksi-atau-eksplisit", "mudah_sekali", "trimmed",
     "print(r.randint(1, 20), '%d.%d' % (r.randint(0, 20), r.randint(1, 9)), '%d.%d' % (r.randint(0, 20), r.randint(1, 9)))\n",
     program(r'''
template <typename T>
T jumlah(T a, T b) {
    return a + b;
}''', r'''    int n;
    double a, b;
    cin >> n >> a >> b;
    cout << "Deduksi: " << jumlah(a, b) << endl;
    cout << "Eksplisit int: " << jumlah<int>(a, b) << endl;
    cout << "Campuran: " << jumlah<double>(n, a) << endl;''', "string"), wajib=WF,
     id=("Deduksi atau Eksplisit", "Saat `jumlah(a, b)` dipanggil, kompiler **menebak** `T` dari tipe argumennya (*template argument deduction*). Kita juga boleh **menentukannya sendiri**: `jumlah<int>(a, b)`; argumen lalu dikonversi ke tipe itu.\n\n"
         "Tulis function template\n\n```\ntemplate <typename T>\nT jumlah(T a, T b)\n```\n\nyang mengembalikan `a + b`.\n\n"
         "Baca sebuah `int` n dan dua `double` a dan b, lalu cetak tiga baris:\n\n- `Deduksi: ` diikuti `jumlah(a, b)` — `T` ditebak sebagai `double`;\n- `Eksplisit int: ` diikuti `jumlah<int>(a, b)` — a dan b masing-masing dipotong menjadi `int` **sebelum** dijumlahkan;\n- `Campuran: ` diikuti `jumlah<double>(n, a)` — `jumlah(n, a)` tanpa `<double>` tidak terkompilasi, karena kompiler tidak bisa memilih antara `int` dan `double`.\n\n" + D_ID.strip() + "\n\nUntuk `3 2.5 3.7`:\n\n```\nDeduksi: 6.2\nEksplisit int: 5\nCampuran: 5.5\n```" + WF_ID,
         "Satu baris: n, a, dan b.", "Tiga baris seperti contoh.", "1 ≤ n ≤ 20; a dan b bersatu angka desimal, antara 0.1 dan 20.9"),
     en=("Deduced or Explicit", "When `jumlah(a, b)` is called, the compiler **works out** `T` from the types of the arguments (*template argument deduction*). We may also **state it ourselves**: `jumlah<int>(a, b)`; the arguments are then converted to that type.\n\n"
         "Write a function template\n\n```\ntemplate <typename T>\nT jumlah(T a, T b)\n```\n\n(`jumlah` = sum) that returns `a + b`.\n\n"
         "Read an `int` n and two `double`s a and b, then print three lines:\n\n- `Deduksi: ` followed by `jumlah(a, b)` — `T` is deduced as `double`;\n- `Eksplisit int: ` followed by `jumlah<int>(a, b)` — a and b are each truncated to `int` **before** they are added;\n- `Campuran: ` (mixed) followed by `jumlah<double>(n, a)` — `jumlah(n, a)` without `<double>` does not compile, because the compiler cannot choose between `int` and `double`.\n\n" + D_EN.strip() + "\n\nFor `3 2.5 3.7`:\n\n```\nDeduksi: 6.2\nEksplisit int: 5\nCampuran: 5.5\n```" + WF_EN,
         "One line: n, a and b.", "Three lines as in the example.", "1 ≤ n ≤ 20; a and b have one decimal digit and lie between 0.1 and 20.9"),
     ar=("استنتاج أم تصريح", "عند استدعاء `jumlah(a, b)` **يستنتج** المترجم `T` من أنواع الوسائط (*template argument deduction*). ويجوز أن **نحدده نحن**: `jumlah<int>(a, b)`؛ فتُحوَّل الوسائط إلى ذلك النوع.\n\n"
         "اكتب قالب دالة\n\n```\ntemplate <typename T>\nT jumlah(T a, T b)\n```\n\n(`jumlah` = المجموع) يُرجع `a + b`.\n\n"
         "اقرأ `int` n وعددين `double` a و b، ثم اطبع ثلاثة أسطر:\n\n- `Deduksi: ` يليه `jumlah(a, b)` — يُستنتج `T` على أنه `double`؛\n- `Eksplisit int: ` يليه `jumlah<int>(a, b)` — يُقتطع كلٌّ من a و b إلى `int` **قبل** الجمع؛\n- `Campuran: ` (مختلط) يليه `jumlah<double>(n, a)` — و `jumlah(n, a)` بلا `<double>` لا تُترجَم لأن المترجم لا يستطيع الاختيار بين `int` و `double`.\n\n" + D_AR.strip() + "\n\nعند `3 2.5 3.7`:\n\n```\nDeduksi: 6.2\nEksplisit int: 5\nCampuran: 5.5\n```" + WF_AR,
         "سطر واحد: n و a و b.", "ثلاثة أسطر كما في المثال.", "1 ≤ n ≤ 20؛ a و b بخانة عشرية واحدة بين 0.1 و 20.9"))

soal("pasangan-sederhana", "mudah_sekali", "trimmed",
     "NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']\nprint(r.choice(NAMA), r.randint(17, 25), '%d.%d' % (r.randint(150, 189), r.randint(1, 9)))\n",
     program(r'''
template <typename T1, typename T2>
class Pasangan {
private:
    T1 satu;
    T2 dua;

public:
    Pasangan(const T1 &a, const T2 &b) : satu(a), dua(b) {
    }

    T1 pertama() const {
        return satu;
    }

    T2 kedua() const {
        return dua;
    }

    void cetak() const {
        cout << "(" << satu << ", " << dua << ")" << endl;
    }
};''', r'''    string nama;
    int umur;
    double tinggi;
    cin >> nama >> umur >> tinggi;
    Pasangan<string, int> a(nama, umur);
    Pasangan<string, double> b(nama, tinggi);
    Pasangan<int, double> c(a.kedua(), b.kedua());
    a.cetak();
    b.cetak();
    c.cetak();''', "string"), wajib=WK,
     id=("Pasangan Dua Tipe", "Sebuah template boleh punya lebih dari satu parameter tipe. `Pasangan<T1, T2>` menyimpan dua nilai yang tipenya boleh berbeda.\n\n"
         "Buat class template\n\n```\ntemplate <typename T1, typename T2>\nclass Pasangan\n```\n\ndengan dua atribut privat (bertipe `T1` dan `T2`), konstruktor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const`, `T2 kedua() const`, dan `void cetak() const` yang mencetak `(<pertama>, <kedua>)` diikuti ganti baris.\n\n"
         "Baca nama (satu kata), umur (`int`), dan tinggi badan (`double`). Buat `Pasangan<string, int> a(nama, umur)`, `Pasangan<string, double> b(nama, tinggi)`, dan `Pasangan<int, double> c(a.kedua(), b.kedua())`; lalu panggil `cetak()` pada a, b, dan c.\n\nUntuk `Budi 20 165.5`:\n\n```\n(Budi, 20)\n(Budi, 165.5)\n(20, 165.5)\n```" + WK_ID,
         "Satu baris: nama, umur, dan tinggi.", "Tiga baris seperti contoh.", "Nama satu kata; umur 17 sampai 25; tinggi bersatu angka desimal (bukan 0), antara 150.1 dan 189.9"),
     en=("A Pair of Two Types", "A template may have more than one type parameter. `Pasangan<T1, T2>` (pair) holds two values whose types may differ.\n\n"
         "Make a class template\n\n```\ntemplate <typename T1, typename T2>\nclass Pasangan\n```\n\nwith two private attributes (of types `T1` and `T2`), a constructor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const` (first), `T2 kedua() const` (second) and `void cetak() const` (print) that prints `(<first>, <second>)` followed by a newline.\n\n"
         "Read a name (one word), an age (`int`) and a height (`double`). Create `Pasangan<string, int> a(nama, umur)`, `Pasangan<string, double> b(nama, tinggi)` and `Pasangan<int, double> c(a.kedua(), b.kedua())`; then call `cetak()` on a, b and c.\n\nFor `Budi 20 165.5`:\n\n```\n(Budi, 20)\n(Budi, 165.5)\n(20, 165.5)\n```" + WK_EN,
         "One line: name, age and height.", "Three lines as in the example.", "The name is one word; the age is 17 to 25; the height has one (non-zero) decimal digit and lies between 150.1 and 189.9"),
     ar=("زوج من نوعين", "يجوز أن يكون للقالب أكثر من معامل نوع. `Pasangan<T1, T2>` (زوج) يحفظ قيمتين قد يختلف نوعاهما.\n\n"
         "أنشئ قالب صنف\n\n```\ntemplate <typename T1, typename T2>\nclass Pasangan\n```\n\nفيه خاصيتان خاصتان (من النوعين `T1` و `T2`) والباني `Pasangan(const T1 &a, const T2 &b)` و `T1 pertama() const` (الأول) و `T2 kedua() const` (الثاني) و `void cetak() const` (اطبع) التي تطبع `(<الأول>, <الثاني>)` يليها سطر جديد.\n\n"
         "اقرأ اسمًا (كلمة واحدة) وعمرًا (`int`) وطولًا (`double`). أنشئ `Pasangan<string, int> a(nama, umur)` و `Pasangan<string, double> b(nama, tinggi)` و `Pasangan<int, double> c(a.kedua(), b.kedua())`؛ ثم استدعِ `cetak()` على a و b و c.\n\nعند `Budi 20 165.5`:\n\n```\n(Budi, 20)\n(Budi, 165.5)\n(20, 165.5)\n```" + WK_AR,
         "سطر واحد: الاسم والعمر والطول.", "ثلاثة أسطر كما في المثال.", "الاسم كلمة واحدة؛ العمر من 17 إلى 25؛ والطول بخانة عشرية واحدة (غير صفر) بين 150.1 و 189.9"))

soal("gandakan-satu-template", "mudah_sekali", "trimmed", NILAI + "print(t, nilai(t))\n",
     program(r'''
template <typename T>
T gandakan(const T &x) {
    return x + x;
}''', r'''    string tipe;
    cin >> tipe;
    if (tipe == "int") {
        int x;
        cin >> x;
        cout << gandakan(x) << endl;
    } else if (tipe == "double") {
        double x;
        cin >> x;
        cout << gandakan(x) << endl;
    } else {
        string x;
        cin >> x;
        cout << gandakan(x) << endl;
    }''', "string"), wajib=WF,
     id=("Tiga Overload Menjadi Satu", "Seorang programmer menulis tiga fungsi overload yang isinya sama:\n\n```\nint gandakan(int x) { return x + x; }\ndouble gandakan(double x) { return x + x; }\nstring gandakan(string x) { return x + x; }\n```\n\n"
         "Ganti ketiganya dengan **satu** function template `template <typename T> T gandakan(const T &x)` yang mengembalikan `x + x`. Template ini berlaku untuk tipe apa pun yang punya operator `+`: untuk bilangan hasilnya dua kali lipat, untuk `string` hasilnya kata itu ditulis dua kali.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`) dan satu nilai; cetak `gandakan(x)`." + D_ID + "\n\nContoh: `int 7` → `14`; `double 1.2` → `2.4`; `string ab` → `abab`." + WF_ID,
         "Satu baris: kata tipe dan satu nilai.", "Satu baris: hasil `gandakan`.", B_ID),
     en=("Three Overloads Become One", "A programmer wrote three overloaded functions with the same body:\n\n```\nint gandakan(int x) { return x + x; }\ndouble gandakan(double x) { return x + x; }\nstring gandakan(string x) { return x + x; }\n```\n\n"
         "Replace all three by **one** function template `template <typename T> T gandakan(const T &x)` (`gandakan` = double it) that returns `x + x`. The template works for every type that has operator `+`: for numbers the result is twice the value, for `string` it is the word written twice.\n\n"
         "Read a type word (`int`, `double` or `string`) and one value; print `gandakan(x)`." + D_EN + "\n\nExamples: `int 7` → `14`; `double 1.2` → `2.4`; `string ab` → `abab`." + WF_EN,
         "One line: the type word and one value.", "One line: the result of `gandakan`.", B_EN),
     ar=("ثلاث دوال محمَّلة تصير واحدة", "كتب مبرمج ثلاث دوال محمَّلة (overload) جسمها واحد:\n\n```\nint gandakan(int x) { return x + x; }\ndouble gandakan(double x) { return x + x; }\nstring gandakan(string x) { return x + x; }\n```\n\n"
         "استبدل بالثلاث قالب دالة **واحدًا** `template <typename T> T gandakan(const T &x)` (`gandakan` = ضاعِف) يُرجع `x + x`. القالب يصلح لكل نوع له العامل `+`: للأعداد تكون النتيجة ضعف القيمة، ولـ `string` تكون الكلمة مكتوبة مرتين.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) وقيمة واحدة؛ واطبع `gandakan(x)`." + D_AR + "\n\nأمثلة: `int 7` ← `14`؛ `double 1.2` ← `2.4`؛ `string ab` ← `abab`." + WF_AR,
         "سطر واحد: كلمة النوع وقيمة واحدة.", "سطر واحد: نتيجة `gandakan`.", B_AR))

soal("banding-dua-nilai", "mudah_sekali", "trimmed", NILAI + "a = nilai(t)\nb = a if i in (3, 4, 5) else nilai(t)\nprint(t, a, b)\n",
     program(r'''
template <typename T>
int banding(const T &a, const T &b) {
    if (a < b) {
        return -1;
    }
    if (b < a) {
        return 1;
    }
    return 0;
}

template <typename T>
void coba() {
    T a, b;
    cin >> a >> b;
    int hasil = banding(a, b);
    string tanda = "=";
    if (hasil < 0) {
        tanda = "<";
    } else if (hasil > 0) {
        tanda = ">";
    }
    cout << a << " " << tanda << " " << b << endl;
}''', tiga("coba"), "string"), wajib=WF,
     id=("Banding Dua Nilai", "Tulis function template\n\n```\ntemplate <typename T>\nint banding(const T &a, const T &b)\n```\n\nyang mengembalikan -1 bila a lebih kecil dari b, 1 bila a lebih besar, dan 0 bila sama. Di dalamnya pakailah **hanya operator `<`**: dengan begitu template ini berlaku untuk setiap tipe yang punya `<`.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`) dan dua nilai, lalu cetak `<a> < <b>`, `<a> > <b>`, atau `<a> = <b>` menurut hasil `banding(a, b)`. Kata dibandingkan menurut abjad." + D_ID + "\n\nContoh: `int 3 9` → `3 < 9`; `string salak apel` → `salak > apel`; `double 2.5 2.5` → `2.5 = 2.5`." + P_ID + WF_ID,
         "Satu baris: kata tipe, lalu dua nilai.", "Satu baris seperti contoh.", B_ID),
     en=("Compare Two Values", "Write a function template\n\n```\ntemplate <typename T>\nint banding(const T &a, const T &b)\n```\n\n(`banding` = compare) that returns -1 if a is smaller than b, 1 if a is larger, and 0 if they are equal. Inside it use **operator `<` only**: that way the template works for every type that has `<`.\n\n"
         "Read a type word (`int`, `double` or `string`) and two values, then print `<a> < <b>`, `<a> > <b>` or `<a> = <b>` according to the result of `banding(a, b)`. Words are compared alphabetically." + D_EN + "\n\nExamples: `int 3 9` → `3 < 9`; `string salak apel` → `salak > apel`; `double 2.5 2.5` → `2.5 = 2.5`." + P_EN + WF_EN,
         "One line: the type word, then two values.", "One line as in the examples.", B_EN),
     ar=("مقارنة قيمتين", "اكتب قالب دالة\n\n```\ntemplate <typename T>\nint banding(const T &a, const T &b)\n```\n\n(`banding` = قارن) يُرجع -1 إذا كان a أصغر من b، و 1 إذا كان أكبر، و 0 إذا تساويا. استعمل داخله **العامل `<` فقط**: بذلك يصلح القالب لكل نوع له `<`.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) وقيمتين، ثم اطبع `<a> < <b>` أو `<a> > <b>` أو `<a> = <b>` بحسب نتيجة `banding(a, b)`. تُقارن الكلمات أبجديًا." + D_AR + "\n\nأمثلة: `int 3 9` ← `3 < 9`؛ `string salak apel` ← `salak > apel`؛ `double 2.5 2.5` ← `2.5 = 2.5`." + P_AR + WF_AR,
         "سطر واحد: كلمة النوع ثم قيمتان.", "سطر واحد كما في الأمثلة.", B_AR))

# ================================= MUDAH (8) =================================

soal("terbesar-overload", "mudah", "trimmed",
     NILAI + "n = {0: 2, 1: 3, 2: 5, 3: 2, 4: 3}.get(i, r.randint(4, 6))\nprint(t, n)\nprint(' '.join(nilai(t) for _ in range(n)))\n",
     program(r'''
template <typename T>
T terbesar(T a, T b) {
    if (a < b) {
        return b;
    }
    return a;
}

template <typename T>
T terbesar(T a, T b, T c) {
    return terbesar(terbesar(a, b), c);
}

template <typename T>
T terbesar(const T data[], int n) {
    T hasil = data[0];
    for (int k = 1; k < n; k++) {
        hasil = terbesar(hasil, data[k]);
    }
    return hasil;
}

template <typename T>
void coba() {
    int n;
    cin >> n;
    T data[6];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    if (n == 2) {
        cout << "dua: " << terbesar(data[0], data[1]) << endl;
    } else if (n == 3) {
        cout << "tiga: " << terbesar(data[0], data[1], data[2]) << endl;
    } else {
        cout << "larik: " << terbesar(data, n) << endl;
    }
}''', tiga("coba"), "string"), wajib=WF,
     id=("Overload Function Template", "Function template boleh di-overload seperti fungsi biasa. Tulis tiga function template bernama sama:\n\n"
         "- `template <typename T> T terbesar(T a, T b)` — terbesar dari dua nilai;\n- `template <typename T> T terbesar(T a, T b, T c)` — terbesar dari tiga nilai; panggil versi dua nilai di dalamnya;\n- `template <typename T> T terbesar(const T data[], int n)` — terbesar dari larik berisi n nilai.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`) dan n, lalu n nilai. Bila n = 2 panggil versi pertama dan cetak `dua: <hasil>`; bila n = 3 panggil versi kedua dan cetak `tiga: <hasil>`; selain itu simpan di larik, panggil versi ketiga dan cetak `larik: <hasil>`. Kompiler memilih versinya dari banyak dan bentuk argumen." + D_ID + "\n\n"
         "Contoh: `int 2` lalu `4 9` → `dua: 9`; `string 3` lalu `salak apel jeruk` → `tiga: salak`; `double 4` lalu `1.5 -2.0 7.5 3.0` → `larik: 7.5`." + P_ID + WF_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai.", "Satu baris seperti contoh.", B_ID + "; 2 ≤ n ≤ 6"),
     en=("Overloading a Function Template", "Function templates can be overloaded like ordinary functions. Write three function templates with the same name:\n\n"
         "- `template <typename T> T terbesar(T a, T b)` — the largest of two values;\n- `template <typename T> T terbesar(T a, T b, T c)` — the largest of three values; call the two-value version inside it;\n- `template <typename T> T terbesar(const T data[], int n)` — the largest of an array of n values.\n\n"
         "Read a type word (`int`, `double` or `string`) and n, then n values. If n = 2 call the first version and print `dua: <result>` (two); if n = 3 call the second and print `tiga: <result>` (three); otherwise store them in an array, call the third and print `larik: <result>` (array). The compiler picks the version from the number and shape of the arguments." + D_EN + "\n\n"
         "Examples: `int 2` then `4 9` → `dua: 9`; `string 3` then `salak apel jeruk` → `tiga: salak`; `double 4` then `1.5 -2.0 7.5 3.0` → `larik: 7.5`." + P_EN + WF_EN,
         "First line: the type word and n. Second line: n values.", "One line as in the examples.", B_EN + "; 2 ≤ n ≤ 6"),
     ar=("تحميل قالب الدالة", "يجوز تحميل (overload) قوالب الدوال كالدوال العادية. اكتب ثلاثة قوالب دوال بالاسم نفسه:\n\n"
         "- `template <typename T> T terbesar(T a, T b)` — الأكبر من قيمتين؛\n- `template <typename T> T terbesar(T a, T b, T c)` — الأكبر من ثلاث قيم؛ واستدعِ نسخة القيمتين داخلها؛\n- `template <typename T> T terbesar(const T data[], int n)` — الأكبر في مصفوفة من n قيمة.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n ثم n قيمة. إذا كان n = 2 فاستدعِ النسخة الأولى واطبع `dua: <النتيجة>` (اثنان)؛ وإذا كان n = 3 فاستدعِ الثانية واطبع `tiga: <النتيجة>` (ثلاثة)؛ وإلا فاحفظها في مصفوفة واستدعِ الثالثة واطبع `larik: <النتيجة>` (مصفوفة). المترجم يختار النسخة من عدد الوسائط وشكلها." + D_AR + "\n\n"
         "أمثلة: `int 2` ثم `4 9` ← `dua: 9`؛ `string 3` ثم `salak apel jeruk` ← `tiga: salak`؛ `double 4` ثم `1.5 -2.0 7.5 3.0` ← `larik: 7.5`." + P_AR + WF_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة.", "سطر واحد كما في الأمثلة.", B_AR + "؛ 2 ≤ n ≤ 6"))

soal("balik-larik", "mudah", "trimmed",
     NILAI + "n = 1 if i == 3 else r.randint(2, 8)\nprint(t, n)\nprint(' '.join(nilai(t) for _ in range(n)))\n",
     program(r'''
template <typename T>
void tukar(T &a, T &b) {
    T sementara = a;
    a = b;
    b = sementara;
}

template <typename T>
void cetakLarik(const T data[], int n) {
    cout << "[";
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << ", ";
        }
        cout << data[k];
    }
    cout << "]" << endl;
}

template <typename T>
void balik(T data[], int n) {
    for (int k = 0; k < n / 2; k++) {
        tukar(data[k], data[n - 1 - k]);
    }
}

template <typename T>
void coba() {
    int n;
    cin >> n;
    T data[8];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    cetakLarik(data, n);
    balik(data, n);
    cetakLarik(data, n);
}''', tiga("coba"), "string"), wajib=WF,
     id=("Balik Larik Tipe Apa Pun", "Tulis tiga function template yang bekerja pada larik bertipe apa pun:\n\n"
         "- `template <typename T> void tukar(T &a, T &b)` — menukar dua nilai;\n- `template <typename T> void cetakLarik(const T data[], int n)` — mencetak `[a, b, c]` (dipisahkan koma dan spasi) diikuti ganti baris;\n- `template <typename T> void balik(T data[], int n)` — membalik urutan isi larik **di tempat**, dengan memanggil `tukar`.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai. Cetak lariknya, balik, lalu cetak lagi. Jangan memakai `std::swap` maupun `std::reverse`." + D_ID + "\n\nUntuk `string 3` lalu `apel duku salak`:\n\n```\n[apel, duku, salak]\n[salak, duku, apel]\n```" + P_ID + WF_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai.", "Dua baris: larik sebelum dan sesudah dibalik.", B_ID + "; 1 ≤ n ≤ 8"),
     en=("Reverse an Array of Any Type", "Write three function templates that work on an array of any type:\n\n"
         "- `template <typename T> void tukar(T &a, T &b)` — swaps two values;\n- `template <typename T> void cetakLarik(const T data[], int n)` — prints `[a, b, c]` (separated by a comma and a space) followed by a newline;\n- `template <typename T> void balik(T data[], int n)` — reverses the order of the array **in place**, by calling `tukar`.\n\n"
         "Read a type word (`int`, `double` or `string`), n and n values. Print the array, reverse it, and print it again. Use neither `std::swap` nor `std::reverse`." + D_EN + "\n\nFor `string 3` then `apel duku salak`:\n\n```\n[apel, duku, salak]\n[salak, duku, apel]\n```" + P_EN + WF_EN,
         "First line: the type word and n. Second line: n values.", "Two lines: the array before and after reversing.", B_EN + "; 1 ≤ n ≤ 8"),
     ar=("عكس مصفوفة من أي نوع", "اكتب ثلاثة قوالب دوال تعمل على مصفوفة من أي نوع:\n\n"
         "- `template <typename T> void tukar(T &a, T &b)` — تبدّل قيمتين؛\n- `template <typename T> void cetakLarik(const T data[], int n)` — تطبع `[a, b, c]` (تفصل بينها فاصلة ومسافة) يليها سطر جديد؛\n- `template <typename T> void balik(T data[], int n)` — تعكس ترتيب المصفوفة **في مكانها** باستدعاء `tukar`.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n و n قيمة. اطبع المصفوفة ثم اعكسها ثم اطبعها ثانية. لا تستعمل `std::swap` ولا `std::reverse`." + D_AR + "\n\nعند `string 3` ثم `apel duku salak`:\n\n```\n[apel, duku, salak]\n[salak, duku, apel]\n```" + P_AR + WF_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة.", "سطران: المصفوفة قبل العكس وبعده.", B_AR + "؛ 1 ≤ n ≤ 8"))

soal("cari-di-larik", "mudah", "trimmed",
     NILAI + "n = 1 if i == 4 else r.randint(3, 8)\ndata = [nilai(t) for _ in range(n)]\nprint(t, n)\nprint(' '.join(data))\nq = r.randint(2, 4)\nprint(q)\nfor k in range(q):\n    print(r.choice(data) if k % 2 == 0 else nilai(t))\n",
     program(r'''
template <typename T>
int cari(const T data[], int n, const T &x) {
    for (int k = 0; k < n; k++) {
        if (data[k] == x) {
            return k;
        }
    }
    return -1;
}

template <typename T>
void coba() {
    int n, q;
    cin >> n;
    T data[8];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    cin >> q;
    for (int k = 0; k < q; k++) {
        T x;
        cin >> x;
        int di = cari(data, n, x);
        if (di >= 0) {
            cout << x << ": indeks " << di << endl;
        } else {
            cout << x << ": tidak ada" << endl;
        }
    }
}''', tiga("coba"), "string"), wajib=WF,
     id=("Cari di Larik", "Tulis function template\n\n```\ntemplate <typename T>\nint cari(const T data[], int n, const T &x)\n```\n\nyang mengembalikan indeks **pertama** tempat `x` berada di larik (mulai dari 0), atau -1 bila tidak ada. Template ini berlaku untuk setiap tipe yang punya operator `==`.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai. Lalu baca q dan q nilai yang dicari. Untuk tiap nilai cetak `<x>: indeks <k>` atau `<x>: tidak ada`." + D_ID + "\n\nUntuk `int 4`, `5 8 5 2`, lalu dicari `5`, `7`, `2`:\n\n```\n5: indeks 0\n7: tidak ada\n2: indeks 3\n```" + P_ID + WF_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai. Baris ketiga: q. Lalu q baris, masing-masing satu nilai.", "q baris seperti contoh.", B_ID + "; 1 ≤ n ≤ 8; 1 ≤ q ≤ 4"),
     en=("Search in an Array", "Write a function template\n\n```\ntemplate <typename T>\nint cari(const T data[], int n, const T &x)\n```\n\n(`cari` = search) that returns the **first** index at which `x` occurs in the array (starting from 0), or -1 if it does not occur. The template works for every type that has operator `==`.\n\n"
         "Read a type word (`int`, `double` or `string`), n and n values. Then read q and q values to look for. For each value print `<x>: indeks <k>` or `<x>: tidak ada` (not there)." + D_EN + "\n\nFor `int 4`, `5 8 5 2`, then looking for `5`, `7`, `2`:\n\n```\n5: indeks 0\n7: tidak ada\n2: indeks 3\n```" + P_EN + WF_EN,
         "First line: the type word and n. Second line: n values. Third line: q. Then q lines with one value each.", "q lines as in the example.", B_EN + "; 1 ≤ n ≤ 8; 1 ≤ q ≤ 4"),
     ar=("البحث في مصفوفة", "اكتب قالب دالة\n\n```\ntemplate <typename T>\nint cari(const T data[], int n, const T &x)\n```\n\n(`cari` = ابحث) يُرجع **أول** فهرس يوجد عنده `x` في المصفوفة (بدءًا من 0)، أو -1 إن لم يوجد. القالب يصلح لكل نوع له العامل `==`.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n و n قيمة. ثم اقرأ q و q قيمة يُبحث عنها. لكل قيمة اطبع `<x>: indeks <k>` أو `<x>: tidak ada` (غير موجود)." + D_AR + "\n\nعند `int 4` و `5 8 5 2` ثم البحث عن `5` و `7` و `2`:\n\n```\n5: indeks 0\n7: tidak ada\n2: indeks 3\n```" + P_AR + WF_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة. السطر الثالث: q. ثم q سطر في كل منها قيمة.", "q سطر كما في المثال.", B_AR + "؛ 1 ≤ n ≤ 8؛ 1 ≤ q ≤ 4"))

soal("banding-beda-tipe", "mudah", "trimmed",
     "def tulis(tt, dasar):\n    if tt == 'int':\n        return str(dasar)\n    return '%.1f' % (dasar + r.choice([0, 0, 0.5, -0.5, 0.3]))\n\n\n"
     "n = r.randint(2, 5)\nprint(n)\nfor k in range(n):\n    t1 = r.choice(['int', 'double'])\n    t2 = r.choice(['int', 'double'])\n    if i == 0 and k < 2:\n        t1, t2 = [('int', 'double'), ('double', 'int')][k]\n"
     "    a = r.randint(-9, 20)\n    b = a if r.random() < 0.4 else r.randint(-9, 20)\n    print(t1, t2, tulis(t1, a), tulis(t2, b))\n",
     program(r'''
template <typename A, typename B>
void bandingkan(const A &a, const B &b) {
    string tanda = "=";
    if (a < b) {
        tanda = "<";
    } else if (a > b) {
        tanda = ">";
    }
    cout << a << " " << tanda << " " << b << endl;
}

template <typename A, typename B>
void proses() {
    A a;
    B b;
    cin >> a >> b;
    bandingkan(a, b);
}''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        string t1, t2;
        cin >> t1 >> t2;
        if (t1 == "int" && t2 == "int") {
            proses<int, int>();
        } else if (t1 == "int") {
            proses<int, double>();
        } else if (t2 == "int") {
            proses<double, int>();
        } else {
            proses<double, double>();
        }
    }''', "string"), wajib=WF,
     id=("Banding Dua Tipe Berbeda", "Dengan satu parameter tipe, `banding(3, 3.5)` tidak terkompilasi: `T` tidak bisa sekaligus `int` dan `double`. Jalan keluarnya **dua parameter tipe**.\n\n"
         "Tulis function template\n\n```\ntemplate <typename A, typename B>\nvoid bandingkan(const A &a, const B &b)\n```\n\nyang mencetak `<a> < <b>`, `<a> > <b>`, atau `<a> = <b>`.\n\n"
         "Baca n, lalu n baris berbentuk `<tipe1> <tipe2> <nilai1> <nilai2>`; tiap tipe adalah `int` atau `double`. Baca tiap nilai ke variabel bertipe yang disebut, lalu panggil `bandingkan`. Satu template itu melayani keempat gabungan tipe." + D_ID + "\n\n"
         "Contoh: `int double 3 3.5` → `3 < 3.5`; `double int 4.0 4` → `4 = 4`; `int int 7 2` → `7 > 2`.\n\n"
         "Petunjuk: sebuah function template tanpa parameter fungsi, `template <typename A, typename B> void proses()`, yang membaca `A a; B b;` lalu memanggil `bandingkan(a, b)` bisa dipanggil sebagai `proses<int, double>()`." + WF_ID,
         "Baris pertama: n. Lalu n baris: dua kata tipe dan dua nilai.", "n baris seperti contoh.", "1 ≤ n ≤ 5; bilangan bulat antara -9 dan 20; bilangan pecahan bersatu angka desimal antara -9.5 dan 20.5"),
     en=("Comparing Two Different Types", "With one type parameter `banding(3, 3.5)` does not compile: `T` cannot be `int` and `double` at once. The way out is **two type parameters**.\n\n"
         "Write a function template\n\n```\ntemplate <typename A, typename B>\nvoid bandingkan(const A &a, const B &b)\n```\n\n(`bandingkan` = compare) that prints `<a> < <b>`, `<a> > <b>` or `<a> = <b>`.\n\n"
         "Read n, then n lines of the form `<type1> <type2> <value1> <value2>`; each type is `int` or `double`. Read each value into a variable of the type named, then call `bandingkan`. The one template serves all four combinations of types." + D_EN + "\n\n"
         "Examples: `int double 3 3.5` → `3 < 3.5`; `double int 4.0 4` → `4 = 4`; `int int 7 2` → `7 > 2`.\n\n"
         "Hint: a function template without function parameters, `template <typename A, typename B> void proses()`, which reads `A a; B b;` and calls `bandingkan(a, b)`, can be called as `proses<int, double>()`." + WF_EN,
         "First line: n. Then n lines: two type words and two values.", "n lines as in the examples.", "1 ≤ n ≤ 5; integers are between -9 and 20; decimals have one decimal digit and lie between -9.5 and 20.5"),
     ar=("مقارنة نوعين مختلفين", "بمعامل نوع واحد لا تُترجَم `banding(3, 3.5)`: لا يمكن أن يكون `T` هو `int` و `double` معًا. والحل **معاملا نوع**.\n\n"
         "اكتب قالب دالة\n\n```\ntemplate <typename A, typename B>\nvoid bandingkan(const A &a, const B &b)\n```\n\n(`bandingkan` = قارن) يطبع `<a> < <b>` أو `<a> > <b>` أو `<a> = <b>`.\n\n"
         "اقرأ n ثم n سطر بالشكل `<النوع1> <النوع2> <القيمة1> <القيمة2>`؛ وكل نوع هو `int` أو `double`. اقرأ كل قيمة في متغير من النوع المذكور ثم استدعِ `bandingkan`. القالب الواحد يخدم تركيبات الأنواع الأربع كلها." + D_AR + "\n\n"
         "أمثلة: `int double 3 3.5` ← `3 < 3.5`؛ `double int 4.0 4` ← `4 = 4`؛ `int int 7 2` ← `7 > 2`.\n\n"
         "تلميح: قالب دالة بلا معاملات، `template <typename A, typename B> void proses()`، يقرأ `A a; B b;` ثم يستدعي `bandingkan(a, b)`، يمكن استدعاؤه هكذا: `proses<int, double>()`." + WF_AR,
         "السطر الأول: n. ثم n سطر: كلمتا نوع وقيمتان.", "n سطر كما في الأمثلة.", "1 ≤ n ≤ 5؛ الأعداد الصحيحة بين -9 و 20؛ والأعداد العشرية بخانة عشرية واحدة بين -9.5 و 20.5"))

soal("tumpukan-sederhana", "mudah", "trimmed",
     NILAI + "n = 1 if i == 3 else r.randint(2, 10)\nprint(t, n)\nprint(' '.join(nilai(t) for _ in range(n)))\n",
     program(r'''
template <typename T>
class Tumpukan {
private:
    T data[100];
    int banyak;

public:
    Tumpukan() : banyak(0) {
    }

    void dorong(const T &x) {
        data[banyak] = x;
        banyak++;
    }

    T ambil() {
        banyak--;
        return data[banyak];
    }

    bool kosong() const {
        return banyak == 0;
    }
};

template <typename T>
void coba() {
    int n;
    cin >> n;
    Tumpukan<T> tumpukan;
    for (int k = 0; k < n; k++) {
        T x;
        cin >> x;
        tumpukan.dorong(x);
    }
    bool awal = true;
    while (!tumpukan.kosong()) {
        if (!awal) {
            cout << " ";
        }
        cout << tumpukan.ambil();
        awal = false;
    }
    cout << endl;
}''', tiga("coba"), "string"), wajib=WK,
     id=("Tumpukan Serbaguna", "Tumpukan (*stack*) menyimpan nilai dengan aturan: yang masuk terakhir keluar pertama. Dengan class template, satu class melayani tumpukan `int`, `double`, maupun `string`.\n\n"
         "Buat class template `template <typename T> class Tumpukan` dengan atribut privat `T data[100]` dan `int banyak`, serta:\n\n- `void dorong(const T &x)` — menaruh x di puncak;\n- `T ambil()` — melepas nilai di puncak dan mengembalikannya (hanya dipanggil saat tumpukan tidak kosong);\n- `bool kosong() const`.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai. Dorong semuanya menurut urutan masukan ke sebuah `Tumpukan<tipe>`, lalu selama tumpukan belum kosong, ambil dan cetak nilainya dalam satu baris dipisahkan spasi. Jangan memakai `std::stack`." + D_ID + "\n\nContoh: `string 3` lalu `apel duku salak` → `salak duku apel`." + P_ID + WK_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai.", "Satu baris: n nilai dalam urutan keluar dari tumpukan.", B_ID + "; 1 ≤ n ≤ 10"),
     en=("An All-Purpose Stack", "A stack (`Tumpukan`) stores values by the rule: last in, first out. With a class template one class serves stacks of `int`, `double` and `string` alike.\n\n"
         "Make a class template `template <typename T> class Tumpukan` with private attributes `T data[100]` and `int banyak` (count), and:\n\n- `void dorong(const T &x)` (push) — puts x on top;\n- `T ambil()` (pop) — removes the top value and returns it (called only when the stack is not empty);\n- `bool kosong() const` (empty).\n\n"
         "Read a type word (`int`, `double` or `string`), n and n values. Push them all in input order onto a `Tumpukan<type>`; then, while the stack is not empty, pop and print the values on one line separated by spaces. Do not use `std::stack`." + D_EN + "\n\nExample: `string 3` then `apel duku salak` → `salak duku apel`." + P_EN + WK_EN,
         "First line: the type word and n. Second line: n values.", "One line: the n values in the order they leave the stack.", B_EN + "; 1 ≤ n ≤ 10"),
     ar=("مكدس لكل الأنواع", "المكدس (`Tumpukan`) يحفظ القيم بقاعدة: الداخل أخيرًا يخرج أولًا. بقالب الصنف يخدم صنف واحد مكدسات `int` و `double` و `string`.\n\n"
         "أنشئ قالب صنف `template <typename T> class Tumpukan` فيه الخاصيتان الخاصتان `T data[100]` و `int banyak` (العدد)، ومعه:\n\n- `void dorong(const T &x)` (ادفع) — تضع x في القمة؛\n- `T ambil()` (اسحب) — تزيل قيمة القمة وتُرجعها (لا تُستدعى إلا والمكدس غير فارغ)؛\n- `bool kosong() const` (فارغ).\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n و n قيمة. ادفعها كلها بترتيب المدخل في `Tumpukan<النوع>`، ثم ما دام المكدس غير فارغ اسحب القيم واطبعها في سطر واحد تفصل بينها مسافات. لا تستعمل `std::stack`." + D_AR + "\n\nمثال: `string 3` ثم `apel duku salak` ← `salak duku apel`." + P_AR + WK_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة.", "سطر واحد: القيم n بترتيب خروجها من المكدس.", B_AR + "؛ 1 ≤ n ≤ 10"))

soal("larik-ukuran-tetap", "mudah", "trimmed",
     NILAI + "print(' '.join(nilai('int') for _ in range(3)))\nprint(' '.join(nilai('double') for _ in range(4)))\nprint(' '.join(r.sample(KATA, 5)))\n",
     program(r'''
template <typename T, int N>
class LarikTetap {
private:
    T data[N];

public:
    int ukuran() const {
        return N;
    }

    void isi(int i, const T &x) {
        data[i] = x;
    }

    T ambil(int i) const {
        return data[i];
    }

    void cetak() const {
        cout << "Ukuran " << N << ":";
        for (int k = 0; k < N; k++) {
            cout << " " << data[k];
        }
        cout << endl;
    }
};''', r'''    LarikTetap<int, 3> a;
    LarikTetap<double, 4> b;
    LarikTetap<string, 5> c;
    for (int k = 0; k < a.ukuran(); k++) {
        int x;
        cin >> x;
        a.isi(k, x);
    }
    for (int k = 0; k < b.ukuran(); k++) {
        double x;
        cin >> x;
        b.isi(k, x);
    }
    for (int k = 0; k < c.ukuran(); k++) {
        string x;
        cin >> x;
        c.isi(k, x);
    }
    a.cetak();
    b.cetak();
    c.cetak();''', "string"), wajib=WK,
     id=("Larik Berukuran Tetap", "Parameter template tidak harus berupa tipe. **Parameter non-tipe** seperti `int N` menerima sebuah nilai yang sudah diketahui saat kompilasi — misalnya ukuran larik.\n\n"
         "Buat class template\n\n```\ntemplate <typename T, int N>\nclass LarikTetap\n```\n\ndengan atribut privat `T data[N]`, serta `int ukuran() const` (mengembalikan N), `void isi(int i, const T &x)`, `T ambil(int i) const`, dan `void cetak() const` yang mencetak `Ukuran <N>:` diikuti tiap elemen yang didahului satu spasi.\n\n"
         "Di `main` buat `LarikTetap<int, 3> a`, `LarikTetap<double, 4> b`, dan `LarikTetap<string, 5> c`. Isi masing-masing dari masukan — perulangannya berjalan sampai `ukuran()` — lalu panggil `cetak()` pada ketiganya." + D_ID + "\n\nUntuk masukan\n\n```\n4 -2 7\n1.5 2.0 -0.5 3.2\napel duku salak jeruk melon\n```\n\nkeluarannya\n\n```\nUkuran 3: 4 -2 7\nUkuran 4: 1.5 2 -0.5 3.2\nUkuran 5: apel duku salak jeruk melon\n```" + WK_ID,
         "Baris pertama: 3 bilangan bulat. Baris kedua: 4 bilangan pecahan. Baris ketiga: 5 kata.", "Tiga baris seperti contoh.", "Bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil"),
     en=("A Fixed-Size Array", "A template parameter need not be a type. A **non-type parameter** such as `int N` receives a value known at compile time — for instance the size of an array.\n\n"
         "Make a class template\n\n```\ntemplate <typename T, int N>\nclass LarikTetap\n```\n\n(`LarikTetap` = fixed array) with a private attribute `T data[N]`, and `int ukuran() const` (size, returns N), `void isi(int i, const T &x)` (set), `T ambil(int i) const` (get) and `void cetak() const` (print) which prints `Ukuran <N>:` followed by each element preceded by one space.\n\n"
         "In `main` create `LarikTetap<int, 3> a`, `LarikTetap<double, 4> b` and `LarikTetap<string, 5> c`. Fill each from the input — the loop runs up to `ukuran()` — then call `cetak()` on all three." + D_EN + "\n\nFor the input\n\n```\n4 -2 7\n1.5 2.0 -0.5 3.2\napel duku salak jeruk melon\n```\n\nthe output is\n\n```\nUkuran 3: 4 -2 7\nUkuran 4: 1.5 2 -0.5 3.2\nUkuran 5: apel duku salak jeruk melon\n```" + WK_EN,
         "First line: 3 integers. Second line: 4 decimals. Third line: 5 words.", "Three lines as in the example.", "Integers are between -50 and 99; decimals have one decimal digit and lie between -30.0 and 60.0; words are lowercase letters"),
     ar=("مصفوفة ثابتة الحجم", "معامل القالب لا يلزم أن يكون نوعًا. **المعامل غير النوعي** مثل `int N` يستقبل قيمة معروفة وقت الترجمة — كحجم مصفوفة.\n\n"
         "أنشئ قالب صنف\n\n```\ntemplate <typename T, int N>\nclass LarikTetap\n```\n\n(`LarikTetap` = مصفوفة ثابتة) فيه الخاصية الخاصة `T data[N]`، ومعه `int ukuran() const` (الحجم، تُرجع N) و `void isi(int i, const T &x)` (املأ) و `T ambil(int i) const` (خذ) و `void cetak() const` (اطبع) التي تطبع `Ukuran <N>:` يليها كل عنصر مسبوقًا بمسافة واحدة.\n\n"
         "في `main` أنشئ `LarikTetap<int, 3> a` و `LarikTetap<double, 4> b` و `LarikTetap<string, 5> c`. املأ كلًّا منها من المدخل — والحلقة تمضي إلى `ukuran()` — ثم استدعِ `cetak()` على الثلاثة." + D_AR + "\n\nعند المدخل\n\n```\n4 -2 7\n1.5 2.0 -0.5 3.2\napel duku salak jeruk melon\n```\n\nيكون المخرج\n\n```\nUkuran 3: 4 -2 7\nUkuran 4: 1.5 2 -0.5 3.2\nUkuran 5: apel duku salak jeruk melon\n```" + WK_AR,
         "السطر الأول: 3 أعداد صحيحة. السطر الثاني: 4 أعداد عشرية. السطر الثالث: 5 كلمات.", "ثلاثة أسطر كما في المثال.", "الأعداد الصحيحة بين -50 و 99؛ الأعداد العشرية بخانة عشرية واحدة بين -30.0 و 60.0؛ والكلمات حروف صغيرة"))

soal("pasangan-tukar", "mudah", "trimmed",
     NILAI + "n = 1 if i == 2 else r.randint(2, 5)\nprint(n)\nfor nama in r.sample(NAMA, n):\n    print(nama, r.randint(0, 100))\n",
     program(r'''
template <typename T1, typename T2>
class Pasangan {
private:
    T1 satu;
    T2 dua;

public:
    Pasangan(const T1 &a, const T2 &b) : satu(a), dua(b) {
    }

    T1 pertama() const {
        return satu;
    }

    T2 kedua() const {
        return dua;
    }

    Pasangan<T2, T1> tukar() const {
        return Pasangan<T2, T1>(dua, satu);
    }

    void cetak() const {
        cout << "(" << satu << ", " << dua << ")";
    }
};''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        string nama;
        int nilai;
        cin >> nama >> nilai;
        Pasangan<string, int> asli(nama, nilai);
        Pasangan<int, string> terbalik = asli.tukar();
        asli.cetak();
        cout << " -> ";
        terbalik.cetak();
        cout << endl;
    }''', "string"), wajib=WK,
     id=("Pasangan yang Ditukar", "`Pasangan<string, int>` dan `Pasangan<int, string>` adalah dua class yang **berbeda**, walaupun berasal dari cetakan yang sama. Sebuah method boleh mengembalikan instansiasi lain dari template-nya sendiri.\n\n"
         "Buat class template `template <typename T1, typename T2> class Pasangan` dengan konstruktor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const`, `T2 kedua() const`, serta:\n\n- `Pasangan<T2, T1> tukar() const` — mengembalikan pasangan baru yang isi **dan tipenya** bertukar tempat;\n- `void cetak() const` — mencetak `(<pertama>, <kedua>)` **tanpa** ganti baris.\n\n"
         "Baca n, lalu n baris berisi nama dan nilai. Untuk tiap baris buat `Pasangan<string, int> asli(nama, nilai)` dan `Pasangan<int, string> terbalik = asli.tukar();`, lalu cetak keduanya dengan ` -> ` di antaranya.\n\nContoh: `Budi 85` → `(Budi, 85) -> (85, Budi)`." + WK_ID,
         "Baris pertama: n. Lalu n baris: nama dan nilai.", "n baris seperti contoh.", "1 ≤ n ≤ 5; nama satu kata; nilai 0 sampai 100"),
     en=("A Swapped Pair", "`Pasangan<string, int>` and `Pasangan<int, string>` are two **different** classes, although they come from the same mould. A method may return another instantiation of its own template.\n\n"
         "Make a class template `template <typename T1, typename T2> class Pasangan` (pair) with a constructor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const` (first), `T2 kedua() const` (second), and:\n\n- `Pasangan<T2, T1> tukar() const` (swap) — returns a new pair whose contents **and types** have changed places;\n- `void cetak() const` (print) — prints `(<first>, <second>)` **without** a newline.\n\n"
         "Read n, then n lines with a name and a score. For each line create `Pasangan<string, int> asli(nama, nilai)` and `Pasangan<int, string> terbalik = asli.tukar();`, then print both with ` -> ` between them.\n\nExample: `Budi 85` → `(Budi, 85) -> (85, Budi)`." + WK_EN,
         "First line: n. Then n lines: a name and a score.", "n lines as in the example.", "1 ≤ n ≤ 5; the name is one word; the score is 0 to 100"),
     ar=("زوج مقلوب", "`Pasangan<string, int>` و `Pasangan<int, string>` صنفان **مختلفان** مع أنهما من القالب نفسه. ويجوز أن تُرجع طريقةٌ نسخة أخرى من قالبها.\n\n"
         "أنشئ قالب صنف `template <typename T1, typename T2> class Pasangan` (زوج) فيه الباني `Pasangan(const T1 &a, const T2 &b)` و `T1 pertama() const` (الأول) و `T2 kedua() const` (الثاني)، ومعه:\n\n- `Pasangan<T2, T1> tukar() const` (بدِّل) — تُرجع زوجًا جديدًا تبادل محتواه **ونوعاه** موضعيهما؛\n- `void cetak() const` (اطبع) — تطبع `(<الأول>, <الثاني>)` **بلا** سطر جديد.\n\n"
         "اقرأ n ثم n سطر في كل منها اسم ودرجة. لكل سطر أنشئ `Pasangan<string, int> asli(nama, nilai)` و `Pasangan<int, string> terbalik = asli.tukar();` ثم اطبعهما وبينهما ` -> `.\n\nمثال: `Budi 85` ← `(Budi, 85) -> (85, Budi)`." + WK_AR,
         "السطر الأول: n. ثم n سطر: اسم ودرجة.", "n سطر كما في المثال.", "1 ≤ n ≤ 5؛ الاسم كلمة واحدة؛ والدرجة من 0 إلى 100"))

soal("jumlah-larik-generik", "mudah", "trimmed",
     NILAI + "n = 1 if i == 3 else r.randint(2, 8)\nprint(t, n)\nprint(' '.join(nilai(t, True) for _ in range(n)))\n",
     program(r'''
template <typename T>
T jumlah(const T data[], int n) {
    T total = T();
    for (int k = 0; k < n; k++) {
        total = total + data[k];
    }
    return total;
}

template <typename T>
void coba() {
    int n;
    cin >> n;
    T data[8];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    cout << "Jumlah: " << jumlah(data, n) << endl;
}''', tiga("coba"), "string"), wajib=WF,
     id=("Jumlah Larik Tipe Apa Pun", "Di dalam template kita tidak tahu apa \"nol\"-nya tipe `T`. Ungkapan **`T()`** memberi nilai bawaan tipe itu: 0 untuk `int`, 0.0 untuk `double`, dan string kosong untuk `string`.\n\n"
         "Tulis function template\n\n```\ntemplate <typename T>\nT jumlah(const T data[], int n)\n```\n\nyang memulai dengan `T total = T();` lalu menambahkan tiap elemen dengan operator `+`, dari indeks 0 sampai n - 1. Untuk bilangan hasilnya jumlah; untuk `string` hasilnya semua kata disambung.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai; cetak `Jumlah: <hasil>`." + D_ID + "\n\nContoh: `int 3` lalu `4 -9 10` → `Jumlah: 5`; `double 2` lalu `1.5 2.5` → `Jumlah: 4`; `string 3` lalu `sa lak ku` → `Jumlah: salakku`." + P_ID + WF_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai.", "Satu baris: `Jumlah: <hasil>`.", "Tipe `int`, `double`, atau `string`; 1 ≤ n ≤ 8; bilangan bulat antara -50 dan 99; bilangan pecahan kelipatan 0.5 antara -20.0 dan 40.0; kata terdiri atas huruf kecil"),
     en=("Sum of an Array of Any Type", "Inside a template we do not know what the \"zero\" of type `T` is. The expression **`T()`** gives the default value of the type: 0 for `int`, 0.0 for `double` and the empty string for `string`.\n\n"
         "Write a function template\n\n```\ntemplate <typename T>\nT jumlah(const T data[], int n)\n```\n\n(`jumlah` = sum) that starts with `T total = T();` and then adds each element with operator `+`, from index 0 to n - 1. For numbers the result is the sum; for `string` it is all the words joined.\n\n"
         "Read a type word (`int`, `double` or `string`), n and n values; print `Jumlah: <result>`." + D_EN + "\n\nExamples: `int 3` then `4 -9 10` → `Jumlah: 5`; `double 2` then `1.5 2.5` → `Jumlah: 4`; `string 3` then `sa lak ku` → `Jumlah: salakku`." + P_EN + WF_EN,
         "First line: the type word and n. Second line: n values.", "One line: `Jumlah: <result>`.", "The type is `int`, `double` or `string`; 1 ≤ n ≤ 8; integers are between -50 and 99; decimals are multiples of 0.5 between -20.0 and 40.0; words are lowercase letters"),
     ar=("مجموع مصفوفة من أي نوع", "داخل القالب لا نعرف ما \"صفر\" النوع `T`. التعبير **`T()`** يعطي القيمة الافتراضية للنوع: 0 لـ `int` و 0.0 لـ `double` والسلسلة الفارغة لـ `string`.\n\n"
         "اكتب قالب دالة\n\n```\ntemplate <typename T>\nT jumlah(const T data[], int n)\n```\n\n(`jumlah` = المجموع) يبدأ بـ `T total = T();` ثم يضيف كل عنصر بالعامل `+` من الفهرس 0 إلى n - 1. للأعداد تكون النتيجة المجموع؛ ولـ `string` تكون الكلمات كلها موصولة.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n و n قيمة؛ واطبع `Jumlah: <النتيجة>`." + D_AR + "\n\nأمثلة: `int 3` ثم `4 -9 10` ← `Jumlah: 5`؛ `double 2` ثم `1.5 2.5` ← `Jumlah: 4`؛ `string 3` ثم `sa lak ku` ← `Jumlah: salakku`." + P_AR + WF_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة.", "سطر واحد: `Jumlah: <النتيجة>`.", "النوع `int` أو `double` أو `string`؛ 1 ≤ n ≤ 8؛ الأعداد الصحيحة بين -50 و 99؛ الأعداد العشرية من مضاعفات 0.5 بين -20.0 و 40.0؛ والكلمات حروف صغيرة"))

# ============================== MUDAH SEDANG (6) ==============================

soal("urutkan-generik", "mudah_sedang", "trimmed",
     NILAI + "n = 1 if i == 3 else r.randint(2, 10)\nprint(t, n)\nprint(' '.join(nilai(t) for _ in range(n)))\n",
     program(r'''
template <typename T>
void tukar(T &a, T &b) {
    T sementara = a;
    a = b;
    b = sementara;
}

template <typename T>
void urutkan(T data[], int n) {
    for (int k = 0; k < n - 1; k++) {
        int terkecil = k;
        for (int j = k + 1; j < n; j++) {
            if (data[j] < data[terkecil]) {
                terkecil = j;
            }
        }
        if (terkecil != k) {
            tukar(data[k], data[terkecil]);
        }
    }
}

template <typename T>
void cetakLarik(const T data[], int n) {
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << " ";
        }
        cout << data[k];
    }
    cout << endl;
}

template <typename T>
void coba() {
    int n;
    cin >> n;
    T data[10];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    urutkan(data, n);
    cetakLarik(data, n);
}''', tiga("coba"), "string"), wajib=WF,
     id=("Urutkan Tipe Apa Pun", "Algoritma pengurutan tidak peduli apa yang diurutkannya, asal dua elemen bisa dibandingkan. Itu sebabnya pengurutan cocok ditulis sebagai template.\n\n"
         "Tulis sendiri (tanpa `std::sort`) function template\n\n```\ntemplate <typename T>\nvoid urutkan(T data[], int n)\n```\n\nyang mengurutkan larik dari kecil ke besar memakai operator `<` saja, dengan algoritma pilihanmu (misalnya *selection sort*). Tulis juga `template <typename T> void tukar(T &a, T &b)` dan `template <typename T> void cetakLarik(const T data[], int n)` (elemen dipisahkan satu spasi) dan pakai keduanya.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai; urutkan lalu cetak. Kata diurutkan menurut abjad." + D_ID + "\n\nContoh: `int 5` lalu `4 -2 9 0 4` → `-2 0 4 4 9`; `string 3` lalu `salak apel duku` → `apel duku salak`." + P_ID + WF_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai.", "Satu baris: n nilai terurut naik.", B_ID + "; 1 ≤ n ≤ 10"),
     en=("Sort Any Type", "A sorting algorithm does not care what it sorts, as long as two elements can be compared. That is why sorting is a natural template.\n\n"
         "Write yourself (without `std::sort`) a function template\n\n```\ntemplate <typename T>\nvoid urutkan(T data[], int n)\n```\n\n(`urutkan` = sort) that sorts the array from small to large using operator `<` only, with an algorithm of your choice (for instance selection sort). Also write `template <typename T> void tukar(T &a, T &b)` (swap) and `template <typename T> void cetakLarik(const T data[], int n)` (print the array, elements separated by one space) and use both.\n\n"
         "Read a type word (`int`, `double` or `string`), n and n values; sort and print them. Words are sorted alphabetically." + D_EN + "\n\nExamples: `int 5` then `4 -2 9 0 4` → `-2 0 4 4 9`; `string 3` then `salak apel duku` → `apel duku salak`." + P_EN + WF_EN,
         "First line: the type word and n. Second line: n values.", "One line: the n values in ascending order.", B_EN + "; 1 ≤ n ≤ 10"),
     ar=("ترتيب أي نوع", "خوارزمية الترتيب لا يهمها ما ترتّبه ما دام يمكن مقارنة عنصرين. لذلك يناسب الترتيبَ أن يُكتب قالبًا.\n\n"
         "اكتب بنفسك (بلا `std::sort`) قالب دالة\n\n```\ntemplate <typename T>\nvoid urutkan(T data[], int n)\n```\n\n(`urutkan` = رتِّب) يرتّب المصفوفة من الأصغر إلى الأكبر بالعامل `<` فقط، بخوارزمية تختارها (مثل الترتيب بالاختيار). واكتب كذلك `template <typename T> void tukar(T &a, T &b)` (بدِّل) و `template <typename T> void cetakLarik(const T data[], int n)` (اطبع المصفوفة، والعناصر تفصل بينها مسافة واحدة) واستعملهما.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n و n قيمة؛ رتّبها ثم اطبعها. تُرتَّب الكلمات أبجديًا." + D_AR + "\n\nأمثلة: `int 5` ثم `4 -2 9 0 4` ← `-2 0 4 4 9`؛ `string 3` ثم `salak apel duku` ← `apel duku salak`." + P_AR + WF_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة.", "سطر واحد: القيم n مرتبة تصاعديًا.", B_AR + "؛ 1 ≤ n ≤ 10"))

soal("prajurit-terkuat", "mudah_sedang", "trimmed",
     NILAI + "n = 1 if i == 4 else r.randint(2, 8)\nif i % 3 == 0:\n    print('int', n)\n    print(' '.join(nilai('int') for _ in range(n)))\nelse:\n    print('prajurit', n)\n    for nama in r.sample(NAMA, n):\n        print(nama, r.choice([50, 60, 70, 80]) if i >= 6 else r.randint(30, 99))\n",
     program(PRAJURIT + r'''
template <typename T>
T terbesar(const T data[], int n) {
    T hasil = data[0];
    for (int k = 1; k < n; k++) {
        if (hasil < data[k]) {
            hasil = data[k];
        }
    }
    return hasil;
}

template <typename T>
T terkecil(const T data[], int n) {
    T hasil = data[0];
    for (int k = 1; k < n; k++) {
        if (data[k] < hasil) {
            hasil = data[k];
        }
    }
    return hasil;
}

template <typename T>
void coba() {
    int n;
    cin >> n;
    T data[8];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    cout << "Terkecil: " << terkecil(data, n) << endl;
    cout << "Terbesar: " << terbesar(data, n) << endl;
}''', r'''    string tipe;
    cin >> tipe;
    if (tipe == "int") {
        coba<int>();
    } else {
        coba<Prajurit>();
    }''', "string"), wajib=WF,
     id=("Prajurit Terkuat", "Sebuah template berlaku juga untuk **class buatan sendiri**, asalkan class itu menyediakan operasi yang dipakai template. `terbesar` memakai `<`; mencetak hasilnya memakai `<<`. Jadi class-nya harus punya kedua operator itu.\n\n"
         "Tulis dua function template yang **hanya memakai operator `<`**:\n\n- `template <typename T> T terbesar(const T data[], int n)`;\n- `template <typename T> T terkecil(const T data[], int n)`.\n\nBila ada beberapa elemen yang setara, kembalikan yang paling awal di larik.\n\n"
         "Buat class `Prajurit` (atribut privat `string nama`, `int kekuatan`; konstruktor tanpa parameter dan konstruktor `Prajurit(const string &n, int k)`) dengan:\n\n- `bool operator<(const Prajurit &lain) const` — membandingkan `kekuatan`;\n- `operator<<` ke `ostream` — mencetak `<nama>(<kekuatan>)`.\n\n"
         "Masukan diawali `int <n>` (lalu n bilangan bulat) atau `prajurit <n>` (lalu n baris `<nama> <kekuatan>`). Cetak `Terkecil: ...` lalu `Terbesar: ...` memakai **template yang sama** untuk kedua tipe.\n\n"
         "Contoh: `prajurit 3`, lalu `Budi 70`, `Citra 85`, `Dewi 70` →\n\n```\nTerkecil: Budi(70)\nTerbesar: Citra(85)\n```\n\nUntuk `int 4` lalu `5 -3 9 9` → `Terkecil: -3` dan `Terbesar: 9`." + WF_ID,
         "Baris pertama: `int` atau `prajurit`, dan n. Lalu n bilangan bulat dalam satu baris, atau n baris berisi nama dan kekuatan.", "Dua baris: `Terkecil: ...` dan `Terbesar: ...`.", "1 ≤ n ≤ 8; bilangan bulat antara -50 dan 99; nama satu kata dan berbeda-beda; kekuatan 30 sampai 99"),
     en=("The Strongest Soldier", "A template also works for a **class of your own**, provided the class supplies the operations the template uses. `terbesar` uses `<`; printing its result uses `<<`. So the class must have both operators.\n\n"
         "Write two function templates that use **operator `<` only**:\n\n- `template <typename T> T terbesar(const T data[], int n)` (largest);\n- `template <typename T> T terkecil(const T data[], int n)` (smallest).\n\nIf several elements are equivalent, return the earliest one in the array.\n\n"
         "Make a class `Prajurit` (soldier; private attributes `string nama`, `int kekuatan` (strength); a constructor without parameters and a constructor `Prajurit(const string &n, int k)`) with:\n\n- `bool operator<(const Prajurit &lain) const` — compares `kekuatan`;\n- `operator<<` to an `ostream` — prints `<name>(<strength>)`.\n\n"
         "The input starts with `int <n>` (then n integers) or `prajurit <n>` (then n lines `<name> <strength>`). Print `Terkecil: ...` and then `Terbesar: ...`, using **the same templates** for both types.\n\n"
         "Example: `prajurit 3`, then `Budi 70`, `Citra 85`, `Dewi 70` →\n\n```\nTerkecil: Budi(70)\nTerbesar: Citra(85)\n```\n\nFor `int 4` then `5 -3 9 9` → `Terkecil: -3` and `Terbesar: 9`." + WF_EN,
         "First line: `int` or `prajurit`, and n. Then n integers on one line, or n lines with a name and a strength.", "Two lines: `Terkecil: ...` and `Terbesar: ...`.", "1 ≤ n ≤ 8; integers are between -50 and 99; names are single words and all differ; strength is 30 to 99"),
     ar=("أقوى جندي", "القالب يصلح أيضًا **لصنف من صنعك** بشرط أن يوفّر الصنف العمليات التي يستعملها القالب. `terbesar` يستعمل `<`؛ وطباعة نتيجته تستعمل `<<`. فلا بد أن يكون للصنف العاملان كلاهما.\n\n"
         "اكتب قالبَي دالتين يستعملان **العامل `<` فقط**:\n\n- `template <typename T> T terbesar(const T data[], int n)` (الأكبر)؛\n- `template <typename T> T terkecil(const T data[], int n)` (الأصغر).\n\nإذا تكافأت عدة عناصر فأرجِع أسبقها في المصفوفة.\n\n"
         "أنشئ صنفًا `Prajurit` (جندي؛ الخاصيتان الخاصتان `string nama` و `int kekuatan` (القوة)؛ بانٍ بلا معاملات والباني `Prajurit(const string &n, int k)`) فيه:\n\n- `bool operator<(const Prajurit &lain) const` — يقارن `kekuatan`؛\n- `operator<<` إلى `ostream` — يطبع `<الاسم>(<القوة>)`.\n\n"
         "يبدأ المدخل بـ `int <n>` (ثم n عدد صحيح) أو `prajurit <n>` (ثم n سطر `<الاسم> <القوة>`). اطبع `Terkecil: ...` ثم `Terbesar: ...` مستعملًا **القالبين نفسيهما** للنوعين.\n\n"
         "مثال: `prajurit 3` ثم `Budi 70` و `Citra 85` و `Dewi 70` ←\n\n```\nTerkecil: Budi(70)\nTerbesar: Citra(85)\n```\n\nوعند `int 4` ثم `5 -3 9 9` ← `Terkecil: -3` و `Terbesar: 9`." + WF_AR,
         "السطر الأول: `int` أو `prajurit` ثم n. ثم n عدد صحيح في سطر واحد، أو n سطر فيها اسم وقوة.", "سطران: `Terkecil: ...` و `Terbesar: ...`.", "1 ≤ n ≤ 8؛ الأعداد الصحيحة بين -50 و 99؛ الأسماء كلمات مفردة مختلفة؛ والقوة من 30 إلى 99"))

soal("tumpukan-perintah", "mudah_sedang", "trimmed",
     NILAI + "print(t)\nm = r.randint(5, 14)\nfor k in range(m):\n    p = r.choice(['dorong', 'dorong', 'dorong', 'ambil', 'ambil', 'puncak', 'ukuran'])\n    if i == 2 and k == 0:\n        p = 'ambil'\n    if i == 3 and k == 0:\n        p = 'puncak'\n    if p == 'dorong':\n        print(p, nilai(t))\n    else:\n        print(p)\nprint('ukuran')\nprint('selesai')\n",
     program(r'''
template <typename T>
class Tumpukan {
private:
    T data[100];
    int banyak;

public:
    Tumpukan();
    void dorong(const T &x);
    bool ambil(T &keluar);
    bool puncak(T &keluar) const;
    int ukuran() const;
};

template <typename T>
Tumpukan<T>::Tumpukan() : banyak(0) {
}

template <typename T>
void Tumpukan<T>::dorong(const T &x) {
    data[banyak] = x;
    banyak++;
}

template <typename T>
bool Tumpukan<T>::ambil(T &keluar) {
    if (banyak == 0) {
        return false;
    }
    banyak--;
    keluar = data[banyak];
    return true;
}

template <typename T>
bool Tumpukan<T>::puncak(T &keluar) const {
    if (banyak == 0) {
        return false;
    }
    keluar = data[banyak - 1];
    return true;
}

template <typename T>
int Tumpukan<T>::ukuran() const {
    return banyak;
}

template <typename T>
void coba() {
    Tumpukan<T> tumpukan;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "dorong") {
            T x;
            cin >> x;
            tumpukan.dorong(x);
        } else if (perintah == "ukuran") {
            cout << tumpukan.ukuran() << endl;
        } else {
            T x = T();
            bool ada = false;
            if (perintah == "ambil") {
                ada = tumpukan.ambil(x);
            } else {
                ada = tumpukan.puncak(x);
            }
            if (ada) {
                cout << x << endl;
            } else {
                cout << "Kosong" << endl;
            }
        }
    }
}''', tiga("coba"), "string"), wajib=WK,
     id=("Tumpukan dengan Perintah", "Fungsi anggota class template boleh hanya **dideklarasikan** di dalam class dan didefinisikan di luarnya. Tiap definisi di luar itu diawali `template <typename T>` dan nama class-nya ditulis lengkap dengan parameternya:\n\n```\ntemplate <typename T>\nvoid Tumpukan<T>::dorong(const T &x) { ... }\n```\n\n"
         "Buat class template `Tumpukan<T>` (atribut privat `T data[100]`, `int banyak`) dan definisikan **semua** fungsi anggotanya di luar badan class:\n\n- konstruktor — tumpukan kosong;\n- `void dorong(const T &x)`;\n- `bool ambil(T &keluar)` — bila kosong mengembalikan `false`; bila tidak, melepas nilai puncak ke `keluar` dan mengembalikan `true`;\n- `bool puncak(T &keluar) const` — seperti `ambil`, tetapi nilainya tidak dilepas;\n- `int ukuran() const`.\n\n"
         "Baris pertama masukan adalah kata tipe (`int`, `double`, atau `string`). Lalu perintah, satu per baris, sampai `selesai`:\n\n- `dorong <x>` — tanpa keluaran;\n- `ambil` — cetak nilai yang dilepas, atau `Kosong`;\n- `puncak` — cetak nilai di puncak, atau `Kosong`;\n- `ukuran` — cetak banyak isi tumpukan." + D_ID + "\n\n"
         "Contoh: `int`, lalu `dorong 5`, `dorong 8`, `puncak`, `ambil`, `ambil`, `ambil`, `ukuran`, `selesai` →\n\n```\n8\n8\n5\nKosong\n0\n```" + P_ID + WK_ID,
         "Baris pertama: kata tipe. Lalu perintah, diakhiri `selesai`.", "Satu baris untuk tiap perintah selain `dorong`.", B_ID + "; paling banyak 16 perintah"),
     en=("A Stack with Commands", "The member functions of a class template may be only **declared** inside the class and defined outside it. Each outside definition starts with `template <typename T>` and writes the class name with its parameter:\n\n```\ntemplate <typename T>\nvoid Tumpukan<T>::dorong(const T &x) { ... }\n```\n\n"
         "Make a class template `Tumpukan<T>` (stack; private attributes `T data[100]`, `int banyak`) and define **all** its member functions outside the class body:\n\n- the constructor — an empty stack;\n- `void dorong(const T &x)` (push);\n- `bool ambil(T &keluar)` (pop) — returns `false` if empty; otherwise moves the top value into `keluar`, removes it and returns `true`;\n- `bool puncak(T &keluar) const` (top) — like `ambil`, but the value is not removed;\n- `int ukuran() const` (size).\n\n"
         "The first input line is a type word (`int`, `double` or `string`). Then commands, one per line, up to `selesai` (done):\n\n- `dorong <x>` — no output;\n- `ambil` — print the removed value, or `Kosong` (empty);\n- `puncak` — print the top value, or `Kosong`;\n- `ukuran` — print the number of values on the stack." + D_EN + "\n\n"
         "Example: `int`, then `dorong 5`, `dorong 8`, `puncak`, `ambil`, `ambil`, `ambil`, `ukuran`, `selesai` →\n\n```\n8\n8\n5\nKosong\n0\n```" + P_EN + WK_EN,
         "First line: the type word. Then commands, ending with `selesai`.", "One line for each command other than `dorong`.", B_EN + "; at most 16 commands"),
     ar=("مكدس بالأوامر", "يجوز أن **يُصرَّح** بالدوال الأعضاء لقالب الصنف داخل الصنف فقط وتُعرَّف خارجه. كل تعريف خارجي يبدأ بـ `template <typename T>` ويُكتب اسم الصنف مع معامله:\n\n```\ntemplate <typename T>\nvoid Tumpukan<T>::dorong(const T &x) { ... }\n```\n\n"
         "أنشئ قالب صنف `Tumpukan<T>` (مكدس؛ الخاصيتان الخاصتان `T data[100]` و `int banyak`) وعرِّف **كل** دواله الأعضاء خارج جسم الصنف:\n\n- الباني — مكدس فارغ؛\n- `void dorong(const T &x)` (ادفع)؛\n- `bool ambil(T &keluar)` (اسحب) — تُرجع `false` إذا كان فارغًا؛ وإلا تنقل قيمة القمة إلى `keluar` وتزيلها وتُرجع `true`؛\n- `bool puncak(T &keluar) const` (القمة) — مثل `ambil` لكن القيمة لا تُزال؛\n- `int ukuran() const` (الحجم).\n\n"
         "السطر الأول من المدخل كلمة النوع (`int` أو `double` أو `string`). ثم أوامر، واحد في كل سطر، حتى `selesai` (انتهى):\n\n- `dorong <x>` — بلا مخرج؛\n- `ambil` — اطبع القيمة المزالة أو `Kosong` (فارغ)؛\n- `puncak` — اطبع قيمة القمة أو `Kosong`؛\n- `ukuran` — اطبع عدد القيم في المكدس." + D_AR + "\n\n"
         "مثال: `int` ثم `dorong 5` و `dorong 8` و `puncak` و `ambil` و `ambil` و `ambil` و `ukuran` و `selesai` ←\n\n```\n8\n8\n5\nKosong\n0\n```" + P_AR + WK_AR,
         "السطر الأول: كلمة النوع. ثم الأوامر منتهية بـ `selesai`.", "سطر لكل أمر غير `dorong`.", B_AR + "؛ 16 أمرًا على الأكثر"))

soal("kotak-penghitung", "mudah_sedang", "trimmed",
     NILAI + "n = r.randint(3, 8)\nprint(n)\nsatu = r.choice(['int', 'double', 'string'])\nfor k in range(n):\n    tt = satu if i == 2 else r.choice(['int', 'double', 'string'])\n    print(tt, nilai(tt))\n",
     program(r'''
template <typename T>
class Kotak {
private:
    T isi;
    static int jumlah;

public:
    Kotak(const T &x) : isi(x) {
        jumlah++;
    }

    T ambil() const {
        return isi;
    }

    static int banyak() {
        return jumlah;
    }
};

template <typename T>
int Kotak<T>::jumlah = 0;

template <typename T>
void buat(const string &tipe) {
    T x;
    cin >> x;
    Kotak<T> kotak(x);
    cout << tipe << " ke-" << Kotak<T>::banyak() << ": " << kotak.ambil() << endl;
}''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        string tipe;
        cin >> tipe;
        if (tipe == "int") {
            buat<int>(tipe);
        } else if (tipe == "double") {
            buat<double>(tipe);
        } else {
            buat<string>(tipe);
        }
    }
    cout << "int: " << Kotak<int>::banyak() << ", double: " << Kotak<double>::banyak() << ", string: " << Kotak<string>::banyak() << endl;''', "string"), wajib=WK,
     id=("Penghitung per Instansiasi", "`Kotak<int>` dan `Kotak<string>` adalah dua class yang terpisah. Akibatnya anggota `static` pun terpisah: **tiap instansiasi punya salinannya sendiri**.\n\n"
         "Buat class template `Kotak<T>` dengan atribut privat `T isi` dan `static int jumlah`. Konstruktor `Kotak(const T &x)` menyimpan x dan menaikkan `jumlah`; `T ambil() const` mengembalikan isinya; `static int banyak()` mengembalikan `jumlah`. Anggota static itu didefinisikan di luar class:\n\n```\ntemplate <typename T>\nint Kotak<T>::jumlah = 0;\n```\n\n"
         "Baca n, lalu n baris berisi kata tipe (`int`, `double`, atau `string`) dan satu nilai. Untuk tiap baris buat sebuah `Kotak` bertipe itu dan cetak `<tipe> ke-<k>: <isi>`, dengan k = `Kotak<tipe>::banyak()` setelah kotak itu dibuat. Terakhir cetak `int: <a>, double: <b>, string: <c>` — banyak kotak yang pernah dibuat untuk tiap tipe." + D_ID + "\n\n"
         "Contoh: 4 baris `int 5`, `string apel`, `int 9`, `double 2.5` →\n\n```\nint ke-1: 5\nstring ke-1: apel\nint ke-2: 9\ndouble ke-1: 2.5\nint: 2, double: 1, string: 1\n```" + WK_ID,
         "Baris pertama: n. Lalu n baris: kata tipe dan satu nilai.", "n baris, lalu satu baris ringkasan.", B_ID + "; 1 ≤ n ≤ 8"),
     en=("A Counter per Instantiation", "`Kotak<int>` and `Kotak<string>` are two separate classes. As a result their `static` members are separate too: **each instantiation has its own copy**.\n\n"
         "Make a class template `Kotak<T>` (box) with private attributes `T isi` and `static int jumlah` (count). The constructor `Kotak(const T &x)` stores x and increments `jumlah`; `T ambil() const` returns the content; `static int banyak()` returns `jumlah`. The static member is defined outside the class:\n\n```\ntemplate <typename T>\nint Kotak<T>::jumlah = 0;\n```\n\n"
         "Read n, then n lines with a type word (`int`, `double` or `string`) and one value. For each line create a `Kotak` of that type and print `<type> ke-<k>: <content>`, where k = `Kotak<type>::banyak()` after the box was created (`ke-k` = number k). Finally print `int: <a>, double: <b>, string: <c>` — how many boxes were ever created for each type." + D_EN + "\n\n"
         "Example: 4 lines `int 5`, `string apel`, `int 9`, `double 2.5` →\n\n```\nint ke-1: 5\nstring ke-1: apel\nint ke-2: 9\ndouble ke-1: 2.5\nint: 2, double: 1, string: 1\n```" + WK_EN,
         "First line: n. Then n lines: a type word and one value.", "n lines, then one summary line.", B_EN + "; 1 ≤ n ≤ 8"),
     ar=("عدّاد لكل نسخة من القالب", "`Kotak<int>` و `Kotak<string>` صنفان منفصلان. ولذلك فأعضاؤهما `static` منفصلة أيضًا: **لكل نسخة من القالب نسختها الخاصة**.\n\n"
         "أنشئ قالب صنف `Kotak<T>` (صندوق) فيه الخاصيتان الخاصتان `T isi` و `static int jumlah` (العدد). الباني `Kotak(const T &x)` يحفظ x ويزيد `jumlah`؛ و `T ambil() const` تُرجع المحتوى؛ و `static int banyak()` تُرجع `jumlah`. ويُعرَّف العضو الساكن خارج الصنف:\n\n```\ntemplate <typename T>\nint Kotak<T>::jumlah = 0;\n```\n\n"
         "اقرأ n ثم n سطر في كل منها كلمة نوع (`int` أو `double` أو `string`) وقيمة واحدة. لكل سطر أنشئ `Kotak` من ذلك النوع واطبع `<النوع> ke-<k>: <المحتوى>` حيث k = `Kotak<النوع>::banyak()` بعد إنشاء الصندوق (`ke-k` = رقم k). وأخيرًا اطبع `int: <a>, double: <b>, string: <c>` — عدد الصناديق التي أُنشئت لكل نوع." + D_AR + "\n\n"
         "مثال: 4 أسطر `int 5` و `string apel` و `int 9` و `double 2.5` ←\n\n```\nint ke-1: 5\nstring ke-1: apel\nint ke-2: 9\ndouble ke-1: 2.5\nint: 2, double: 1, string: 1\n```" + WK_AR,
         "السطر الأول: n. ثم n سطر: كلمة نوع وقيمة واحدة.", "n سطر ثم سطر ملخص.", B_AR + "؛ 1 ≤ n ≤ 8"))

soal("argumen-bawaan", "mudah_sedang", "trimmed",
     NILAI + "for tt in ['int', 'double', 'string']:\n    k = r.randint(1, 3) if i == 3 else r.randint(1, 7)\n    print(k, ' '.join(nilai(tt) for _ in range(k)))\n",
     program(r'''
template <typename T = int, int N = 3>
class Penampung {
private:
    T data[N];
    int banyak;

public:
    Penampung() : banyak(0) {
    }

    bool tambah(const T &x) {
        if (banyak == N) {
            return false;
        }
        data[banyak] = x;
        banyak++;
        return true;
    }

    int kapasitas() const {
        return N;
    }

    int terisi() const {
        return banyak;
    }

    T ambil(int i) const {
        return data[i];
    }
};

template <typename T, int N>
void isiDanLaporkan(Penampung<T, N> &p) {
    int k;
    cin >> k;
    int ditolak = 0;
    for (int j = 0; j < k; j++) {
        T x;
        cin >> x;
        if (!p.tambah(x)) {
            ditolak++;
        }
    }
    cout << "Kapasitas " << p.kapasitas() << ", terisi " << p.terisi() << ", ditolak " << ditolak << ":";
    for (int j = 0; j < p.terisi(); j++) {
        cout << " " << p.ambil(j);
    }
    cout << endl;
}''', r'''    Penampung<> a;
    Penampung<double> b;
    Penampung<string, 5> c;
    isiDanLaporkan(a);
    isiDanLaporkan(b);
    isiDanLaporkan(c);''', "string"), wajib=WK,
     id=("Argumen Template Bawaan", "Seperti parameter fungsi, parameter template boleh punya **nilai bawaan**:\n\n```\ntemplate <typename T = int, int N = 3>\nclass Penampung\n```\n\nMaka `Penampung<>` berarti `Penampung<int, 3>`, `Penampung<double>` berarti `Penampung<double, 3>`, dan `Penampung<string, 5>` menyebut keduanya.\n\n"
         "Buat class template itu dengan atribut privat `T data[N]` dan `int banyak`, serta:\n\n- `bool tambah(const T &x)` — menyimpan x dan mengembalikan `true`; bila sudah berisi N nilai, x ditolak dan mengembalikan `false`;\n- `int kapasitas() const` — mengembalikan N;\n- `int terisi() const`;\n- `T ambil(int i) const`.\n\n"
         "Di `main` buat `Penampung<> a;`, `Penampung<double> b;`, dan `Penampung<string, 5> c;`. Masukan terdiri atas tiga baris — untuk a, b, lalu c — masing-masing berisi k diikuti k nilai. Coba `tambah` semua nilai menurut urutan, lalu cetak `Kapasitas <N>, terisi <t>, ditolak <d>:` diikuti tiap nilai yang tersimpan, masing-masing didahului satu spasi." + D_ID + "\n\n"
         "Untuk masukan\n\n```\n5 4 8 1 9 3\n2 1.5 2.5\n6 apel duku salak jeruk melon sawo\n```\n\nkeluarannya\n\n```\nKapasitas 3, terisi 3, ditolak 2: 4 8 1\nKapasitas 3, terisi 2, ditolak 0: 1.5 2.5\nKapasitas 5, terisi 5, ditolak 1: apel duku salak jeruk melon\n```\n\n"
         "Petunjuk: bagian baca–tambah–cetak bisa ditulis satu kali sebagai `template <typename T, int N> void isiDanLaporkan(Penampung<T, N> &p)`; kompiler menebak `T` dan `N` dari argumennya." + WK_ID,
         "Tiga baris; masing-masing: k, lalu k nilai (baris pertama bilangan bulat, kedua bilangan pecahan, ketiga kata).", "Tiga baris seperti contoh.", "1 ≤ k ≤ 7; bilangan bulat antara -50 dan 99; bilangan pecahan bersatu angka desimal antara -30.0 dan 60.0; kata terdiri atas huruf kecil"),
     en=("Default Template Arguments", "Like function parameters, template parameters may have **default values**:\n\n```\ntemplate <typename T = int, int N = 3>\nclass Penampung\n```\n\nThen `Penampung<>` means `Penampung<int, 3>`, `Penampung<double>` means `Penampung<double, 3>`, and `Penampung<string, 5>` names both.\n\n"
         "Make that class template (`Penampung` = container) with private attributes `T data[N]` and `int banyak`, and:\n\n- `bool tambah(const T &x)` (add) — stores x and returns `true`; if it already holds N values, x is rejected and it returns `false`;\n- `int kapasitas() const` (capacity) — returns N;\n- `int terisi() const` (number stored);\n- `T ambil(int i) const` (get).\n\n"
         "In `main` create `Penampung<> a;`, `Penampung<double> b;` and `Penampung<string, 5> c;`. The input has three lines — for a, b, then c — each holding k followed by k values. Try to `tambah` every value in order, then print `Kapasitas <N>, terisi <t>, ditolak <d>:` (capacity, stored, rejected) followed by each stored value, each preceded by one space." + D_EN + "\n\n"
         "For the input\n\n```\n5 4 8 1 9 3\n2 1.5 2.5\n6 apel duku salak jeruk melon sawo\n```\n\nthe output is\n\n```\nKapasitas 3, terisi 3, ditolak 2: 4 8 1\nKapasitas 3, terisi 2, ditolak 0: 1.5 2.5\nKapasitas 5, terisi 5, ditolak 1: apel duku salak jeruk melon\n```\n\n"
         "Hint: the read–add–print part can be written once as `template <typename T, int N> void isiDanLaporkan(Penampung<T, N> &p)`; the compiler deduces `T` and `N` from the argument." + WK_EN,
         "Three lines; each: k, then k values (integers on the first line, decimals on the second, words on the third).", "Three lines as in the example.", "1 ≤ k ≤ 7; integers are between -50 and 99; decimals have one decimal digit and lie between -30.0 and 60.0; words are lowercase letters"),
     ar=("وسائط القالب الافتراضية", "كمعاملات الدوال، يجوز أن تكون لمعاملات القالب **قيم افتراضية**:\n\n```\ntemplate <typename T = int, int N = 3>\nclass Penampung\n```\n\nفيكون `Penampung<>` هو `Penampung<int, 3>`، و `Penampung<double>` هو `Penampung<double, 3>`، أما `Penampung<string, 5>` فيذكر الاثنين.\n\n"
         "أنشئ ذلك القالب (`Penampung` = وعاء) بالخاصيتين الخاصتين `T data[N]` و `int banyak`، ومعه:\n\n- `bool tambah(const T &x)` (أضف) — تحفظ x وتُرجع `true`؛ وإذا كان فيه N قيمة تُرفض x وتُرجع `false`؛\n- `int kapasitas() const` (السعة) — تُرجع N؛\n- `int terisi() const` (عدد المحفوظ)؛\n- `T ambil(int i) const` (خذ).\n\n"
         "في `main` أنشئ `Penampung<> a;` و `Penampung<double> b;` و `Penampung<string, 5> c;`. المدخل ثلاثة أسطر — لـ a ثم b ثم c — في كل منها k يليه k قيمة. حاول `tambah` لكل القيم بالترتيب، ثم اطبع `Kapasitas <N>, terisi <t>, ditolak <d>:` (السعة، المحفوظ، المرفوض) يليها كل قيمة محفوظة مسبوقة بمسافة واحدة." + D_AR + "\n\n"
         "عند المدخل\n\n```\n5 4 8 1 9 3\n2 1.5 2.5\n6 apel duku salak jeruk melon sawo\n```\n\nيكون المخرج\n\n```\nKapasitas 3, terisi 3, ditolak 2: 4 8 1\nKapasitas 3, terisi 2, ditolak 0: 1.5 2.5\nKapasitas 5, terisi 5, ditolak 1: apel duku salak jeruk melon\n```\n\n"
         "تلميح: يمكن كتابة جزء القراءة والإضافة والطباعة مرة واحدة هكذا: `template <typename T, int N> void isiDanLaporkan(Penampung<T, N> &p)`؛ والمترجم يستنتج `T` و `N` من الوسيط." + WK_AR,
         "ثلاثة أسطر؛ في كل منها: k ثم k قيمة (أعداد صحيحة في الأول، وعشرية في الثاني، وكلمات في الثالث).", "ثلاثة أسطر كما في المثال.", "1 ≤ k ≤ 7؛ الأعداد الصحيحة بين -50 و 99؛ الأعداد العشرية بخانة عشرية واحدة بين -30.0 و 60.0؛ والكلمات حروف صغيرة"))

soal("anggota-template", "mudah_sedang", "trimmed",
     "n = 1 if i == 0 else r.randint(2, 4)\nprint(n)\nfor k in range(n):\n    a = r.randint(-9, 20)\n    if r.random() < 0.6:\n        b = a * 10 + r.choice([-5, 5, 3, -3, -15, 15, 7])\n    else:\n        b = r.randint(-95, 205)\n    if b % 10 == 0:\n        b += 4\n    print(a, '%.1f' % (b / 10))\n",
     program(r'''
template <typename T>
class Kotak {
private:
    T isi;

public:
    Kotak(const T &x) : isi(x) {
    }

    T ambil() const {
        return isi;
    }

    template <typename U>
    Kotak<U> sebagai() const {
        return Kotak<U>(static_cast<U>(isi));
    }

    template <typename U>
    bool lebihBesar(const Kotak<U> &lain) const {
        return isi > lain.ambil();
    }
};

string yaTidak(bool b) {
    if (b) {
        return "ya";
    }
    return "tidak";
}''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        int a;
        double b;
        cin >> a >> b;
        Kotak<int> ka(a);
        Kotak<double> kb(b);
        cout << a << " > " << b << ": " << yaTidak(ka.lebihBesar(kb)) << endl;
        Kotak<int> kc = kb.sebagai<int>();
        cout << b << " sebagai int: " << kc.ambil() << endl;
        cout << a << " > " << kc.ambil() << ": " << yaTidak(ka.lebihBesar(kc)) << endl;
    }''', "string"), wajib=WK,
     id=("Fungsi Anggota yang Juga Template", "Sebuah fungsi anggota boleh punya parameter template **sendiri**, di samping parameter class-nya. Di dalam `Kotak<T>`, method berikut menerima kotak bertipe isi apa pun:\n\n```\ntemplate <typename U>\nbool lebihBesar(const Kotak<U> &lain) const\n```\n\n"
         "Buat class template `Kotak<T>` (atribut privat `T isi`, konstruktor `Kotak(const T &x)`, `T ambil() const`) dengan dua **fungsi anggota template**:\n\n- `lebihBesar` seperti di atas — `true` bila isi kotak ini lebih besar daripada isi `lain`. `Kotak<U>` adalah class lain, jadi atribut privatnya tidak terjangkau: pakai `lain.ambil()`;\n- `template <typename U> Kotak<U> sebagai() const` — mengembalikan kotak baru berisi `static_cast<U>(isi)`.\n\n"
         "Baca n, lalu n baris berisi `int` a dan `double` b. Buat `Kotak<int> ka(a)` dan `Kotak<double> kb(b)`, lalu cetak tiga baris:\n\n- `<a> > <b>: ` diikuti `ya` atau `tidak` — hasil `ka.lebihBesar(kb)`;\n- `<b> sebagai int: <c>` — c adalah isi `kb.sebagai<int>()` (bagian pecahannya dibuang);\n- `<a> > <c>: ` diikuti `ya` atau `tidak` — hasil `ka.lebihBesar(...)` terhadap kotak hasil `sebagai<int>()` tadi.\n\n"
         "Contoh: `7 6.5` →\n\n```\n7 > 6.5: ya\n6.5 sebagai int: 6\n7 > 6: ya\n```\n\nUntuk `-2 -2.5`: `-2 > -2.5: ya`, `-2.5 sebagai int: -2`, `-2 > -2: tidak`." + WK_ID,
         "Baris pertama: n. Lalu n baris: a dan b.", "Tiga baris untuk tiap baris masukan.", "1 ≤ n ≤ 4; a antara -9 dan 20; b bersatu angka desimal (bukan 0), antara -11.0 dan 22.0"),
     en=("A Member Function That Is Itself a Template", "A member function may have a template parameter **of its own**, next to the parameter of its class. Inside `Kotak<T>` the following method accepts a box with any content type:\n\n```\ntemplate <typename U>\nbool lebihBesar(const Kotak<U> &lain) const\n```\n\n"
         "Make a class template `Kotak<T>` (box; private attribute `T isi`, constructor `Kotak(const T &x)`, `T ambil() const`) with two **member function templates**:\n\n- `lebihBesar` (is larger) as above — `true` if the content of this box is larger than the content of `lain`. `Kotak<U>` is a different class, so its private attribute is out of reach: use `lain.ambil()`;\n- `template <typename U> Kotak<U> sebagai() const` (as) — returns a new box holding `static_cast<U>(isi)`.\n\n"
         "Read n, then n lines with an `int` a and a `double` b. Create `Kotak<int> ka(a)` and `Kotak<double> kb(b)`, then print three lines:\n\n- `<a> > <b>: ` followed by `ya` (yes) or `tidak` (no) — the result of `ka.lebihBesar(kb)`;\n- `<b> sebagai int: <c>` — c is the content of `kb.sebagai<int>()` (the fraction is dropped);\n- `<a> > <c>: ` followed by `ya` or `tidak` — the result of `ka.lebihBesar(...)` against the box returned by that `sebagai<int>()`.\n\n"
         "Example: `7 6.5` →\n\n```\n7 > 6.5: ya\n6.5 sebagai int: 6\n7 > 6: ya\n```\n\nFor `-2 -2.5`: `-2 > -2.5: ya`, `-2.5 sebagai int: -2`, `-2 > -2: tidak`." + WK_EN,
         "First line: n. Then n lines: a and b.", "Three lines for each input line.", "1 ≤ n ≤ 4; a is between -9 and 20; b has one (non-zero) decimal digit and lies between -11.0 and 22.0"),
     ar=("دالة عضو هي نفسها قالب", "يجوز أن يكون للدالة العضو معامل قالب **خاص بها** إلى جانب معامل صنفها. داخل `Kotak<T>` تقبل الطريقة التالية صندوقًا محتواه من أي نوع:\n\n```\ntemplate <typename U>\nbool lebihBesar(const Kotak<U> &lain) const\n```\n\n"
         "أنشئ قالب صنف `Kotak<T>` (صندوق؛ الخاصية الخاصة `T isi` والباني `Kotak(const T &x)` و `T ambil() const`) فيه **قالبا دالتين عضوين**:\n\n- `lebihBesar` (أكبر) كما سبق — `true` إذا كان محتوى هذا الصندوق أكبر من محتوى `lain`. و `Kotak<U>` صنف آخر فلا تُطال خاصيته الخاصة: استعمل `lain.ambil()`؛\n- `template <typename U> Kotak<U> sebagai() const` (بوصفه) — تُرجع صندوقًا جديدًا يحوي `static_cast<U>(isi)`.\n\n"
         "اقرأ n ثم n سطر في كل منها `int` a و `double` b. أنشئ `Kotak<int> ka(a)` و `Kotak<double> kb(b)` ثم اطبع ثلاثة أسطر:\n\n- `<a> > <b>: ` يليه `ya` (نعم) أو `tidak` (لا) — نتيجة `ka.lebihBesar(kb)`؛\n- `<b> sebagai int: <c>` — و c محتوى `kb.sebagai<int>()` (يُحذف الكسر)؛\n- `<a> > <c>: ` يليه `ya` أو `tidak` — نتيجة `ka.lebihBesar(...)` مع الصندوق الذي أرجعته `sebagai<int>()`.\n\n"
         "مثال: `7 6.5` ←\n\n```\n7 > 6.5: ya\n6.5 sebagai int: 6\n7 > 6: ya\n```\n\nوعند `-2 -2.5`: `-2 > -2.5: ya` و `-2.5 sebagai int: -2` و `-2 > -2: tidak`." + WK_AR,
         "السطر الأول: n. ثم n سطر: a و b.", "ثلاثة أسطر لكل سطر من المدخل.", "1 ≤ n ≤ 4؛ a بين -9 و 20؛ و b بخانة عشرية واحدة (غير صفر) بين -11.0 و 22.0"))

# ================================= SEDANG (6) =================================

soal("antrean-generik", "sedang", "trimmed",
     NILAI + "print(t)\nm = r.randint(6, 14)\nfor k in range(m):\n    p = r.choice(['masuk', 'masuk', 'masuk', 'keluar', 'keluar'])\n    if i == 2:\n        p = 'masuk' if k < 6 else 'keluar'\n    if i == 3 and k == 0:\n        p = 'keluar'\n    if p == 'masuk':\n        print(p, nilai(t))\n    else:\n        print(p)\nprint('selesai')\n",
     program(r'''
template <typename T, int N>
class Antrean {
private:
    T data[N];
    int depan;
    int banyak;

public:
    Antrean() : depan(0), banyak(0) {
    }

    int ukuran() const {
        return banyak;
    }

    bool masuk(const T &x) {
        if (banyak == N) {
            return false;
        }
        data[(depan + banyak) % N] = x;
        banyak++;
        return true;
    }

    bool keluar(T &hasil) {
        if (banyak == 0) {
            return false;
        }
        hasil = data[depan];
        depan = (depan + 1) % N;
        banyak--;
        return true;
    }

    T lihat(int i) const {
        return data[(depan + i) % N];
    }
};

template <typename T>
void coba() {
    Antrean<T, 4> antrean;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "masuk") {
            T x;
            cin >> x;
            if (antrean.masuk(x)) {
                cout << x << " masuk" << endl;
            } else {
                cout << "Penuh" << endl;
            }
        } else {
            T x = T();
            if (antrean.keluar(x)) {
                cout << x << " keluar" << endl;
            } else {
                cout << "Kosong" << endl;
            }
        }
    }
    cout << "Isi:";
    if (antrean.ukuran() == 0) {
        cout << " -";
    }
    for (int k = 0; k < antrean.ukuran(); k++) {
        cout << " " << antrean.lihat(k);
    }
    cout << endl;
}''', tiga("coba"), "string"), wajib=WK,
     id=("Antrean Melingkar", "Antrean (*queue*): yang masuk pertama keluar pertama. Buat class template dengan satu parameter tipe dan satu parameter non-tipe:\n\n```\ntemplate <typename T, int N>\nclass Antrean\n```\n\n"
         "Isinya disimpan di `T data[N]` sebagai **larik melingkar**: catat indeks `depan` dan `banyak`; elemen ke-i dari depan berada di `data[(depan + i) % N]`, sehingga tidak ada elemen yang perlu digeser. Sediakan:\n\n"
         "- `bool masuk(const T &x)` — menaruh x di belakang; `false` bila antrean sudah berisi N nilai;\n- `bool keluar(T &hasil)` — melepas nilai terdepan ke `hasil`; `false` bila kosong;\n- `int ukuran() const`;\n- `T lihat(int i) const` — nilai ke-i dari depan (0 = terdepan), tanpa melepasnya.\n\n"
         "Baris pertama masukan adalah kata tipe (`int`, `double`, atau `string`); program memakai `Antrean<tipe, 4>`. Lalu perintah sampai `selesai`:\n\n- `masuk <x>` — cetak `<x> masuk`, atau `Penuh` bila ditolak;\n- `keluar` — cetak `<x> keluar`, atau `Kosong`.\n\nSetelah `selesai`, cetak `Isi:` diikuti isi antrean dari depan ke belakang, masing-masing didahului satu spasi; bila kosong cetak `Isi: -`. Jangan memakai `std::queue`." + D_ID + "\n\n"
         "Contoh: `int`, lalu `masuk 1`, `masuk 2`, `masuk 3`, `masuk 4`, `masuk 5`, `keluar`, `masuk 6`, `keluar`, `selesai` →\n\n```\n1 masuk\n2 masuk\n3 masuk\n4 masuk\nPenuh\n1 keluar\n6 masuk\n2 keluar\nIsi: 3 4 6\n```" + P_ID + WK_ID,
         "Baris pertama: kata tipe. Lalu perintah, diakhiri `selesai`.", "Satu baris untuk tiap perintah, lalu baris `Isi:`.", B_ID + "; paling banyak 14 perintah"),
     en=("A Circular Queue", "A queue (`Antrean`): first in, first out. Make a class template with one type parameter and one non-type parameter:\n\n```\ntemplate <typename T, int N>\nclass Antrean\n```\n\n"
         "Its contents are kept in `T data[N]` as a **circular array**: record the index `depan` (front) and `banyak` (count); the i-th element from the front is at `data[(depan + i) % N]`, so no element ever has to be shifted. Provide:\n\n"
         "- `bool masuk(const T &x)` (enqueue) — puts x at the back; `false` if the queue already holds N values;\n- `bool keluar(T &hasil)` (dequeue) — moves the front value into `hasil` and removes it; `false` if empty;\n- `int ukuran() const` (size);\n- `T lihat(int i) const` (peek) — the i-th value from the front (0 = front), without removing it.\n\n"
         "The first input line is a type word (`int`, `double` or `string`); the program uses `Antrean<type, 4>`. Then commands up to `selesai` (done):\n\n- `masuk <x>` — print `<x> masuk`, or `Penuh` (full) if it is rejected;\n- `keluar` — print `<x> keluar`, or `Kosong` (empty).\n\nAfter `selesai`, print `Isi:` (contents) followed by the queue from front to back, each value preceded by one space; if it is empty print `Isi: -`. Do not use `std::queue`." + D_EN + "\n\n"
         "Example: `int`, then `masuk 1`, `masuk 2`, `masuk 3`, `masuk 4`, `masuk 5`, `keluar`, `masuk 6`, `keluar`, `selesai` →\n\n```\n1 masuk\n2 masuk\n3 masuk\n4 masuk\nPenuh\n1 keluar\n6 masuk\n2 keluar\nIsi: 3 4 6\n```" + P_EN + WK_EN,
         "First line: the type word. Then commands, ending with `selesai`.", "One line for each command, then the `Isi:` line.", B_EN + "; at most 14 commands"),
     ar=("طابور دائري", "الطابور (`Antrean`): الداخل أولًا يخرج أولًا. أنشئ قالب صنف بمعامل نوع واحد ومعامل غير نوعي واحد:\n\n```\ntemplate <typename T, int N>\nclass Antrean\n```\n\n"
         "يُحفظ محتواه في `T data[N]` على شكل **مصفوفة دائرية**: سجِّل الفهرس `depan` (المقدمة) و `banyak` (العدد)؛ والعنصر رقم i من المقدمة في `data[(depan + i) % N]`، فلا يُزاح أي عنصر. وفِّر:\n\n"
         "- `bool masuk(const T &x)` (ادخل) — تضع x في المؤخرة؛ و `false` إذا كان في الطابور N قيمة؛\n- `bool keluar(T &hasil)` (اخرج) — تنقل قيمة المقدمة إلى `hasil` وتزيلها؛ و `false` إذا كان فارغًا؛\n- `int ukuran() const` (الحجم)؛\n- `T lihat(int i) const` (انظر) — القيمة رقم i من المقدمة (0 = المقدمة) بلا إزالتها.\n\n"
         "السطر الأول من المدخل كلمة النوع (`int` أو `double` أو `string`)؛ والبرنامج يستعمل `Antrean<النوع, 4>`. ثم أوامر حتى `selesai` (انتهى):\n\n- `masuk <x>` — اطبع `<x> masuk` أو `Penuh` (ممتلئ) إذا رُفضت؛\n- `keluar` — اطبع `<x> keluar` أو `Kosong` (فارغ).\n\nبعد `selesai` اطبع `Isi:` (المحتوى) يليه الطابور من المقدمة إلى المؤخرة، وكل قيمة مسبوقة بمسافة واحدة؛ وإذا كان فارغًا فاطبع `Isi: -`. لا تستعمل `std::queue`." + D_AR + "\n\n"
         "مثال: `int` ثم `masuk 1` و `masuk 2` و `masuk 3` و `masuk 4` و `masuk 5` و `keluar` و `masuk 6` و `keluar` و `selesai` ←\n\n```\n1 masuk\n2 masuk\n3 masuk\n4 masuk\nPenuh\n1 keluar\n6 masuk\n2 keluar\nIsi: 3 4 6\n```" + P_AR + WK_AR,
         "السطر الأول: كلمة النوع. ثم الأوامر منتهية بـ `selesai`.", "سطر لكل أمر ثم سطر `Isi:`.", B_AR + "؛ 14 أمرًا على الأكثر"))

soal("larik-dinamis", "sedang", "trimmed",
     NILAI + "n = {2: 1, 3: 2}.get(i, r.randint(3, 12))\nprint(t, n)\nprint(' '.join(nilai(t) for _ in range(n)))\n",
     program(r'''
template <typename T>
class LarikDinamis {
private:
    T *data;
    int banyak;
    int daya;

public:
    LarikDinamis() : data(new T[2]), banyak(0), daya(2) {
    }

    LarikDinamis(const LarikDinamis &lain) : data(new T[lain.daya]), banyak(lain.banyak), daya(lain.daya) {
        for (int k = 0; k < banyak; k++) {
            data[k] = lain.data[k];
        }
    }

    LarikDinamis &operator=(const LarikDinamis &lain) = delete;

    ~LarikDinamis() {
        delete[] data;
    }

    void tambah(const T &x) {
        if (banyak == daya) {
            T *baru = new T[daya * 2];
            for (int k = 0; k < banyak; k++) {
                baru[k] = data[k];
            }
            delete[] data;
            data = baru;
            cout << "Kapasitas: " << daya << " -> " << daya * 2 << endl;
            daya = daya * 2;
        }
        data[banyak] = x;
        banyak++;
    }

    T &operator[](int i) {
        return data[i];
    }

    const T &operator[](int i) const {
        return data[i];
    }

    int ukuran() const {
        return banyak;
    }

    int kapasitas() const {
        return daya;
    }
};

template <typename T>
void cetak(const string &judul, const LarikDinamis<T> &larik) {
    cout << judul << ":";
    for (int k = 0; k < larik.ukuran(); k++) {
        cout << " " << larik[k];
    }
    cout << endl;
}

template <typename T>
void coba() {
    int n;
    cin >> n;
    LarikDinamis<T> asli;
    for (int k = 0; k < n; k++) {
        T x;
        cin >> x;
        asli.tambah(x);
    }
    cout << "Ukuran " << asli.ukuran() << ", kapasitas " << asli.kapasitas() << endl;
    LarikDinamis<T> salinan = asli;
    asli[0] = asli[n - 1];
    cetak("Asli", asli);
    cetak("Salinan", salinan);
}''', tiga("coba"), "string"), wajib=WK,
     id=("Larik Dinamis", "Buat class template `LarikDinamis<T>`: larik yang tumbuh sendiri, disimpan di memori dinamis (`new T[...]` / `delete[]`). Jangan memakai `std::vector`.\n\n"
         "- Atribut privat: `T *data`, `int banyak`, `int daya` (kapasitas).\n- Konstruktor: kapasitas awal **2**, belum berisi.\n- `void tambah(const T &x)`: bila larik penuh, lebih dulu sediakan larik baru berkapasitas **dua kali lipat**, salin isinya, hapus larik lama, dan cetak `Kapasitas: <lama> -> <baru>`; lalu simpan x di belakang.\n- `T &operator[](int i)` dan versi `const`-nya.\n- `int ukuran() const`, `int kapasitas() const`.\n- **Konstruktor salin** yang menyalin isi ke larik baru (*deep copy*) dan destruktor yang membebaskan memori.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), n, dan n nilai; `tambah` semuanya ke `LarikDinamis<tipe> asli`. Cetak `Ukuran <n>, kapasitas <k>`. Lalu buat `LarikDinamis<tipe> salinan = asli;`, jalankan `asli[0] = asli[n - 1];`, dan cetak `Asli:` serta `Salinan:` masing-masing diikuti isinya (tiap elemen didahului satu spasi). Karena salinannya mandiri, isinya tidak ikut berubah." + D_ID + "\n\n"
         "Untuk `int 5` lalu `4 8 1 9 3`:\n\n```\nKapasitas: 2 -> 4\nKapasitas: 4 -> 8\nUkuran 5, kapasitas 8\nAsli: 3 8 1 9 3\nSalinan: 4 8 1 9 3\n```" + P_ID + WK_ID,
         "Baris pertama: kata tipe dan n. Baris kedua: n nilai.", "Baris `Kapasitas: ...` tiap kali larik tumbuh, lalu tiga baris seperti contoh.", B_ID + "; 1 ≤ n ≤ 12"),
     en=("A Dynamic Array", "Make a class template `LarikDinamis<T>` (dynamic array): an array that grows by itself, kept in dynamic memory (`new T[...]` / `delete[]`). Do not use `std::vector`.\n\n"
         "- Private attributes: `T *data`, `int banyak` (count), `int daya` (capacity).\n- Constructor: initial capacity **2**, nothing stored.\n- `void tambah(const T &x)` (append): if the array is full, first allocate a new array of **twice** the capacity, copy the contents, delete the old array and print `Kapasitas: <old> -> <new>`; then store x at the end.\n- `T &operator[](int i)` and its `const` version.\n- `int ukuran() const` (size), `int kapasitas() const` (capacity).\n- A **copy constructor** that copies the contents into a new array (deep copy) and a destructor that frees the memory.\n\n"
         "Read a type word (`int`, `double` or `string`), n and n values; `tambah` them all to `LarikDinamis<type> asli` (original). Print `Ukuran <n>, kapasitas <k>`. Then create `LarikDinamis<type> salinan = asli;` (copy), run `asli[0] = asli[n - 1];`, and print `Asli:` and `Salinan:`, each followed by its contents (every element preceded by one space). Because the copy is independent, its contents do not change." + D_EN + "\n\n"
         "For `int 5` then `4 8 1 9 3`:\n\n```\nKapasitas: 2 -> 4\nKapasitas: 4 -> 8\nUkuran 5, kapasitas 8\nAsli: 3 8 1 9 3\nSalinan: 4 8 1 9 3\n```" + P_EN + WK_EN,
         "First line: the type word and n. Second line: n values.", "A `Kapasitas: ...` line each time the array grows, then three lines as in the example.", B_EN + "; 1 ≤ n ≤ 12"),
     ar=("مصفوفة ديناميكية", "أنشئ قالب صنف `LarikDinamis<T>` (مصفوفة ديناميكية): مصفوفة تكبر من تلقاء نفسها وتُحفظ في الذاكرة الديناميكية (`new T[...]` / `delete[]`). لا تستعمل `std::vector`.\n\n"
         "- الخصائص الخاصة: `T *data` و `int banyak` (العدد) و `int daya` (السعة).\n- الباني: السعة الابتدائية **2** ولا شيء محفوظ.\n- `void tambah(const T &x)` (أضف): إذا امتلأت المصفوفة فاحجز أولًا مصفوفة جديدة سعتها **الضعف**، وانسخ المحتوى، واحذف القديمة، واطبع `Kapasitas: <القديمة> -> <الجديدة>`؛ ثم احفظ x في الآخر.\n- `T &operator[](int i)` ونسختها `const`.\n- `int ukuran() const` (الحجم) و `int kapasitas() const` (السعة).\n- **بانٍ ناسخ** ينسخ المحتوى إلى مصفوفة جديدة (نسخ عميق) وهادم يحرر الذاكرة.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) و n و n قيمة؛ وأضفها كلها بـ `tambah` إلى `LarikDinamis<النوع> asli` (الأصل). اطبع `Ukuran <n>, kapasitas <k>`. ثم أنشئ `LarikDinamis<النوع> salinan = asli;` (النسخة) ونفّذ `asli[0] = asli[n - 1];` واطبع `Asli:` و `Salinan:` كلًّا يليه محتواه (كل عنصر مسبوق بمسافة واحدة). ولأن النسخة مستقلة فمحتواها لا يتغير." + D_AR + "\n\n"
         "عند `int 5` ثم `4 8 1 9 3`:\n\n```\nKapasitas: 2 -> 4\nKapasitas: 4 -> 8\nUkuran 5, kapasitas 8\nAsli: 3 8 1 9 3\nSalinan: 4 8 1 9 3\n```" + P_AR + WK_AR,
         "السطر الأول: كلمة النوع و n. السطر الثاني: n قيمة.", "سطر `Kapasitas: ...` كلما كبرت المصفوفة، ثم ثلاثة أسطر كما في المثال.", B_AR + "؛ 1 ≤ n ≤ 12"))

soal("rentang-nilai", "sedang", "trimmed",
     NILAI + "tt = ['int', 'prajurit', 'string'][i % 3]\n\n\ndef butir():\n    if tt == 'prajurit':\n        return r.choice(NAMA) + ' ' + str(r.randint(20, 99))\n    return nilai(tt)\n\n\nn = 1 if i == 3 else r.randint(2, 8)\nprint(tt)\nprint(n)\nfor _ in range(n):\n    print(butir())\nq = r.randint(2, 4)\nprint(q)\nfor _ in range(q):\n    print(butir())\n",
     program(PRAJURIT + r'''
template <typename T>
class Rentang {
private:
    T kecil;
    T besar;
    int n;

public:
    Rentang() : kecil(), besar(), n(0) {
    }

    void catat(const T &x) {
        if (n == 0) {
            kecil = x;
            besar = x;
        } else {
            if (x < kecil) {
                kecil = x;
            }
            if (besar < x) {
                besar = x;
            }
        }
        n++;
    }

    int banyak() const {
        return n;
    }

    T terkecil() const {
        return kecil;
    }

    T terbesar() const {
        return besar;
    }

    bool memuat(const T &x) const {
        return !(x < kecil) && !(besar < x);
    }
};

template <typename T>
void coba() {
    int n, q;
    cin >> n;
    Rentang<T> rentang;
    for (int k = 0; k < n; k++) {
        T x;
        cin >> x;
        rentang.catat(x);
    }
    cout << "Banyak: " << rentang.banyak() << endl;
    cout << "Terkecil: " << rentang.terkecil() << endl;
    cout << "Terbesar: " << rentang.terbesar() << endl;
    cin >> q;
    for (int k = 0; k < q; k++) {
        T x;
        cin >> x;
        if (rentang.memuat(x)) {
            cout << x << ": di dalam" << endl;
        } else {
            cout << x << ": di luar" << endl;
        }
    }
}''', r'''    string tipe;
    cin >> tipe;
    if (tipe == "int") {
        coba<int>();
    } else if (tipe == "string") {
        coba<string>();
    } else {
        coba<Prajurit>();
    }''', "string"), wajib=WK,
     id=("Rentang Nilai", "Sebuah class template menuntut hal tertentu dari tipe yang diisikan kepadanya. `Rentang<T>` di bawah ini hanya memakai **operator `<`** milik `T` (dan konstruktor tanpa parameternya); program yang mencetak dan membaca nilainya memakai `<<` dan `>>`. Tipe apa pun yang menyediakan itu boleh dipakai — termasuk class buatan sendiri.\n\n"
         "Buat class template `Rentang<T>` yang mencatat nilai terkecil dan terbesar dari nilai-nilai yang pernah diberikan kepadanya:\n\n- `void catat(const T &x)`;\n- `int banyak() const` — banyak nilai yang sudah dicatat;\n- `T terkecil() const`, `T terbesar() const` — bila ada yang setara, yang dicatat **lebih dulu** yang dipertahankan;\n- `bool memuat(const T &x) const` — `true` bila x tidak lebih kecil dari yang terkecil dan tidak lebih besar dari yang terbesar.\n\n"
         "Buat class `Prajurit` (`string nama`, `int kekuatan`, konstruktor tanpa parameter) dengan `operator<` yang membandingkan `kekuatan`, `operator<<` yang mencetak `<nama>(<kekuatan>)`, dan `operator>>` yang membaca nama lalu kekuatan.\n\n"
         "Baris pertama masukan: `int`, `string`, atau `prajurit`. Lalu n dan n nilai (satu per baris; prajurit ditulis `<nama> <kekuatan>`), lalu q dan q nilai yang ditanyakan. Catat n nilai itu, cetak `Banyak: ...`, `Terkecil: ...`, `Terbesar: ...`, lalu untuk tiap nilai yang ditanyakan cetak `<x>: di dalam` atau `<x>: di luar`.\n\n"
         "Contoh: `prajurit`; 3 nilai `Budi 70`, `Citra 40`, `Dewi 70`; 2 pertanyaan `Eko 55`, `Fajar 90` →\n\n```\nBanyak: 3\nTerkecil: Citra(40)\nTerbesar: Budi(70)\nEko(55): di dalam\nFajar(90): di luar\n```" + WK_ID,
         "Baris pertama: kata tipe. Baris kedua: n. Lalu n baris nilai. Lalu q dan q baris nilai.", "Tiga baris ringkasan, lalu q baris.", "1 ≤ n ≤ 8; 1 ≤ q ≤ 4; bilangan bulat antara -50 dan 99; kata terdiri atas huruf kecil; nama satu kata; kekuatan 20 sampai 99"),
     en=("A Range of Values", "A class template demands certain things from the type put into it. `Rentang<T>` below uses only **operator `<`** of `T` (and its constructor without parameters); the program that prints and reads the values uses `<<` and `>>`. Any type that supplies those may be used — including a class of your own.\n\n"
         "Make a class template `Rentang<T>` (range) that records the smallest and the largest of the values given to it:\n\n- `void catat(const T &x)` (record);\n- `int banyak() const` — how many values have been recorded;\n- `T terkecil() const` (smallest), `T terbesar() const` (largest) — if several are equivalent, the one recorded **first** is kept;\n- `bool memuat(const T &x) const` (contains) — `true` if x is not smaller than the smallest and not larger than the largest.\n\n"
         "Make a class `Prajurit` (soldier; `string nama`, `int kekuatan` (strength), a constructor without parameters) with an `operator<` that compares `kekuatan`, an `operator<<` that prints `<name>(<strength>)`, and an `operator>>` that reads the name and then the strength.\n\n"
         "First input line: `int`, `string` or `prajurit`. Then n and n values (one per line; a soldier is written `<name> <strength>`), then q and q values to ask about. Record the n values, print `Banyak: ...`, `Terkecil: ...`, `Terbesar: ...`, and then for each asked value print `<x>: di dalam` (inside) or `<x>: di luar` (outside).\n\n"
         "Example: `prajurit`; 3 values `Budi 70`, `Citra 40`, `Dewi 70`; 2 questions `Eko 55`, `Fajar 90` →\n\n```\nBanyak: 3\nTerkecil: Citra(40)\nTerbesar: Budi(70)\nEko(55): di dalam\nFajar(90): di luar\n```" + WK_EN,
         "First line: the type word. Second line: n. Then n lines of values. Then q and q lines of values.", "Three summary lines, then q lines.", "1 ≤ n ≤ 8; 1 ≤ q ≤ 4; integers are between -50 and 99; words are lowercase letters; names are single words; strength is 20 to 99"),
     ar=("مدى القيم", "قالب الصنف يطلب أشياء معينة من النوع الذي يوضع فيه. `Rentang<T>` أدناه يستعمل **العامل `<`** فقط من `T` (وبانيه بلا معاملات)؛ والبرنامج الذي يطبع القيم ويقرؤها يستعمل `<<` و `>>`. فكل نوع يوفّر ذلك يجوز استعماله — ومنه صنف من صنعك.\n\n"
         "أنشئ قالب صنف `Rentang<T>` (مدى) يسجّل أصغر القيم التي أُعطيت له وأكبرها:\n\n- `void catat(const T &x)` (سجِّل)؛\n- `int banyak() const` — عدد القيم المسجلة؛\n- `T terkecil() const` (الأصغر) و `T terbesar() const` (الأكبر) — إذا تكافأت عدة قيم فالمحتفَظ بها هي المسجلة **أولًا**؛\n- `bool memuat(const T &x) const` (يحوي) — `true` إذا لم تكن x أصغر من الأصغر ولا أكبر من الأكبر.\n\n"
         "أنشئ صنفًا `Prajurit` (جندي؛ `string nama` و `int kekuatan` (القوة) وبانٍ بلا معاملات) فيه `operator<` يقارن `kekuatan`، و `operator<<` يطبع `<الاسم>(<القوة>)`، و `operator>>` يقرأ الاسم ثم القوة.\n\n"
         "السطر الأول من المدخل: `int` أو `string` أو `prajurit`. ثم n و n قيمة (واحدة في كل سطر؛ والجندي يُكتب `<الاسم> <القوة>`)، ثم q و q قيمة يُسأل عنها. سجِّل القيم n واطبع `Banyak: ...` و `Terkecil: ...` و `Terbesar: ...`، ثم لكل قيمة مسؤول عنها اطبع `<x>: di dalam` (داخل) أو `<x>: di luar` (خارج).\n\n"
         "مثال: `prajurit`؛ 3 قيم `Budi 70` و `Citra 40` و `Dewi 70`؛ وسؤالان `Eko 55` و `Fajar 90` ←\n\n```\nBanyak: 3\nTerkecil: Citra(40)\nTerbesar: Budi(70)\nEko(55): di dalam\nFajar(90): di luar\n```" + WK_AR,
         "السطر الأول: كلمة النوع. السطر الثاني: n. ثم n سطر قيم. ثم q و q سطر قيم.", "ثلاثة أسطر ملخص ثم q سطر.", "1 ≤ n ≤ 8؛ 1 ≤ q ≤ 4؛ الأعداد الصحيحة بين -50 و 99؛ الكلمات حروف صغيرة؛ الأسماء كلمات مفردة؛ والقوة من 20 إلى 99"))

soal("urutkan-dengan-pembanding", "sedang", "trimmed",
     NILAI + "tt = ['int', 'prajurit', 'string'][i % 3]\nkunci = {'int': ['naik', 'turun'], 'string': ['naik', 'turun', 'panjang'], 'prajurit': ['nama', 'kekuatan']}[tt]\n"
     "n = 1 if i == 5 else r.randint(3, 10)\nprint(tt, kunci[(i // 3) % len(kunci)])\nprint(n)\nif tt == 'prajurit':\n    for nama in r.sample(NAMA, n):\n        print(nama, r.choice([50, 60, 70, 80, 90]))\nelse:\n    print(' '.join(nilai(tt) for _ in range(n)))\n",
     program(r'''
struct Prajurit {
    string nama;
    int kekuatan;
};

ostream &operator<<(ostream &keluar, const Prajurit &p) {
    keluar << p.nama << "(" << p.kekuatan << ")";
    return keluar;
}

istream &operator>>(istream &masuk, Prajurit &p) {
    masuk >> p.nama >> p.kekuatan;
    return masuk;
}

template <typename T, typename Banding>
void urutkan(T data[], int n, Banding lebihDulu) {
    for (int k = 1; k < n; k++) {
        T x = data[k];
        int j = k - 1;
        while (j >= 0 && lebihDulu(x, data[j])) {
            data[j + 1] = data[j];
            j--;
        }
        data[j + 1] = x;
    }
}

bool intNaik(int a, int b) {
    return a < b;
}

bool intTurun(int a, int b) {
    return a > b;
}

bool kataNaik(const string &a, const string &b) {
    return a < b;
}

bool kataTurun(const string &a, const string &b) {
    return a > b;
}

bool kataPanjang(const string &a, const string &b) {
    return a.size() < b.size();
}

bool menurutNama(const Prajurit &a, const Prajurit &b) {
    return a.nama < b.nama;
}

bool menurutKekuatan(const Prajurit &a, const Prajurit &b) {
    return a.kekuatan > b.kekuatan;
}

template <typename T, typename Banding>
void proses(Banding lebihDulu) {
    int n;
    cin >> n;
    T data[10];
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    urutkan(data, n, lebihDulu);
    for (int k = 0; k < n; k++) {
        if (k > 0) {
            cout << " ";
        }
        cout << data[k];
    }
    cout << endl;
}''', r'''    string tipe, kunci;
    cin >> tipe >> kunci;
    if (tipe == "int") {
        if (kunci == "naik") {
            proses<int>(intNaik);
        } else {
            proses<int>(intTurun);
        }
    } else if (tipe == "string") {
        if (kunci == "naik") {
            proses<string>(kataNaik);
        } else if (kunci == "turun") {
            proses<string>(kataTurun);
        } else {
            proses<string>(kataPanjang);
        }
    } else {
        if (kunci == "nama") {
            proses<Prajurit>(menurutNama);
        } else {
            proses<Prajurit>(menurutKekuatan);
        }
    }''', "string"), wajib=WF,
     id=("Urutkan dengan Pembanding", "Parameter tipe sebuah template boleh diisi **fungsi**. Dengan begitu cara membandingkan tidak ditanam di dalam pengurutan, melainkan dikirim dari luar:\n\n```\ntemplate <typename T, typename Banding>\nvoid urutkan(T data[], int n, Banding lebihDulu)\n```\n\n`lebihDulu(a, b)` mengembalikan `true` bila a harus berada di depan b. Yang dikirim boleh nama fungsi biasa atau lambda; kompiler menebak tipe `Banding`.\n\n"
         "Tulis `urutkan` sendiri (tanpa `std::sort`) sebagai pengurutan **stabil** — misalnya pengurutan sisip (*insertion sort*): dua elemen yang tidak saling mendahului menurut `lebihDulu` tetap dalam urutan masukan.\n\n"
         "Baris pertama masukan berisi tipe dan kunci urut:\n\n- `int naik`, `int turun` — bilangan bulat dari kecil ke besar / besar ke kecil;\n- `string naik`, `string turun` — kata menurut abjad / kebalikannya;\n- `string panjang` — kata dari yang terpendek;\n- `prajurit nama` — menurut nama, sesuai abjad;\n- `prajurit kekuatan` — dari kekuatan terbesar.\n\n"
         "Baris kedua n. Lalu n bilangan atau n kata dalam satu baris; untuk prajurit, n baris `<nama> <kekuatan>`. `Prajurit` cukup berupa `struct` dengan `string nama` dan `int kekuatan`, ditambah `operator<<` yang mencetak `<nama>(<kekuatan>)`. Cetak hasil pengurutan dalam satu baris, dipisahkan spasi.\n\n"
         "Contoh: `prajurit kekuatan`, n = 4, `Budi 70`, `Citra 90`, `Dewi 70`, `Eko 80` → `Citra(90) Eko(80) Budi(70) Dewi(70)`. Untuk `string panjang`, n = 4, `salak apel duku melon` → `apel duku salak melon`." + WF_ID,
         "Baris pertama: tipe dan kunci urut. Baris kedua: n. Lalu datanya.", "Satu baris: data terurut.", "1 ≤ n ≤ 10; bilangan bulat antara -50 dan 99; kata terdiri atas huruf kecil; nama prajurit berbeda-beda; kekuatan 50 sampai 90"),
     en=("Sorting with a Comparator", "A type parameter of a template may be filled by a **function**. That way the manner of comparing is not built into the sort but passed in from outside:\n\n```\ntemplate <typename T, typename Banding>\nvoid urutkan(T data[], int n, Banding lebihDulu)\n```\n\n`lebihDulu(a, b)` (comes first) returns `true` if a must stand before b. What is passed may be the name of an ordinary function or a lambda; the compiler deduces the type `Banding`.\n\n"
         "Write `urutkan` (sort) yourself (without `std::sort`) as a **stable** sort — for instance insertion sort: two elements neither of which comes first according to `lebihDulu` stay in input order.\n\n"
         "The first input line holds the type and the sort key:\n\n- `int naik`, `int turun` — integers ascending / descending;\n- `string naik`, `string turun` — words in alphabetical order / the reverse;\n- `string panjang` — words from the shortest;\n- `prajurit nama` — by name, alphabetically;\n- `prajurit kekuatan` — from the greatest strength.\n\n"
         "The second line is n. Then n integers or n words on one line; for soldiers, n lines `<name> <strength>`. `Prajurit` (soldier) can simply be a `struct` with `string nama` and `int kekuatan`, plus an `operator<<` that prints `<name>(<strength>)`. Print the sorted result on one line, separated by spaces.\n\n"
         "Example: `prajurit kekuatan`, n = 4, `Budi 70`, `Citra 90`, `Dewi 70`, `Eko 80` → `Citra(90) Eko(80) Budi(70) Dewi(70)`. For `string panjang`, n = 4, `salak apel duku melon` → `apel duku salak melon`." + WF_EN,
         "First line: the type and the sort key. Second line: n. Then the data.", "One line: the sorted data.", "1 ≤ n ≤ 10; integers are between -50 and 99; words are lowercase letters; soldiers' names all differ; strength is 50 to 90"),
     ar=("ترتيب بدالة مقارنة", "يجوز أن يُملأ معامل النوع في القالب **بدالة**. بذلك لا تُزرع طريقة المقارنة داخل الترتيب بل تُرسل من الخارج:\n\n```\ntemplate <typename T, typename Banding>\nvoid urutkan(T data[], int n, Banding lebihDulu)\n```\n\n`lebihDulu(a, b)` (يسبق) تُرجع `true` إذا وجب أن يكون a قبل b. والمرسَل قد يكون اسم دالة عادية أو lambda؛ والمترجم يستنتج النوع `Banding`.\n\n"
         "اكتب `urutkan` (رتِّب) بنفسك (بلا `std::sort`) ترتيبًا **مستقرًّا** — كالترتيب بالإدراج: العنصران اللذان لا يسبق أحدهما الآخر بحسب `lebihDulu` يبقيان بترتيب المدخل.\n\n"
         "في السطر الأول من المدخل النوع ومفتاح الترتيب:\n\n- `int naik` و `int turun` — أعداد صحيحة تصاعديًا / تنازليًا؛\n- `string naik` و `string turun` — كلمات بالترتيب الأبجدي / عكسه؛\n- `string panjang` — كلمات من الأقصر؛\n- `prajurit nama` — بحسب الاسم أبجديًا؛\n- `prajurit kekuatan` — من القوة الكبرى.\n\n"
         "في السطر الثاني n. ثم n عدد أو n كلمة في سطر واحد؛ وللجنود n سطر `<الاسم> <القوة>`. يكفي أن يكون `Prajurit` (جندي) `struct` فيه `string nama` و `int kekuatan` مع `operator<<` يطبع `<الاسم>(<القوة>)`. اطبع نتيجة الترتيب في سطر واحد تفصل بينها مسافات.\n\n"
         "مثال: `prajurit kekuatan` و n = 4 و `Budi 70` و `Citra 90` و `Dewi 70` و `Eko 80` ← `Citra(90) Eko(80) Budi(70) Dewi(70)`. وعند `string panjang` و n = 4 و `salak apel duku melon` ← `apel duku salak melon`." + WF_AR,
         "السطر الأول: النوع ومفتاح الترتيب. السطر الثاني: n. ثم البيانات.", "سطر واحد: البيانات مرتبة.", "1 ≤ n ≤ 10؛ الأعداد الصحيحة بين -50 و 99؛ الكلمات حروف صغيرة؛ أسماء الجنود مختلفة؛ والقوة من 50 إلى 90"))

soal("kamus-generik", "sedang", "trimmed",
     NILAI + "tk = ['string', 'int'][i % 2]\ntv = ['int', 'string'][(i // 2) % 2]\nprint(tk, tv)\nkolam = []\nwhile len(kolam) < 5:\n    k = nilai(tk)\n    if k not in kolam:\n        kolam.append(k)\nm = r.randint(5, 12)\nfor j in range(m):\n    if (j == 0 and i == 4) or r.random() < 0.35:\n        print('ambil', r.choice(kolam))\n    else:\n        print('pasang', r.choice(kolam[:4]), nilai(tv))\nprint('selesai')\n",
     program(r'''
template <typename K, typename V>
class Kamus {
private:
    K kunci[50];
    V nilai[50];
    int banyak;

    int posisi(const K &k) const {
        for (int j = 0; j < banyak; j++) {
            if (kunci[j] == k) {
                return j;
            }
        }
        return -1;
    }

public:
    Kamus() : banyak(0) {
    }

    void pasang(const K &k, const V &v) {
        int p = posisi(k);
        if (p >= 0) {
            nilai[p] = v;
        } else {
            kunci[banyak] = k;
            nilai[banyak] = v;
            banyak++;
        }
    }

    bool ambil(const K &k, V &hasil) const {
        int p = posisi(k);
        if (p < 0) {
            return false;
        }
        hasil = nilai[p];
        return true;
    }

    int ukuran() const {
        return banyak;
    }

    void cetak() const {
        for (int j = 0; j < banyak; j++) {
            cout << kunci[j] << " = " << nilai[j] << endl;
        }
    }
};

template <typename K, typename V>
void jalankan() {
    Kamus<K, V> kamus;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        K k;
        cin >> k;
        if (perintah == "pasang") {
            V v;
            cin >> v;
            kamus.pasang(k, v);
        } else {
            V v = V();
            if (kamus.ambil(k, v)) {
                cout << k << " = " << v << endl;
            } else {
                cout << k << " tidak ada" << endl;
            }
        }
    }
    cout << "Ukuran: " << kamus.ukuran() << endl;
    kamus.cetak();
}''', r'''    string tipeKunci, tipeNilai;
    cin >> tipeKunci >> tipeNilai;
    if (tipeKunci == "int" && tipeNilai == "int") {
        jalankan<int, int>();
    } else if (tipeKunci == "int") {
        jalankan<int, string>();
    } else if (tipeNilai == "int") {
        jalankan<string, int>();
    } else {
        jalankan<string, string>();
    }''', "string"), wajib=WK,
     id=("Kamus Dua Tipe", "Buat class template dengan dua parameter tipe yang memasangkan sebuah **kunci** dengan sebuah **nilai**:\n\n```\ntemplate <typename K, typename V>\nclass Kamus\n```\n\n"
         "Simpan pasangan-pasangannya di dua larik sejajar (`K kunci[50]`, `V nilai[50]`) dan cari dengan menelusuri satu per satu. Jangan memakai `std::map` maupun `std::pair`.\n\n"
         "- `void pasang(const K &k, const V &v)` — bila kunci k sudah ada, nilainya **diganti**; bila belum, pasangan baru ditaruh di belakang;\n- `bool ambil(const K &k, V &hasil) const` — `false` bila kunci tidak ada;\n- `int ukuran() const`;\n- `void cetak() const` — tiap pasangan satu baris `<kunci> = <nilai>`, menurut urutan kunci pertama kali dipasang.\n\n"
         "Baris pertama masukan menyebut tipe kunci dan tipe nilai, masing-masing `int` atau `string`. Lalu perintah sampai `selesai`:\n\n- `pasang <k> <v>` — tanpa keluaran;\n- `ambil <k>` — cetak `<k> = <v>`, atau `<k> tidak ada`.\n\nSetelah `selesai` cetak `Ukuran: <banyak pasangan>` lalu panggil `cetak()`.\n\n"
         "Contoh: `string int`, lalu `pasang apel 5`, `pasang duku 2`, `ambil apel`, `pasang apel 9`, `ambil salak`, `selesai` →\n\n```\napel = 5\nsalak tidak ada\nUkuran: 2\napel = 9\nduku = 2\n```\n\n"
         "Petunjuk: `template <typename K, typename V> void jalankan()` bisa dipanggil sebagai `jalankan<string, int>()`." + WK_ID,
         "Baris pertama: tipe kunci dan tipe nilai. Lalu perintah, diakhiri `selesai`.", "Satu baris untuk tiap `ambil`, lalu `Ukuran: ...` dan isi kamus.", "Paling banyak 12 perintah; bilangan bulat antara -50 dan 99; kata terdiri atas huruf kecil"),
     en=("A Dictionary of Two Types", "Make a class template with two type parameters that pairs a **key** with a **value**:\n\n```\ntemplate <typename K, typename V>\nclass Kamus\n```\n\n"
         "(`Kamus` = dictionary.) Keep the pairs in two parallel arrays (`K kunci[50]`, `V nilai[50]`) and search by going through them one by one. Use neither `std::map` nor `std::pair`.\n\n"
         "- `void pasang(const K &k, const V &v)` (put) — if key k already exists its value is **replaced**; otherwise the new pair is put at the end;\n- `bool ambil(const K &k, V &hasil) const` (get) — `false` if the key does not exist;\n- `int ukuran() const` (size);\n- `void cetak() const` (print) — one line `<key> = <value>` per pair, in the order in which the keys were first put.\n\n"
         "The first input line names the key type and the value type, each `int` or `string`. Then commands up to `selesai` (done):\n\n- `pasang <k> <v>` — no output;\n- `ambil <k>` — print `<k> = <v>`, or `<k> tidak ada` (not there).\n\nAfter `selesai` print `Ukuran: <number of pairs>` and then call `cetak()`.\n\n"
         "Example: `string int`, then `pasang apel 5`, `pasang duku 2`, `ambil apel`, `pasang apel 9`, `ambil salak`, `selesai` →\n\n```\napel = 5\nsalak tidak ada\nUkuran: 2\napel = 9\nduku = 2\n```\n\n"
         "Hint: `template <typename K, typename V> void jalankan()` can be called as `jalankan<string, int>()`." + WK_EN,
         "First line: the key type and the value type. Then commands, ending with `selesai`.", "One line for each `ambil`, then `Ukuran: ...` and the contents of the dictionary.", "At most 12 commands; integers are between -50 and 99; words are lowercase letters"),
     ar=("قاموس من نوعين", "أنشئ قالب صنف بمعاملَي نوع يقرن **مفتاحًا** بـ**قيمة**:\n\n```\ntemplate <typename K, typename V>\nclass Kamus\n```\n\n"
         "(`Kamus` = قاموس.) احفظ الأزواج في مصفوفتين متوازيتين (`K kunci[50]` و `V nilai[50]`) وابحث بالمرور عليها واحدًا واحدًا. لا تستعمل `std::map` ولا `std::pair`.\n\n"
         "- `void pasang(const K &k, const V &v)` (ضع) — إذا كان المفتاح k موجودًا **تُستبدل** قيمته؛ وإلا يوضع الزوج الجديد في الآخر؛\n- `bool ambil(const K &k, V &hasil) const` (خذ) — `false` إذا لم يوجد المفتاح؛\n- `int ukuran() const` (الحجم)؛\n- `void cetak() const` (اطبع) — سطر `<المفتاح> = <القيمة>` لكل زوج بترتيب وضع المفاتيح أول مرة.\n\n"
         "السطر الأول من المدخل يذكر نوع المفتاح ونوع القيمة، وكلٌّ منهما `int` أو `string`. ثم أوامر حتى `selesai` (انتهى):\n\n- `pasang <k> <v>` — بلا مخرج؛\n- `ambil <k>` — اطبع `<k> = <v>` أو `<k> tidak ada` (غير موجود).\n\nبعد `selesai` اطبع `Ukuran: <عدد الأزواج>` ثم استدعِ `cetak()`.\n\n"
         "مثال: `string int` ثم `pasang apel 5` و `pasang duku 2` و `ambil apel` و `pasang apel 9` و `ambil salak` و `selesai` ←\n\n```\napel = 5\nsalak tidak ada\nUkuran: 2\napel = 9\nduku = 2\n```\n\n"
         "تلميح: `template <typename K, typename V> void jalankan()` يمكن استدعاؤه هكذا: `jalankan<string, int>()`." + WK_AR,
         "السطر الأول: نوع المفتاح ونوع القيمة. ثم الأوامر منتهية بـ `selesai`.", "سطر لكل `ambil` ثم `Ukuran: ...` ومحتوى القاموس.", "12 أمرًا على الأكثر؛ الأعداد الصحيحة بين -50 و 99؛ والكلمات حروف صغيرة"))

soal("larik-gabung", "sedang", "trimmed",
     NILAI + "print(t)\nprint(' '.join(nilai(t, True) for _ in range(3)))\nprint(' '.join(nilai(t, True) for _ in range(2)))\n",
     program(r'''
template <typename T, int N>
class Larik {
private:
    T data[N];

public:
    int ukuran() const {
        return N;
    }

    T &operator[](int i) {
        return data[i];
    }

    const T &operator[](int i) const {
        return data[i];
    }
};

template <typename T, int N>
void cetak(const Larik<T, N> &a) {
    cout << N << ":";
    for (int k = 0; k < N; k++) {
        cout << " " << a[k];
    }
    cout << endl;
}

template <typename T, int N>
T jumlah(const Larik<T, N> &a) {
    T total = T();
    for (int k = 0; k < N; k++) {
        total = total + a[k];
    }
    return total;
}

template <typename T, int N, int M>
Larik<T, N + M> gabung(const Larik<T, N> &a, const Larik<T, M> &b) {
    Larik<T, N + M> hasil;
    for (int k = 0; k < N; k++) {
        hasil[k] = a[k];
    }
    for (int k = 0; k < M; k++) {
        hasil[N + k] = b[k];
    }
    return hasil;
}

template <typename T>
void coba() {
    Larik<T, 3> a;
    Larik<T, 2> b;
    for (int k = 0; k < a.ukuran(); k++) {
        cin >> a[k];
    }
    for (int k = 0; k < b.ukuran(); k++) {
        cin >> b[k];
    }
    Larik<T, 5> c = gabung(a, b);
    Larik<T, 8> d = gabung(c, a);
    cetak(a);
    cetak(b);
    cetak(c);
    cetak(d);
    cout << "Jumlah: " << jumlah(d) << endl;
}''', tiga("coba"), "string"), wajib=WFK,
     id=("Gabung Dua Larik", "Ukuran yang menjadi parameter template ikut **ditebak** kompiler dari argumen sebuah function template, dan boleh dihitung: menggabungkan `Larik<T, 3>` dengan `Larik<T, 2>` menghasilkan `Larik<T, 5>` — tipe yang lain lagi.\n\n"
         "Buat class template `template <typename T, int N> class Larik` dengan atribut privat `T data[N]`, `int ukuran() const`, serta `T &operator[](int i)` dan versi `const`-nya.\n\n"
         "Lalu tulis tiga **function template** di luar class:\n\n- `template <typename T, int N> void cetak(const Larik<T, N> &a)` — mencetak `<N>:` diikuti tiap elemen yang didahului satu spasi;\n- `template <typename T, int N> T jumlah(const Larik<T, N> &a)` — mulai dari `T()` lalu menambahkan tiap elemen dengan `+` (untuk `string`: menyambung);\n- `template <typename T, int N, int M> Larik<T, N + M> gabung(const Larik<T, N> &a, const Larik<T, M> &b)` — isi a diikuti isi b.\n\n"
         "Baca kata tipe (`int`, `double`, atau `string`), lalu 3 nilai untuk `Larik<tipe, 3> a` dan 2 nilai untuk `Larik<tipe, 2> b`. Buat `c = gabung(a, b)` dan `d = gabung(c, a)`. Cetak a, b, c, d dengan `cetak`, lalu `Jumlah: <jumlah(d)>`." + D_ID + "\n\n"
         "Untuk `int`, `1 2 3`, `4 5`:\n\n```\n3: 1 2 3\n2: 4 5\n5: 1 2 3 4 5\n8: 1 2 3 4 5 1 2 3\nJumlah: 21\n```" + P_ID + WFK_ID,
         "Baris pertama: kata tipe. Baris kedua: 3 nilai. Baris ketiga: 2 nilai.", "Lima baris seperti contoh.", "Tipe `int`, `double`, atau `string`; bilangan bulat antara -50 dan 99; bilangan pecahan kelipatan 0.5 antara -20.0 dan 40.0; kata terdiri atas huruf kecil"),
     en=("Joining Two Arrays", "A size that is a template parameter is also **deduced** by the compiler from the arguments of a function template, and may be computed with: joining a `Larik<T, 3>` and a `Larik<T, 2>` gives a `Larik<T, 5>` — yet another type.\n\n"
         "Make a class template `template <typename T, int N> class Larik` (array) with a private attribute `T data[N]`, `int ukuran() const` (size), and `T &operator[](int i)` with its `const` version.\n\n"
         "Then write three **function templates** outside the class:\n\n- `template <typename T, int N> void cetak(const Larik<T, N> &a)` (print) — prints `<N>:` followed by each element preceded by one space;\n- `template <typename T, int N> T jumlah(const Larik<T, N> &a)` (sum) — starts from `T()` and adds each element with `+` (for `string`: concatenation);\n- `template <typename T, int N, int M> Larik<T, N + M> gabung(const Larik<T, N> &a, const Larik<T, M> &b)` (join) — the contents of a followed by those of b.\n\n"
         "Read a type word (`int`, `double` or `string`), then 3 values for `Larik<type, 3> a` and 2 values for `Larik<type, 2> b`. Create `c = gabung(a, b)` and `d = gabung(c, a)`. Print a, b, c, d with `cetak`, then `Jumlah: <jumlah(d)>`." + D_EN + "\n\n"
         "For `int`, `1 2 3`, `4 5`:\n\n```\n3: 1 2 3\n2: 4 5\n5: 1 2 3 4 5\n8: 1 2 3 4 5 1 2 3\nJumlah: 21\n```" + P_EN + WFK_EN,
         "First line: the type word. Second line: 3 values. Third line: 2 values.", "Five lines as in the example.", "The type is `int`, `double` or `string`; integers are between -50 and 99; decimals are multiples of 0.5 between -20.0 and 40.0; words are lowercase letters"),
     ar=("ضم مصفوفتين", "الحجم الذي هو معامل قالب **يستنتجه** المترجم أيضًا من وسائط قالب الدالة، ويجوز الحساب به: ضم `Larik<T, 3>` إلى `Larik<T, 2>` يعطي `Larik<T, 5>` — وهو نوع آخر.\n\n"
         "أنشئ قالب صنف `template <typename T, int N> class Larik` (مصفوفة) فيه الخاصية الخاصة `T data[N]` و `int ukuran() const` (الحجم) و `T &operator[](int i)` ونسختها `const`.\n\n"
         "ثم اكتب ثلاثة **قوالب دوال** خارج الصنف:\n\n- `template <typename T, int N> void cetak(const Larik<T, N> &a)` (اطبع) — تطبع `<N>:` يليها كل عنصر مسبوقًا بمسافة واحدة؛\n- `template <typename T, int N> T jumlah(const Larik<T, N> &a)` (المجموع) — تبدأ من `T()` وتضيف كل عنصر بـ `+` (لـ `string`: الوصل)؛\n- `template <typename T, int N, int M> Larik<T, N + M> gabung(const Larik<T, N> &a, const Larik<T, M> &b)` (ضُمَّ) — محتوى a يليه محتوى b.\n\n"
         "اقرأ كلمة النوع (`int` أو `double` أو `string`) ثم 3 قيم لـ `Larik<النوع, 3> a` وقيمتين لـ `Larik<النوع, 2> b`. أنشئ `c = gabung(a, b)` و `d = gabung(c, a)`. اطبع a و b و c و d بـ `cetak` ثم `Jumlah: <jumlah(d)>`." + D_AR + "\n\n"
         "عند `int` و `1 2 3` و `4 5`:\n\n```\n3: 1 2 3\n2: 4 5\n5: 1 2 3 4 5\n8: 1 2 3 4 5 1 2 3\nJumlah: 21\n```" + P_AR + WFK_AR,
         "السطر الأول: كلمة النوع. السطر الثاني: 3 قيم. السطر الثالث: قيمتان.", "خمسة أسطر كما في المثال.", "النوع `int` أو `double` أو `string`؛ الأعداد الصحيحة بين -50 و 99؛ الأعداد العشرية من مضاعفات 0.5 بين -20.0 و 40.0؛ والكلمات حروف صغيرة"))

# ================================== SULIT (4) ==================================

soal("kurung-seimbang", "sulit", "trimmed",
     "BUKA = '([{'\nTUTUP = ')]}'\n\n\ndef seimbang(sisa):\n    hasil = ''\n    while sisa > 0:\n        j = r.randint(0, 2)\n        dalam = r.randint(0, sisa - 1)\n        hasil += r.choice(['', 'a', 'x1']) + BUKA[j] + seimbang(dalam) + TUTUP[j]\n        sisa -= dalam + 1\n    return hasil + r.choice(['', 'b', '2'])\n\n\n"
     "s = seimbang(r.randint(1, 7))\nragam = i % 4\nif ragam == 1:\n    p = r.choice([k for k, c in enumerate(s) if c in TUTUP])\n    s = s[:p] + r.choice([c for c in TUTUP if c != s[p]]) + s[p + 1:]\nelif ragam == 2:\n    p = r.choice([k for k, c in enumerate(s) if c in TUTUP])\n    s = s[:p] + s[p + 1:]\nelif ragam == 3:\n    p = r.choice([k for k, c in enumerate(s) if c in BUKA])\n    s = s[:p] + s[p + 1:]\nprint(s)\n",
     program(r'''
template <typename T>
class Tumpukan {
private:
    T data[100];
    int banyak;

public:
    Tumpukan() : banyak(0) {
    }

    void dorong(const T &x) {
        data[banyak] = x;
        banyak++;
    }

    T ambil() {
        if (banyak == 0) {
            return T();
        }
        banyak--;
        return data[banyak];
    }

    T puncak() const {
        if (banyak == 0) {
            return T();
        }
        return data[banyak - 1];
    }

    bool kosong() const {
        return banyak == 0;
    }

    int ukuran() const {
        return banyak;
    }
};

bool pasangan(char buka, char tutup) {
    return (buka == '(' && tutup == ')') || (buka == '[' && tutup == ']') || (buka == '{' && tutup == '}');
}''', r'''    string teks;
    cin >> teks;
    Tumpukan<char> kurung;
    Tumpukan<int> posisi;
    int terdalam = 0;
    int panjang = static_cast<int>(teks.size());
    for (int k = 0; k < panjang; k++) {
        char c = teks[k];
        if (c == '(' || c == '[' || c == '{') {
            kurung.dorong(c);
            posisi.dorong(k + 1);
            if (kurung.ukuran() > terdalam) {
                terdalam = kurung.ukuran();
            }
        } else if (c == ')' || c == ']' || c == '}') {
            char buka = kurung.ambil();
            posisi.ambil();
            if (!pasangan(buka, c)) {
                cout << "Salah di posisi " << k + 1 << endl;
                return 0;
            }
        }
    }
    if (kurung.kosong()) {
        cout << "Seimbang, kedalaman " << terdalam << endl;
    } else {
        cout << "Belum ditutup: posisi " << posisi.puncak() << endl;
    }''', "string"), wajib=WK,
     id=("Kurung Seimbang", "Satu class template dipakai dengan **dua tipe sekaligus** dalam satu program: `Tumpukan<char>` menyimpan kurung buka yang belum ditutup, `Tumpukan<int>` menyimpan posisinya.\n\n"
         "Buat class template `Tumpukan<T>` (di atas larik `T data[100]`; jangan memakai `std::stack`) dengan `void dorong(const T &x)`, `T ambil()`, `T puncak() const`, `bool kosong() const`, dan `int ukuran() const`. Karena exception belum dipelajari, `ambil()` dan `puncak()` pada tumpukan kosong mengembalikan nilai bawaan **`T()`** (untuk `char`: karakter nol, yang bukan kurung apa pun).\n\n"
         "Baca satu kata berisi huruf, angka, dan kurung `( ) [ ] { }`. Telusuri dari kiri; posisi dihitung mulai 1.\n\n"
         "- Kurung buka: dorong karakternya dan posisinya.\n- Kurung tutup: ambil dari kedua tumpukan. Bila tumpukan kosong atau kurung buka yang terambil bukan pasangannya, cetak `Salah di posisi <p>` (p = posisi kurung tutup itu) dan berhenti.\n- Karakter lain dilewati.\n\n"
         "Bila sampai akhir tidak ada kesalahan: jika masih ada kurung buka yang belum ditutup, cetak `Belum ditutup: posisi <p>` dengan p posisi kurung buka yang **paling akhir** dibuka dan belum ditutup; jika tidak ada, cetak `Seimbang, kedalaman <d>` dengan d banyak isi tumpukan terbesar yang pernah terjadi.\n\n"
         "Contoh: `a(b[c]{d})` → `Seimbang, kedalaman 2`; `(a]b` → `Salah di posisi 3`; `x)` → `Salah di posisi 2`; `((a)[` → `Belum ditutup: posisi 5`." + WK_ID,
         "Satu baris: satu kata tanpa spasi.", "Satu baris seperti contoh.", "Panjang kata 1 sampai 50; hanya huruf kecil, angka, dan kurung `( ) [ ] { }`"),
     en=("Balanced Brackets", "One class template is used with **two types at once** in a single program: a `Tumpukan<char>` holds the opening brackets not yet closed, a `Tumpukan<int>` holds their positions.\n\n"
         "Make a class template `Tumpukan<T>` (stack; on an array `T data[100]`; do not use `std::stack`) with `void dorong(const T &x)` (push), `T ambil()` (pop), `T puncak() const` (top), `bool kosong() const` (empty) and `int ukuran() const` (size). Because exceptions have not been taught yet, `ambil()` and `puncak()` on an empty stack return the default value **`T()`** (for `char`: the null character, which is no bracket at all).\n\n"
         "Read one word made of letters, digits and the brackets `( ) [ ] { }`. Go through it from the left; positions count from 1.\n\n"
         "- An opening bracket: push its character and its position.\n- A closing bracket: pop from both stacks. If the stack was empty or the popped opening bracket is not its partner, print `Salah di posisi <p>` (wrong at position p, the position of that closing bracket) and stop.\n- Other characters are skipped.\n\n"
         "If the end is reached without an error: if some opening bracket is still unclosed, print `Belum ditutup: posisi <p>` (not closed yet) with p the position of the **most recently** opened bracket that is still open; otherwise print `Seimbang, kedalaman <d>` (balanced, depth d) with d the largest number of items the stack ever held.\n\n"
         "Examples: `a(b[c]{d})` → `Seimbang, kedalaman 2`; `(a]b` → `Salah di posisi 3`; `x)` → `Salah di posisi 2`; `((a)[` → `Belum ditutup: posisi 5`." + WK_EN,
         "One line: one word without spaces.", "One line as in the examples.", "The word has 1 to 50 characters; only lowercase letters, digits and the brackets `( ) [ ] { }`"),
     ar=("أقواس متوازنة", "يُستعمل قالب صنف واحد **بنوعين معًا** في برنامج واحد: `Tumpukan<char>` يحفظ أقواس الفتح التي لم تُغلق بعد، و `Tumpukan<int>` يحفظ مواضعها.\n\n"
         "أنشئ قالب صنف `Tumpukan<T>` (مكدس؛ فوق المصفوفة `T data[100]`؛ ولا تستعمل `std::stack`) فيه `void dorong(const T &x)` (ادفع) و `T ambil()` (اسحب) و `T puncak() const` (القمة) و `bool kosong() const` (فارغ) و `int ukuran() const` (الحجم). ولأن الاستثناءات لم تُدرَّس بعد، تُرجع `ambil()` و `puncak()` على مكدس فارغ القيمة الافتراضية **`T()`** (لـ `char`: المحرف الصفري، وليس قوسًا).\n\n"
         "اقرأ كلمة واحدة من حروف وأرقام والأقواس `( ) [ ] { }`. مُرَّ عليها من اليسار؛ والمواضع تُعدّ من 1.\n\n"
         "- قوس فتح: ادفع محرفه وموضعه.\n- قوس إغلاق: اسحب من المكدسين. إذا كان المكدس فارغًا أو لم يكن قوس الفتح المسحوب قرينه فاطبع `Salah di posisi <p>` (خطأ في الموضع p، موضع قوس الإغلاق ذاك) وتوقف.\n- المحارف الأخرى تُتجاوز.\n\n"
         "إذا بلغت النهاية بلا خطأ: فإن بقي قوس فتح لم يُغلق فاطبع `Belum ditutup: posisi <p>` (لم يُغلق بعد) و p موضع **آخر** قوس فُتح ولم يُغلق؛ وإلا فاطبع `Seimbang, kedalaman <d>` (متوازن، العمق d) و d أكبر عدد من العناصر بلغه المكدس.\n\n"
         "أمثلة: `a(b[c]{d})` ← `Seimbang, kedalaman 2`؛ `(a]b` ← `Salah di posisi 3`؛ `x)` ← `Salah di posisi 2`؛ `((a)[` ← `Belum ditutup: posisi 5`." + WK_AR,
         "سطر واحد: كلمة واحدة بلا فراغات.", "سطر واحد كما في الأمثلة.", "طول الكلمة من 1 إلى 50؛ حروف صغيرة وأرقام والأقواس `( ) [ ] { }` فقط"))

soal("daftar-terurut", "sulit", "trimmed",
     NILAI + "print(t)\nkolam = [nilai(t) for _ in range(6)]\nm = r.randint(6, 14)\nfor j in range(m):\n    x = r.random()\n    if i == 2 and j == 0:\n        print('hapus', kolam[0])\n    elif i == 3 and j == 0:\n        print('cetak')\n    elif x < 0.55:\n        print('sisip', r.choice(kolam))\n    elif x < 0.8:\n        print('hapus', r.choice(kolam))\n    else:\n        print('cetak')\nprint('cetak')\nprint('selesai')\n",
     program(r'''
template <typename T>
class DaftarTerurut {
private:
    struct Simpul {
        T isi;
        Simpul *lanjut;
    };

    Simpul *kepala;
    int n;

public:
    DaftarTerurut() : kepala(nullptr), n(0) {
    }

    DaftarTerurut(const DaftarTerurut &lain) = delete;

    DaftarTerurut &operator=(const DaftarTerurut &lain) = delete;

    ~DaftarTerurut() {
        while (kepala != nullptr) {
            Simpul *buang = kepala;
            kepala = kepala->lanjut;
            delete buang;
        }
    }

    void sisip(const T &x) {
        Simpul *baru = new Simpul;
        baru->isi = x;
        if (kepala == nullptr || x < kepala->isi) {
            baru->lanjut = kepala;
            kepala = baru;
        } else {
            Simpul *p = kepala;
            while (p->lanjut != nullptr && !(x < p->lanjut->isi)) {
                p = p->lanjut;
            }
            baru->lanjut = p->lanjut;
            p->lanjut = baru;
        }
        n++;
    }

    bool hapus(const T &x) {
        Simpul *sebelum = nullptr;
        Simpul *p = kepala;
        while (p != nullptr && p->isi < x) {
            sebelum = p;
            p = p->lanjut;
        }
        if (p == nullptr || x < p->isi) {
            return false;
        }
        if (sebelum == nullptr) {
            kepala = p->lanjut;
        } else {
            sebelum->lanjut = p->lanjut;
        }
        delete p;
        n--;
        return true;
    }

    int banyak() const {
        return n;
    }

    void cetak() const {
        cout << "[";
        for (Simpul *p = kepala; p != nullptr; p = p->lanjut) {
            if (p != kepala) {
                cout << ", ";
            }
            cout << p->isi;
        }
        cout << "]" << endl;
    }
};

template <typename T>
void coba() {
    DaftarTerurut<T> daftar;
    string perintah;
    while (cin >> perintah && perintah != "selesai") {
        if (perintah == "cetak") {
            daftar.cetak();
        } else {
            T x;
            cin >> x;
            if (perintah == "sisip") {
                daftar.sisip(x);
            } else if (daftar.hapus(x)) {
                cout << x << " dihapus" << endl;
            } else {
                cout << x << " tidak ada" << endl;
            }
        }
    }
    cout << "Banyak: " << daftar.banyak() << endl;
}''', tiga("coba"), "string"), wajib=WK,
     id=("Daftar Berantai Terurut", "Buat class template `DaftarTerurut<T>`: **daftar berantai** (*linked list*) yang isinya selalu terurut dari kecil ke besar. Simpulnya dibuat dengan `new` dan dibebaskan dengan `delete`; jangan memakai `std::list` atau larik.\n\n"
         "- Di bagian privat: `struct Simpul { T isi; Simpul *lanjut; };`, pointer `kepala`, dan pencacah isi.\n- `void sisip(const T &x)` — menaruh x di tempat yang menjaga urutan (nilai yang sama boleh ada lebih dari satu).\n- `bool hapus(const T &x)` — melepas **satu** simpul yang isinya setara dengan x; `false` bila tidak ada.\n- `int banyak() const`.\n- `void cetak() const` — mencetak `[a, b, c]`; daftar kosong dicetak `[]`.\n- Destruktor membebaskan semua simpul yang tersisa.\n\n"
         "Seluruh class hanya boleh memakai **operator `<`** milik `T`: a dan b dianggap setara bila `!(a < b) && !(b < a)`.\n\n"
         "Baris pertama masukan adalah kata tipe (`int`, `double`, atau `string`). Lalu perintah sampai `selesai`:\n\n- `sisip <x>` — tanpa keluaran;\n- `hapus <x>` — cetak `<x> dihapus` atau `<x> tidak ada`;\n- `cetak` — panggil `cetak()`.\n\nSetelah `selesai` cetak `Banyak: <banyak isi>`." + D_ID + "\n\n"
         "Contoh: `int`, lalu `sisip 5`, `sisip 2`, `sisip 8`, `sisip 5`, `cetak`, `hapus 5`, `hapus 7`, `cetak`, `selesai` →\n\n```\n[2, 5, 5, 8]\n5 dihapus\n7 tidak ada\n[2, 5, 8]\nBanyak: 3\n```" + P_ID + WK_ID,
         "Baris pertama: kata tipe. Lalu perintah, diakhiri `selesai`.", "Satu baris untuk tiap `hapus` dan `cetak`, lalu `Banyak: ...`.", B_ID + "; paling banyak 15 perintah"),
     en=("A Sorted Linked List", "Make a class template `DaftarTerurut<T>` (sorted list): a **linked list** whose contents are always in order from small to large. Its nodes are created with `new` and freed with `delete`; use neither `std::list` nor an array.\n\n"
         "- In the private part: `struct Simpul { T isi; Simpul *lanjut; };` (node: content, next), a pointer `kepala` (head) and a counter.\n- `void sisip(const T &x)` (insert) — puts x at the place that keeps the order (equal values may occur more than once).\n- `bool hapus(const T &x)` (remove) — removes **one** node whose content is equivalent to x; `false` if there is none.\n- `int banyak() const` (count).\n- `void cetak() const` (print) — prints `[a, b, c]`; an empty list is printed as `[]`.\n- The destructor frees all remaining nodes.\n\n"
         "The whole class may use **operator `<`** of `T` only: a and b count as equivalent if `!(a < b) && !(b < a)`.\n\n"
         "The first input line is a type word (`int`, `double` or `string`). Then commands up to `selesai` (done):\n\n- `sisip <x>` — no output;\n- `hapus <x>` — print `<x> dihapus` (removed) or `<x> tidak ada` (not there);\n- `cetak` — call `cetak()`.\n\nAfter `selesai` print `Banyak: <number of items>`." + D_EN + "\n\n"
         "Example: `int`, then `sisip 5`, `sisip 2`, `sisip 8`, `sisip 5`, `cetak`, `hapus 5`, `hapus 7`, `cetak`, `selesai` →\n\n```\n[2, 5, 5, 8]\n5 dihapus\n7 tidak ada\n[2, 5, 8]\nBanyak: 3\n```" + P_EN + WK_EN,
         "First line: the type word. Then commands, ending with `selesai`.", "One line for each `hapus` and `cetak`, then `Banyak: ...`.", B_EN + "; at most 15 commands"),
     ar=("قائمة مترابطة مرتبة", "أنشئ قالب صنف `DaftarTerurut<T>` (قائمة مرتبة): **قائمة مترابطة** محتواها مرتب دائمًا من الأصغر إلى الأكبر. تُنشأ عقدها بـ `new` وتُحرَّر بـ `delete`؛ ولا تستعمل `std::list` ولا مصفوفة.\n\n"
         "- في الجزء الخاص: `struct Simpul { T isi; Simpul *lanjut; };` (عقدة: المحتوى، التالي) والمؤشر `kepala` (الرأس) وعدّاد.\n- `void sisip(const T &x)` (أدرِج) — تضع x في الموضع الذي يحفظ الترتيب (يجوز تكرار القيم المتساوية).\n- `bool hapus(const T &x)` (احذف) — تزيل عقدة **واحدة** محتواها مكافئ لـ x؛ و `false` إن لم توجد.\n- `int banyak() const` (العدد).\n- `void cetak() const` (اطبع) — تطبع `[a, b, c]`؛ والقائمة الفارغة تُطبع `[]`.\n- الهادم يحرر كل العقد الباقية.\n\n"
         "لا يجوز للصنف كله إلا استعمال **العامل `<`** من `T`: يُعدّ a و b متكافئين إذا كان `!(a < b) && !(b < a)`.\n\n"
         "السطر الأول من المدخل كلمة النوع (`int` أو `double` أو `string`). ثم أوامر حتى `selesai` (انتهى):\n\n- `sisip <x>` — بلا مخرج؛\n- `hapus <x>` — اطبع `<x> dihapus` (حُذف) أو `<x> tidak ada` (غير موجود)؛\n- `cetak` — استدعِ `cetak()`.\n\nبعد `selesai` اطبع `Banyak: <عدد العناصر>`." + D_AR + "\n\n"
         "مثال: `int` ثم `sisip 5` و `sisip 2` و `sisip 8` و `sisip 5` و `cetak` و `hapus 5` و `hapus 7` و `cetak` و `selesai` ←\n\n```\n[2, 5, 5, 8]\n5 dihapus\n7 tidak ada\n[2, 5, 8]\nBanyak: 3\n```" + P_AR + WK_AR,
         "السطر الأول: كلمة النوع. ثم الأوامر منتهية بـ `selesai`.", "سطر لكل `hapus` و `cetak` ثم `Banyak: ...`.", B_AR + "؛ 15 أمرًا على الأكثر"))

soal("matriks-generik", "sulit", "trimmed",
     "tt = ['int', 'double'][i % 2]\n\n\ndef sel():\n    if tt == 'int':\n        return str(r.randint(-9, 9))\n    return '%.1f' % (r.randint(-10, 10) / 2)\n\n\nprint(tt)\nfor _ in range(2):\n    print(' '.join(sel() for _ in range(3)))\nfor _ in range(3):\n    print(' '.join(sel() for _ in range(2)))\n",
     program(r'''
template <typename T, int B, int K>
class Matriks {
private:
    T sel[B][K];

public:
    int baris() const {
        return B;
    }

    int kolom() const {
        return K;
    }

    T &di(int b, int k) {
        return sel[b][k];
    }

    const T &di(int b, int k) const {
        return sel[b][k];
    }

    Matriks<T, K, B> transpos() const {
        Matriks<T, K, B> hasil;
        for (int b = 0; b < B; b++) {
            for (int k = 0; k < K; k++) {
                hasil.di(k, b) = sel[b][k];
            }
        }
        return hasil;
    }

    template <int K2>
    Matriks<T, B, K2> kali(const Matriks<T, K, K2> &lain) const {
        Matriks<T, B, K2> hasil;
        for (int b = 0; b < B; b++) {
            for (int j = 0; j < K2; j++) {
                T total = T();
                for (int k = 0; k < K; k++) {
                    total = total + sel[b][k] * lain.di(k, j);
                }
                hasil.di(b, j) = total;
            }
        }
        return hasil;
    }

    void baca() {
        for (int b = 0; b < B; b++) {
            for (int k = 0; k < K; k++) {
                cin >> sel[b][k];
            }
        }
    }

    void cetak(const string &judul) const {
        cout << judul << " (" << B << "x" << K << "):" << endl;
        for (int b = 0; b < B; b++) {
            for (int k = 0; k < K; k++) {
                if (k > 0) {
                    cout << " ";
                }
                cout << sel[b][k];
            }
            cout << endl;
        }
    }
};

template <typename T>
void coba() {
    Matriks<T, 2, 3> a;
    Matriks<T, 3, 2> b;
    a.baca();
    b.baca();
    Matriks<T, 2, 2> ab = a.kali(b);
    Matriks<T, 3, 3> ba = b.kali(a);
    Matriks<T, 3, 2> at = a.transpos();
    ab.cetak("A x B");
    ba.cetak("B x A");
    at.cetak("Transpos A");
}''', r'''    string tipe;
    cin >> tipe;
    if (tipe == "int") {
        coba<int>();
    } else {
        coba<double>();
    }''', "string"), wajib=WK,
     id=("Matriks Berukuran di Tipenya", "Bila banyak baris dan kolom menjadi parameter template, **ukuran matriks ikut menjadi bagian tipenya**. Perkalian yang ukurannya tidak cocok lalu ditolak kompiler, bukan baru ketahuan saat program berjalan.\n\n"
         "Buat class template\n\n```\ntemplate <typename T, int B, int K>\nclass Matriks\n```\n\ndengan atribut privat `T sel[B][K]`, serta:\n\n- `int baris() const`, `int kolom() const`;\n- `T &di(int b, int k)` dan versi `const`-nya — sel pada baris b, kolom k (mulai 0);\n- `void baca()` — membaca B × K nilai, baris demi baris;\n- `Matriks<T, K, B> transpos() const`;\n- sebuah **fungsi anggota template**\n\n```\ntemplate <int K2>\nMatriks<T, B, K2> kali(const Matriks<T, K, K2> &lain) const\n```\n\n  yang mengembalikan hasil kali matriks: sel (b, j) adalah jumlah `sel[b][k] * lain.di(k, j)` untuk k = 0 … K - 1, dimulai dari `T()`. `Matriks<T, K, K2>` adalah class lain, jadi isinya dijangkau lewat `di`;\n- `void cetak(const string &judul) const` — mencetak `<judul> (<B>x<K>):` lalu B baris berisi K nilai dipisahkan spasi.\n\n"
         "Baca kata tipe (`int` atau `double`), lalu matriks A berukuran 2 × 3 dan matriks B berukuran 3 × 2. Hitung `A.kali(B)` (2 × 2), `B.kali(A)` (3 × 3), dan `A.transpos()` (3 × 2), lalu cetak ketiganya dengan judul `A x B`, `B x A`, dan `Transpos A`." + D_ID + "\n\n"
         "Untuk `int`, A = `1 2 3` / `4 5 6`, B = `1 0` / `0 1` / `2 2`:\n\n```\nA x B (2x2):\n7 8\n16 17\nB x A (3x3):\n1 2 3\n4 5 6\n10 14 18\nTranspos A (3x2):\n1 4\n2 5\n3 6\n```" + P_ID + WK_ID,
         "Baris pertama: kata tipe. Dua baris berisi 3 nilai (matriks A). Tiga baris berisi 2 nilai (matriks B).", "Tiga matriks, masing-masing didahului baris judul.", "Tipe `int` atau `double`; bilangan bulat antara -9 dan 9; bilangan pecahan kelipatan 0.5 antara -5.0 dan 5.0"),
     en=("A Matrix with Its Size in Its Type", "When the numbers of rows and columns are template parameters, **the size of a matrix becomes part of its type**. A product whose sizes do not fit is then rejected by the compiler instead of being discovered while the program runs.\n\n"
         "Make a class template\n\n```\ntemplate <typename T, int B, int K>\nclass Matriks\n```\n\n(B = rows, K = columns) with a private attribute `T sel[B][K]`, and:\n\n- `int baris() const` (rows), `int kolom() const` (columns);\n- `T &di(int b, int k)` and its `const` version — the cell at row b, column k (from 0);\n- `void baca()` (read) — reads B × K values, row by row;\n- `Matriks<T, K, B> transpos() const`;\n- a **member function template**\n\n```\ntemplate <int K2>\nMatriks<T, B, K2> kali(const Matriks<T, K, K2> &lain) const\n```\n\n  (`kali` = times) that returns the matrix product: cell (b, j) is the sum of `sel[b][k] * lain.di(k, j)` for k = 0 … K - 1, starting from `T()`. `Matriks<T, K, K2>` is a different class, so its cells are reached through `di`;\n- `void cetak(const string &judul) const` (print) — prints `<title> (<B>x<K>):` and then B lines of K values separated by spaces.\n\n"
         "Read a type word (`int` or `double`), then a matrix A of size 2 × 3 and a matrix B of size 3 × 2. Compute `A.kali(B)` (2 × 2), `B.kali(A)` (3 × 3) and `A.transpos()` (3 × 2), and print all three with the titles `A x B`, `B x A` and `Transpos A`." + D_EN + "\n\n"
         "For `int`, A = `1 2 3` / `4 5 6`, B = `1 0` / `0 1` / `2 2`:\n\n```\nA x B (2x2):\n7 8\n16 17\nB x A (3x3):\n1 2 3\n4 5 6\n10 14 18\nTranspos A (3x2):\n1 4\n2 5\n3 6\n```" + P_EN + WK_EN,
         "First line: the type word. Two lines of 3 values (matrix A). Three lines of 2 values (matrix B).", "Three matrices, each preceded by a title line.", "The type is `int` or `double`; integers are between -9 and 9; decimals are multiples of 0.5 between -5.0 and 5.0"),
     ar=("مصفوفة حجمها في نوعها", "إذا كان عدد الصفوف والأعمدة معاملَي قالب **صار حجم المصفوفة جزءًا من نوعها**. فالضرب الذي لا تتوافق أحجامه يرفضه المترجم بدل أن يُكتشف أثناء تشغيل البرنامج.\n\n"
         "أنشئ قالب صنف\n\n```\ntemplate <typename T, int B, int K>\nclass Matriks\n```\n\n(B = الصفوف، K = الأعمدة) فيه الخاصية الخاصة `T sel[B][K]`، ومعه:\n\n- `int baris() const` (الصفوف) و `int kolom() const` (الأعمدة)؛\n- `T &di(int b, int k)` ونسختها `const` — الخانة في الصف b والعمود k (من 0)؛\n- `void baca()` (اقرأ) — تقرأ B × K قيمة صفًّا صفًّا؛\n- `Matriks<T, K, B> transpos() const`؛\n- **قالب دالة عضو**\n\n```\ntemplate <int K2>\nMatriks<T, B, K2> kali(const Matriks<T, K, K2> &lain) const\n```\n\n  (`kali` = ضرب) يُرجع حاصل ضرب المصفوفتين: الخانة (b, j) هي مجموع `sel[b][k] * lain.di(k, j)` لـ k = 0 … K - 1 بدءًا من `T()`. و `Matriks<T, K, K2>` صنف آخر فتُطال خاناته عبر `di`؛\n- `void cetak(const string &judul) const` (اطبع) — تطبع `<العنوان> (<B>x<K>):` ثم B سطر في كل منها K قيمة تفصل بينها مسافات.\n\n"
         "اقرأ كلمة النوع (`int` أو `double`) ثم المصفوفة A بحجم 2 × 3 والمصفوفة B بحجم 3 × 2. احسب `A.kali(B)` (2 × 2) و `B.kali(A)` (3 × 3) و `A.transpos()` (3 × 2)، واطبع الثلاث بالعناوين `A x B` و `B x A` و `Transpos A`." + D_AR + "\n\n"
         "عند `int` و A = `1 2 3` / `4 5 6` و B = `1 0` / `0 1` / `2 2`:\n\n```\nA x B (2x2):\n7 8\n16 17\nB x A (3x3):\n1 2 3\n4 5 6\n10 14 18\nTranspos A (3x2):\n1 4\n2 5\n3 6\n```" + P_AR + WK_AR,
         "السطر الأول: كلمة النوع. سطران في كل منهما 3 قيم (المصفوفة A). ثلاثة أسطر في كل منها قيمتان (المصفوفة B).", "ثلاث مصفوفات، قبل كل منها سطر عنوان.", "النوع `int` أو `double`؛ الأعداد الصحيحة بين -9 و 9؛ والأعداد العشرية من مضاعفات 0.5 بين -5.0 و 5.0"))

soal("antrean-giliran", "sulit", "trimmed",
     "NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']\nn = 1 if i == 2 else r.randint(2, 6)\nprint(n, r.randint(1, 4))\nfor nama in r.sample(NAMA, n):\n    print(nama, r.randint(1, 9))\n",
     program(r'''
template <typename T1, typename T2>
class Pasangan {
private:
    T1 satu;
    T2 dua;

public:
    Pasangan() : satu(), dua() {
    }

    Pasangan(const T1 &a, const T2 &b) : satu(a), dua(b) {
    }

    T1 pertama() const {
        return satu;
    }

    T2 kedua() const {
        return dua;
    }

    void aturKedua(const T2 &b) {
        dua = b;
    }
};

template <typename T>
class Antrean {
private:
    T data[16];
    int depan;
    int banyak;

public:
    Antrean() : depan(0), banyak(0) {
    }

    bool kosong() const {
        return banyak == 0;
    }

    void masuk(const T &x) {
        data[(depan + banyak) % 16] = x;
        banyak++;
    }

    T keluar() {
        T hasil = data[depan];
        depan = (depan + 1) % 16;
        banyak--;
        return hasil;
    }
};''', r'''    int n, jatah;
    cin >> n >> jatah;
    Antrean<Pasangan<string, int>> antre;
    Antrean<string> selesai;
    for (int k = 0; k < n; k++) {
        string nama;
        int perlu;
        cin >> nama >> perlu;
        antre.masuk(Pasangan<string, int>(nama, perlu));
    }
    int waktu = 0;
    int giliran = 0;
    while (!antre.kosong()) {
        Pasangan<string, int> p = antre.keluar();
        int jalan = p.kedua();
        if (jalan > jatah) {
            jalan = jatah;
        }
        waktu += jalan;
        giliran++;
        p.aturKedua(p.kedua() - jalan);
        if (p.kedua() > 0) {
            antre.masuk(p);
        } else {
            cout << p.pertama() << " selesai pada " << waktu << endl;
            selesai.masuk(p.pertama());
        }
    }
    cout << "Urutan selesai:";
    while (!selesai.kosong()) {
        cout << " " << selesai.keluar();
    }
    cout << endl;
    cout << "Total giliran: " << giliran << endl;''', "string"), wajib=WK,
     id=("Antrean Giliran", "Argumen sebuah template boleh berupa **instansiasi template lain**: `Antrean<Pasangan<string, int>>` adalah antrean yang tiap isinya sepasang nama dan bilangan.\n\n"
         "Buat dua class template (tanpa `std::queue` dan `std::pair`):\n\n- `Pasangan<T1, T2>` — konstruktor tanpa parameter (kedua isi bernilai bawaan `T1()` dan `T2()`), konstruktor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const`, `T2 kedua() const`, `void aturKedua(const T2 &b)`;\n- `Antrean<T>` — larik melingkar berkapasitas 16 dengan `bool kosong() const`, `void masuk(const T &x)`, dan `T keluar()` (melepas dan mengembalikan yang terdepan; hanya dipanggil saat tidak kosong).\n\n"
         "Sebuah loket melayani orang secara bergiliran. Baca n dan jatah waktu q, lalu n baris `<nama> <perlu>` — waktu layanan yang masih diperlukan orang itu. Masukkan semuanya, menurut urutan masukan, ke `Antrean<Pasangan<string, int>>`.\n\n"
         "Selama antrean belum kosong: keluarkan orang terdepan; ia dilayani selama `min(q, perlu)` satuan waktu — jam bertambah sebanyak itu, kebutuhannya berkurang sebanyak itu, dan ini dihitung satu giliran. Bila kebutuhannya masih tersisa ia masuk lagi ke **belakang** antrean; bila habis, cetak `<nama> selesai pada <jam>` dan masukkan namanya ke sebuah `Antrean<string>`.\n\n"
         "Terakhir cetak `Urutan selesai:` diikuti nama-nama dari `Antrean<string>` itu (masing-masing didahului satu spasi), lalu `Total giliran: <banyak giliran>`.\n\n"
         "Contoh: n = 3, q = 2; `Andi 3`, `Budi 2`, `Citra 5` →\n\n```\nBudi selesai pada 4\nAndi selesai pada 7\nCitra selesai pada 10\nUrutan selesai: Budi Andi Citra\nTotal giliran: 6\n```" + WK_ID,
         "Baris pertama: n dan q. Lalu n baris: nama dan waktu yang diperlukan.", "n baris `... selesai pada ...`, lalu dua baris ringkasan.", "1 ≤ n ≤ 6; 1 ≤ q ≤ 4; waktu yang diperlukan 1 sampai 9; nama satu kata dan berbeda-beda"),
     en=("A Round-Robin Queue", "The argument of a template may be **an instantiation of another template**: `Antrean<Pasangan<string, int>>` is a queue each item of which is a pair of a name and a number.\n\n"
         "Make two class templates (without `std::queue` and `std::pair`):\n\n- `Pasangan<T1, T2>` (pair) — a constructor without parameters (both contents get the default values `T1()` and `T2()`), a constructor `Pasangan(const T1 &a, const T2 &b)`, `T1 pertama() const` (first), `T2 kedua() const` (second), `void aturKedua(const T2 &b)` (set second);\n- `Antrean<T>` (queue) — a circular array of capacity 16 with `bool kosong() const` (empty), `void masuk(const T &x)` (enqueue) and `T keluar()` (dequeue: removes and returns the front item; called only when not empty).\n\n"
         "A counter serves people in turns. Read n and the time slice q, then n lines `<name> <need>` — the service time that person still needs. Put them all, in input order, into an `Antrean<Pasangan<string, int>>`.\n\n"
         "While the queue is not empty: take out the person at the front; they are served for `min(q, need)` time units — the clock advances by that much, their need decreases by that much, and this counts as one turn. If some need remains they go to the **back** of the queue again; if none remains, print `<name> selesai pada <clock>` (finished at) and put the name into an `Antrean<string>`.\n\n"
         "Finally print `Urutan selesai:` (finishing order) followed by the names from that `Antrean<string>` (each preceded by one space), then `Total giliran: <number of turns>`.\n\n"
         "Example: n = 3, q = 2; `Andi 3`, `Budi 2`, `Citra 5` →\n\n```\nBudi selesai pada 4\nAndi selesai pada 7\nCitra selesai pada 10\nUrutan selesai: Budi Andi Citra\nTotal giliran: 6\n```" + WK_EN,
         "First line: n and q. Then n lines: a name and the time needed.", "n lines `... selesai pada ...`, then two summary lines.", "1 ≤ n ≤ 6; 1 ≤ q ≤ 4; the time needed is 1 to 9; names are single words and all differ"),
     ar=("طابور الأدوار", "يجوز أن يكون وسيط القالب **نسخة من قالب آخر**: `Antrean<Pasangan<string, int>>` طابور كل عنصر فيه زوج من اسم وعدد.\n\n"
         "أنشئ قالبَي صنفين (بلا `std::queue` ولا `std::pair`):\n\n- `Pasangan<T1, T2>` (زوج) — بانٍ بلا معاملات (المحتويان بالقيمتين الافتراضيتين `T1()` و `T2()`) والباني `Pasangan(const T1 &a, const T2 &b)` و `T1 pertama() const` (الأول) و `T2 kedua() const` (الثاني) و `void aturKedua(const T2 &b)` (اضبط الثاني)؛\n- `Antrean<T>` (طابور) — مصفوفة دائرية سعتها 16 فيها `bool kosong() const` (فارغ) و `void masuk(const T &x)` (ادخل) و `T keluar()` (اخرج: تزيل عنصر المقدمة وتُرجعه؛ لا تُستدعى إلا وهو غير فارغ).\n\n"
         "شبّاك يخدم الناس بالدور. اقرأ n وحصة الوقت q ثم n سطر `<الاسم> <الحاجة>` — وقت الخدمة الذي ما زال الشخص يحتاجه. أدخلهم جميعًا بترتيب المدخل في `Antrean<Pasangan<string, int>>`.\n\n"
         "ما دام الطابور غير فارغ: أخرِج من في المقدمة؛ يُخدم مدة `min(q, الحاجة)` وحدة زمن — فتتقدم الساعة بذلك المقدار وتنقص حاجته بذلك المقدار، ويُحسب ذلك دورًا واحدًا. إذا بقي من حاجته شيء عاد إلى **مؤخرة** الطابور؛ وإذا انتهت فاطبع `<الاسم> selesai pada <الساعة>` (انتهى عند) وأدخل اسمه في `Antrean<string>`.\n\n"
         "وأخيرًا اطبع `Urutan selesai:` (ترتيب الانتهاء) يليها الأسماء من ذلك الـ `Antrean<string>` (كل اسم مسبوق بمسافة واحدة)، ثم `Total giliran: <عدد الأدوار>`.\n\n"
         "مثال: n = 3 و q = 2؛ `Andi 3` و `Budi 2` و `Citra 5` ←\n\n```\nBudi selesai pada 4\nAndi selesai pada 7\nCitra selesai pada 10\nUrutan selesai: Budi Andi Citra\nTotal giliran: 6\n```" + WK_AR,
         "السطر الأول: n و q. ثم n سطر: اسم والوقت المطلوب.", "n سطر `... selesai pada ...` ثم سطرا ملخص.", "1 ≤ n ≤ 6؛ 1 ≤ q ≤ 4؛ الوقت المطلوب من 1 إلى 9؛ والأسماء كلمات مفردة مختلفة"))

tulis(__file__, "PBO301", 12, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
