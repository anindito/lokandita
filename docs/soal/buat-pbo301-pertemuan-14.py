#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-14.json.

PBO301 pertemuan 14 — Exception Handling Lanjut dan Exception Safety. Semua
konsep pertemuan sebelumnya diizinkan (kontainer dan algoritma STL, smart
pointer, template, operator), ditambah EXCEPTION.

Yang dibuat terlihat di keluaran: hierarki exception standar dan menangkap
lewat `const &`; urutan blok `catch` dari turunan ke induk dan `catch (...)`;
class exception buatan sendiri dengan data tambahan dan `what()` yang ditimpa;
konstruktor yang melempar (destruktor objeknya tidak jalan, anggota yang sudah
jadi dihancurkan); pelepasan tumpukan (stack unwinding) dan urutan destruktor;
`throw;` dan penerjemahan exception tingkat rendah menjadi exception domain;
RAII (objek penjaga, `unique_ptr`); jaminan dasar dan jaminan kuat (operasi
yang tuntas atau tidak mengubah apa pun; salin-lalu-tukar); exception yang
benar-benar dilempar pustaka standar (`vector::at`, `stoi`).

Dua macam syarat konsep di kode mahasiswa:
- W1 = EXCEPTION — soal yang hanya melempar / menangkap exception standar.
  Pemeriksaannya: ada `try` atau `throw` di kode.
- W3 = CLASS_OBJECT, INHERITANCE, EXCEPTION — soal yang meminta class exception
  turunan. Pemeriksaannya: ada class dengan daftar induk dan ada `try` /
  `throw`. Apakah induknya benar-benar `std::exception`, apakah `what()`
  ditimpa, apakah urutan `catch`-nya seperti yang diminta, dan apakah
  pemulihan dilakukan dengan RAII atau salin-lalu-tukar tidak diperiksa judge.

Demi keluaran yang pasti: teks `what()` milik exception yang dilempar pustaka
standar (`at`, `stoi`) tidak pernah dicetak; tidak ada exception yang lolos
dari `main`; tidak ada destruktor yang melempar.

Dilewati dari silabus pertemuan 14 (tidak bisa dinilai dari keluaran): diagram
class UML untuk hierarki exception; `std::bad_alloc` (tidak bisa dipicu dengan
aman di judge); `noexcept` sebagai kontrak (melanggarnya memanggil
`std::terminate`; hanya dipakai di solusi referensi pada `what()` dan fungsi
tukar); "throw by value" melawan cara lain dan irisan saat menangkap lewat
nilai (hanya disebut di pernyataan); anti-pattern exception untuk alur normal.

    python3 docs/soal/buat-pbo301-pertemuan-14.py
"""
from bangun import program, soal, tulis

W1 = ("EXCEPTION",)
W1_ID = "\n\n**Kode harus memuat `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai."
W1_EN = "\n\n**The code must contain `try` / `throw`**: correct output without them gets only half the marks."
W1_AR = "\n\n**يجب أن يحتوي الكود على `try` / `throw`**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط."

W3 = ("CLASS_OBJECT", "INHERITANCE", "EXCEPTION")
W3_ID = "\n\n**Kode harus memuat class exception turunan serta `try` / `throw`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai."
W3_EN = "\n\n**The code must contain a derived exception class and `try` / `throw`**: correct output without them gets only half the marks."
W3_AR = "\n\n**يجب أن يحتوي الكود على صنف استثناء مشتق وعلى `try` / `throw`**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط."

NAMA = "NAMA = ['andi', 'budi', 'citra', 'dewi', 'eko', 'fajar', 'gita', 'hadi', 'indah', 'joko']\n"
BARANG = "BARANG = ['paku', 'baut', 'mur', 'kabel', 'lem', 'cat', 'kuas', 'palu', 'obeng', 'tang']\n"
KATA = "KATA = ['abc', 'dua', 'nol', 'x', 'lima', 'kosong', 'banyak', 'satu', 'tiga', 'qwerty']\n"

# ============================== MUDAH SEKALI (8) ==============================

soal("bagi-aman", "mudah_sekali", "trimmed", "print(r.randint(0, 100), 0 if i % 3 == 1 else r.randint(1, 12))\n",
     program(r'''
int bagi(int a, int b) {
    if (b == 0) {
        throw runtime_error("pembagi nol");
    }
    return a / b;
}''', r'''    int a, b;
    cin >> a >> b;
    try {
        int hasil = bagi(a, b);
        cout << "Hasil: " << hasil << endl;
    } catch (const runtime_error &e) {
        cout << "Galat: " << e.what() << endl;
    }
    cout << "Selesai" << endl;''', "stdexcept", "string"), wajib=W1,
     id=("Bagi dengan Aman", "Fungsi yang tidak bisa menyelesaikan tugasnya **melempar** exception dengan `throw`; pemanggilnya **menangkap** dengan `try` / `catch`. Exception ditangkap lewat **referensi const**: `catch (const runtime_error &e)`.\n\n"
         "Tulis `int bagi(int a, int b)` yang mengembalikan `a / b`, dan melempar `runtime_error(\"pembagi nol\")` bila `b` nol.\n\n"
         "Di `main`, baca a dan b. Di dalam `try`, panggil `bagi` dan cetak `Hasil: <hasil>`. Di `catch`, cetak `Galat: <e.what()>`. Sesudah itu — berhasil atau tidak — cetak `Selesai`.\n\n"
         "Contoh: `17 5` →\n\n```\nHasil: 3\nSelesai\n```\n\n`8 0` →\n\n```\nGalat: pembagi nol\nSelesai\n```" + W1_ID,
         "Satu baris: a dan b.", "Dua baris seperti contoh.", "0 ≤ a ≤ 100; 0 ≤ b ≤ 12"),
     en=("Safe Division", "A function that cannot do its job **throws** an exception with `throw`; its caller **catches** it with `try` / `catch`. Exceptions are caught by **const reference**: `catch (const runtime_error &e)`.\n\n"
         "Write `int bagi(int a, int b)` (divide) that returns `a / b`, and throws `runtime_error(\"pembagi nol\")` (divisor is zero) when `b` is zero.\n\n"
         "In `main`, read a and b. Inside `try`, call `bagi` and print `Hasil: <result>`. In `catch`, print `Galat: <e.what()>`. After that — success or not — print `Selesai` (done).\n\n"
         "Examples: `17 5` →\n\n```\nHasil: 3\nSelesai\n```\n\n`8 0` →\n\n```\nGalat: pembagi nol\nSelesai\n```" + W1_EN,
         "One line: a and b.", "Two lines as in the examples.", "0 ≤ a ≤ 100; 0 ≤ b ≤ 12"),
     ar=("قسمة آمنة", "الدالة التي لا تستطيع إتمام عملها **ترمي** استثناءً بـ `throw`؛ ومن يستدعيها **يلتقطه** بـ `try` / `catch`. تُلتقط الاستثناءات عبر **مرجع ثابت**: `catch (const runtime_error &e)`.\n\n"
         "اكتب `int bagi(int a, int b)` (قسمة) تُرجع `a / b`، وترمي `runtime_error(\"pembagi nol\")` (المقسوم عليه صفر) إذا كان `b` صفرًا.\n\n"
         "في `main` اقرأ a و b. داخل `try` استدعِ `bagi` واطبع `Hasil: <الناتج>`. وفي `catch` اطبع `Galat: <e.what()>`. بعد ذلك — نجحت العملية أم لا — اطبع `Selesai` (انتهى).\n\n"
         "أمثلة: `17 5` ←\n\n```\nHasil: 3\nSelesai\n```\n\n`8 0` ←\n\n```\nGalat: pembagi nol\nSelesai\n```" + W1_AR,
         "سطر واحد: a و b.", "سطران كما في الأمثلة.", "0 ≤ a ≤ 100؛ 0 ≤ b ≤ 12"))

soal("indeks-at", "mudah_sekali", "trimmed",
     "n = r.randint(2, 6)\nprint(n)\nprint(*[r.randint(1, 99) for _ in range(n)])\nprint(r.choice([n, n + 1, n + 4, -1, -3]) if i % 3 == 1 else {5: 0, 6: n - 1}.get(i, r.randint(0, n - 1)))\n",
     program("", r'''    int n;
    cin >> n;
    vector<int> data(n);
    for (int j = 0; j < n; j++) {
        cin >> data[j];
    }
    int k;
    cin >> k;
    try {
        int nilai = data.at(k);
        cout << "Nilai: " << nilai << endl;
    } catch (const out_of_range &) {
        cout << "Galat: indeks " << k << " di luar 0.." << n - 1 << endl;
    }''', "stdexcept", "vector"), wajib=W1,
     id=("Indeks dengan at()", "`data[k]` pada `vector` tidak memeriksa apa pun: indeks yang salah adalah perilaku tak terdefinisi. **`data.at(k)`** memeriksa indeksnya dan melempar `std::out_of_range` bila k di luar isi vector.\n\n"
         "Baca n bilangan ke dalam `vector<int> data`, lalu baca indeks k (sebuah `int`). Di dalam `try`, ambil `data.at(k)` dan cetak `Nilai: <nilai>`. Tangkap `const out_of_range &` dan cetak `Galat: indeks <k> di luar 0..<n-1>`.\n\n"
         "Jangan mencetak `what()` milik exception ini: teksnya berbeda-beda antar-kompiler.\n\n"
         "Contoh: data `10 20 30`, k = 1 → `Nilai: 20`; k = 3 → `Galat: indeks 3 di luar 0..2`; k = -1 → `Galat: indeks -1 di luar 0..2`." + W1_ID,
         "Baris pertama: n. Baris kedua: n bilangan. Baris ketiga: k.", "Satu baris.", "2 ≤ n ≤ 6; tiap bilangan 1 sampai 99; -3 ≤ k ≤ n + 4"),
     en=("Indexing with at()", "`data[k]` on a `vector` checks nothing: a wrong index is undefined behaviour. **`data.at(k)`** checks the index and throws `std::out_of_range` when k is outside the vector.\n\n"
         "Read n numbers into `vector<int> data`, then read an index k (an `int`). Inside `try`, take `data.at(k)` and print `Nilai: <value>`. Catch `const out_of_range &` and print `Galat: indeks <k> di luar 0..<n-1>` (error: index k outside 0..n-1).\n\n"
         "Do not print the `what()` of this exception: its text differs between compilers.\n\n"
         "Examples: data `10 20 30`, k = 1 → `Nilai: 20`; k = 3 → `Galat: indeks 3 di luar 0..2`; k = -1 → `Galat: indeks -1 di luar 0..2`." + W1_EN,
         "First line: n. Second line: n numbers. Third line: k.", "One line.", "2 ≤ n ≤ 6; each number 1 to 99; -3 ≤ k ≤ n + 4"),
     ar=("الفهرسة بـ at()", "`data[k]` على `vector` لا تفحص شيئًا: الفهرس الخاطئ سلوك غير معرَّف. أما **`data.at(k)`** فتفحص الفهرس وترمي `std::out_of_range` إذا كان k خارج المتجه.\n\n"
         "اقرأ n عددًا في `vector<int> data` ثم اقرأ الفهرس k (من النوع `int`). داخل `try` خذ `data.at(k)` واطبع `Nilai: <القيمة>`. التقط `const out_of_range &` واطبع `Galat: indeks <k> di luar 0..<n-1>` (خطأ: الفهرس k خارج 0..n-1).\n\n"
         "لا تطبع `what()` لهذا الاستثناء: نصه يختلف بين المترجمات.\n\n"
         "أمثلة: البيانات `10 20 30` و k = 1 ← `Nilai: 20`؛ k = 3 ← `Galat: indeks 3 di luar 0..2`؛ k = -1 ← `Galat: indeks -1 di luar 0..2`." + W1_AR,
         "السطر الأول: n. السطر الثاني: n عددًا. السطر الثالث: k.", "سطر واحد.", "2 ≤ n ≤ 6؛ كل عدد من 1 إلى 99؛ -3 ≤ k ≤ n + 4"))

soal("ubah-angka", "mudah_sekali", "trimmed",
     KATA + "j = i % 4\nif j == 0:\n    print(r.randint(-99999, 99999))\nelif j == 1:\n    print(r.choice(KATA))\nelif j == 2:\n    print(r.choice(['', '-']) + str(r.randint(10 ** 10, 10 ** 14)))\nelse:\n    print('00' + str(r.randint(0, 999)))\n",
     program("", r'''    string teks;
    cin >> teks;
    try {
        int angka = stoi(teks);
        cout << "Angka: " << angka << endl;
    } catch (const invalid_argument &) {
        cout << "Bukan angka" << endl;
    } catch (const out_of_range &) {
        cout << "Di luar jangkauan" << endl;
    }''', "stdexcept", "string"), wajib=W1,
     id=("Mengubah Teks Menjadi Angka", "`stoi(teks)` mengubah string menjadi `int`. Bila gagal ia melempar salah satu dari dua exception standar:\n\n- `std::invalid_argument` — teksnya tidak diawali angka;\n- `std::out_of_range` — angkanya tidak muat di `int`.\n\n"
         "Baca satu kata. Di dalam `try`, panggil `stoi` dan cetak `Angka: <nilai>`. Sediakan **dua** blok `catch`: untuk `invalid_argument` cetak `Bukan angka`, untuk `out_of_range` cetak `Di luar jangkauan`.\n\n"
         "Contoh: `0042` → `Angka: 42`; `lima` → `Bukan angka`; `123456789012` → `Di luar jangkauan`." + W1_ID,
         "Satu kata.", "Satu baris.", "Kata itu seluruhnya huruf, atau sebuah bilangan bulat (boleh diawali `-` atau nol) paling panjang 16 karakter."),
     en=("Turning Text into a Number", "`stoi(text)` converts a string to an `int`. When it fails it throws one of two standard exceptions:\n\n- `std::invalid_argument` — the text does not start with a number;\n- `std::out_of_range` — the number does not fit in an `int`.\n\n"
         "Read one word. Inside `try`, call `stoi` and print `Angka: <value>` (number). Provide **two** `catch` blocks: for `invalid_argument` print `Bukan angka` (not a number), for `out_of_range` print `Di luar jangkauan` (out of range).\n\n"
         "Examples: `0042` → `Angka: 42`; `lima` → `Bukan angka`; `123456789012` → `Di luar jangkauan`." + W1_EN,
         "One word.", "One line.", "The word is all letters, or an integer (possibly starting with `-` or zeros) of at most 16 characters."),
     ar=("تحويل النص إلى عدد", "`stoi(teks)` تحوّل السلسلة إلى `int`. وعند الفشل ترمي أحد استثناءين قياسيين:\n\n- `std::invalid_argument` — النص لا يبدأ بعدد؛\n- `std::out_of_range` — العدد لا يتسع له `int`.\n\n"
         "اقرأ كلمة واحدة. داخل `try` استدعِ `stoi` واطبع `Angka: <القيمة>` (عدد). وفّر كتلتَي `catch` **اثنتين**: عند `invalid_argument` اطبع `Bukan angka` (ليس عددًا)، وعند `out_of_range` اطبع `Di luar jangkauan` (خارج المدى).\n\n"
         "أمثلة: `0042` ← `Angka: 42`؛ `lima` ← `Bukan angka`؛ `123456789012` ← `Di luar jangkauan`." + W1_AR,
         "كلمة واحدة.", "سطر واحد.", "الكلمة كلها حروف، أو عدد صحيح (قد يبدأ بـ `-` أو بأصفار) من 16 محرفًا على الأكثر."))

soal("urutan-catch", "mudah_sekali", "trimmed",
     "if i == 2:\n    kode = [0, 1, 2, 3, 4, 5]\nelse:\n    kode = [r.randint(0, 5) for _ in range(r.randint(3, 7))]\n    kode[0] = [1, 2][i] if i < 2 else kode[0]\nprint(len(kode))\nprint(*kode)\n",
     program(r'''
void picu(int kode) {
    if (kode == 1) {
        throw out_of_range("satu");
    }
    if (kode == 2) {
        throw invalid_argument("dua");
    }
    if (kode == 3) {
        throw runtime_error("tiga");
    }
    if (kode == 4) {
        throw 42;
    }
    if (kode == 5) {
        throw logic_error("lima");
    }
}''', r'''    int n;
    cin >> n;
    for (int j = 0; j < n; j++) {
        int kode;
        cin >> kode;
        cout << kode << ": ";
        try {
            picu(kode);
            cout << "aman" << endl;
        } catch (const out_of_range &) {
            cout << "out_of_range" << endl;
        } catch (const logic_error &) {
            cout << "logic_error" << endl;
        } catch (const exception &) {
            cout << "exception" << endl;
        } catch (...) {
            cout << "tak dikenal" << endl;
        }
    }''', "stdexcept"), wajib=W1,
     id=("Urutan Blok catch", "Exception standar membentuk hierarki: `exception` adalah akarnya; `logic_error` dan `runtime_error` turunannya; `out_of_range` dan `invalid_argument` turunan `logic_error`. Blok `catch` dicoba **dari atas ke bawah** dan yang pertama cocok yang dipakai — `catch` untuk class induk juga menangkap turunannya. Karena itu urutannya dari yang paling khusus ke yang paling umum, dan `catch (...)` (menangkap apa saja) paling akhir.\n\n"
         "Tulis `void picu(int kode)`: kode 1 melempar `out_of_range`, 2 `invalid_argument`, 3 `runtime_error`, 4 melempar bilangan `42` (`throw 42;`), 5 `logic_error`; kode 0 tidak melempar apa-apa. Pesan exception-nya bebas.\n\n"
         "Untuk tiap kode, panggil `picu` di dalam `try` dengan empat blok `catch` **berurutan**: `const out_of_range &` → cetak `out_of_range`; `const logic_error &` → `logic_error`; `const exception &` → `exception`; `...` → `tak dikenal`. Bila tidak ada yang dilempar cetak `aman`. Tiap baris diawali `<kode>: `.\n\n"
         "Contoh: kode `0 1 2 3 4 5` →\n\n```\n0: aman\n1: out_of_range\n2: logic_error\n3: exception\n4: tak dikenal\n5: logic_error\n```" + W1_ID,
         "Baris pertama: n. Baris kedua: n kode.", "n baris.", "1 ≤ n ≤ 7; tiap kode 0 sampai 5"),
     en=("Order of catch Blocks", "The standard exceptions form a hierarchy: `exception` is the root; `logic_error` and `runtime_error` derive from it; `out_of_range` and `invalid_argument` derive from `logic_error`. `catch` blocks are tried **from top to bottom** and the first that matches is used — a `catch` for a base class also catches its derived classes. So they are ordered from most specific to most general, with `catch (...)` (catches anything) last.\n\n"
         "Write `void picu(int kode)` (trigger): code 1 throws `out_of_range`, 2 `invalid_argument`, 3 `runtime_error`, 4 throws the number `42` (`throw 42;`), 5 `logic_error`; code 0 throws nothing. The exception messages are up to you.\n\n"
         "For each code, call `picu` inside a `try` with four `catch` blocks **in this order**: `const out_of_range &` → print `out_of_range`; `const logic_error &` → `logic_error`; `const exception &` → `exception`; `...` → `tak dikenal` (unknown). If nothing is thrown print `aman` (safe). Each line starts with `<code>: `.\n\n"
         "Example: codes `0 1 2 3 4 5` →\n\n```\n0: aman\n1: out_of_range\n2: logic_error\n3: exception\n4: tak dikenal\n5: logic_error\n```" + W1_EN,
         "First line: n. Second line: n codes.", "n lines.", "1 ≤ n ≤ 7; each code 0 to 5"),
     ar=("ترتيب كتل catch", "الاستثناءات القياسية تشكّل هرمًا: `exception` هو الجذر؛ و `logic_error` و `runtime_error` مشتقان منه؛ و `out_of_range` و `invalid_argument` مشتقان من `logic_error`. تُجرَّب كتل `catch` **من الأعلى إلى الأسفل** وتُستعمل أول كتلة مطابقة — و `catch` للصنف الأساس يلتقط مشتقاته أيضًا. لذلك تُرتَّب من الأخص إلى الأعم، وتكون `catch (...)` (تلتقط أي شيء) في الآخر.\n\n"
         "اكتب `void picu(int kode)` (إطلاق): الرمز 1 يرمي `out_of_range`، و 2 `invalid_argument`، و 3 `runtime_error`، و 4 يرمي العدد `42` (`throw 42;`)، و 5 `logic_error`؛ والرمز 0 لا يرمي شيئًا. رسائل الاستثناءات اختيارية.\n\n"
         "لكل رمز استدعِ `picu` داخل `try` بأربع كتل `catch` **بهذا الترتيب**: `const out_of_range &` ← اطبع `out_of_range`؛ `const logic_error &` ← `logic_error`؛ `const exception &` ← `exception`؛ `...` ← `tak dikenal` (غير معروف). وإذا لم يُرمَ شيء فاطبع `aman` (آمن). كل سطر يبدأ بـ `<الرمز>: `.\n\n"
         "مثال: الرموز `0 1 2 3 4 5` ←\n\n```\n0: aman\n1: out_of_range\n2: logic_error\n3: exception\n4: tak dikenal\n5: logic_error\n```" + W1_AR,
         "السطر الأول: n. السطر الثاني: n رمزًا.", "n سطرًا.", "1 ≤ n ≤ 7؛ كل رمز من 0 إلى 5"))

soal("umur-valid", "mudah_sekali", "trimmed",
     "print({0: r.randint(1, 149), 1: r.randint(-50, -1), 2: r.randint(151, 400), 3: 0, 4: 150, 5: 151, 6: -1}.get(i, r.choice([r.randint(0, 150), r.randint(-99, -1), r.randint(151, 999)])))\n",
     program(r'''
void periksaUmur(int umur) {
    if (umur < 0) {
        throw invalid_argument("umur negatif");
    }
    if (umur > 150) {
        throw out_of_range("umur terlalu besar");
    }
}''', r'''    int umur;
    cin >> umur;
    try {
        periksaUmur(umur);
        cout << "Umur " << umur << " diterima" << endl;
    } catch (const exception &e) {
        cout << "Ditolak: " << e.what() << endl;
    }''', "stdexcept", "string"), wajib=W1,
     id=("Umur yang Sah", "Satu blok `catch (const exception &e)` menangkap **semua** exception turunan `std::exception`, dan `e.what()` tetap mengembalikan pesan milik objek yang sebenarnya dilempar — itulah gunanya menangkap lewat referensi ke class induk.\n\n"
         "Tulis `void periksaUmur(int umur)`: melempar `invalid_argument(\"umur negatif\")` bila umur < 0, dan `out_of_range(\"umur terlalu besar\")` bila umur > 150.\n\n"
         "Di `main`, baca umur, panggil `periksaUmur` di dalam `try`, lalu cetak `Umur <umur> diterima`. Tangkap dengan **satu** `catch (const exception &e)` dan cetak `Ditolak: <e.what()>`.\n\n"
         "Contoh: `20` → `Umur 20 diterima`; `-3` → `Ditolak: umur negatif`; `200` → `Ditolak: umur terlalu besar`." + W1_ID,
         "Satu bilangan bulat: umur.", "Satu baris.", "-99 ≤ umur ≤ 999"),
     en=("A Valid Age", "A single `catch (const exception &e)` block catches **every** exception derived from `std::exception`, and `e.what()` still returns the message of the object that was really thrown — that is the point of catching by reference to the base class.\n\n"
         "Write `void periksaUmur(int umur)` (check age): it throws `invalid_argument(\"umur negatif\")` (negative age) when the age is < 0, and `out_of_range(\"umur terlalu besar\")` (age too large) when it is > 150.\n\n"
         "In `main`, read the age, call `periksaUmur` inside `try`, then print `Umur <age> diterima` (accepted). Catch with **one** `catch (const exception &e)` and print `Ditolak: <e.what()>` (rejected).\n\n"
         "Examples: `20` → `Umur 20 diterima`; `-3` → `Ditolak: umur negatif`; `200` → `Ditolak: umur terlalu besar`." + W1_EN,
         "One integer: the age.", "One line.", "-99 ≤ age ≤ 999"),
     ar=("عمر صالح", "كتلة واحدة `catch (const exception &e)` تلتقط **كل** استثناء مشتق من `std::exception`، ومع ذلك تُرجع `e.what()` رسالة الكائن المرمي فعلًا — وهذه فائدة الالتقاط عبر مرجع إلى الصنف الأساس.\n\n"
         "اكتب `void periksaUmur(int umur)` (فحص العمر): ترمي `invalid_argument(\"umur negatif\")` (عمر سالب) إذا كان العمر < 0، و `out_of_range(\"umur terlalu besar\")` (عمر كبير جدًا) إذا كان > 150.\n\n"
         "في `main` اقرأ العمر واستدعِ `periksaUmur` داخل `try` ثم اطبع `Umur <العمر> diterima` (مقبول). التقط بكتلة **واحدة** `catch (const exception &e)` واطبع `Ditolak: <e.what()>` (مرفوض).\n\n"
         "أمثلة: `20` ← `Umur 20 diterima`؛ `-3` ← `Ditolak: umur negatif`؛ `200` ← `Ditolak: umur terlalu besar`." + W1_AR,
         "عدد صحيح واحد: العمر.", "سطر واحد.", "-99 ≤ العمر ≤ 999"))

soal("galat-stok", "mudah_sekali", "trimmed",
     "stok = r.randint(1, 50)\nprint(stok, r.randint(stok + 1, stok + 30) if i % 2 == 1 else {4: stok}.get(i, r.randint(1, stok)))\n",
     program(r'''
class GalatStok : public exception {
public:
    const char *what() const noexcept override {
        return "stok tidak cukup";
    }
};

int ambil(int stok, int minta) {
    if (minta > stok) {
        throw GalatStok();
    }
    return stok - minta;
}''', r'''    int stok, minta;
    cin >> stok >> minta;
    try {
        int sisa = ambil(stok, minta);
        cout << "Sisa: " << sisa << endl;
    } catch (const GalatStok &e) {
        cout << "Galat: " << e.what() << endl;
    }''', "exception"), wajib=W3,
     id=("Exception Buatan Sendiri", "Exception adalah objek biasa, jadi kita boleh membuat class-nya sendiri. Supaya bisa ditangkap bersama exception standar, class itu **mewarisi `std::exception`** dan menimpa method virtualnya:\n\n```\nconst char *what() const noexcept override\n```\n\n"
         "Buat class `GalatStok` turunan `public exception` dengan `what()` yang mengembalikan `stok tidak cukup`.\n\n"
         "Tulis `int ambil(int stok, int minta)`: bila `minta > stok` lempar `GalatStok()`, selain itu kembalikan `stok - minta`.\n\n"
         "Di `main`, baca stok dan minta; panggil `ambil` di dalam `try` dan cetak `Sisa: <sisa>`; tangkap `const GalatStok &e` dan cetak `Galat: <e.what()>`.\n\n"
         "Contoh: `10 4` → `Sisa: 6`; `10 11` → `Galat: stok tidak cukup`." + W3_ID,
         "Satu baris: stok dan minta.", "Satu baris.", "1 ≤ stok ≤ 50; 1 ≤ minta ≤ 80"),
     en=("Your Own Exception", "An exception is an ordinary object, so we may write its class ourselves. To be catchable together with the standard exceptions, the class **inherits from `std::exception`** and overrides its virtual method:\n\n```\nconst char *what() const noexcept override\n```\n\n"
         "Make a class `GalatStok` (stock error) derived from `public exception` whose `what()` returns `stok tidak cukup` (not enough stock).\n\n"
         "Write `int ambil(int stok, int minta)` (take): when `minta > stok` (requested more than in stock) throw `GalatStok()`, otherwise return `stok - minta`.\n\n"
         "In `main`, read stok and minta; call `ambil` inside `try` and print `Sisa: <remaining>`; catch `const GalatStok &e` and print `Galat: <e.what()>`.\n\n"
         "Examples: `10 4` → `Sisa: 6`; `10 11` → `Galat: stok tidak cukup`." + W3_EN,
         "One line: stok and minta.", "One line.", "1 ≤ stok ≤ 50; 1 ≤ minta ≤ 80"),
     ar=("استثناء من صنعك", "الاستثناء كائن عادي، فيجوز أن نكتب صنفه بأنفسنا. وليمكن التقاطه مع الاستثناءات القياسية **يرث الصنف من `std::exception`** ويعيد تعريف طريقته الافتراضية:\n\n```\nconst char *what() const noexcept override\n```\n\n"
         "أنشئ صنفًا `GalatStok` (خطأ المخزون) مشتقًا من `public exception` تُرجع `what()` فيه `stok tidak cukup` (المخزون لا يكفي).\n\n"
         "اكتب `int ambil(int stok, int minta)` (أخذ): إذا كان `minta > stok` (المطلوب أكثر من المخزون) فارمِ `GalatStok()`، وإلا فأرجع `stok - minta`.\n\n"
         "في `main` اقرأ stok و minta؛ استدعِ `ambil` داخل `try` واطبع `Sisa: <الباقي>`؛ والتقط `const GalatStok &e` واطبع `Galat: <e.what()>`.\n\n"
         "أمثلة: `10 4` ← `Sisa: 6`؛ `10 11` ← `Galat: stok tidak cukup`." + W3_AR,
         "سطر واحد: stok و minta.", "سطر واحد.", "1 ≤ stok ≤ 50؛ 1 ≤ minta ≤ 80"))

soal("galat-nilai", "mudah_sekali", "trimmed",
     "print({0: r.randint(1, 99), 1: r.randint(101, 300), 2: r.randint(-200, -1), 3: 0, 4: 100, 5: 101, 6: -1}.get(i, r.randint(-150, 250)))\n",
     program(r'''
class GalatNilai : public runtime_error {
private:
    int nilai;

public:
    GalatNilai(int n) : runtime_error("nilai di luar 0..100"), nilai(n) {
    }

    int getNilai() const {
        return nilai;
    }
};

void periksa(int n) {
    if (n < 0 || n > 100) {
        throw GalatNilai(n);
    }
}''', r'''    int n;
    cin >> n;
    try {
        periksa(n);
        cout << "Nilai " << n << " sah" << endl;
    } catch (const GalatNilai &e) {
        cout << "Galat: " << e.what() << " (" << e.getNilai() << ")" << endl;
    }''', "stdexcept", "string"), wajib=W3,
     id=("Exception yang Membawa Data", "Cara termudah membuat exception sendiri: mewarisi `std::runtime_error` dan meneruskan pesannya ke konstruktor induk — `what()` sudah disediakan induk. Class turunan boleh **menambah data** tentang apa yang salah.\n\n"
         "Buat class `GalatNilai` turunan `public runtime_error` dengan atribut `private` `int nilai`. Konstruktor `GalatNilai(int n)` meneruskan pesan `nilai di luar 0..100` ke `runtime_error` dan menyimpan n. Sediakan `int getNilai() const`.\n\n"
         "Tulis `void periksa(int n)` yang melempar `GalatNilai(n)` bila n < 0 atau n > 100.\n\n"
         "Di `main`, baca n. Bila lolos cetak `Nilai <n> sah`. Bila tertangkap (`const GalatNilai &e`) cetak `Galat: <e.what()> (<e.getNilai()>)`.\n\n"
         "Contoh: `80` → `Nilai 80 sah`; `-5` → `Galat: nilai di luar 0..100 (-5)`." + W3_ID,
         "Satu bilangan bulat.", "Satu baris.", "-200 ≤ n ≤ 300"),
     en=("An Exception that Carries Data", "The easiest way to write your own exception: inherit from `std::runtime_error` and pass the message to the base constructor — `what()` is already provided by the base. The derived class may **add data** about what went wrong.\n\n"
         "Make a class `GalatNilai` (value error) derived from `public runtime_error` with a `private` attribute `int nilai`. The constructor `GalatNilai(int n)` passes the message `nilai di luar 0..100` (value outside 0..100) to `runtime_error` and stores n. Provide `int getNilai() const`.\n\n"
         "Write `void periksa(int n)` (check) that throws `GalatNilai(n)` when n < 0 or n > 100.\n\n"
         "In `main`, read n. If it passes print `Nilai <n> sah` (valid). If caught (`const GalatNilai &e`) print `Galat: <e.what()> (<e.getNilai()>)`.\n\n"
         "Examples: `80` → `Nilai 80 sah`; `-5` → `Galat: nilai di luar 0..100 (-5)`." + W3_EN,
         "One integer.", "One line.", "-200 ≤ n ≤ 300"),
     ar=("استثناء يحمل بيانات", "أسهل طريقة لكتابة استثنائك: أن ترث من `std::runtime_error` وتمرّر الرسالة إلى باني الأساس — فـ `what()` يوفّرها الأساس. ويجوز للصنف المشتق أن **يضيف بيانات** عمّا حدث من خطأ.\n\n"
         "أنشئ صنفًا `GalatNilai` (خطأ القيمة) مشتقًا من `public runtime_error` له الخاصية الخاصة `int nilai`. الباني `GalatNilai(int n)` يمرّر الرسالة `nilai di luar 0..100` (القيمة خارج 0..100) إلى `runtime_error` ويحفظ n. ووفّر `int getNilai() const`.\n\n"
         "اكتب `void periksa(int n)` (فحص) ترمي `GalatNilai(n)` إذا كان n < 0 أو n > 100.\n\n"
         "في `main` اقرأ n. إذا نجح الفحص فاطبع `Nilai <n> sah` (صالح). وإذا التُقط (`const GalatNilai &e`) فاطبع `Galat: <e.what()> (<e.getNilai()>)`.\n\n"
         "أمثلة: `80` ← `Nilai 80 sah`؛ `-5` ← `Galat: nilai di luar 0..100 (-5)`." + W3_AR,
         "عدد صحيح واحد.", "سطر واحد.", "-200 ≤ n ≤ 300"))

soal("penjaga-pintu", "mudah_sekali", "trimmed",
     "print(r.randint(6, 12) if i % 2 == 1 else {4: 5}.get(i, r.randint(1, 5)))\n",
     program(r'''
class Pintu {
public:
    Pintu() {
        cout << "Pintu dibuka" << endl;
    }

    ~Pintu() {
        cout << "Pintu ditutup" << endl;
    }
};

void masuk(int orang) {
    Pintu pintu;
    if (orang > 5) {
        throw runtime_error("ruang penuh");
    }
    cout << orang << " orang masuk" << endl;
}''', r'''    int orang;
    cin >> orang;
    try {
        masuk(orang);
    } catch (const runtime_error &e) {
        cout << "Galat: " << e.what() << endl;
    }
    cout << "Selesai" << endl;''', "stdexcept"), wajib=W1,
     id=("Pintu yang Selalu Ditutup", "Ketika exception meninggalkan sebuah fungsi, semua objek lokal fungsi itu tetap **dihancurkan** — destruktornya jalan — sebelum `catch` dikerjakan. Karena itu pekerjaan \"membereskan\" ditaruh di destruktor (RAII), bukan di baris terakhir fungsi.\n\n"
         "Buat class `Pintu`: konstruktornya mencetak `Pintu dibuka`, destruktornya mencetak `Pintu ditutup`.\n\n"
         "Tulis `void masuk(int orang)`: buat objek lokal `Pintu`; bila `orang > 5` lempar `runtime_error(\"ruang penuh\")`; selain itu cetak `<orang> orang masuk`.\n\n"
         "Di `main`, baca `orang`, panggil `masuk` di dalam `try`; di `catch` cetak `Galat: <e.what()>`; terakhir cetak `Selesai`.\n\n"
         "Contoh: `3` →\n\n```\nPintu dibuka\n3 orang masuk\nPintu ditutup\nSelesai\n```\n\n`8` →\n\n```\nPintu dibuka\nPintu ditutup\nGalat: ruang penuh\nSelesai\n```" + W1_ID,
         "Satu bilangan bulat: banyak orang.", "Empat baris seperti contoh.", "1 ≤ orang ≤ 12"),
     en=("A Door that Always Closes", "When an exception leaves a function, all local objects of that function are still **destroyed** — their destructors run — before the `catch` is executed. That is why clean-up work is put in a destructor (RAII), not on the last line of the function.\n\n"
         "Make a class `Pintu` (door): its constructor prints `Pintu dibuka` (door opened), its destructor prints `Pintu ditutup` (door closed).\n\n"
         "Write `void masuk(int orang)` (enter; number of people): create a local `Pintu` object; when `orang > 5` throw `runtime_error(\"ruang penuh\")` (room full); otherwise print `<orang> orang masuk`.\n\n"
         "In `main`, read `orang`, call `masuk` inside `try`; in `catch` print `Galat: <e.what()>`; finally print `Selesai`.\n\n"
         "Examples: `3` →\n\n```\nPintu dibuka\n3 orang masuk\nPintu ditutup\nSelesai\n```\n\n`8` →\n\n```\nPintu dibuka\nPintu ditutup\nGalat: ruang penuh\nSelesai\n```" + W1_EN,
         "One integer: the number of people.", "Four lines as in the examples.", "1 ≤ orang ≤ 12"),
     ar=("باب يُغلق دائمًا", "حين يغادر استثناءٌ دالةً، تُهدم مع ذلك كل الكائنات المحلية لتلك الدالة — أي تعمل هادماتها — قبل تنفيذ `catch`. لذلك يوضع عمل «التنظيف» في الهادم (RAII) لا في آخر سطر من الدالة.\n\n"
         "أنشئ صنفًا `Pintu` (باب): بانيه يطبع `Pintu dibuka` (فُتح الباب) وهادمه يطبع `Pintu ditutup` (أُغلق الباب).\n\n"
         "اكتب `void masuk(int orang)` (دخول؛ عدد الأشخاص): أنشئ كائنًا محليًا `Pintu`؛ إذا كان `orang > 5` فارمِ `runtime_error(\"ruang penuh\")` (الغرفة ممتلئة)؛ وإلا فاطبع `<orang> orang masuk`.\n\n"
         "في `main` اقرأ `orang` واستدعِ `masuk` داخل `try`؛ وفي `catch` اطبع `Galat: <e.what()>`؛ وأخيرًا اطبع `Selesai`.\n\n"
         "أمثلة: `3` ←\n\n```\nPintu dibuka\n3 orang masuk\nPintu ditutup\nSelesai\n```\n\n`8` ←\n\n```\nPintu dibuka\nPintu ditutup\nGalat: ruang penuh\nSelesai\n```" + W1_AR,
         "عدد صحيح واحد: عدد الأشخاص.", "أربعة أسطر كما في الأمثلة.", "1 ≤ orang ≤ 12"))

# ================================= MUDAH (8) ==================================

soal("galat-toko", "mudah", "trimmed",
     BARANG + "m = r.randint(2, 4)\nada = r.sample(BARANG, m)\nprint(m)\nfor b in ada:\n    print(b, r.randint(1, 20))\nn = r.randint(3, 7)\nprint(n)\nfor _ in range(n):\n    print(r.choice(ada) if r.random() < 0.75 else r.choice(BARANG), r.randint(1, 15))\n",
     program(r'''
class GalatToko : public runtime_error {
public:
    GalatToko(const string &pesan) : runtime_error(pesan) {
    }
};

class BarangTidakAda : public GalatToko {
public:
    BarangTidakAda(const string &nama) : GalatToko("barang " + nama + " tidak ada") {
    }
};

class StokKurang : public GalatToko {
public:
    StokKurang(const string &nama, int tersedia)
        : GalatToko("stok " + nama + " kurang, tersedia " + to_string(tersedia)) {
    }
};

void beli(map<string, int> &stok, const string &nama, int jumlah) {
    if (stok.count(nama) == 0) {
        throw BarangTidakAda(nama);
    }
    if (stok[nama] < jumlah) {
        throw StokKurang(nama, stok[nama]);
    }
    stok[nama] -= jumlah;
}''', r'''    int m;
    cin >> m;
    map<string, int> stok;
    for (int j = 0; j < m; j++) {
        string nama;
        int banyak;
        cin >> nama >> banyak;
        stok[nama] = banyak;
    }
    int n;
    cin >> n;
    int berhasil = 0;
    int gagal = 0;
    for (int j = 0; j < n; j++) {
        string nama;
        int jumlah;
        cin >> nama >> jumlah;
        try {
            beli(stok, nama, jumlah);
            cout << nama << " terjual " << jumlah << endl;
            berhasil++;
        } catch (const GalatToko &e) {
            cout << "Gagal: " << e.what() << endl;
            gagal++;
        }
    }
    cout << "Berhasil: " << berhasil << ", gagal: " << gagal << endl;''', "stdexcept", "string", "map"), wajib=W3,
     id=("Hierarki Galat Toko", "Sebuah aplikasi biasanya punya **hierarki exception sendiri**: satu class induk untuk semua galat aplikasi itu, dan satu turunan untuk tiap macam galat. Pemanggil yang tidak peduli macamnya cukup menangkap induknya.\n\n"
         "Buat:\n\n- `GalatToko` turunan `public runtime_error`; konstruktor `GalatToko(const string &pesan)`;\n- `BarangTidakAda` turunan `GalatToko`; konstruktor menerima nama barang; pesannya `barang <nama> tidak ada`;\n- `StokKurang` turunan `GalatToko`; konstruktor menerima nama dan stok yang tersedia; pesannya `stok <nama> kurang, tersedia <stok>`.\n\n"
         "Tulis `void beli(map<string, int> &stok, const string &nama, int jumlah)`: lempar `BarangTidakAda` bila barang tidak ada di `stok`; lempar `StokKurang` bila stoknya kurang dari `jumlah`; selain itu kurangi stoknya.\n\n"
         "Baca m barang (nama dan stok), lalu n pembelian (nama dan jumlah). Untuk tiap pembelian cetak `<nama> terjual <jumlah>`, atau — lewat **satu** `catch (const GalatToko &e)` — `Gagal: <e.what()>`. Di akhir cetak `Berhasil: <a>, gagal: <b>`.\n\n"
         "Contoh: stok `paku 10`, `lem 2`; pembelian `paku 4`, `lem 3`, `cat 1`, `paku 6`, `paku 1` →\n\n```\npaku terjual 4\nGagal: stok lem kurang, tersedia 2\nGagal: barang cat tidak ada\npaku terjual 6\nGagal: stok paku kurang, tersedia 0\nBerhasil: 2, gagal: 3\n```" + W3_ID,
         "Baris pertama: m. Lalu m baris `nama stok`. Lalu n, dan n baris `nama jumlah`.", "n baris, lalu satu baris ringkasan.", "1 ≤ m ≤ 4; 1 ≤ n ≤ 7; stok dan jumlah 1 sampai 20; nama barang satu kata dan berbeda-beda"),
     en=("A Shop's Error Hierarchy", "An application usually has **its own exception hierarchy**: one base class for all errors of that application, and one derived class per kind of error. A caller that does not care about the kind just catches the base.\n\n"
         "Make:\n\n- `GalatToko` (shop error) derived from `public runtime_error`; constructor `GalatToko(const string &pesan)`;\n- `BarangTidakAda` (no such item) derived from `GalatToko`; the constructor takes the item name; its message is `barang <name> tidak ada`;\n- `StokKurang` (not enough stock) derived from `GalatToko`; the constructor takes the name and the stock available; its message is `stok <name> kurang, tersedia <stock>`.\n\n"
         "Write `void beli(map<string, int> &stok, const string &nama, int jumlah)` (buy): throw `BarangTidakAda` when the item is not in `stok`; throw `StokKurang` when its stock is less than `jumlah`; otherwise reduce the stock.\n\n"
         "Read m items (name and stock), then n purchases (name and quantity). For each purchase print `<name> terjual <quantity>` (sold), or — through **one** `catch (const GalatToko &e)` — `Gagal: <e.what()>` (failed). At the end print `Berhasil: <a>, gagal: <b>` (succeeded, failed).\n\n"
         "Example: stock `paku 10`, `lem 2`; purchases `paku 4`, `lem 3`, `cat 1`, `paku 6`, `paku 1` →\n\n```\npaku terjual 4\nGagal: stok lem kurang, tersedia 2\nGagal: barang cat tidak ada\npaku terjual 6\nGagal: stok paku kurang, tersedia 0\nBerhasil: 2, gagal: 3\n```" + W3_EN,
         "First line: m. Then m lines `name stock`. Then n, and n lines `name quantity`.", "n lines, then one summary line.", "1 ≤ m ≤ 4; 1 ≤ n ≤ 7; stock and quantity 1 to 20; item names are single words and all different"),
     ar=("هرم أخطاء المتجر", "للتطبيق عادةً **هرم استثناءات خاص به**: صنف أساس واحد لكل أخطاء التطبيق، وصنف مشتق لكل نوع من الخطأ. والمستدعي الذي لا يهمّه النوع يكتفي بالتقاط الأساس.\n\n"
         "أنشئ:\n\n- `GalatToko` (خطأ المتجر) مشتقًا من `public runtime_error`؛ الباني `GalatToko(const string &pesan)`؛\n- `BarangTidakAda` (السلعة غير موجودة) مشتقًا من `GalatToko`؛ الباني يستقبل اسم السلعة؛ ورسالته `barang <الاسم> tidak ada`؛\n- `StokKurang` (المخزون لا يكفي) مشتقًا من `GalatToko`؛ الباني يستقبل الاسم والمخزون المتاح؛ ورسالته `stok <الاسم> kurang, tersedia <المخزون>`.\n\n"
         "اكتب `void beli(map<string, int> &stok, const string &nama, int jumlah)` (شراء): ارمِ `BarangTidakAda` إذا لم تكن السلعة في `stok`؛ وارمِ `StokKurang` إذا كان مخزونها أقل من `jumlah`؛ وإلا فأنقص المخزون.\n\n"
         "اقرأ m سلعة (الاسم والمخزون) ثم n عملية شراء (الاسم والكمية). لكل عملية اطبع `<الاسم> terjual <الكمية>` (بيع)، أو — عبر كتلة **واحدة** `catch (const GalatToko &e)` — `Gagal: <e.what()>` (فشل). وفي النهاية اطبع `Berhasil: <a>, gagal: <b>` (نجح، فشل).\n\n"
         "مثال: المخزون `paku 10` و `lem 2`؛ المشتريات `paku 4` و `lem 3` و `cat 1` و `paku 6` و `paku 1` ←\n\n```\npaku terjual 4\nGagal: stok lem kurang, tersedia 2\nGagal: barang cat tidak ada\npaku terjual 6\nGagal: stok paku kurang, tersedia 0\nBerhasil: 2, gagal: 3\n```" + W3_AR,
         "السطر الأول: m. ثم m سطر `الاسم المخزون`. ثم n و n سطر `الاسم الكمية`.", "n سطرًا ثم سطر ملخص.", "1 ≤ m ≤ 4؛ 1 ≤ n ≤ 7؛ المخزون والكمية من 1 إلى 20؛ أسماء السلع كلمات مفردة ومختلفة"))

soal("galat-rentang", "mudah", "trimmed",
     "bawah = r.randint(-20, 20)\natas = bawah + r.randint(5, 30)\nprint(bawah, atas)\nn = {2: 1}.get(i, r.randint(3, 7))\nprint(n)\nprint(*[r.choice([bawah, atas, bawah - 1, atas + 1, r.randint(bawah - 15, atas + 15)]) for _ in range(n)])\n",
     program(r'''
class GalatRentang : public exception {
private:
    int nilai;
    string pesan;

public:
    GalatRentang(int n, int bawah, int atas)
        : nilai(n), pesan("nilai " + to_string(n) + " di luar " + to_string(bawah) + ".." + to_string(atas)) {
    }

    const char *what() const noexcept override {
        return pesan.c_str();
    }

    int getNilai() const {
        return nilai;
    }
};

void periksa(int n, int bawah, int atas) {
    if (n < bawah || n > atas) {
        throw GalatRentang(n, bawah, atas);
    }
}''', r'''    int bawah, atas, n;
    cin >> bawah >> atas >> n;
    int ditolak = 0;
    int jumlah = 0;
    for (int j = 0; j < n; j++) {
        int x;
        cin >> x;
        try {
            periksa(x, bawah, atas);
            cout << x << " diterima" << endl;
        } catch (const GalatRentang &e) {
            cout << "Galat: " << e.what() << endl;
            ditolak++;
            jumlah += e.getNilai();
        }
    }
    cout << "Ditolak: " << ditolak << ", jumlahnya " << jumlah << endl;''', "exception", "string"), wajib=W3,
     id=("what() yang Disusun Sendiri", "Class yang mewarisi `std::exception` **langsung** harus menyimpan pesannya sendiri dan menimpa `what()`. Pesan boleh disusun di konstruktor dari data galatnya.\n\n"
         "Buat class `GalatRentang` turunan `public exception` dengan atribut `private` `int nilai` dan `string pesan`. Konstruktor `GalatRentang(int n, int bawah, int atas)` menyimpan n dan menyusun pesan `nilai <n> di luar <bawah>..<atas>`. Timpa `const char *what() const noexcept override` supaya mengembalikan `pesan.c_str()`, dan sediakan `int getNilai() const`.\n\n"
         "Tulis `void periksa(int n, int bawah, int atas)` yang melempar `GalatRentang` bila n < bawah atau n > atas.\n\n"
         "Baca bawah, atas, lalu n bilangan. Untuk tiap bilangan cetak `<x> diterima` atau `Galat: <e.what()>`. Di akhir cetak `Ditolak: <banyak>, jumlahnya <jumlah semua getNilai() yang ditolak>`.\n\n"
         "Contoh: rentang `1 10`, bilangan `5 15 0 10` →\n\n```\n5 diterima\nGalat: nilai 15 di luar 1..10\nGalat: nilai 0 di luar 1..10\n10 diterima\nDitolak: 2, jumlahnya 15\n```" + W3_ID,
         "Baris pertama: bawah dan atas. Baris kedua: n. Baris ketiga: n bilangan.", "n baris, lalu satu baris ringkasan.", "-20 ≤ bawah < atas ≤ 50; 1 ≤ n ≤ 7; tiap bilangan antara -40 dan 70"),
     en=("A what() You Build Yourself", "A class that inherits from `std::exception` **directly** has to store its own message and override `what()`. The message may be built in the constructor from the data of the error.\n\n"
         "Make a class `GalatRentang` (range error) derived from `public exception` with `private` attributes `int nilai` and `string pesan`. The constructor `GalatRentang(int n, int bawah, int atas)` (value, lower, upper) stores n and builds the message `nilai <n> di luar <lower>..<upper>`. Override `const char *what() const noexcept override` to return `pesan.c_str()`, and provide `int getNilai() const`.\n\n"
         "Write `void periksa(int n, int bawah, int atas)` that throws `GalatRentang` when n < bawah or n > atas.\n\n"
         "Read bawah, atas, then n numbers. For each number print `<x> diterima` (accepted) or `Galat: <e.what()>`. At the end print `Ditolak: <count>, jumlahnya <sum of getNilai() of all rejected>`.\n\n"
         "Example: range `1 10`, numbers `5 15 0 10` →\n\n```\n5 diterima\nGalat: nilai 15 di luar 1..10\nGalat: nilai 0 di luar 1..10\n10 diterima\nDitolak: 2, jumlahnya 15\n```" + W3_EN,
         "First line: bawah and atas. Second line: n. Third line: n numbers.", "n lines, then one summary line.", "-20 ≤ bawah < atas ≤ 50; 1 ≤ n ≤ 7; each number between -40 and 70"),
     ar=("what() تبنيها بنفسك", "الصنف الذي يرث من `std::exception` **مباشرة** عليه أن يحفظ رسالته بنفسه وأن يعيد تعريف `what()`. ويجوز بناء الرسالة في الباني من بيانات الخطأ.\n\n"
         "أنشئ صنفًا `GalatRentang` (خطأ المدى) مشتقًا من `public exception` له الخاصيتان الخاصتان `int nilai` و `string pesan`. الباني `GalatRentang(int n, int bawah, int atas)` (القيمة، الحد الأدنى، الحد الأعلى) يحفظ n ويبني الرسالة `nilai <n> di luar <الأدنى>..<الأعلى>`. أعد تعريف `const char *what() const noexcept override` لتُرجع `pesan.c_str()`، ووفّر `int getNilai() const`.\n\n"
         "اكتب `void periksa(int n, int bawah, int atas)` ترمي `GalatRentang` إذا كان n < bawah أو n > atas.\n\n"
         "اقرأ bawah و atas ثم n عددًا. لكل عدد اطبع `<x> diterima` (مقبول) أو `Galat: <e.what()>`. وفي النهاية اطبع `Ditolak: <العدد>, jumlahnya <مجموع getNilai() لكل المرفوضات>`.\n\n"
         "مثال: المدى `1 10` والأعداد `5 15 0 10` ←\n\n```\n5 diterima\nGalat: nilai 15 di luar 1..10\nGalat: nilai 0 di luar 1..10\n10 diterima\nDitolak: 2, jumlahnya 15\n```" + W3_AR,
         "السطر الأول: bawah و atas. السطر الثاني: n. السطر الثالث: n عددًا.", "n سطرًا ثم سطر ملخص.", "-20 ≤ bawah < atas ≤ 50؛ 1 ≤ n ≤ 7؛ كل عدد بين -40 و 70"))

soal("lempar-ulang", "mudah", "trimmed",
     "n = r.randint(3, 6)\nx = [r.choice([r.randint(0, 100), r.randint(-50, -1), r.randint(101, 300)]) for _ in range(n)]\nif i < 2:\n    x[0] = [r.randint(-50, -1), r.randint(101, 300)][i]\nif i == 3:\n    x = [0, 100, 101, -1]\nprint(len(x))\nprint(*x)\n",
     program(r'''
void periksa(int x) {
    if (x < 0) {
        throw invalid_argument("negatif");
    }
    if (x > 100) {
        throw out_of_range("terlalu besar");
    }
}

void catat(int x) {
    try {
        periksa(x);
    } catch (const exception &) {
        cout << "catat: " << x << " bermasalah" << endl;
        throw;
    }
    cout << "catat: " << x << " baik" << endl;
}''', r'''    int n;
    cin >> n;
    for (int j = 0; j < n; j++) {
        int x;
        cin >> x;
        try {
            catat(x);
            cout << "main: " << x << " diterima" << endl;
        } catch (const out_of_range &e) {
            cout << "main: out_of_range " << e.what() << endl;
        } catch (const invalid_argument &e) {
            cout << "main: invalid_argument " << e.what() << endl;
        }
    }''', "stdexcept"), wajib=W1,
     id=("Melempar Ulang", "Sebuah fungsi kadang ingin **tahu** bahwa ada exception lewat (untuk mencatat) tanpa menanganinya. Ia menangkapnya, berbuat sesuatu, lalu menulis **`throw;`** — tanpa operan — yang melempar ulang objek exception **yang sama**, dengan tipe aslinya, walaupun ditangkap sebagai `const exception &`.\n\n"
         "Tulis:\n\n- `void periksa(int x)` — melempar `invalid_argument(\"negatif\")` bila x < 0, `out_of_range(\"terlalu besar\")` bila x > 100;\n- `void catat(int x)` — memanggil `periksa(x)` di dalam `try`. Bila ada exception (`catch (const exception &)`), cetak `catat: <x> bermasalah` lalu `throw;`. Bila tidak, cetak `catat: <x> baik`.\n\n"
         "Di `main`, untuk tiap x panggil `catat(x)` di dalam `try`, lalu cetak `main: <x> diterima`. Sediakan dua `catch`: `const out_of_range &e` → `main: out_of_range <e.what()>`; `const invalid_argument &e` → `main: invalid_argument <e.what()>`.\n\n"
         "Contoh: `5 -2 150` →\n\n```\ncatat: 5 baik\nmain: 5 diterima\ncatat: -2 bermasalah\nmain: invalid_argument negatif\ncatat: 150 bermasalah\nmain: out_of_range terlalu besar\n```" + W1_ID,
         "Baris pertama: n. Baris kedua: n bilangan.", "Dua baris untuk tiap bilangan.", "1 ≤ n ≤ 6; tiap bilangan antara -50 dan 300"),
     en=("Rethrowing", "A function sometimes wants to **know** that an exception passes through (to log it) without handling it. It catches it, does something, then writes **`throw;`** — with no operand — which rethrows **the same** exception object, with its original type, even though it was caught as `const exception &`.\n\n"
         "Write:\n\n- `void periksa(int x)` (check) — throws `invalid_argument(\"negatif\")` when x < 0, `out_of_range(\"terlalu besar\")` (too large) when x > 100;\n- `void catat(int x)` (log) — calls `periksa(x)` inside `try`. On an exception (`catch (const exception &)`), print `catat: <x> bermasalah` (has a problem) and then `throw;`. Otherwise print `catat: <x> baik` (fine).\n\n"
         "In `main`, for each x call `catat(x)` inside `try`, then print `main: <x> diterima` (accepted). Provide two `catch` blocks: `const out_of_range &e` → `main: out_of_range <e.what()>`; `const invalid_argument &e` → `main: invalid_argument <e.what()>`.\n\n"
         "Example: `5 -2 150` →\n\n```\ncatat: 5 baik\nmain: 5 diterima\ncatat: -2 bermasalah\nmain: invalid_argument negatif\ncatat: 150 bermasalah\nmain: out_of_range terlalu besar\n```" + W1_EN,
         "First line: n. Second line: n numbers.", "Two lines for each number.", "1 ≤ n ≤ 6; each number between -50 and 300"),
     ar=("إعادة الرمي", "تريد الدالة أحيانًا أن **تعلم** بمرور استثناء (لتسجيله) دون أن تعالجه. فتلتقطه وتفعل شيئًا ثم تكتب **`throw;`** — بلا معامل — فيُعاد رمي كائن الاستثناء **نفسه** بنوعه الأصلي، وإن التُقط بوصفه `const exception &`.\n\n"
         "اكتب:\n\n- `void periksa(int x)` (فحص) — ترمي `invalid_argument(\"negatif\")` إذا كان x < 0، و `out_of_range(\"terlalu besar\")` (كبير جدًا) إذا كان x > 100؛\n- `void catat(int x)` (تسجيل) — تستدعي `periksa(x)` داخل `try`. عند استثناء (`catch (const exception &)`) اطبع `catat: <x> bermasalah` (فيه مشكلة) ثم `throw;`. وإلا فاطبع `catat: <x> baik` (سليم).\n\n"
         "في `main` لكل x استدعِ `catat(x)` داخل `try` ثم اطبع `main: <x> diterima` (مقبول). ووفّر كتلتَي `catch`: `const out_of_range &e` ← `main: out_of_range <e.what()>`؛ و `const invalid_argument &e` ← `main: invalid_argument <e.what()>`.\n\n"
         "مثال: `5 -2 150` ←\n\n```\ncatat: 5 baik\nmain: 5 diterima\ncatat: -2 bermasalah\nmain: invalid_argument negatif\ncatat: 150 bermasalah\nmain: out_of_range terlalu besar\n```" + W1_AR,
         "السطر الأول: n. السطر الثاني: n عددًا.", "سطران لكل عدد.", "1 ≤ n ≤ 6؛ كل عدد بين -50 و 300"))

soal("galat-konfigurasi", "mudah", "trimmed",
     KATA + "KUNCI = ['port', 'batas', 'ukuran', 'jeda', 'ulang', 'lebar', 'tinggi', 'kuota']\nn = r.randint(3, 6)\nprint(n)\nfor k, kunci in enumerate(r.sample(KUNCI, n)):\n    j = k if i < 2 and k < 3 else r.randint(0, 3)\n    if j == 0 or j == 3:\n        print(kunci, r.randint(-9999, 99999))\n    elif j == 1:\n        print(kunci, r.choice(KATA))\n    else:\n        print(kunci, r.randint(10 ** 10, 10 ** 13))\n",
     program(r'''
class GalatKonfigurasi : public runtime_error {
public:
    GalatKonfigurasi(const string &pesan) : runtime_error(pesan) {
    }
};

int bacaAngka(const string &kunci, const string &teks) {
    try {
        return stoi(teks);
    } catch (const invalid_argument &) {
        throw GalatKonfigurasi("kunci " + kunci + ": bukan angka");
    } catch (const out_of_range &) {
        throw GalatKonfigurasi("kunci " + kunci + ": di luar jangkauan");
    }
}''', r'''    int n;
    cin >> n;
    int sah = 0;
    for (int j = 0; j < n; j++) {
        string kunci, teks;
        cin >> kunci >> teks;
        try {
            int angka = bacaAngka(kunci, teks);
            cout << kunci << " = " << angka << endl;
            sah++;
        } catch (const GalatKonfigurasi &e) {
            cout << "Galat: " << e.what() << endl;
        }
    }
    cout << "Sah: " << sah << " dari " << n << endl;''', "stdexcept", "string"), wajib=W3,
     id=("Menerjemahkan Exception", "Exception dari lapisan bawah (`stoi` melempar `invalid_argument` atau `out_of_range`) sering tidak berarti bagi pemanggil di lapisan atas. Lapisan tengah **menerjemahkannya**: menangkap exception tingkat rendah, lalu melempar exception milik aplikasi yang pesannya menjelaskan *apa* yang gagal.\n\n"
         "Buat class `GalatKonfigurasi` turunan `public runtime_error` (konstruktor menerima `const string &pesan`).\n\n"
         "Tulis `int bacaAngka(const string &kunci, const string &teks)`: kembalikan `stoi(teks)`. Bila `stoi` melempar `invalid_argument`, lempar `GalatKonfigurasi` berpesan `kunci <kunci>: bukan angka`; bila `out_of_range`, pesannya `kunci <kunci>: di luar jangkauan`.\n\n"
         "Baca n baris `kunci nilai`. `main` hanya mengenal `GalatKonfigurasi`: cetak `<kunci> = <angka>` atau `Galat: <e.what()>`. Di akhir cetak `Sah: <banyak yang sah> dari <n>`.\n\n"
         "Contoh: `port 8080`, `batas banyak`, `ukuran 99999999999` →\n\n```\nport = 8080\nGalat: kunci batas: bukan angka\nGalat: kunci ukuran: di luar jangkauan\nSah: 1 dari 3\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris `kunci nilai`.", "n baris, lalu satu baris ringkasan.", "1 ≤ n ≤ 6; kunci satu kata; nilai seluruhnya huruf, atau sebuah bilangan bulat paling panjang 14 digit"),
     en=("Translating an Exception", "An exception from a lower layer (`stoi` throws `invalid_argument` or `out_of_range`) often means nothing to the caller in an upper layer. The middle layer **translates** it: it catches the low-level exception and throws an exception of the application whose message says *what* failed.\n\n"
         "Make a class `GalatKonfigurasi` (configuration error) derived from `public runtime_error` (the constructor takes `const string &pesan`).\n\n"
         "Write `int bacaAngka(const string &kunci, const string &teks)` (read number; key, text): return `stoi(teks)`. When `stoi` throws `invalid_argument`, throw `GalatKonfigurasi` with the message `kunci <key>: bukan angka` (not a number); when `out_of_range`, the message is `kunci <key>: di luar jangkauan` (out of range).\n\n"
         "Read n lines `key value`. `main` knows only `GalatKonfigurasi`: print `<key> = <number>` or `Galat: <e.what()>`. At the end print `Sah: <number of valid ones> dari <n>`.\n\n"
         "Example: `port 8080`, `batas banyak`, `ukuran 99999999999` →\n\n```\nport = 8080\nGalat: kunci batas: bukan angka\nGalat: kunci ukuran: di luar jangkauan\nSah: 1 dari 3\n```" + W3_EN,
         "First line: n. Then n lines `key value`.", "n lines, then one summary line.", "1 ≤ n ≤ 6; a key is one word; a value is all letters, or an integer of at most 14 digits"),
     ar=("ترجمة الاستثناء", "الاستثناء القادم من طبقة سفلى (`stoi` ترمي `invalid_argument` أو `out_of_range`) لا يعني شيئًا غالبًا للمستدعي في طبقة عليا. فالطبقة الوسطى **تترجمه**: تلتقط الاستثناء المنخفض المستوى وترمي استثناءً خاصًّا بالتطبيق تشرح رسالته *ما* الذي فشل.\n\n"
         "أنشئ صنفًا `GalatKonfigurasi` (خطأ الإعدادات) مشتقًا من `public runtime_error` (الباني يستقبل `const string &pesan`).\n\n"
         "اكتب `int bacaAngka(const string &kunci, const string &teks)` (قراءة عدد؛ المفتاح، النص): أرجع `stoi(teks)`. إذا رمت `stoi` الاستثناء `invalid_argument` فارمِ `GalatKonfigurasi` برسالة `kunci <المفتاح>: bukan angka` (ليس عددًا)؛ وإذا رمت `out_of_range` فالرسالة `kunci <المفتاح>: di luar jangkauan` (خارج المدى).\n\n"
         "اقرأ n سطرًا `المفتاح القيمة`. و `main` لا تعرف إلا `GalatKonfigurasi`: اطبع `<المفتاح> = <العدد>` أو `Galat: <e.what()>`. وفي النهاية اطبع `Sah: <عدد الصالحة> dari <n>`.\n\n"
         "مثال: `port 8080` و `batas banyak` و `ukuran 99999999999` ←\n\n```\nport = 8080\nGalat: kunci batas: bukan angka\nGalat: kunci ukuran: di luar jangkauan\nSah: 1 dari 3\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر `المفتاح القيمة`.", "n سطرًا ثم سطر ملخص.", "1 ≤ n ≤ 6؛ المفتاح كلمة واحدة؛ والقيمة كلها حروف أو عدد صحيح من 14 رقمًا على الأكثر"))

soal("konstruktor-gagal", "mudah", "trimmed",
     "MESIN = ['Bor', 'Gerinda', 'Pompa', 'Kipas', 'Bubut', 'Las', 'Genset', 'Mixer']\nn = {2: 1, 3: 1}.get(i, r.randint(2, 4))\nprint(n)\nfor k, nama in enumerate(r.sample(MESIN, n)):\n    daya = r.randint(1, 20) if r.random() < 0.5 else r.randint(-5, 0)\n    if k == 0 and i < 4:\n        daya = [r.randint(1, 20), r.randint(-5, 0), 0, 1][i]\n    print(nama, daya)\n",
     program(r'''
class Bagian {
private:
    string nama;

public:
    Bagian(const string &n) : nama(n) {
        cout << "+" << nama << endl;
    }

    ~Bagian() {
        cout << "-" << nama << endl;
    }
};

class Mesin {
private:
    string nama;
    Bagian rangka;
    Bagian motor;

public:
    Mesin(const string &n, int daya) : nama(n), rangka("rangka"), motor("motor") {
        if (daya <= 0) {
            throw invalid_argument("daya harus positif");
        }
        cout << "+Mesin " << nama << endl;
    }

    ~Mesin() {
        cout << "-Mesin " << nama << endl;
    }

    void kerja() const {
        cout << nama << " bekerja" << endl;
    }
};''', r'''    int n;
    cin >> n;
    for (int j = 0; j < n; j++) {
        string nama;
        int daya;
        cin >> nama >> daya;
        try {
            Mesin mesin(nama, daya);
            mesin.kerja();
        } catch (const invalid_argument &e) {
            cout << "Gagal " << nama << ": " << e.what() << endl;
        }
    }''', "stdexcept", "string"), wajib=W1,
     id=("Konstruktor yang Gagal", "Konstruktor tidak punya nilai kembalian; satu-satunya cara menyatakan \"objek ini tidak bisa dibuat\" adalah melempar exception. Akibatnya: objek itu **tidak pernah ada**, jadi **destruktornya tidak dijalankan** — tetapi anggota-anggota yang sudah selesai dibangun tetap dihancurkan, dalam urutan terbalik.\n\n"
         "Buat class `Bagian` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`.\n\n"
         "Buat class `Mesin` dengan anggota, berurutan: `string nama`, `Bagian rangka` (bernama `rangka`), `Bagian motor` (bernama `motor`). Konstruktor `Mesin(const string &n, int daya)`: bila `daya <= 0` lempar `invalid_argument(\"daya harus positif\")`; selain itu cetak `+Mesin <nama>`. Destruktor mencetak `-Mesin <nama>`. Method `void kerja() const` mencetak `<nama> bekerja`.\n\n"
         "Untuk tiap baris `nama daya`: di dalam blok `try`, buat `Mesin` lokal lalu panggil `kerja()`. Di `catch` cetak `Gagal <nama>: <e.what()>`.\n\n"
         "Contoh: `Bor 5`, `Pompa 0` →\n\n```\n+rangka\n+motor\n+Mesin Bor\nBor bekerja\n-Mesin Bor\n-motor\n-rangka\n+rangka\n+motor\n-motor\n-rangka\nGagal Pompa: daya harus positif\n```" + W1_ID,
         "Baris pertama: n. Lalu n baris `nama daya`.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 4; nama satu kata; -5 ≤ daya ≤ 20"),
     en=("A Constructor that Fails", "A constructor has no return value; the only way to say \"this object cannot be made\" is to throw an exception. The consequence: the object **never exists**, so **its destructor does not run** — but the members that were already fully built are still destroyed, in reverse order.\n\n"
         "Make a class `Bagian` (part; attribute `string nama`): the constructor prints `+<name>`, the destructor prints `-<name>`.\n\n"
         "Make a class `Mesin` (machine) with these members, in this order: `string nama`, `Bagian rangka` (named `rangka`, frame), `Bagian motor` (named `motor`). The constructor `Mesin(const string &n, int daya)` (power): when `daya <= 0` throw `invalid_argument(\"daya harus positif\")` (power must be positive); otherwise print `+Mesin <name>`. The destructor prints `-Mesin <name>`. The method `void kerja() const` (work) prints `<name> bekerja`.\n\n"
         "For each line `name power`: inside a `try` block, create a local `Mesin` and call `kerja()`. In `catch` print `Gagal <name>: <e.what()>`.\n\n"
         "Example: `Bor 5`, `Pompa 0` →\n\n```\n+rangka\n+motor\n+Mesin Bor\nBor bekerja\n-Mesin Bor\n-motor\n-rangka\n+rangka\n+motor\n-motor\n-rangka\nGagal Pompa: daya harus positif\n```" + W1_EN,
         "First line: n. Then n lines `name power`.", "Lines as in the example.", "1 ≤ n ≤ 4; a name is one word; -5 ≤ power ≤ 20"),
     ar=("بانٍ يفشل", "الباني لا قيمة مرجعة له؛ والطريقة الوحيدة ليقول «لا يمكن إنشاء هذا الكائن» هي رمي استثناء. والنتيجة: الكائن **لا يوجد أبدًا**، فـ**لا يعمل هادمه** — لكن الأعضاء التي اكتمل بناؤها تُهدم مع ذلك بترتيب معكوس.\n\n"
         "أنشئ صنفًا `Bagian` (جزء؛ الخاصية `string nama`): الباني يطبع `+<الاسم>` والهادم يطبع `-<الاسم>`.\n\n"
         "أنشئ صنفًا `Mesin` (آلة) أعضاؤه بهذا الترتيب: `string nama` ثم `Bagian rangka` (اسمه `rangka`، الهيكل) ثم `Bagian motor` (اسمه `motor`). الباني `Mesin(const string &n, int daya)` (القدرة): إذا كان `daya <= 0` فارمِ `invalid_argument(\"daya harus positif\")` (القدرة يجب أن تكون موجبة)؛ وإلا فاطبع `+Mesin <الاسم>`. الهادم يطبع `-Mesin <الاسم>`. والطريقة `void kerja() const` (عمل) تطبع `<الاسم> bekerja`.\n\n"
         "لكل سطر `الاسم القدرة`: داخل كتلة `try` أنشئ `Mesin` محليًا ثم استدعِ `kerja()`. وفي `catch` اطبع `Gagal <الاسم>: <e.what()>`.\n\n"
         "مثال: `Bor 5` و `Pompa 0` ←\n\n```\n+rangka\n+motor\n+Mesin Bor\nBor bekerja\n-Mesin Bor\n-motor\n-rangka\n+rangka\n+motor\n-motor\n-rangka\nGagal Pompa: daya harus positif\n```" + W1_AR,
         "السطر الأول: n. ثم n سطر `الاسم القدرة`.", "أسطر كما في المثال.", "1 ≤ n ≤ 4؛ الاسم كلمة واحدة؛ -5 ≤ القدرة ≤ 20"))

soal("pelepasan-tumpukan", "mudah", "trimmed",
     "k = [r.randint(0, 3) for _ in range(r.randint(2, 4))]\nk[0] = (i + 2) % 4\nif i == 4:\n    k = [0, 1, 2, 3]\nprint(len(k))\nprint(*k)\n",
     program(r'''
class Jejak {
private:
    string nama;

public:
    Jejak(const string &n) : nama(n) {
        cout << "+" << nama << endl;
    }

    ~Jejak() {
        cout << "-" << nama << endl;
    }
};

void lapisC(int k) {
    Jejak jejak("c");
    if (k == 3) {
        throw runtime_error("gagal di c");
    }
    cout << "c selesai" << endl;
}

void lapisB(int k) {
    Jejak jejak("b");
    if (k == 2) {
        throw runtime_error("gagal di b");
    }
    lapisC(k);
    cout << "b selesai" << endl;
}

void lapisA(int k) {
    Jejak jejak("a");
    if (k == 1) {
        throw runtime_error("gagal di a");
    }
    lapisB(k);
    cout << "a selesai" << endl;
}''', r'''    int n;
    cin >> n;
    for (int j = 0; j < n; j++) {
        int k;
        cin >> k;
        try {
            lapisA(k);
            cout << "tuntas" << endl;
        } catch (const runtime_error &e) {
            cout << "Tertangkap: " << e.what() << endl;
        }
    }''', "stdexcept", "string"), wajib=W1,
     id=("Pelepasan Tumpukan", "Exception yang tidak ditangkap di sebuah fungsi naik ke pemanggilnya, lalu ke pemanggil dari pemanggilnya, sampai bertemu `catch` yang cocok. Di setiap fungsi yang ditinggalkan, objek lokalnya dihancurkan dan sisa perintahnya **dilewati**. Inilah *stack unwinding*.\n\n"
         "Buat class `Jejak` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor `-<nama>`.\n\n"
         "Tulis tiga fungsi yang saling memanggil; masing-masing mula-mula membuat `Jejak` lokal:\n\n- `void lapisA(int k)` — `Jejak` bernama `a`; bila k = 1 lempar `runtime_error(\"gagal di a\")`; panggil `lapisB(k)`; cetak `a selesai`;\n- `void lapisB(int k)` — `Jejak` `b`; bila k = 2 lempar `gagal di b`; panggil `lapisC(k)`; cetak `b selesai`;\n- `void lapisC(int k)` — `Jejak` `c`; bila k = 3 lempar `gagal di c`; cetak `c selesai`.\n\n"
         "Untuk tiap k: panggil `lapisA(k)` di dalam `try`, lalu cetak `tuntas`; di `catch` cetak `Tertangkap: <e.what()>`.\n\n"
         "Contoh: k = `0 2` →\n\n```\n+a\n+b\n+c\nc selesai\n-c\nb selesai\n-b\na selesai\n-a\ntuntas\n+a\n+b\n-b\n-a\nTertangkap: gagal di b\n```" + W1_ID,
         "Baris pertama: n. Baris kedua: n nilai k.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 4; 0 ≤ k ≤ 3"),
     en=("Stack Unwinding", "An exception that is not caught in a function rises to its caller, then to the caller's caller, until it meets a matching `catch`. In every function that is left, the local objects are destroyed and the remaining statements are **skipped**. This is *stack unwinding*.\n\n"
         "Make a class `Jejak` (trace; attribute `string nama`): the constructor prints `+<name>`, the destructor `-<name>`.\n\n"
         "Write three functions that call one another; each first creates a local `Jejak`:\n\n- `void lapisA(int k)` — a `Jejak` named `a`; when k = 1 throw `runtime_error(\"gagal di a\")` (failed in a); call `lapisB(k)`; print `a selesai` (a done);\n- `void lapisB(int k)` — `Jejak` `b`; when k = 2 throw `gagal di b`; call `lapisC(k)`; print `b selesai`;\n- `void lapisC(int k)` — `Jejak` `c`; when k = 3 throw `gagal di c`; print `c selesai`.\n\n"
         "For each k: call `lapisA(k)` inside `try`, then print `tuntas` (complete); in `catch` print `Tertangkap: <e.what()>` (caught).\n\n"
         "Example: k = `0 2` →\n\n```\n+a\n+b\n+c\nc selesai\n-c\nb selesai\n-b\na selesai\n-a\ntuntas\n+a\n+b\n-b\n-a\nTertangkap: gagal di b\n```" + W1_EN,
         "First line: n. Second line: n values of k.", "Lines as in the example.", "1 ≤ n ≤ 4; 0 ≤ k ≤ 3"),
     ar=("تفكيك المكدس", "الاستثناء الذي لا يُلتقط في دالة يصعد إلى مستدعيها ثم إلى مستدعي مستدعيها حتى يلقى `catch` مطابقة. وفي كل دالة يغادرها تُهدم كائناتها المحلية و**تُتخطى** بقية تعليماتها. هذا هو *stack unwinding*.\n\n"
         "أنشئ صنفًا `Jejak` (أثر؛ الخاصية `string nama`): الباني يطبع `+<الاسم>` والهادم `-<الاسم>`.\n\n"
         "اكتب ثلاث دوال يستدعي بعضها بعضًا؛ وكلٌّ منها تنشئ أولًا `Jejak` محليًا:\n\n- `void lapisA(int k)` — `Jejak` اسمه `a`؛ إذا كان k = 1 فارمِ `runtime_error(\"gagal di a\")` (فشل في a)؛ استدعِ `lapisB(k)`؛ اطبع `a selesai` (انتهى a)؛\n- `void lapisB(int k)` — `Jejak` اسمه `b`؛ إذا كان k = 2 فارمِ `gagal di b`؛ استدعِ `lapisC(k)`؛ اطبع `b selesai`؛\n- `void lapisC(int k)` — `Jejak` اسمه `c`؛ إذا كان k = 3 فارمِ `gagal di c`؛ اطبع `c selesai`.\n\n"
         "لكل k: استدعِ `lapisA(k)` داخل `try` ثم اطبع `tuntas` (اكتمل)؛ وفي `catch` اطبع `Tertangkap: <e.what()>` (التُقط).\n\n"
         "مثال: k = `0 2` ←\n\n```\n+a\n+b\n+c\nc selesai\n-c\nb selesai\n-b\na selesai\n-a\ntuntas\n+a\n+b\n-b\n-a\nTertangkap: gagal di b\n```" + W1_AR,
         "السطر الأول: n. السطر الثاني: n قيمة لـ k.", "أسطر كما في المثال.", "1 ≤ n ≤ 4؛ 0 ≤ k ≤ 3"))

soal("penjaga-pemulih", "mudah", "trimmed",
     "print(r.randint(50, 300))\nn = r.randint(3, 6)\nprint(n)\nfor k in range(n):\n    t = r.randint(-250, 250)\n    if i < 2 and k == 0:\n        t = [r.randint(1, 50), -350][i]\n    print(t, r.randint(1, 4))\n",
     program(r'''
class Pemulih {
private:
    int &sasaran;
    int lama;
    bool aktif;

public:
    Pemulih(int &s) : sasaran(s), lama(s), aktif(true) {
    }

    ~Pemulih() {
        if (aktif) {
            sasaran = lama;
        }
    }

    void lepas() {
        aktif = false;
    }
};

void ubah(int &saldo, int tambah, int kali) {
    Pemulih pemulih(saldo);
    saldo += tambah;
    if (saldo < 0) {
        throw runtime_error("saldo negatif");
    }
    saldo *= kali;
    if (saldo > 1000) {
        throw runtime_error("melebihi 1000");
    }
    pemulih.lepas();
}''', r'''    int saldo, n;
    cin >> saldo >> n;
    for (int j = 0; j < n; j++) {
        int tambah, kali;
        cin >> tambah >> kali;
        try {
            ubah(saldo, tambah, kali);
            cout << "Saldo: " << saldo << endl;
        } catch (const runtime_error &e) {
            cout << "Batal: " << e.what() << ", saldo " << saldo << endl;
        }
    }
    cout << "Akhir: " << saldo << endl;''', "stdexcept"), wajib=W1,
     id=("Penjaga yang Memulihkan", "Sebuah operasi beberapa langkah bisa gagal di tengah jalan, ketika datanya sudah setengah berubah. Objek **penjaga** menyelesaikannya dengan RAII: ia mengingat nilai lama saat dibuat, dan destruktornya **mengembalikan** nilai itu — kecuali operasi sempat menyatakan dirinya berhasil.\n\n"
         "Buat class `Pemulih`: konstruktor `Pemulih(int &s)` menyimpan referensi ke `s` dan nilai `s` saat itu; `void lepas()` mematikan penjaga; destruktor mengembalikan nilai lama ke `s` bila penjaga masih aktif.\n\n"
         "Tulis `void ubah(int &saldo, int tambah, int kali)`:\n\n1. buat `Pemulih` untuk `saldo`;\n2. `saldo += tambah`; bila saldo < 0 lempar `runtime_error(\"saldo negatif\")`;\n3. `saldo *= kali`; bila saldo > 1000 lempar `runtime_error(\"melebihi 1000\")`;\n4. panggil `lepas()`.\n\n"
         "Baca saldo awal dan n operasi (`tambah kali`). Untuk tiap operasi cetak `Saldo: <saldo>`, atau di `catch`: `Batal: <e.what()>, saldo <saldo>` — saldo harus sudah kembali seperti sebelum operasi itu. Di akhir cetak `Akhir: <saldo>`.\n\n"
         "Contoh: saldo 100; operasi `50 2`, `-400 1`, `100 3`, `-100 1` →\n\n```\nSaldo: 300\nBatal: saldo negatif, saldo 300\nBatal: melebihi 1000, saldo 300\nSaldo: 200\nAkhir: 200\n```" + W1_ID,
         "Baris pertama: saldo awal. Baris kedua: n. Lalu n baris `tambah kali`.", "n baris, lalu satu baris akhir.", "50 ≤ saldo awal ≤ 300; 1 ≤ n ≤ 6; -350 ≤ tambah ≤ 250; 1 ≤ kali ≤ 4"),
     en=("A Guard that Restores", "An operation of several steps can fail half-way, when its data is already half changed. A **guard** object solves this with RAII: it remembers the old value when it is created, and its destructor **puts that value back** — unless the operation managed to declare itself successful.\n\n"
         "Make a class `Pemulih` (restorer): the constructor `Pemulih(int &s)` keeps a reference to `s` and the value of `s` at that moment; `void lepas()` (release) switches the guard off; the destructor writes the old value back into `s` if the guard is still active.\n\n"
         "Write `void ubah(int &saldo, int tambah, int kali)` (change; balance, add, times):\n\n1. create a `Pemulih` for `saldo`;\n2. `saldo += tambah`; when saldo < 0 throw `runtime_error(\"saldo negatif\")`;\n3. `saldo *= kali`; when saldo > 1000 throw `runtime_error(\"melebihi 1000\")` (exceeds 1000);\n4. call `lepas()`.\n\n"
         "Read the starting balance and n operations (`tambah kali`). For each operation print `Saldo: <balance>`, or in `catch`: `Batal: <e.what()>, saldo <balance>` (cancelled) — the balance must already be back to what it was before that operation. At the end print `Akhir: <balance>` (final).\n\n"
         "Example: balance 100; operations `50 2`, `-400 1`, `100 3`, `-100 1` →\n\n```\nSaldo: 300\nBatal: saldo negatif, saldo 300\nBatal: melebihi 1000, saldo 300\nSaldo: 200\nAkhir: 200\n```" + W1_EN,
         "First line: the starting balance. Second line: n. Then n lines `tambah kali`.", "n lines, then one final line.", "50 ≤ starting balance ≤ 300; 1 ≤ n ≤ 6; -350 ≤ tambah ≤ 250; 1 ≤ kali ≤ 4"),
     ar=("حارس يستعيد القيمة", "العملية المؤلفة من عدة خطوات قد تفشل في منتصفها وقد تغيّر نصف بياناتها. كائن **الحارس** يحل ذلك بـ RAII: يتذكر القيمة القديمة عند إنشائه، وهادمه **يعيد** تلك القيمة — إلا إذا أعلنت العملية نجاحها.\n\n"
         "أنشئ صنفًا `Pemulih` (المستعيد): الباني `Pemulih(int &s)` يحفظ مرجعًا إلى `s` وقيمة `s` في تلك اللحظة؛ و `void lepas()` (إطلاق) تعطّل الحارس؛ والهادم يعيد القيمة القديمة إلى `s` إذا كان الحارس ما زال فعّالًا.\n\n"
         "اكتب `void ubah(int &saldo, int tambah, int kali)` (تغيير؛ الرصيد، الإضافة، المضاعف):\n\n1. أنشئ `Pemulih` لـ `saldo`؛\n2. `saldo += tambah`؛ وإذا كان saldo < 0 فارمِ `runtime_error(\"saldo negatif\")`؛\n3. `saldo *= kali`؛ وإذا كان saldo > 1000 فارمِ `runtime_error(\"melebihi 1000\")` (تجاوز 1000)؛\n4. استدعِ `lepas()`.\n\n"
         "اقرأ الرصيد الابتدائي و n عملية (`tambah kali`). لكل عملية اطبع `Saldo: <الرصيد>`، أو في `catch`: `Batal: <e.what()>, saldo <الرصيد>` (أُلغيت) — ويجب أن يكون الرصيد قد عاد إلى ما كان عليه قبل تلك العملية. وفي النهاية اطبع `Akhir: <الرصيد>` (النهائي).\n\n"
         "مثال: الرصيد 100؛ العمليات `50 2` و `-400 1` و `100 3` و `-100 1` ←\n\n```\nSaldo: 300\nBatal: saldo negatif, saldo 300\nBatal: melebihi 1000, saldo 300\nSaldo: 200\nAkhir: 200\n```" + W1_AR,
         "السطر الأول: الرصيد الابتدائي. السطر الثاني: n. ثم n سطر `tambah kali`.", "n سطرًا ثم سطر ختامي.", "50 ≤ الرصيد الابتدائي ≤ 300؛ 1 ≤ n ≤ 6؛ -350 ≤ tambah ≤ 250؛ 1 ≤ kali ≤ 4"))

soal("tanggal-sah", "mudah", "trimmed",
     "n = r.randint(3, 6)\nprint(n)\nfor k in range(n):\n    t = r.choice([1900, 2000, 2023, 2024, 2100, r.randint(1990, 2030)])\n    j = k if i < 2 and k < 3 else r.randint(0, 5)\n    if j == 0:\n        print(r.randint(1, 31), r.choice([0, 13, 14]), t)\n    elif j == 1:\n        print(r.randint(28, 30), 2, t)\n    elif j == 2:\n        print(r.choice([0, 31, 32]), r.randint(1, 12), t)\n    else:\n        print(r.randint(1, 28), r.randint(1, 12), t)\n",
     program(r'''
class GalatTanggal : public invalid_argument {
public:
    GalatTanggal(const string &pesan) : invalid_argument(pesan) {
    }
};

class Tanggal {
private:
    int hari;
    int bulan;
    int tahun;

public:
    Tanggal(int h, int b, int t) : hari(h), bulan(b), tahun(t) {
        if (b < 1 || b > 12) {
            throw GalatTanggal("bulan " + to_string(b) + " tidak sah");
        }
        int panjang[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        bool kabisat = (t % 4 == 0 && t % 100 != 0) || t % 400 == 0;
        int maks = panjang[b - 1];
        if (b == 2 && kabisat) {
            maks = 29;
        }
        if (h < 1 || h > maks) {
            throw GalatTanggal("hari " + to_string(h) + " tidak sah");
        }
    }

    string teks() const {
        return to_string(hari) + "-" + to_string(bulan) + "-" + to_string(tahun);
    }
};''', r'''    int n;
    cin >> n;
    int sah = 0;
    for (int j = 0; j < n; j++) {
        int h, b, t;
        cin >> h >> b >> t;
        try {
            Tanggal tanggal(h, b, t);
            cout << tanggal.teks() << " sah" << endl;
            sah++;
        } catch (const GalatTanggal &e) {
            cout << "Galat: " << e.what() << endl;
        }
    }
    cout << "Sah: " << sah << " dari " << n << endl;''', "stdexcept", "string"), wajib=W3,
     id=("Tanggal yang Sah", "Konstruktor yang melempar exception menjamin satu hal penting: **tidak pernah ada objek yang isinya tidak sah**. Siapa pun yang memegang sebuah `Tanggal` boleh percaya tanggal itu benar.\n\n"
         "Buat class `GalatTanggal` turunan `public invalid_argument` (konstruktor menerima `const string &pesan`).\n\n"
         "Buat class `Tanggal` dengan konstruktor `Tanggal(int h, int b, int t)` yang memeriksa, berurutan:\n\n1. bulan harus 1 sampai 12; bila tidak, lempar `GalatTanggal` berpesan `bulan <b> tidak sah`;\n2. hari harus 1 sampai panjang bulan itu; bila tidak, pesannya `hari <h> tidak sah`. Februari 29 hari pada tahun kabisat (habis dibagi 4 tetapi tidak habis dibagi 100, atau habis dibagi 400), selain itu 28.\n\n"
         "Sediakan `string teks() const` yang mengembalikan `<h>-<b>-<t>`.\n\n"
         "Untuk tiap baris `h b t`, buat `Tanggal` di dalam `try` dan cetak `<teks()> sah`; di `catch` cetak `Galat: <e.what()>`. Di akhir cetak `Sah: <banyak yang sah> dari <n>`.\n\n"
         "Contoh: `29 2 2024`, `29 2 2023`, `10 13 2020` →\n\n```\n29-2-2024 sah\nGalat: hari 29 tidak sah\nGalat: bulan 13 tidak sah\nSah: 1 dari 3\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris `h b t`.", "n baris, lalu satu baris ringkasan.", "1 ≤ n ≤ 6; 0 ≤ h ≤ 32; 0 ≤ b ≤ 14; 1900 ≤ t ≤ 2100"),
     en=("A Valid Date", "A constructor that throws guarantees one important thing: **there is never an object with invalid contents**. Whoever holds a `Tanggal` may trust that the date is right.\n\n"
         "Make a class `GalatTanggal` (date error) derived from `public invalid_argument` (the constructor takes `const string &pesan`).\n\n"
         "Make a class `Tanggal` (date) with a constructor `Tanggal(int h, int b, int t)` (day, month, year) that checks, in this order:\n\n1. the month must be 1 to 12; if not, throw `GalatTanggal` with the message `bulan <b> tidak sah` (month not valid);\n2. the day must be 1 to the length of that month; if not, the message is `hari <h> tidak sah` (day not valid). February has 29 days in a leap year (divisible by 4 but not by 100, or divisible by 400), otherwise 28.\n\n"
         "Provide `string teks() const` returning `<h>-<b>-<t>`.\n\n"
         "For each line `h b t`, create a `Tanggal` inside `try` and print `<teks()> sah` (valid); in `catch` print `Galat: <e.what()>`. At the end print `Sah: <number valid> dari <n>`.\n\n"
         "Example: `29 2 2024`, `29 2 2023`, `10 13 2020` →\n\n```\n29-2-2024 sah\nGalat: hari 29 tidak sah\nGalat: bulan 13 tidak sah\nSah: 1 dari 3\n```" + W3_EN,
         "First line: n. Then n lines `h b t`.", "n lines, then one summary line.", "1 ≤ n ≤ 6; 0 ≤ h ≤ 32; 0 ≤ b ≤ 14; 1900 ≤ t ≤ 2100"),
     ar=("تاريخ صالح", "الباني الذي يرمي استثناءً يضمن أمرًا مهمًّا: **لا يوجد أبدًا كائن محتواه غير صالح**. فكل من يحمل `Tanggal` له أن يثق بأن التاريخ صحيح.\n\n"
         "أنشئ صنفًا `GalatTanggal` (خطأ التاريخ) مشتقًا من `public invalid_argument` (الباني يستقبل `const string &pesan`).\n\n"
         "أنشئ صنفًا `Tanggal` (تاريخ) بانيه `Tanggal(int h, int b, int t)` (اليوم، الشهر، السنة) يفحص بالترتيب:\n\n1. الشهر يجب أن يكون من 1 إلى 12؛ وإلا فارمِ `GalatTanggal` برسالة `bulan <b> tidak sah` (الشهر غير صالح)؛\n2. اليوم يجب أن يكون من 1 إلى طول ذلك الشهر؛ وإلا فالرسالة `hari <h> tidak sah` (اليوم غير صالح). فبراير 29 يومًا في السنة الكبيسة (تقبل القسمة على 4 لا على 100، أو تقبل القسمة على 400) وإلا 28.\n\n"
         "ووفّر `string teks() const` تُرجع `<h>-<b>-<t>`.\n\n"
         "لكل سطر `h b t` أنشئ `Tanggal` داخل `try` واطبع `<teks()> sah` (صالح)؛ وفي `catch` اطبع `Galat: <e.what()>`. وفي النهاية اطبع `Sah: <عدد الصالحة> dari <n>`.\n\n"
         "مثال: `29 2 2024` و `29 2 2023` و `10 13 2020` ←\n\n```\n29-2-2024 sah\nGalat: hari 29 tidak sah\nGalat: bulan 13 tidak sah\nSah: 1 dari 3\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر `h b t`.", "n سطرًا ثم سطر ملخص.", "1 ≤ n ≤ 6؛ 0 ≤ h ≤ 32؛ 0 ≤ b ≤ 14؛ 1900 ≤ t ≤ 2100"))

# ============================== MUDAH SEDANG (6) ==============================

soal("galat-rekening", "mudah_sedang", "trimmed",
     "print(r.randint(0, 20) * 10)\nn = r.randint(4, 8)\nprint(n)\nfor k in range(n):\n    p = r.choice(['setor', 'tarik', 'tarik'])\n    j = r.choice([0, -r.randint(1, 50)]) if r.random() < 0.15 else r.randint(1, 250)\n    if i < 2 and k == 0:\n        p, j = [('tarik', 500), ('setor', 0)][i]\n    print(p, j)\n",
     program(r'''
class GalatBank : public runtime_error {
public:
    GalatBank(const string &pesan) : runtime_error(pesan) {
    }
};

class JumlahTidakSah : public GalatBank {
public:
    JumlahTidakSah() : GalatBank("jumlah harus positif") {
    }
};

class SaldoKurang : public GalatBank {
private:
    int kurang;

public:
    SaldoKurang(int k) : GalatBank("saldo kurang"), kurang(k) {
    }

    int getKurang() const {
        return kurang;
    }
};

class Rekening {
private:
    int saldo;

public:
    Rekening(int awal) : saldo(awal) {
    }

    void setor(int jumlah) {
        if (jumlah <= 0) {
            throw JumlahTidakSah();
        }
        saldo += jumlah;
    }

    void tarik(int jumlah) {
        if (jumlah <= 0) {
            throw JumlahTidakSah();
        }
        if (jumlah > saldo) {
            throw SaldoKurang(jumlah - saldo);
        }
        saldo -= jumlah;
    }

    int getSaldo() const {
        return saldo;
    }
};''', r'''    int awal, n;
    cin >> awal >> n;
    Rekening rekening(awal);
    int ditolak = 0;
    for (int j = 0; j < n; j++) {
        string perintah;
        int jumlah;
        cin >> perintah >> jumlah;
        try {
            if (perintah == "setor") {
                rekening.setor(jumlah);
            } else {
                rekening.tarik(jumlah);
            }
            cout << "Saldo: " << rekening.getSaldo() << endl;
        } catch (const SaldoKurang &e) {
            cout << "Ditolak: saldo kurang " << e.getKurang() << endl;
            ditolak++;
        } catch (const GalatBank &e) {
            cout << "Ditolak: " << e.what() << endl;
            ditolak++;
        }
    }
    cout << "Akhir: " << rekening.getSaldo() << ", ditolak " << ditolak << endl;''', "stdexcept", "string"), wajib=W3,
     id=("Galat Rekening", "Bila salah satu galat perlu perlakuan khusus, `catch` untuk class **turunan** ditaruh di atas `catch` untuk class **induk**: yang khusus memakai data tambahannya, yang lain jatuh ke penangan umum.\n\n"
         "Hierarki exception:\n\n- `GalatBank` turunan `public runtime_error`; konstruktor menerima pesan;\n- `JumlahTidakSah` turunan `GalatBank`; pesannya `jumlah harus positif`;\n- `SaldoKurang` turunan `GalatBank`; pesannya `saldo kurang`; menyimpan `int kurang` (berapa rupiah kurangnya) dengan `int getKurang() const`.\n\n"
         "Class `Rekening` (atribut `private` `int saldo`; konstruktor menerima saldo awal):\n\n- `void setor(int jumlah)` — lempar `JumlahTidakSah` bila jumlah ≤ 0;\n- `void tarik(int jumlah)` — lempar `JumlahTidakSah` bila jumlah ≤ 0; lempar `SaldoKurang(jumlah - saldo)` bila jumlah > saldo;\n- `int getSaldo() const`.\n\n"
         "Baca saldo awal, lalu n perintah `setor <jumlah>` atau `tarik <jumlah>`. Bila berhasil cetak `Saldo: <saldo>`. Sediakan dua `catch` berurutan: `const SaldoKurang &e` → `Ditolak: saldo kurang <e.getKurang()>`; `const GalatBank &e` → `Ditolak: <e.what()>`. Di akhir cetak `Akhir: <saldo>, ditolak <banyak>`.\n\n"
         "Contoh: saldo 100; `setor 50`, `tarik 200`, `setor 0`, `tarik 150`, `tarik -5` →\n\n```\nSaldo: 150\nDitolak: saldo kurang 50\nDitolak: jumlah harus positif\nSaldo: 0\nDitolak: jumlah harus positif\nAkhir: 0, ditolak 3\n```" + W3_ID,
         "Baris pertama: saldo awal. Baris kedua: n. Lalu n baris perintah.", "n baris, lalu satu baris akhir.", "0 ≤ saldo awal ≤ 200; 1 ≤ n ≤ 8; -50 ≤ jumlah ≤ 500"),
     en=("Account Errors", "When one of the errors needs special treatment, the `catch` for the **derived** class goes above the `catch` for the **base** class: the special one uses its extra data, the others fall through to the general handler.\n\n"
         "The exception hierarchy:\n\n- `GalatBank` (bank error) derived from `public runtime_error`; the constructor takes a message;\n- `JumlahTidakSah` (invalid amount) derived from `GalatBank`; its message is `jumlah harus positif` (amount must be positive);\n- `SaldoKurang` (insufficient balance) derived from `GalatBank`; its message is `saldo kurang`; it stores `int kurang` (how much is missing) with `int getKurang() const`.\n\n"
         "The class `Rekening` (account; `private` attribute `int saldo`; the constructor takes the starting balance):\n\n- `void setor(int jumlah)` (deposit) — throws `JumlahTidakSah` when the amount is ≤ 0;\n- `void tarik(int jumlah)` (withdraw) — throws `JumlahTidakSah` when the amount is ≤ 0; throws `SaldoKurang(jumlah - saldo)` when the amount > the balance;\n- `int getSaldo() const`.\n\n"
         "Read the starting balance, then n commands `setor <amount>` or `tarik <amount>`. On success print `Saldo: <balance>`. Provide two `catch` blocks in this order: `const SaldoKurang &e` → `Ditolak: saldo kurang <e.getKurang()>`; `const GalatBank &e` → `Ditolak: <e.what()>` (rejected). At the end print `Akhir: <balance>, ditolak <count>`.\n\n"
         "Example: balance 100; `setor 50`, `tarik 200`, `setor 0`, `tarik 150`, `tarik -5` →\n\n```\nSaldo: 150\nDitolak: saldo kurang 50\nDitolak: jumlah harus positif\nSaldo: 0\nDitolak: jumlah harus positif\nAkhir: 0, ditolak 3\n```" + W3_EN,
         "First line: the starting balance. Second line: n. Then n command lines.", "n lines, then one final line.", "0 ≤ starting balance ≤ 200; 1 ≤ n ≤ 8; -50 ≤ amount ≤ 500"),
     ar=("أخطاء الحساب", "إذا احتاج أحد الأخطاء معاملة خاصة توضع `catch` الصنف **المشتق** فوق `catch` الصنف **الأساس**: الخاصة تستعمل بياناتها الإضافية، والبقية تنزل إلى المعالج العام.\n\n"
         "هرم الاستثناءات:\n\n- `GalatBank` (خطأ البنك) مشتق من `public runtime_error`؛ الباني يستقبل رسالة؛\n- `JumlahTidakSah` (مبلغ غير صالح) مشتق من `GalatBank`؛ رسالته `jumlah harus positif` (المبلغ يجب أن يكون موجبًا)؛\n- `SaldoKurang` (الرصيد لا يكفي) مشتق من `GalatBank`؛ رسالته `saldo kurang`؛ ويحفظ `int kurang` (مقدار النقص) مع `int getKurang() const`.\n\n"
         "الصنف `Rekening` (حساب؛ الخاصية الخاصة `int saldo`؛ الباني يستقبل الرصيد الابتدائي):\n\n- `void setor(int jumlah)` (إيداع) — ترمي `JumlahTidakSah` إذا كان المبلغ ≤ 0؛\n- `void tarik(int jumlah)` (سحب) — ترمي `JumlahTidakSah` إذا كان المبلغ ≤ 0؛ وترمي `SaldoKurang(jumlah - saldo)` إذا كان المبلغ > الرصيد؛\n- `int getSaldo() const`.\n\n"
         "اقرأ الرصيد الابتدائي ثم n أمرًا `setor <المبلغ>` أو `tarik <المبلغ>`. عند النجاح اطبع `Saldo: <الرصيد>`. ووفّر كتلتَي `catch` بهذا الترتيب: `const SaldoKurang &e` ← `Ditolak: saldo kurang <e.getKurang()>`؛ و `const GalatBank &e` ← `Ditolak: <e.what()>` (مرفوض). وفي النهاية اطبع `Akhir: <الرصيد>, ditolak <العدد>`.\n\n"
         "مثال: الرصيد 100؛ `setor 50` و `tarik 200` و `setor 0` و `tarik 150` و `tarik -5` ←\n\n```\nSaldo: 150\nDitolak: saldo kurang 50\nDitolak: jumlah harus positif\nSaldo: 0\nDitolak: jumlah harus positif\nAkhir: 0, ditolak 3\n```" + W3_AR,
         "السطر الأول: الرصيد الابتدائي. السطر الثاني: n. ثم n سطر أوامر.", "n سطرًا ثم سطر ختامي.", "0 ≤ الرصيد الابتدائي ≤ 200؛ 1 ≤ n ≤ 8؛ -50 ≤ المبلغ ≤ 500"))

soal("tumpukan-aman", "mudah_sedang", "trimmed",
     "print(r.randint(1, 4))\nn = r.randint(5, 10)\nprint(n)\nfor k in range(n):\n    p = r.choice(['push', 'push', 'push', 'push', 'push', 'pop', 'pop', 'pop', 'puncak', 'puncak'])\n    if i < 2 and k == 0:\n        p = ['pop', 'push'][i]\n    print(p + ' ' + str(r.randint(1, 99)) if p == 'push' else p)\n",
     program(r'''
class GalatTumpukan : public logic_error {
public:
    GalatTumpukan(const string &pesan) : logic_error(pesan) {
    }
};

class TumpukanPenuh : public GalatTumpukan {
public:
    TumpukanPenuh() : GalatTumpukan("tumpukan penuh") {
    }
};

class TumpukanKosong : public GalatTumpukan {
public:
    TumpukanKosong() : GalatTumpukan("tumpukan kosong") {
    }
};

class Tumpukan {
private:
    vector<int> isi;
    int kapasitas;

public:
    Tumpukan(int k) : kapasitas(k) {
    }

    void push(int x) {
        if ((int) isi.size() == kapasitas) {
            throw TumpukanPenuh();
        }
        isi.push_back(x);
    }

    int pop() {
        if (isi.empty()) {
            throw TumpukanKosong();
        }
        int x = isi.back();
        isi.pop_back();
        return x;
    }

    int puncak() const {
        if (isi.empty()) {
            throw TumpukanKosong();
        }
        return isi.back();
    }

    string teks() const {
        if (isi.empty()) {
            return "kosong";
        }
        string hasil;
        for (size_t k = 0; k < isi.size(); k++) {
            if (k > 0) {
                hasil += " ";
            }
            hasil += to_string(isi[k]);
        }
        return hasil;
    }
};''', r'''    int kapasitas, n;
    cin >> kapasitas >> n;
    Tumpukan tumpukan(kapasitas);
    int galat = 0;
    for (int j = 0; j < n; j++) {
        string perintah;
        cin >> perintah;
        try {
            if (perintah == "push") {
                int x;
                cin >> x;
                tumpukan.push(x);
                cout << "push " << x << endl;
            } else if (perintah == "pop") {
                int x = tumpukan.pop();
                cout << "pop " << x << endl;
            } else {
                int x = tumpukan.puncak();
                cout << "puncak " << x << endl;
            }
        } catch (const GalatTumpukan &e) {
            cout << "Galat: " << e.what() << endl;
            galat++;
        }
    }
    cout << "Isi: " << tumpukan.teks() << endl;
    cout << "Banyak galat: " << galat << endl;''', "stdexcept", "string", "vector"), wajib=W3,
     id=("Tumpukan yang Aman", "Sebuah class menjaga dirinya dengan menolak operasi yang salah lewat exception — dan **tidak berubah** ketika menolak. Kesalahan pemakaian seperti ini (mengambil dari tumpukan kosong) lazim diturunkan dari `std::logic_error`.\n\n"
         "Hierarki: `GalatTumpukan` turunan `public logic_error` (konstruktor menerima pesan); `TumpukanPenuh` (pesan `tumpukan penuh`) dan `TumpukanKosong` (pesan `tumpukan kosong`), keduanya turunan `GalatTumpukan`.\n\n"
         "Class `Tumpukan` menyimpan `int` di dalam `vector<int>`; konstruktor menerima kapasitas:\n\n- `void push(int x)` — lempar `TumpukanPenuh` bila isinya sudah sebanyak kapasitas;\n- `int pop()` — keluarkan dan kembalikan elemen teratas; lempar `TumpukanKosong` bila kosong;\n- `int puncak() const` — kembalikan elemen teratas tanpa mengeluarkannya; lempar `TumpukanKosong` bila kosong.\n\n"
         "Baca kapasitas, lalu n perintah: `push <x>`, `pop`, atau `puncak`. Cetak `push <x>`, `pop <x>`, `puncak <x>`, atau — lewat `catch (const GalatTumpukan &e)` — `Galat: <e.what()>`. Di akhir cetak `Isi: <elemen dari dasar ke puncak, dipisah spasi>` (atau `Isi: kosong`), lalu `Banyak galat: <g>`.\n\n"
         "Contoh: kapasitas 2; `pop`, `push 5`, `push 7`, `push 9`, `puncak`, `pop` →\n\n```\nGalat: tumpukan kosong\npush 5\npush 7\nGalat: tumpukan penuh\npuncak 7\npop 7\nIsi: 5\nBanyak galat: 2\n```" + W3_ID,
         "Baris pertama: kapasitas. Baris kedua: n. Lalu n baris perintah.", "n baris, lalu dua baris ringkasan.", "1 ≤ kapasitas ≤ 4; 1 ≤ n ≤ 10; 1 ≤ x ≤ 99"),
     en=("A Safe Stack", "A class protects itself by refusing wrong operations through exceptions — and it **does not change** when it refuses. Usage mistakes of this kind (taking from an empty stack) are customarily derived from `std::logic_error`.\n\n"
         "The hierarchy: `GalatTumpukan` (stack error) derived from `public logic_error` (the constructor takes a message); `TumpukanPenuh` (stack full; message `tumpukan penuh`) and `TumpukanKosong` (stack empty; message `tumpukan kosong`), both derived from `GalatTumpukan`.\n\n"
         "The class `Tumpukan` (stack) stores `int`s in a `vector<int>`; the constructor takes the capacity:\n\n- `void push(int x)` — throws `TumpukanPenuh` when it already holds as many as the capacity;\n- `int pop()` — removes and returns the top element; throws `TumpukanKosong` when empty;\n- `int puncak() const` (top) — returns the top element without removing it; throws `TumpukanKosong` when empty.\n\n"
         "Read the capacity, then n commands: `push <x>`, `pop`, or `puncak`. Print `push <x>`, `pop <x>`, `puncak <x>`, or — through `catch (const GalatTumpukan &e)` — `Galat: <e.what()>`. At the end print `Isi: <elements from bottom to top, separated by spaces>` (or `Isi: kosong`, empty), then `Banyak galat: <g>` (number of errors).\n\n"
         "Example: capacity 2; `pop`, `push 5`, `push 7`, `push 9`, `puncak`, `pop` →\n\n```\nGalat: tumpukan kosong\npush 5\npush 7\nGalat: tumpukan penuh\npuncak 7\npop 7\nIsi: 5\nBanyak galat: 2\n```" + W3_EN,
         "First line: the capacity. Second line: n. Then n command lines.", "n lines, then two summary lines.", "1 ≤ capacity ≤ 4; 1 ≤ n ≤ 10; 1 ≤ x ≤ 99"),
     ar=("مكدس آمن", "الصنف يحمي نفسه برفض العمليات الخاطئة عبر الاستثناءات — و**لا يتغير** حين يرفض. وأخطاء الاستعمال من هذا النوع (الأخذ من مكدس فارغ) تُشتق عادةً من `std::logic_error`.\n\n"
         "الهرم: `GalatTumpukan` (خطأ المكدس) مشتق من `public logic_error` (الباني يستقبل رسالة)؛ و `TumpukanPenuh` (المكدس ممتلئ؛ الرسالة `tumpukan penuh`) و `TumpukanKosong` (المكدس فارغ؛ الرسالة `tumpukan kosong`) وكلاهما مشتق من `GalatTumpukan`.\n\n"
         "الصنف `Tumpukan` (مكدس) يحفظ أعدادًا `int` في `vector<int>`؛ والباني يستقبل السعة:\n\n- `void push(int x)` — ترمي `TumpukanPenuh` إذا بلغ المحتوى السعة؛\n- `int pop()` — تُخرج العنصر الأعلى وتُرجعه؛ وترمي `TumpukanKosong` إذا كان فارغًا؛\n- `int puncak() const` (القمة) — تُرجع العنصر الأعلى دون إخراجه؛ وترمي `TumpukanKosong` إذا كان فارغًا.\n\n"
         "اقرأ السعة ثم n أمرًا: `push <x>` أو `pop` أو `puncak`. اطبع `push <x>` أو `pop <x>` أو `puncak <x>`، أو — عبر `catch (const GalatTumpukan &e)` — `Galat: <e.what()>`. وفي النهاية اطبع `Isi: <العناصر من القاع إلى القمة مفصولة بمسافات>` (أو `Isi: kosong` أي فارغ) ثم `Banyak galat: <g>` (عدد الأخطاء).\n\n"
         "مثال: السعة 2؛ `pop` و `push 5` و `push 7` و `push 9` و `puncak` و `pop` ←\n\n```\nGalat: tumpukan kosong\npush 5\npush 7\nGalat: tumpukan penuh\npuncak 7\npop 7\nIsi: 5\nBanyak galat: 2\n```" + W3_AR,
         "السطر الأول: السعة. السطر الثاني: n. ثم n سطر أوامر.", "n سطرًا ثم سطرا ملخص.", "1 ≤ السعة ≤ 4؛ 1 ≤ n ≤ 10؛ 1 ≤ x ≤ 99"))

soal("sisip-serentak", "mudah_sedang", "trimmed",
     "n = r.randint(3, 5)\nprint(n)\nfor k in range(n):\n    b = [r.randint(0, 12) if r.random() < 0.9 else -r.randint(1, 5) for _ in range(r.randint(1, 4))]\n    if i < 2 and k == 0:\n        b = [[3, 7], [4, 4, 1]][i]\n    print(len(b), *b)\n",
     program(r'''
class GalatData : public runtime_error {
private:
    int nilai;

public:
    GalatData(int n, const string &sebab) : runtime_error(sebab), nilai(n) {
    }

    int getNilai() const {
        return nilai;
    }
};

class Daftar {
private:
    vector<int> isi;

    static bool memuat(const vector<int> &v, int x) {
        for (int y : v) {
            if (y == x) {
                return true;
            }
        }
        return false;
    }

public:
    void tambahSemua(const vector<int> &baru) {
        vector<int> salinan = isi;
        for (int x : baru) {
            if (x < 0) {
                throw GalatData(x, "negatif");
            }
            if (memuat(salinan, x)) {
                throw GalatData(x, "ganda");
            }
            salinan.push_back(x);
        }
        isi.swap(salinan);
    }

    string teks() const {
        if (isi.empty()) {
            return "kosong";
        }
        string hasil;
        for (size_t k = 0; k < isi.size(); k++) {
            if (k > 0) {
                hasil += " ";
            }
            hasil += to_string(isi[k]);
        }
        return hasil;
    }
};''', r'''    int n;
    cin >> n;
    Daftar daftar;
    for (int j = 1; j <= n; j++) {
        int k;
        cin >> k;
        vector<int> baru(k);
        for (int t = 0; t < k; t++) {
            cin >> baru[t];
        }
        try {
            daftar.tambahSemua(baru);
            cout << "Kelompok " << j << ": masuk " << k << endl;
        } catch (const GalatData &e) {
            cout << "Kelompok " << j << ": batal, nilai " << e.getNilai() << " " << e.what() << endl;
        }
    }
    cout << "Isi: " << daftar.teks() << endl;''', "stdexcept", "string", "vector"), wajib=W3,
     id=("Sisip Serentak", "**Jaminan kuat** (*strong guarantee*): sebuah operasi tuntas seluruhnya, atau — bila melempar exception — objeknya persis seperti sebelum operasi dimulai. Cara termudah mencapainya adalah **salin-lalu-tukar**: kerjakan semuanya pada salinan; bila selamat sampai akhir, tukar salinan dengan aslinya (penukaran tidak pernah gagal).\n\n"
         "Buat class `GalatData` turunan `public runtime_error`: konstruktor `GalatData(int n, const string &sebab)` meneruskan `sebab` sebagai pesan dan menyimpan n; `int getNilai() const`.\n\n"
         "Buat class `Daftar` yang menyimpan `vector<int> isi`, dengan `void tambahSemua(const vector<int> &baru)`: masukkan bilangan-bilangan `baru` satu per satu, berurutan, ke **salinan** `isi`. Bila sebuah bilangan negatif, lempar `GalatData(x, \"negatif\")`; bila sudah ada di salinan (termasuk yang baru saja dimasukkan dari kelompok yang sama), lempar `GalatData(x, \"ganda\")`. Bila semua masuk, tukar salinan dengan `isi`.\n\n"
         "Baca n kelompok; tiap kelompok satu baris: k lalu k bilangan. Cetak `Kelompok <j>: masuk <k>`, atau `Kelompok <j>: batal, nilai <e.getNilai()> <e.what()>` — dan **tidak satu pun** bilangan kelompok itu masuk. Di akhir cetak `Isi: <isi menurut urutan masuk>` (atau `Isi: kosong`).\n\n"
         "Contoh: kelompok `5 8 2`; `9 8 1`; `4 4`; `7 -1`; `9 1` →\n\n```\nKelompok 1: masuk 3\nKelompok 2: batal, nilai 8 ganda\nKelompok 3: batal, nilai 4 ganda\nKelompok 4: batal, nilai -1 negatif\nKelompok 5: masuk 2\nIsi: 5 8 2 9 1\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris: k diikuti k bilangan.", "n baris, lalu satu baris isi.", "1 ≤ n ≤ 5; 1 ≤ k ≤ 4; tiap bilangan antara -5 dan 12"),
     en=("Insert All at Once", "The **strong guarantee**: an operation either completes entirely, or — when it throws — leaves the object exactly as it was before the operation began. The easiest way to get it is **copy-and-swap**: do all the work on a copy; if you reach the end safely, swap the copy with the original (swapping never fails).\n\n"
         "Make a class `GalatData` (data error) derived from `public runtime_error`: the constructor `GalatData(int n, const string &sebab)` passes `sebab` (the reason) as the message and stores n; `int getNilai() const`.\n\n"
         "Make a class `Daftar` (list) that stores `vector<int> isi`, with `void tambahSemua(const vector<int> &baru)` (add all): insert the numbers of `baru` one by one, in order, into a **copy** of `isi`. When a number is negative, throw `GalatData(x, \"negatif\")`; when it is already in the copy (including numbers just inserted from the same group), throw `GalatData(x, \"ganda\")` (duplicate). When all are in, swap the copy with `isi`.\n\n"
         "Read n groups; each group is one line: k and then k numbers. Print `Kelompok <j>: masuk <k>` (group j: k inserted), or `Kelompok <j>: batal, nilai <e.getNilai()> <e.what()>` (cancelled) — and **none** of the numbers of that group is inserted. At the end print `Isi: <contents in insertion order>` (or `Isi: kosong`).\n\n"
         "Example: groups `5 8 2`; `9 8 1`; `4 4`; `7 -1`; `9 1` →\n\n```\nKelompok 1: masuk 3\nKelompok 2: batal, nilai 8 ganda\nKelompok 3: batal, nilai 4 ganda\nKelompok 4: batal, nilai -1 negatif\nKelompok 5: masuk 2\nIsi: 5 8 2 9 1\n```" + W3_EN,
         "First line: n. Then n lines: k followed by k numbers.", "n lines, then one line with the contents.", "1 ≤ n ≤ 5; 1 ≤ k ≤ 4; each number between -5 and 12"),
     ar=("إدراج دفعة واحدة", "**الضمان القوي** (*strong guarantee*): العملية إما أن تكتمل كلها، وإما — إذا رمت استثناءً — أن تترك الكائن تمامًا كما كان قبل بدئها. وأسهل طريق إليه **انسخ ثم بدِّل**: أنجز العمل كله على نسخة؛ فإذا بلغت النهاية بسلام فبدِّل النسخة بالأصل (التبديل لا يفشل أبدًا).\n\n"
         "أنشئ صنفًا `GalatData` (خطأ البيانات) مشتقًا من `public runtime_error`: الباني `GalatData(int n, const string &sebab)` يمرّر `sebab` (السبب) رسالةً ويحفظ n؛ و `int getNilai() const`.\n\n"
         "أنشئ صنفًا `Daftar` (قائمة) يحفظ `vector<int> isi`، وفيه `void tambahSemua(const vector<int> &baru)` (أضف الكل): أدرج أعداد `baru` واحدًا واحدًا بالترتيب في **نسخة** من `isi`. إذا كان العدد سالبًا فارمِ `GalatData(x, \"negatif\")`؛ وإذا كان موجودًا في النسخة (ومنها ما أُدرج للتوّ من المجموعة نفسها) فارمِ `GalatData(x, \"ganda\")` (مكرر). وإذا دخلت كلها فبدِّل النسخة بـ `isi`.\n\n"
         "اقرأ n مجموعة؛ كل مجموعة في سطر: k ثم k عددًا. اطبع `Kelompok <j>: masuk <k>` (المجموعة j: دخل k)، أو `Kelompok <j>: batal, nilai <e.getNilai()> <e.what()>` (أُلغيت) — و**لا يدخل أي** عدد من تلك المجموعة. وفي النهاية اطبع `Isi: <المحتوى بترتيب الإدراج>` (أو `Isi: kosong`).\n\n"
         "مثال: المجموعات `5 8 2`؛ `9 8 1`؛ `4 4`؛ `7 -1`؛ `9 1` ←\n\n```\nKelompok 1: masuk 3\nKelompok 2: batal, nilai 8 ganda\nKelompok 3: batal, nilai 4 ganda\nKelompok 4: batal, nilai -1 negatif\nKelompok 5: masuk 2\nIsi: 5 8 2 9 1\n```" + W3_AR,
         "السطر الأول: n. ثم n سطرًا: k يليه k عددًا.", "n سطرًا ثم سطر المحتوى.", "1 ≤ n ≤ 5؛ 1 ≤ k ≤ 4؛ كل عدد بين -5 و 12"))

soal("pabrik-bentuk", "mudah_sedang", "trimmed",
     "n = r.randint(3, 7)\nprint(n)\nfor k in range(n):\n    j = k if i < 2 and k < 2 else r.randint(0, 5)\n    if i == 1 and k < 2:\n        j = 3 + k\n    if j == 0 or j == 5:\n        print('persegi', r.randint(1, 20))\n    elif j == 1:\n        print('panjang', r.randint(1, 20), r.randint(1, 20))\n    elif j == 2:\n        print('persegi', r.randint(-9, 0))\n    elif j == 3:\n        print('panjang', r.choice([r.randint(-9, 0), r.randint(1, 20)]), r.randint(-9, 0))\n    else:\n        print(r.choice(['lingkaran 7', 'segitiga 3 4', 'titik', 'garis 12']))\n",
     program(r'''
class Bentuk {
public:
    virtual ~Bentuk() {
    }

    virtual int luas() const = 0;
};

class Persegi : public Bentuk {
private:
    int sisi;

public:
    Persegi(int s) : sisi(s) {
        if (s <= 0) {
            throw invalid_argument("sisi harus positif");
        }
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
        if (p <= 0 || l <= 0) {
            throw invalid_argument("ukuran harus positif");
        }
    }

    int luas() const override {
        return panjang * lebar;
    }
};

class GalatBaris : public runtime_error {
private:
    int baris;

public:
    GalatBaris(int b, const string &sebab) : runtime_error("baris " + to_string(b) + ": " + sebab), baris(b) {
    }

    int getBaris() const {
        return baris;
    }
};

unique_ptr<Bentuk> baca(int nomor) {
    string jenis;
    cin >> jenis;
    try {
        if (jenis == "persegi") {
            int s;
            cin >> s;
            return make_unique<Persegi>(s);
        }
        if (jenis == "panjang") {
            int p, l;
            cin >> p >> l;
            return make_unique<PersegiPanjang>(p, l);
        }
    } catch (const invalid_argument &e) {
        throw GalatBaris(nomor, e.what());
    }
    string sisa;
    getline(cin, sisa);
    throw GalatBaris(nomor, "jenis " + jenis + " tidak dikenal");
}''', r'''    int n;
    cin >> n;
    vector<unique_ptr<Bentuk>> daftar;
    vector<int> gagal;
    for (int k = 1; k <= n; k++) {
        try {
            daftar.push_back(baca(k));
        } catch (const GalatBaris &e) {
            cout << "Galat " << e.what() << endl;
            gagal.push_back(e.getBaris());
        }
    }
    int total = 0;
    for (const auto &bentuk : daftar) {
        total += bentuk->luas();
    }
    cout << "Bentuk: " << daftar.size() << ", total luas: " << total << endl;
    cout << "Baris gagal:";
    if (gagal.empty()) {
        cout << " tidak ada";
    }
    for (int g : gagal) {
        cout << " " << g;
    }
    cout << endl;''', "stdexcept", "string", "vector", "memory"), wajib=W3,
     id=("Pabrik Bentuk", "Konstruktor yang melempar, `unique_ptr`, dan penerjemahan exception bekerja sama dengan baik: objek yang gagal dibuat tidak pernah masuk ke daftar, tidak ada memori yang bocor, dan pemanggil mendapat galat yang menyebut **baris masukan** — sesuatu yang tidak diketahui konstruktor.\n\n"
         "Class `Bentuk` (abstrak: `virtual int luas() const = 0`, destruktor virtual) dan turunannya:\n\n- `Persegi(int s)` — melempar `invalid_argument(\"sisi harus positif\")` bila s ≤ 0;\n- `PersegiPanjang(int p, int l)` — melempar `invalid_argument(\"ukuran harus positif\")` bila p ≤ 0 atau l ≤ 0.\n\n"
         "Class `GalatBaris` turunan `public runtime_error`: konstruktor `GalatBaris(int b, const string &sebab)` menyusun pesan `baris <b>: <sebab>` dan menyimpan b; `int getBaris() const`.\n\n"
         "Tulis `unique_ptr<Bentuk> baca(int nomor)` yang membaca satu baris masukan: `persegi <s>` atau `panjang <p> <l>`, dan mengembalikan objeknya. `invalid_argument` dari konstruktor ditangkap dan **diterjemahkan** menjadi `GalatBaris(nomor, e.what())`. Jenis lain (sisa barisnya dibuang) → `GalatBaris(nomor, \"jenis <jenis> tidak dikenal\")`.\n\n"
         "Di `main`, baca n baris (bernomor 1 … n) ke `vector<unique_ptr<Bentuk>>`. Untuk tiap `GalatBaris` cetak `Galat <e.what()>`. Di akhir cetak `Bentuk: <banyak>, total luas: <jumlah luas>` lalu `Baris gagal: <nomor-nomor dari getBaris()>` (atau `Baris gagal: tidak ada`).\n\n"
         "Contoh: `persegi 3`, `panjang 2 -5`, `lingkaran 7`, `panjang 2 5` →\n\n```\nGalat baris 2: ukuran harus positif\nGalat baris 3: jenis lingkaran tidak dikenal\nBentuk: 2, total luas: 19\nBaris gagal: 2 3\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris bentuk.", "Satu baris untuk tiap galat, lalu dua baris ringkasan.", "1 ≤ n ≤ 7; tiap ukuran antara -9 dan 20; jenis satu kata, sisa barisnya paling banyak dua bilangan"),
     en=("A Shape Factory", "Throwing constructors, `unique_ptr` and exception translation work well together: an object that could not be built never enters the list, no memory leaks, and the caller gets an error that names the **input line** — something the constructor does not know.\n\n"
         "The class `Bentuk` (shape; abstract: `virtual int luas() const = 0`, virtual destructor) and its derived classes:\n\n- `Persegi(int s)` (square) — throws `invalid_argument(\"sisi harus positif\")` (side must be positive) when s ≤ 0;\n- `PersegiPanjang(int p, int l)` (rectangle) — throws `invalid_argument(\"ukuran harus positif\")` (sizes must be positive) when p ≤ 0 or l ≤ 0.\n\n"
         "The class `GalatBaris` (line error) derived from `public runtime_error`: the constructor `GalatBaris(int b, const string &sebab)` builds the message `baris <b>: <reason>` and stores b; `int getBaris() const`.\n\n"
         "Write `unique_ptr<Bentuk> baca(int nomor)` (read; line number) that reads one input line: `persegi <s>` or `panjang <p> <l>`, and returns the object. An `invalid_argument` from a constructor is caught and **translated** into `GalatBaris(nomor, e.what())`. Any other kind (the rest of its line is discarded) → `GalatBaris(nomor, \"jenis <kind> tidak dikenal\")` (unknown kind).\n\n"
         "In `main`, read n lines (numbered 1 … n) into a `vector<unique_ptr<Bentuk>>`. For each `GalatBaris` print `Galat <e.what()>`. At the end print `Bentuk: <count>, total luas: <sum of areas>` and then `Baris gagal: <the numbers from getBaris()>` (failed lines; or `Baris gagal: tidak ada`, none).\n\n"
         "Example: `persegi 3`, `panjang 2 -5`, `lingkaran 7`, `panjang 2 5` →\n\n```\nGalat baris 2: ukuran harus positif\nGalat baris 3: jenis lingkaran tidak dikenal\nBentuk: 2, total luas: 19\nBaris gagal: 2 3\n```" + W3_EN,
         "First line: n. Then n shape lines.", "One line per error, then two summary lines.", "1 ≤ n ≤ 7; each size between -9 and 20; a kind is one word, the rest of its line holds at most two numbers"),
     ar=("مصنع الأشكال", "البواني التي ترمي و `unique_ptr` وترجمة الاستثناء تعمل معًا جيدًا: الكائن الذي فشل بناؤه لا يدخل القائمة أبدًا، ولا تتسرب ذاكرة، والمستدعي يحصل على خطأ يذكر **سطر الإدخال** — وهو شيء لا يعرفه الباني.\n\n"
         "الصنف `Bentuk` (شكل؛ مجرد: `virtual int luas() const = 0` وهادم افتراضي) ومشتقاه:\n\n- `Persegi(int s)` (مربع) — يرمي `invalid_argument(\"sisi harus positif\")` (الضلع يجب أن يكون موجبًا) إذا كان s ≤ 0؛\n- `PersegiPanjang(int p, int l)` (مستطيل) — يرمي `invalid_argument(\"ukuran harus positif\")` (القياسات يجب أن تكون موجبة) إذا كان p ≤ 0 أو l ≤ 0.\n\n"
         "الصنف `GalatBaris` (خطأ السطر) مشتق من `public runtime_error`: الباني `GalatBaris(int b, const string &sebab)` يبني الرسالة `baris <b>: <السبب>` ويحفظ b؛ و `int getBaris() const`.\n\n"
         "اكتب `unique_ptr<Bentuk> baca(int nomor)` (قراءة؛ رقم السطر) تقرأ سطر إدخال واحدًا: `persegi <s>` أو `panjang <p> <l>` وتُرجع الكائن. يُلتقط `invalid_argument` القادم من الباني و**يُترجم** إلى `GalatBaris(nomor, e.what())`. وأي نوع آخر (تُهمل بقية سطره) ← `GalatBaris(nomor, \"jenis <النوع> tidak dikenal\")` (نوع غير معروف).\n\n"
         "في `main` اقرأ n سطرًا (مرقمة 1 … n) في `vector<unique_ptr<Bentuk>>`. لكل `GalatBaris` اطبع `Galat <e.what()>`. وفي النهاية اطبع `Bentuk: <العدد>, total luas: <مجموع المساحات>` ثم `Baris gagal: <الأرقام من getBaris()>` (الأسطر الفاشلة؛ أو `Baris gagal: tidak ada` أي لا شيء).\n\n"
         "مثال: `persegi 3` و `panjang 2 -5` و `lingkaran 7` و `panjang 2 5` ←\n\n```\nGalat baris 2: ukuran harus positif\nGalat baris 3: jenis lingkaran tidak dikenal\nBentuk: 2, total luas: 19\nBaris gagal: 2 3\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر أشكال.", "سطر لكل خطأ ثم سطرا ملخص.", "1 ≤ n ≤ 7؛ كل قياس بين -9 و 20؛ النوع كلمة واحدة وبقية سطره عددان على الأكثر"))

soal("catatan-galat", "mudah_sedang", "trimmed",
     KATA + "m = r.randint(2, 5)\nprint(m)\nprint(*[r.randint(1, 99) for _ in range(m)])\nn = r.randint(4, 8)\nprint(n)\nfor k in range(n):\n    p = r.choice(['ambil', 'ubah', 'bagi', 'isi'])\n    if i < 2 and k == 0:\n        p = ['ambil', 'isi'][i]\n    teks = r.choice([str(r.randint(-999, 999)), str(r.randint(0, 99)), r.choice(KATA), str(r.randint(10 ** 10, 10 ** 12))])\n    if p == 'ambil':\n        print(p, r.randint(-1, m + 1))\n    elif p == 'ubah':\n        print(p, teks)\n    elif p == 'bagi':\n        print(p, r.randint(0, 99), r.choice([0, r.randint(1, 9), r.randint(1, 9)]))\n    else:\n        print(p, r.randint(-1, m + 1), teks)\n",
     program(r'''
int bagi(int a, int b) {
    if (b == 0) {
        throw runtime_error("pembagi nol");
    }
    return a / b;
}''', r'''    int m;
    cin >> m;
    vector<int> data(m);
    for (int j = 0; j < m; j++) {
        cin >> data[j];
    }
    int n;
    cin >> n;
    int luar = 0;
    int bukan = 0;
    int jalan = 0;
    for (int j = 0; j < n; j++) {
        string perintah;
        cin >> perintah;
        try {
            if (perintah == "ambil") {
                int k;
                cin >> k;
                cout << "ambil " << k << ": ";
                int nilai = data.at(k);
                cout << nilai << endl;
            } else if (perintah == "ubah") {
                string teks;
                cin >> teks;
                cout << "ubah " << teks << ": ";
                int nilai = stoi(teks);
                cout << nilai << endl;
            } else if (perintah == "bagi") {
                int a, b;
                cin >> a >> b;
                cout << "bagi " << a << " " << b << ": ";
                int hasil = bagi(a, b);
                cout << hasil << endl;
            } else {
                int k;
                string teks;
                cin >> k >> teks;
                cout << "isi " << k << " " << teks << ": ";
                int nilai = stoi(teks);
                data.at(k) = nilai;
                cout << "ok" << endl;
            }
        } catch (const out_of_range &) {
            cout << "gagal (out_of_range)" << endl;
            luar++;
        } catch (const invalid_argument &) {
            cout << "gagal (invalid_argument)" << endl;
            bukan++;
        } catch (const runtime_error &) {
            cout << "gagal (runtime_error)" << endl;
            jalan++;
        }
    }
    cout << "out_of_range: " << luar << ", invalid_argument: " << bukan << ", runtime_error: " << jalan << endl;
    cout << "Data:";
    for (int x : data) {
        cout << " " << x;
    }
    cout << endl;''', "stdexcept", "string", "vector"), wajib=W1,
     id=("Catatan Galat", "Pustaka standar sendiri melempar exception: `vector::at` melempar `out_of_range`; `stoi` melempar `invalid_argument` (bukan angka) atau `out_of_range` (tidak muat di `int`). Satu blok `try` dengan beberapa `catch` memilah galat **menurut tipenya**, dari mana pun asalnya.\n\n"
         "Tulis `int bagi(int a, int b)` yang melempar `runtime_error(\"pembagi nol\")` bila b nol.\n\n"
         "Baca m bilangan ke `vector<int> data`, lalu n perintah:\n\n- `ambil <k>` — hasilnya `data.at(k)`;\n- `ubah <teks>` — hasilnya `stoi(teks)`;\n- `bagi <a> <b>` — hasilnya `bagi(a, b)`;\n- `isi <k> <teks>` — **mula-mula** `stoi(teks)`, **lalu** simpan ke `data.at(k)`; hasilnya kata `ok`.\n\n"
         "Untuk tiap perintah cetak perintahnya persis seperti di masukan, lalu `: `, lalu hasilnya — atau `gagal (out_of_range)`, `gagal (invalid_argument)`, `gagal (runtime_error)` menurut tipe exception yang tertangkap. Jangan mencetak `what()`.\n\n"
         "Di akhir cetak `out_of_range: <a>, invalid_argument: <b>, runtime_error: <c>` lalu `Data: <isi data>`.\n\n"
         "Contoh: data `10 20 30`; perintah `ambil 1`, `ambil 3`, `ubah dua`, `bagi 7 0`, `isi 0 99999999999`, `isi 2 5` →\n\n```\nambil 1: 20\nambil 3: gagal (out_of_range)\nubah dua: gagal (invalid_argument)\nbagi 7 0: gagal (runtime_error)\nisi 0 99999999999: gagal (out_of_range)\nisi 2 5: ok\nout_of_range: 2, invalid_argument: 1, runtime_error: 1\nData: 10 20 5\n```" + W1_ID,
         "Baris pertama: m. Baris kedua: m bilangan. Lalu n, dan n baris perintah.", "n baris, lalu dua baris ringkasan.", "2 ≤ m ≤ 5; 1 ≤ n ≤ 8; -1 ≤ k ≤ m + 1; 0 ≤ a ≤ 99; 0 ≤ b ≤ 9; teks seluruhnya huruf, atau bilangan bulat tanpa nol di depan paling panjang 13 karakter"),
     en=("An Error Log", "The standard library itself throws exceptions: `vector::at` throws `out_of_range`; `stoi` throws `invalid_argument` (not a number) or `out_of_range` (does not fit in an `int`). One `try` block with several `catch` blocks sorts errors **by their type**, wherever they come from.\n\n"
         "Write `int bagi(int a, int b)` (divide) that throws `runtime_error(\"pembagi nol\")` when b is zero.\n\n"
         "Read m numbers into `vector<int> data`, then n commands:\n\n- `ambil <k>` (get) — the result is `data.at(k)`;\n- `ubah <text>` (convert) — the result is `stoi(text)`;\n- `bagi <a> <b>` — the result is `bagi(a, b)`;\n- `isi <k> <text>` (fill) — **first** `stoi(text)`, **then** store it in `data.at(k)`; the result is the word `ok`.\n\n"
         "For each command print the command exactly as in the input, then `: `, then the result — or `gagal (out_of_range)`, `gagal (invalid_argument)`, `gagal (runtime_error)` (failed) according to the type of the exception caught. Do not print `what()`.\n\n"
         "At the end print `out_of_range: <a>, invalid_argument: <b>, runtime_error: <c>` and then `Data: <contents of data>`.\n\n"
         "Example: data `10 20 30`; commands `ambil 1`, `ambil 3`, `ubah dua`, `bagi 7 0`, `isi 0 99999999999`, `isi 2 5` →\n\n```\nambil 1: 20\nambil 3: gagal (out_of_range)\nubah dua: gagal (invalid_argument)\nbagi 7 0: gagal (runtime_error)\nisi 0 99999999999: gagal (out_of_range)\nisi 2 5: ok\nout_of_range: 2, invalid_argument: 1, runtime_error: 1\nData: 10 20 5\n```" + W1_EN,
         "First line: m. Second line: m numbers. Then n, and n command lines.", "n lines, then two summary lines.", "2 ≤ m ≤ 5; 1 ≤ n ≤ 8; -1 ≤ k ≤ m + 1; 0 ≤ a ≤ 99; 0 ≤ b ≤ 9; a text is all letters, or an integer without leading zeros of at most 13 characters"),
     ar=("سجل الأخطاء", "المكتبة القياسية نفسها ترمي استثناءات: `vector::at` ترمي `out_of_range`؛ و `stoi` ترمي `invalid_argument` (ليس عددًا) أو `out_of_range` (لا يتسع له `int`). كتلة `try` واحدة بعدة كتل `catch` تفرز الأخطاء **بحسب نوعها** أيًّا كان مصدرها.\n\n"
         "اكتب `int bagi(int a, int b)` (قسمة) ترمي `runtime_error(\"pembagi nol\")` إذا كان b صفرًا.\n\n"
         "اقرأ m عددًا في `vector<int> data` ثم n أمرًا:\n\n- `ambil <k>` (جلب) — النتيجة `data.at(k)`؛\n- `ubah <النص>` (تحويل) — النتيجة `stoi(teks)`؛\n- `bagi <a> <b>` — النتيجة `bagi(a, b)`؛\n- `isi <k> <النص>` (تعبئة) — **أولًا** `stoi(teks)` **ثم** خزّنه في `data.at(k)`؛ والنتيجة الكلمة `ok`.\n\n"
         "لكل أمر اطبع الأمر كما ورد في المدخل تمامًا ثم `: ` ثم النتيجة — أو `gagal (out_of_range)` أو `gagal (invalid_argument)` أو `gagal (runtime_error)` (فشل) بحسب نوع الاستثناء الملتقط. لا تطبع `what()`.\n\n"
         "وفي النهاية اطبع `out_of_range: <a>, invalid_argument: <b>, runtime_error: <c>` ثم `Data: <محتوى data>`.\n\n"
         "مثال: البيانات `10 20 30`؛ الأوامر `ambil 1` و `ambil 3` و `ubah dua` و `bagi 7 0` و `isi 0 99999999999` و `isi 2 5` ←\n\n```\nambil 1: 20\nambil 3: gagal (out_of_range)\nubah dua: gagal (invalid_argument)\nbagi 7 0: gagal (runtime_error)\nisi 0 99999999999: gagal (out_of_range)\nisi 2 5: ok\nout_of_range: 2, invalid_argument: 1, runtime_error: 1\nData: 10 20 5\n```" + W1_AR,
         "السطر الأول: m. السطر الثاني: m عددًا. ثم n و n سطر أوامر.", "n سطرًا ثم سطرا ملخص.", "2 ≤ m ≤ 5؛ 1 ≤ n ≤ 8؛ -1 ≤ k ≤ m + 1؛ 0 ≤ a ≤ 99؛ 0 ≤ b ≤ 9؛ النص كله حروف أو عدد صحيح بلا أصفار بادئة من 13 محرفًا على الأكثر"))

soal("pemegang-sumber", "mudah_sedang", "trimmed",
     "SUMBER = ['berkas', 'kunci', 'soket', 'memori', 'kanal', 'log']\nn = r.randint(2, 4)\nprint(n)\nfor s in range(n):\n    k = r.randint(1, 4)\n    nama = r.sample(SUMBER, k)\n    rusak = r.randint(0, k - 1) if r.random() < 0.5 else -1\n    if i < 2 and s == 0:\n        rusak = [-1, k - 1][i]\n    print(k, *[x + (' rusak' if t == rusak else ' baik') for t, x in enumerate(nama)])\n",
     program(r'''
class GalatSumber : public runtime_error {
public:
    GalatSumber(const string &nama) : runtime_error("sumber " + nama + " rusak") {
    }
};

class Sumber {
private:
    string nama;

public:
    Sumber(const string &n) : nama(n) {
        cout << "+" << nama << endl;
    }

    ~Sumber() {
        cout << "-" << nama << endl;
    }
};

class Pemegang {
private:
    vector<unique_ptr<Sumber>> daftar;

public:
    ~Pemegang() {
        while (!daftar.empty()) {
            daftar.pop_back();
        }
    }

    void ambil(const string &nama, bool rusak) {
        if (rusak) {
            throw GalatSumber(nama);
        }
        daftar.push_back(make_unique<Sumber>(nama));
    }

    int banyak() const {
        return (int) daftar.size();
    }
};

void jalankan(const vector<pair<string, string>> &rencana) {
    Pemegang pemegang;
    for (const auto &butir : rencana) {
        pemegang.ambil(butir.first, butir.second == "rusak");
    }
    cout << "bekerja dengan " << pemegang.banyak() << " sumber" << endl;
}''', r'''    int n;
    cin >> n;
    for (int j = 1; j <= n; j++) {
        int k;
        cin >> k;
        vector<pair<string, string>> rencana(k);
        for (int t = 0; t < k; t++) {
            cin >> rencana[t].first >> rencana[t].second;
        }
        cout << "Sesi " << j << endl;
        try {
            jalankan(rencana);
            cout << "Sesi " << j << " berhasil" << endl;
        } catch (const GalatSumber &e) {
            cout << "Sesi " << j << " gagal: " << e.what() << endl;
        }
    }''', "stdexcept", "string", "vector", "memory", "utility"), wajib=W3,
     id=("Pemegang Sumber Daya", "Pekerjaan yang memerlukan beberapa sumber daya harus melepas **semua yang sudah didapat** bila sumber berikutnya gagal diperoleh. Dengan RAII hal itu terjadi sendiri: sumber-sumber dipegang oleh satu objek lokal, dan destruktor objek itulah yang melepas — baik fungsi berakhir biasa maupun ditinggalkan oleh exception.\n\n"
         "- `GalatSumber` turunan `public runtime_error`; konstruktor menerima nama; pesannya `sumber <nama> rusak`.\n- `Sumber` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor `-<nama>`.\n- `Pemegang` menyimpan `vector<unique_ptr<Sumber>>`. `void ambil(const string &nama, bool rusak)`: bila `rusak`, lempar `GalatSumber(nama)`; selain itu buat `Sumber` baru dan simpan. `int banyak() const`. **Destruktornya** melepas sumber satu per satu **dari yang terakhir diambil** (`pop_back` berulang).\n\n"
         "Tulis `void jalankan(const vector<pair<string, string>> &rencana)`: buat `Pemegang` lokal, ambil tiap sumber di `rencana` (nama, status) berurutan, lalu cetak `bekerja dengan <banyak> sumber`.\n\n"
         "Baca n sesi; tiap sesi satu baris: k lalu k pasang `nama status` (status `baik` atau `rusak`). Untuk sesi ke-j cetak `Sesi <j>`, panggil `jalankan`, lalu cetak `Sesi <j> berhasil` atau `Sesi <j> gagal: <e.what()>`.\n\n"
         "Contoh: `2 berkas baik kunci baik` lalu `3 berkas baik soket rusak kunci baik` →\n\n```\nSesi 1\n+berkas\n+kunci\nbekerja dengan 2 sumber\n-kunci\n-berkas\nSesi 1 berhasil\nSesi 2\n+berkas\n-berkas\nSesi 2 gagal: sumber soket rusak\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris sesi.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 4; 1 ≤ k ≤ 4; nama sumber dalam satu sesi berbeda-beda"),
     en=("A Resource Holder", "A job that needs several resources has to release **everything it already got** when the next resource cannot be obtained. With RAII that happens by itself: the resources are held by one local object, and it is the destructor of that object that releases them — whether the function ends normally or is left by an exception.\n\n"
         "- `GalatSumber` (resource error) derived from `public runtime_error`; the constructor takes a name; its message is `sumber <name> rusak` (resource broken).\n- `Sumber` (resource; attribute `string nama`): the constructor prints `+<name>`, the destructor `-<name>`.\n- `Pemegang` (holder) stores a `vector<unique_ptr<Sumber>>`. `void ambil(const string &nama, bool rusak)` (acquire): when `rusak` (broken), throw `GalatSumber(nama)`; otherwise create a new `Sumber` and keep it. `int banyak() const` (how many). **Its destructor** releases the resources one by one, **starting with the one acquired last** (repeated `pop_back`).\n\n"
         "Write `void jalankan(const vector<pair<string, string>> &rencana)` (run; plan): create a local `Pemegang`, acquire each resource of `rencana` (name, status) in order, then print `bekerja dengan <count> sumber` (working with … resources).\n\n"
         "Read n sessions; each session is one line: k and then k pairs `name status` (the status is `baik`, good, or `rusak`). For session j print `Sesi <j>`, call `jalankan`, then print `Sesi <j> berhasil` (succeeded) or `Sesi <j> gagal: <e.what()>` (failed).\n\n"
         "Example: `2 berkas baik kunci baik` and then `3 berkas baik soket rusak kunci baik` →\n\n```\nSesi 1\n+berkas\n+kunci\nbekerja dengan 2 sumber\n-kunci\n-berkas\nSesi 1 berhasil\nSesi 2\n+berkas\n-berkas\nSesi 2 gagal: sumber soket rusak\n```" + W3_EN,
         "First line: n. Then n session lines.", "Lines as in the example.", "1 ≤ n ≤ 4; 1 ≤ k ≤ 4; resource names within one session are all different"),
     ar=("حامل الموارد", "العمل الذي يحتاج عدة موارد عليه أن يحرّر **كل ما حصل عليه** إذا تعذّر الحصول على المورد التالي. ومع RAII يحدث ذلك تلقائيًّا: الموارد يحملها كائن محلي واحد، وهادم ذلك الكائن هو الذي يحررها — سواء انتهت الدالة عاديًّا أم غادرها استثناء.\n\n"
         "- `GalatSumber` (خطأ المورد) مشتق من `public runtime_error`؛ الباني يستقبل اسمًا؛ ورسالته `sumber <الاسم> rusak` (المورد معطوب).\n- `Sumber` (مورد؛ الخاصية `string nama`): الباني يطبع `+<الاسم>` والهادم `-<الاسم>`.\n- `Pemegang` (الحامل) يحفظ `vector<unique_ptr<Sumber>>`. `void ambil(const string &nama, bool rusak)` (حيازة): إذا كان `rusak` (معطوبًا) فارمِ `GalatSumber(nama)`؛ وإلا فأنشئ `Sumber` جديدًا واحفظه. و `int banyak() const` (العدد). و**هادمه** يحرر الموارد واحدًا واحدًا **بدءًا بآخر ما أُخذ** (`pop_back` متكررة).\n\n"
         "اكتب `void jalankan(const vector<pair<string, string>> &rencana)` (تشغيل؛ الخطة): أنشئ `Pemegang` محليًّا، وخذ كل مورد في `rencana` (الاسم، الحالة) بالترتيب، ثم اطبع `bekerja dengan <العدد> sumber` (يعمل بـ … موارد).\n\n"
         "اقرأ n جلسة؛ كل جلسة في سطر: k ثم k زوجًا `الاسم الحالة` (الحالة `baik` أي سليم أو `rusak`). للجلسة j اطبع `Sesi <j>` واستدعِ `jalankan` ثم اطبع `Sesi <j> berhasil` (نجحت) أو `Sesi <j> gagal: <e.what()>` (فشلت).\n\n"
         "مثال: `2 berkas baik kunci baik` ثم `3 berkas baik soket rusak kunci baik` ←\n\n```\nSesi 1\n+berkas\n+kunci\nbekerja dengan 2 sumber\n-kunci\n-berkas\nSesi 1 berhasil\nSesi 2\n+berkas\n-berkas\nSesi 2 gagal: sumber soket rusak\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر جلسات.", "أسطر كما في المثال.", "1 ≤ n ≤ 4؛ 1 ≤ k ≤ 4؛ أسماء الموارد في الجلسة الواحدة مختلفة"))

# ================================= SEDANG (6) =================================

soal("transfer-rekening", "sedang", "trimmed",
     NAMA + "batas = r.randint(3, 8) * 100\nprint(batas)\nm = r.randint(2, 4)\nada = r.sample(NAMA[:6], m)\nprint(m)\nfor x in ada:\n    print(x, r.randint(0, batas // 10) * 10)\nn = r.randint(4, 8)\nprint(n)\nfor _ in range(n):\n    a = r.choice(ada) if r.random() < 0.85 else r.choice(NAMA)\n    b = r.choice(ada) if r.random() < 0.85 else r.choice(NAMA)\n    while b == a:\n        b = r.choice(NAMA)\n    print(a, b, r.randint(1, 40) * 10)\n",
     program(r'''
class GalatTransfer : public runtime_error {
public:
    GalatTransfer(const string &pesan) : runtime_error(pesan) {
    }
};

class RekeningTidakAda : public GalatTransfer {
public:
    RekeningTidakAda(const string &nama) : GalatTransfer("rekening " + nama + " tidak ada") {
    }
};

class SaldoKurang : public GalatTransfer {
public:
    SaldoKurang(const string &nama) : GalatTransfer("saldo " + nama + " kurang") {
    }
};

class MelebihiBatas : public GalatTransfer {
public:
    MelebihiBatas(const string &nama) : GalatTransfer("saldo " + nama + " melebihi batas") {
    }
};

class Bank {
private:
    map<string, int> saldo;
    int batas;

public:
    Bank(int b) : batas(b) {
    }

    void buka(const string &nama, int awal) {
        saldo[nama] = awal;
    }

    void tarik(const string &nama, int jumlah) {
        if (saldo.count(nama) == 0) {
            throw RekeningTidakAda(nama);
        }
        if (saldo[nama] < jumlah) {
            throw SaldoKurang(nama);
        }
        saldo[nama] -= jumlah;
    }

    void setor(const string &nama, int jumlah) {
        if (saldo.count(nama) == 0) {
            throw RekeningTidakAda(nama);
        }
        if (saldo[nama] + jumlah > batas) {
            throw MelebihiBatas(nama);
        }
        saldo[nama] += jumlah;
    }

    void transfer(const string &dari, const string &ke, int jumlah) {
        tarik(dari, jumlah);
        try {
            setor(ke, jumlah);
        } catch (const GalatTransfer &) {
            saldo[dari] += jumlah;
            throw;
        }
    }

    void cetak() const {
        int total = 0;
        for (const auto &p : saldo) {
            cout << p.first << " " << p.second << endl;
            total += p.second;
        }
        cout << "Total: " << total << endl;
    }
};''', r'''    int batas, m;
    cin >> batas >> m;
    Bank bank(batas);
    for (int j = 0; j < m; j++) {
        string nama;
        int awal;
        cin >> nama >> awal;
        bank.buka(nama, awal);
    }
    int n;
    cin >> n;
    for (int j = 0; j < n; j++) {
        string dari, ke;
        int jumlah;
        cin >> dari >> ke >> jumlah;
        try {
            bank.transfer(dari, ke, jumlah);
            cout << dari << " -> " << ke << " " << jumlah << ": berhasil" << endl;
        } catch (const GalatTransfer &e) {
            cout << dari << " -> " << ke << " " << jumlah << ": gagal, " << e.what() << endl;
        }
    }
    bank.cetak();''', "stdexcept", "string", "map"), wajib=W3,
     id=("Transfer Antar-Rekening", "Transfer terdiri atas dua langkah: menarik dari rekening asal, lalu menyetor ke rekening tujuan. Bila langkah kedua gagal **setelah** langkah pertama berhasil, uangnya hilang — kecuali `transfer` menangkap galat itu, **mengembalikan** uang ke rekening asal, lalu melempar ulang dengan `throw;`. Itulah jaminan kuat: transfer terjadi seluruhnya atau tidak sama sekali.\n\n"
         "Hierarki: `GalatTransfer` turunan `public runtime_error`; turunannya (konstruktor menerima nama rekening): `RekeningTidakAda` — pesan `rekening <nama> tidak ada`; `SaldoKurang` — `saldo <nama> kurang`; `MelebihiBatas` — `saldo <nama> melebihi batas`.\n\n"
         "Class `Bank` menyimpan `map<string, int>` saldo dan sebuah `batas` (saldo terbesar yang boleh dimiliki satu rekening):\n\n- `void tarik(const string &nama, int jumlah)` — `RekeningTidakAda` bila tidak ada; `SaldoKurang` bila saldonya kurang dari jumlah;\n- `void setor(const string &nama, int jumlah)` — `RekeningTidakAda` bila tidak ada; `MelebihiBatas` bila saldo sesudah disetor akan lebih dari batas;\n- `void transfer(const string &dari, const string &ke, int jumlah)` — `tarik(dari)`, **lalu** `setor(ke)`; bila `setor` melempar, kembalikan uang `dari` dan lempar ulang.\n\n"
         "Baca batas, m rekening (nama dan saldo awal), lalu n transfer `dari ke jumlah`. Cetak `<dari> -> <ke> <jumlah>: berhasil` atau `<dari> -> <ke> <jumlah>: gagal, <e.what()>`. Di akhir cetak semua rekening menurut abjad (`<nama> <saldo>`), lalu `Total: <jumlah semua saldo>`.\n\n"
         "Contoh: batas 500; `andi 300`, `budi 400`, `citra 100`; transfer `andi citra 200`, `andi budi 150`, `citra budi 150`, `budi dodi 50`, `eko andi 10` →\n\n```\nandi -> citra 200: berhasil\nandi -> budi 150: gagal, saldo andi kurang\ncitra -> budi 150: gagal, saldo budi melebihi batas\nbudi -> dodi 50: gagal, rekening dodi tidak ada\neko -> andi 10: gagal, rekening eko tidak ada\nandi 100\nbudi 400\ncitra 300\nTotal: 800\n```" + W3_ID,
         "Baris pertama: batas. Lalu m dan m baris `nama saldo`. Lalu n dan n baris `dari ke jumlah`.", "n baris, lalu daftar rekening dan total.", "300 ≤ batas ≤ 800; 2 ≤ m ≤ 4; 1 ≤ n ≤ 8; 10 ≤ jumlah ≤ 400; saldo awal tidak melebihi batas; `dari` dan `ke` selalu berbeda"),
     en=("Transfers between Accounts", "A transfer has two steps: withdraw from the source account, then deposit into the destination account. If the second step fails **after** the first succeeded, the money is gone — unless `transfer` catches that error, **puts the money back** into the source account, and rethrows with `throw;`. That is the strong guarantee: a transfer happens entirely or not at all.\n\n"
         "The hierarchy: `GalatTransfer` derived from `public runtime_error`; its derived classes (the constructor takes the account name): `RekeningTidakAda` — message `rekening <name> tidak ada` (no such account); `SaldoKurang` — `saldo <name> kurang` (insufficient balance); `MelebihiBatas` — `saldo <name> melebihi batas` (balance exceeds the limit).\n\n"
         "The class `Bank` stores a `map<string, int>` of balances and a `batas` (the largest balance one account may hold):\n\n- `void tarik(const string &nama, int jumlah)` (withdraw) — `RekeningTidakAda` if absent; `SaldoKurang` if the balance is less than the amount;\n- `void setor(const string &nama, int jumlah)` (deposit) — `RekeningTidakAda` if absent; `MelebihiBatas` if the balance after the deposit would exceed the limit;\n- `void transfer(const string &dari, const string &ke, int jumlah)` (from, to, amount) — `tarik(dari)`, **then** `setor(ke)`; if `setor` throws, give `dari` its money back and rethrow.\n\n"
         "Read the limit, m accounts (name and starting balance), then n transfers `from to amount`. Print `<from> -> <to> <amount>: berhasil` (succeeded) or `<from> -> <to> <amount>: gagal, <e.what()>` (failed). At the end print all accounts in alphabetical order (`<name> <balance>`), then `Total: <sum of all balances>`.\n\n"
         "Example: limit 500; `andi 300`, `budi 400`, `citra 100`; transfers `andi citra 200`, `andi budi 150`, `citra budi 150`, `budi dodi 50`, `eko andi 10` →\n\n```\nandi -> citra 200: berhasil\nandi -> budi 150: gagal, saldo andi kurang\ncitra -> budi 150: gagal, saldo budi melebihi batas\nbudi -> dodi 50: gagal, rekening dodi tidak ada\neko -> andi 10: gagal, rekening eko tidak ada\nandi 100\nbudi 400\ncitra 300\nTotal: 800\n```" + W3_EN,
         "First line: the limit. Then m and m lines `name balance`. Then n and n lines `from to amount`.", "n lines, then the list of accounts and the total.", "300 ≤ limit ≤ 800; 2 ≤ m ≤ 4; 1 ≤ n ≤ 8; 10 ≤ amount ≤ 400; starting balances do not exceed the limit; `from` and `to` always differ"),
     ar=("التحويل بين الحسابات", "التحويل خطوتان: السحب من حساب المصدر ثم الإيداع في حساب الوجهة. فإذا فشلت الخطوة الثانية **بعد** نجاح الأولى ضاع المال — إلا إذا التقطت `transfer` ذلك الخطأ و**أعادت** المال إلى حساب المصدر ثم أعادت الرمي بـ `throw;`. وهذا هو الضمان القوي: التحويل يقع كله أو لا يقع أبدًا.\n\n"
         "الهرم: `GalatTransfer` مشتق من `public runtime_error`؛ ومشتقاته (الباني يستقبل اسم الحساب): `RekeningTidakAda` — الرسالة `rekening <الاسم> tidak ada` (الحساب غير موجود)؛ `SaldoKurang` — `saldo <الاسم> kurang` (الرصيد لا يكفي)؛ `MelebihiBatas` — `saldo <الاسم> melebihi batas` (الرصيد يتجاوز الحد).\n\n"
         "الصنف `Bank` يحفظ `map<string, int>` للأرصدة و `batas` (أكبر رصيد مسموح لحساب واحد):\n\n- `void tarik(const string &nama, int jumlah)` (سحب) — `RekeningTidakAda` إن لم يوجد؛ `SaldoKurang` إن كان الرصيد أقل من المبلغ؛\n- `void setor(const string &nama, int jumlah)` (إيداع) — `RekeningTidakAda` إن لم يوجد؛ `MelebihiBatas` إن كان الرصيد بعد الإيداع سيتجاوز الحد؛\n- `void transfer(const string &dari, const string &ke, int jumlah)` (من، إلى، المبلغ) — `tarik(dari)` **ثم** `setor(ke)`؛ وإذا رمت `setor` فأعد مال `dari` وأعد الرمي.\n\n"
         "اقرأ الحد و m حسابًا (الاسم والرصيد الابتدائي) ثم n تحويلًا `من إلى المبلغ`. اطبع `<من> -> <إلى> <المبلغ>: berhasil` (نجح) أو `<من> -> <إلى> <المبلغ>: gagal, <e.what()>` (فشل). وفي النهاية اطبع كل الحسابات بالترتيب الأبجدي (`<الاسم> <الرصيد>`) ثم `Total: <مجموع الأرصدة>`.\n\n"
         "مثال: الحد 500؛ `andi 300` و `budi 400` و `citra 100`؛ التحويلات `andi citra 200` و `andi budi 150` و `citra budi 150` و `budi dodi 50` و `eko andi 10` ←\n\n```\nandi -> citra 200: berhasil\nandi -> budi 150: gagal, saldo andi kurang\ncitra -> budi 150: gagal, saldo budi melebihi batas\nbudi -> dodi 50: gagal, rekening dodi tidak ada\neko -> andi 10: gagal, rekening eko tidak ada\nandi 100\nbudi 400\ncitra 300\nTotal: 800\n```" + W3_AR,
         "السطر الأول: الحد. ثم m و m سطر `الاسم الرصيد`. ثم n و n سطر `من إلى المبلغ`.", "n سطرًا ثم قائمة الحسابات والمجموع.", "300 ≤ الحد ≤ 800؛ 2 ≤ m ≤ 4؛ 1 ≤ n ≤ 8؛ 10 ≤ المبلغ ≤ 400؛ الأرصدة الابتدائية لا تتجاوز الحد؛ و `dari` و `ke` مختلفان دائمًا"))

soal("salin-tukar", "sedang", "trimmed",
     "print(r.randint(6, 15))\nn = r.randint(5, 9)\nprint(n)\nfor k in range(n):\n    p = r.choice(['isi'] * 10 + ['salin'] * 7 + ['kosongkan'] * 3)\n    if k == 0:\n        p = 'isi'\n    if i < 2 and k == 1:\n        p = ['salin', 'isi'][i]\n    x, y = r.sample('ABC', 2)\n    if p == 'isi':\n        print(p, x, r.randint(1, 8), r.randint(0, 9))\n    elif p == 'salin':\n        print(p, x, y)\n    else:\n        print(p, x)\n",
     program(r'''
class GalatKuota : public runtime_error {
private:
    int kurang;

public:
    GalatKuota(int k) : runtime_error("kuota kurang " + to_string(k)), kurang(k) {
    }

    int getKurang() const {
        return kurang;
    }
};

class Larik {
private:
    int *data;
    int n;
    static int sisa;

    static int *pesan(int banyak) {
        if (banyak > sisa) {
            throw GalatKuota(banyak - sisa);
        }
        sisa -= banyak;
        return new int[banyak];
    }

public:
    static void aturKuota(int q) {
        sisa = q;
    }

    static int kuotaSisa() {
        return sisa;
    }

    Larik() : data(nullptr), n(0) {
    }

    Larik(int banyak, int nilai) : data(pesan(banyak)), n(banyak) {
        for (int k = 0; k < n; k++) {
            data[k] = nilai;
        }
    }

    Larik(const Larik &lain) : data(pesan(lain.n)), n(lain.n) {
        for (int k = 0; k < n; k++) {
            data[k] = lain.data[k];
        }
    }

    ~Larik() {
        delete[] data;
        sisa += n;
    }

    void tukar(Larik &lain) noexcept {
        swap(data, lain.data);
        swap(n, lain.n);
    }

    Larik &operator=(const Larik &lain) {
        Larik salinan(lain);
        tukar(salinan);
        return *this;
    }

    void isiUlang(int banyak, int nilai) {
        Larik baru(banyak, nilai);
        tukar(baru);
    }

    void kosongkan() {
        Larik kosong;
        tukar(kosong);
    }

    int ukuran() const {
        return n;
    }

    string teks() const {
        if (n == 0) {
            return "kosong";
        }
        string hasil;
        for (int k = 0; k < n; k++) {
            if (k > 0) {
                hasil += " ";
            }
            hasil += to_string(data[k]);
        }
        return hasil;
    }
};

int Larik::sisa = 0;''', r'''    int kuota, m;
    cin >> kuota >> m;
    Larik::aturKuota(kuota);
    {
        Larik larik[3];
        string nama[3] = {"A", "B", "C"};
        for (int j = 0; j < m; j++) {
            string perintah, x;
            cin >> perintah >> x;
            int ix = x[0] - 'A';
            try {
                if (perintah == "isi") {
                    int banyak, nilai;
                    cin >> banyak >> nilai;
                    larik[ix].isiUlang(banyak, nilai);
                } else if (perintah == "salin") {
                    string y;
                    cin >> y;
                    larik[ix] = larik[y[0] - 'A'];
                } else {
                    larik[ix].kosongkan();
                }
                cout << x << ": " << larik[ix].ukuran() << " elemen, sisa kuota " << Larik::kuotaSisa() << endl;
            } catch (const GalatKuota &e) {
                cout << "Gagal: " << e.what() << endl;
            }
        }
        for (int j = 0; j < 3; j++) {
            cout << nama[j] << ": " << larik[j].teks() << endl;
        }
    }
    cout << "Kuota kembali: " << Larik::kuotaSisa() << endl;''', "stdexcept", "string", "utility"), wajib=W3,
     id=("Salin-lalu-Tukar", "`operator=` yang ditulis \"hapus isi lama, lalu salin isi baru\" berbahaya: bila penyalinan gagal, isi lama sudah telanjur hilang. Idiom **salin-lalu-tukar** membaliknya: buat **salinan dulu** (di sinilah exception bisa muncul, dan objek kita belum disentuh), lalu **tukar** isi kita dengan salinan itu (tidak bisa gagal: `noexcept`); isi lama ikut hancur bersama salinan.\n\n"
         "Memori di soal ini dijatah: paling banyak Q elemen `int` boleh hidup pada saat yang sama.\n\n"
         "- `GalatKuota` turunan `public runtime_error`: konstruktor `GalatKuota(int k)`, pesan `kuota kurang <k>`.\n- Class `Larik` (`int *data`, `int n`) dengan anggota `static int sisa` (jatah yang belum terpakai). Setiap kali memesan memori untuk b elemen: bila b > sisa lempar `GalatKuota(b - sisa)`; selain itu `sisa -= b` lalu `new int[b]`. Destruktor: `delete[] data` dan `sisa += n`.\n- Konstruktor: bawaan (kosong, tidak memesan), `Larik(int banyak, int nilai)`, dan konstruktor salin.\n- `void tukar(Larik &lain) noexcept` menukar `data` dan `n`.\n- `Larik &operator=(const Larik &lain)`: buat salinan `lain`, lalu `tukar` dengannya.\n- `void isiUlang(int banyak, int nilai)`: buat `Larik` baru, lalu `tukar`. `void kosongkan()`: tukar dengan `Larik` kosong.\n\n"
         "Ada tiga larik bernama `A`, `B`, `C`, mula-mula kosong. Perintah: `isi <X> <banyak> <nilai>`, `salin <X> <Y>` (yakni `X = Y`), `kosongkan <X>`. Perhatikan akibat idiomnya: memori untuk isi **baru** dipesan ketika isi **lama** X masih ada.\n\n"
         "Untuk tiap perintah cetak `<X>: <ukuran X> elemen, sisa kuota <sisa>`, atau `Gagal: <e.what()>` — dan X **tidak berubah**. Di akhir cetak isi `A`, `B`, `C` (`A: 7 7 7` atau `A: kosong`), lalu — setelah ketiga larik dihancurkan — `Kuota kembali: <sisa>` (harus sama dengan Q).\n\n"
         "Contoh: Q = 10; `isi A 4 7`, `salin B A`, `isi A 3 1`, `kosongkan B`, `isi A 3 1`, `salin C A` →\n\n```\nA: 4 elemen, sisa kuota 6\nB: 4 elemen, sisa kuota 2\nGagal: kuota kurang 1\nB: 0 elemen, sisa kuota 6\nA: 3 elemen, sisa kuota 7\nC: 3 elemen, sisa kuota 4\nA: 1 1 1\nB: kosong\nC: 1 1 1\nKuota kembali: 10\n```" + W3_ID,
         "Baris pertama: Q. Baris kedua: banyak perintah. Lalu perintah-perintahnya.", "Satu baris tiap perintah, lalu empat baris akhir.", "6 ≤ Q ≤ 15; paling banyak 9 perintah; 1 ≤ banyak ≤ 8; 0 ≤ nilai ≤ 9; pada `salin`, X dan Y berbeda"),
     en=("Copy-and-Swap", "An `operator=` written as \"delete the old contents, then copy the new ones\" is dangerous: if copying fails, the old contents are already gone. The **copy-and-swap** idiom turns it around: make the **copy first** (this is where an exception can appear, and our object is still untouched), then **swap** our contents with that copy (cannot fail: `noexcept`); the old contents die with the copy.\n\n"
         "Memory is rationed in this problem: at most Q `int` elements may be alive at the same time.\n\n"
         "- `GalatKuota` (quota error) derived from `public runtime_error`: constructor `GalatKuota(int k)`, message `kuota kurang <k>` (quota short by k).\n- The class `Larik` (array; `int *data`, `int n`) with a member `static int sisa` (the quota not yet used). Every time memory for b elements is requested: if b > sisa throw `GalatKuota(b - sisa)`; otherwise `sisa -= b` and then `new int[b]`. Destructor: `delete[] data` and `sisa += n`.\n- Constructors: default (empty, requests nothing), `Larik(int banyak, int nilai)` (count, value), and the copy constructor.\n- `void tukar(Larik &lain) noexcept` (swap) swaps `data` and `n`.\n- `Larik &operator=(const Larik &lain)`: make a copy of `lain`, then `tukar` with it.\n- `void isiUlang(int banyak, int nilai)` (refill): make a new `Larik`, then `tukar`. `void kosongkan()` (empty): swap with an empty `Larik`.\n\n"
         "There are three arrays named `A`, `B`, `C`, empty at first. Commands: `isi <X> <count> <value>`, `salin <X> <Y>` (that is `X = Y`), `kosongkan <X>`. Note the consequence of the idiom: memory for the **new** contents is requested while the **old** contents of X still exist.\n\n"
         "For each command print `<X>: <size of X> elemen, sisa kuota <sisa>`, or `Gagal: <e.what()>` — and X is **unchanged**. At the end print the contents of `A`, `B`, `C` (`A: 7 7 7` or `A: kosong`), then — after the three arrays have been destroyed — `Kuota kembali: <sisa>` (quota returned; it must equal Q).\n\n"
         "Example: Q = 10; `isi A 4 7`, `salin B A`, `isi A 3 1`, `kosongkan B`, `isi A 3 1`, `salin C A` →\n\n```\nA: 4 elemen, sisa kuota 6\nB: 4 elemen, sisa kuota 2\nGagal: kuota kurang 1\nB: 0 elemen, sisa kuota 6\nA: 3 elemen, sisa kuota 7\nC: 3 elemen, sisa kuota 4\nA: 1 1 1\nB: kosong\nC: 1 1 1\nKuota kembali: 10\n```" + W3_EN,
         "First line: Q. Second line: the number of commands. Then the commands.", "One line per command, then four final lines.", "6 ≤ Q ≤ 15; at most 9 commands; 1 ≤ count ≤ 8; 0 ≤ value ≤ 9; in `salin`, X and Y differ"),
     ar=("انسخ ثم بدِّل", "`operator=` المكتوب على طريقة «احذف المحتوى القديم ثم انسخ الجديد» خطِر: إذا فشل النسخ فقد ضاع المحتوى القديم. أسلوب **انسخ ثم بدِّل** يعكس ذلك: أنشئ **النسخة أولًا** (وهنا قد يظهر الاستثناء وكائننا لم يُمَسّ بعد)، ثم **بدِّل** محتوانا بتلك النسخة (لا يمكن أن يفشل: `noexcept`)؛ فيموت المحتوى القديم مع النسخة.\n\n"
         "الذاكرة في هذه المسألة مقنَّنة: لا يجوز أن يعيش في الوقت نفسه أكثر من Q عنصرًا `int`.\n\n"
         "- `GalatKuota` (خطأ الحصة) مشتق من `public runtime_error`: الباني `GalatKuota(int k)` والرسالة `kuota kurang <k>` (الحصة تنقص k).\n- الصنف `Larik` (مصفوفة؛ `int *data` و `int n`) فيه العضو `static int sisa` (الحصة غير المستعملة). عند كل طلب ذاكرة لـ b عنصرًا: إذا كان b > sisa فارمِ `GalatKuota(b - sisa)`؛ وإلا `sisa -= b` ثم `new int[b]`. الهادم: `delete[] data` و `sisa += n`.\n- البواني: الافتراضي (فارغ، لا يطلب شيئًا) و `Larik(int banyak, int nilai)` (العدد، القيمة) وباني النسخ.\n- `void tukar(Larik &lain) noexcept` (تبديل) تبدّل `data` و `n`.\n- `Larik &operator=(const Larik &lain)`: أنشئ نسخة من `lain` ثم `tukar` معها.\n- `void isiUlang(int banyak, int nilai)` (إعادة تعبئة): أنشئ `Larik` جديدًا ثم `tukar`. و `void kosongkan()` (تفريغ): بدِّل مع `Larik` فارغ.\n\n"
         "توجد ثلاث مصفوفات أسماؤها `A` و `B` و `C` فارغة في البداية. الأوامر: `isi <X> <العدد> <القيمة>` و `salin <X> <Y>` (أي `X = Y`) و `kosongkan <X>`. لاحظ أثر الأسلوب: ذاكرة المحتوى **الجديد** تُطلب والمحتوى **القديم** لـ X ما زال موجودًا.\n\n"
         "لكل أمر اطبع `<X>: <حجم X> elemen, sisa kuota <sisa>`، أو `Gagal: <e.what()>` — و X **لا يتغير**. وفي النهاية اطبع محتوى `A` و `B` و `C` (`A: 7 7 7` أو `A: kosong`)، ثم — بعد هدم المصفوفات الثلاث — `Kuota kembali: <sisa>` (الحصة العائدة؛ ويجب أن تساوي Q).\n\n"
         "مثال: Q = 10؛ `isi A 4 7` و `salin B A` و `isi A 3 1` و `kosongkan B` و `isi A 3 1` و `salin C A` ←\n\n```\nA: 4 elemen, sisa kuota 6\nB: 4 elemen, sisa kuota 2\nGagal: kuota kurang 1\nB: 0 elemen, sisa kuota 6\nA: 3 elemen, sisa kuota 7\nC: 3 elemen, sisa kuota 4\nA: 1 1 1\nB: kosong\nC: 1 1 1\nKuota kembali: 10\n```" + W3_AR,
         "السطر الأول: Q. السطر الثاني: عدد الأوامر. ثم الأوامر.", "سطر لكل أمر ثم أربعة أسطر ختامية.", "6 ≤ Q ≤ 15؛ 9 أوامر على الأكثر؛ 1 ≤ العدد ≤ 8؛ 0 ≤ القيمة ≤ 9؛ وفي `salin` يختلف X عن Y"))

soal("inventaris-gudang", "sedang", "trimmed",
     BARANG + "ada = r.sample(BARANG, 4)\nn = r.randint(6, 12)\nprint(n)\nfor k in range(n):\n    p = r.choice(['masuk'] * 4 + ['tambah'] * 5 + ['ambil'] * 7 + ['lihat'] * 4)\n    if i == 1 and k < 2:\n        p = ['masuk', 'tambah'][k]\n    if i == 0 and k == 0:\n        p = 'ambil'\n    b = r.choice(ada)\n    if p == 'masuk':\n        print(p, 'admin' if i == 1 and k == 0 else r.choice(['admin', 'admin', 'staf', 'staf', 'tamu']))\n    elif p == 'lihat':\n        print(p, b)\n    else:\n        print(p, b, r.randint(1, 9))\n",
     program(r'''
class GalatInventaris : public runtime_error {
private:
    string kode;

public:
    GalatInventaris(const string &k, const string &pesan) : runtime_error(pesan), kode(k) {
    }

    string getKode() const {
        return kode;
    }
};

class BarangTidakAda : public GalatInventaris {
public:
    BarangTidakAda(const string &nama) : GalatInventaris("E1", "barang " + nama + " tidak ada") {
    }
};

class StokHabis : public GalatInventaris {
private:
    int kurang;

public:
    StokHabis(const string &nama, int k)
        : GalatInventaris("E2", "stok " + nama + " kurang " + to_string(k)), kurang(k) {
    }

    int getKurang() const {
        return kurang;
    }
};

class AksesDitolak : public GalatInventaris {
public:
    AksesDitolak(const string &peran, const string &perintah)
        : GalatInventaris("E3", "peran " + peran + " tidak boleh " + perintah) {
    }
};

class Gudang {
private:
    map<string, int> stok;
    string peran = "tamu";

public:
    void masuk(const string &p) {
        peran = p;
    }

    int tambah(const string &nama, int banyak) {
        if (peran != "admin") {
            throw AksesDitolak(peran, "tambah");
        }
        stok[nama] += banyak;
        return stok[nama];
    }

    int ambil(const string &nama, int banyak) {
        if (peran == "tamu") {
            throw AksesDitolak(peran, "ambil");
        }
        if (stok.count(nama) == 0) {
            throw BarangTidakAda(nama);
        }
        if (stok[nama] < banyak) {
            throw StokHabis(nama, banyak - stok[nama]);
        }
        stok[nama] -= banyak;
        return stok[nama];
    }

    int lihat(const string &nama) const {
        if (stok.count(nama) == 0) {
            throw BarangTidakAda(nama);
        }
        return stok.at(nama);
    }

    void cetak() const {
        for (const auto &p : stok) {
            cout << p.first << " " << p.second << endl;
        }
    }
};''', r'''    int n;
    cin >> n;
    Gudang gudang;
    int e1 = 0;
    int e2 = 0;
    int e3 = 0;
    int kekurangan = 0;
    for (int j = 0; j < n; j++) {
        string perintah, nama;
        cin >> perintah >> nama;
        try {
            if (perintah == "masuk") {
                gudang.masuk(nama);
                cout << "Peran: " << nama << endl;
            } else {
                int sisa = 0;
                if (perintah == "lihat") {
                    sisa = gudang.lihat(nama);
                } else {
                    int banyak;
                    cin >> banyak;
                    if (perintah == "tambah") {
                        sisa = gudang.tambah(nama, banyak);
                    } else {
                        sisa = gudang.ambil(nama, banyak);
                    }
                }
                cout << nama << ": " << sisa << endl;
            }
        } catch (const StokHabis &e) {
            cout << "[" << e.getKode() << "] " << e.what() << endl;
            e2++;
            kekurangan += e.getKurang();
        } catch (const GalatInventaris &e) {
            cout << "[" << e.getKode() << "] " << e.what() << endl;
            if (e.getKode() == "E1") {
                e1++;
            } else {
                e3++;
            }
        }
    }
    cout << "E1: " << e1 << ", E2: " << e2 << ", E3: " << e3 << endl;
    cout << "Kekurangan total: " << kekurangan << endl;
    gudang.cetak();''', "stdexcept", "string", "map"), wajib=W3,
     id=("Inventaris Gudang", "Rancang hierarki exception untuk aplikasi inventaris: satu induk yang membawa **kode galat**, tiga turunan untuk tiga macam kegagalan.\n\n"
         "- `GalatInventaris` turunan `public runtime_error`: konstruktor `(const string &kode, const string &pesan)`; `string getKode() const`.\n- `BarangTidakAda` — kode `E1`, pesan `barang <nama> tidak ada`.\n- `StokHabis` — kode `E2`, pesan `stok <nama> kurang <k>`; menyimpan k dengan `int getKurang() const`.\n- `AksesDitolak` — kode `E3`, pesan `peran <peran> tidak boleh <perintah>`.\n\n"
         "Class `Gudang` menyimpan stok (`map<string, int>`) dan peran pemakai saat ini (mula-mula `tamu`). Perintah:\n\n- `masuk <peran>` — ganti peran (`admin`, `staf`, `tamu`); cetak `Peran: <peran>`;\n- `tambah <barang> <n>` — hanya `admin`; menambah stok (barang baru dibuat bila belum ada);\n- `ambil <barang> <n>` — `admin` dan `staf`; barang harus ada; stok harus cukup — bila tidak, k = n − stok;\n- `lihat <barang>` — semua peran; barang harus ada.\n\n"
         "Pemeriksaan berurutan: **hak akses**, lalu **keberadaan barang**, lalu **stok**. `tambah`, `ambil`, `lihat` yang berhasil mencetak `<barang>: <stok sekarang>`. Yang gagal mencetak `[<kode>] <e.what()>`.\n\n"
         "Tangkap `StokHabis` secara khusus (untuk menjumlahkan `getKurang()`), dan sisanya lewat `GalatInventaris`. Di akhir cetak `E1: <a>, E2: <b>, E3: <c>`, lalu `Kekurangan total: <jumlah k>`, lalu semua barang menurut abjad (`<nama> <stok>`).\n\n"
         "Contoh: `tambah paku 5`, `masuk admin`, `tambah paku 5`, `masuk staf`, `ambil paku 8`, `ambil baut 1`, `ambil paku 2`, `masuk tamu`, `lihat paku`, `ambil paku 1` →\n\n```\n[E3] peran tamu tidak boleh tambah\nPeran: admin\npaku: 5\nPeran: staf\n[E2] stok paku kurang 3\n[E1] barang baut tidak ada\npaku: 3\nPeran: tamu\npaku: 3\n[E3] peran tamu tidak boleh ambil\nE1: 1, E2: 1, E3: 2\nKekurangan total: 3\npaku 3\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris perintah.", "n baris, dua baris ringkasan, lalu daftar stok.", "1 ≤ n ≤ 12; 1 ≤ banyak ≤ 9; nama barang satu kata huruf kecil"),
     en=("A Warehouse Inventory", "Design an exception hierarchy for an inventory application: one base that carries an **error code**, three derived classes for three kinds of failure.\n\n"
         "- `GalatInventaris` (inventory error) derived from `public runtime_error`: constructor `(const string &kode, const string &pesan)`; `string getKode() const`.\n- `BarangTidakAda` (no such item) — code `E1`, message `barang <name> tidak ada`.\n- `StokHabis` (stock depleted) — code `E2`, message `stok <name> kurang <k>`; it stores k with `int getKurang() const`.\n- `AksesDitolak` (access denied) — code `E3`, message `peran <role> tidak boleh <command>` (role … may not …).\n\n"
         "The class `Gudang` (warehouse) stores the stock (`map<string, int>`) and the role of the current user (initially `tamu`, guest). Commands:\n\n- `masuk <role>` (log in) — change the role (`admin`, `staf`, `tamu`); print `Peran: <role>`;\n- `tambah <item> <n>` (add) — `admin` only; adds stock (a new item is created if absent);\n- `ambil <item> <n>` (take) — `admin` and `staf`; the item must exist; the stock must suffice — if not, k = n − stock;\n- `lihat <item>` (look) — every role; the item must exist.\n\n"
         "Checks happen in this order: **access right**, then **existence of the item**, then **stock**. A successful `tambah`, `ambil` or `lihat` prints `<item>: <stock now>`. A failed one prints `[<code>] <e.what()>`.\n\n"
         "Catch `StokHabis` specially (to add up `getKurang()`), and the rest through `GalatInventaris`. At the end print `E1: <a>, E2: <b>, E3: <c>`, then `Kekurangan total: <sum of k>` (total shortage), then all items in alphabetical order (`<name> <stock>`).\n\n"
         "Example: `tambah paku 5`, `masuk admin`, `tambah paku 5`, `masuk staf`, `ambil paku 8`, `ambil baut 1`, `ambil paku 2`, `masuk tamu`, `lihat paku`, `ambil paku 1` →\n\n```\n[E3] peran tamu tidak boleh tambah\nPeran: admin\npaku: 5\nPeran: staf\n[E2] stok paku kurang 3\n[E1] barang baut tidak ada\npaku: 3\nPeran: tamu\npaku: 3\n[E3] peran tamu tidak boleh ambil\nE1: 1, E2: 1, E3: 2\nKekurangan total: 3\npaku 3\n```" + W3_EN,
         "First line: n. Then n command lines.", "n lines, two summary lines, then the stock list.", "1 ≤ n ≤ 12; 1 ≤ quantity ≤ 9; item names are single lowercase words"),
     ar=("جرد المستودع", "صمّم هرم استثناءات لتطبيق جرد: أساس واحد يحمل **رمز الخطأ** وثلاثة مشتقات لثلاثة أنواع من الفشل.\n\n"
         "- `GalatInventaris` (خطأ الجرد) مشتق من `public runtime_error`: الباني `(const string &kode, const string &pesan)`؛ و `string getKode() const`.\n- `BarangTidakAda` (السلعة غير موجودة) — الرمز `E1` والرسالة `barang <الاسم> tidak ada`.\n- `StokHabis` (نفد المخزون) — الرمز `E2` والرسالة `stok <الاسم> kurang <k>`؛ ويحفظ k مع `int getKurang() const`.\n- `AksesDitolak` (رُفض الوصول) — الرمز `E3` والرسالة `peran <الدور> tidak boleh <الأمر>` (الدور … لا يجوز له …).\n\n"
         "الصنف `Gudang` (مستودع) يحفظ المخزون (`map<string, int>`) ودور المستخدم الحالي (في البداية `tamu` أي ضيف). الأوامر:\n\n- `masuk <الدور>` (دخول) — تغيير الدور (`admin` أو `staf` أو `tamu`)؛ اطبع `Peran: <الدور>`؛\n- `tambah <السلعة> <n>` (إضافة) — لـ `admin` فقط؛ تزيد المخزون (وتُنشأ السلعة إن لم توجد)؛\n- `ambil <السلعة> <n>` (أخذ) — لـ `admin` و `staf`؛ يجب أن توجد السلعة؛ ويجب أن يكفي المخزون — وإلا فـ k = n − المخزون؛\n- `lihat <السلعة>` (نظر) — لكل الأدوار؛ يجب أن توجد السلعة.\n\n"
         "ترتيب الفحص: **حق الوصول** ثم **وجود السلعة** ثم **المخزون**. الأمر الناجح من `tambah` أو `ambil` أو `lihat` يطبع `<السلعة>: <المخزون الآن>`. والفاشل يطبع `[<الرمز>] <e.what()>`.\n\n"
         "التقط `StokHabis` خصوصًا (لجمع `getKurang()`) والبقية عبر `GalatInventaris`. وفي النهاية اطبع `E1: <a>, E2: <b>, E3: <c>` ثم `Kekurangan total: <مجموع k>` (النقص الكلي) ثم كل السلع بالترتيب الأبجدي (`<الاسم> <المخزون>`).\n\n"
         "مثال: `tambah paku 5` و `masuk admin` و `tambah paku 5` و `masuk staf` و `ambil paku 8` و `ambil baut 1` و `ambil paku 2` و `masuk tamu` و `lihat paku` و `ambil paku 1` ←\n\n```\n[E3] peran tamu tidak boleh tambah\nPeran: admin\npaku: 5\nPeran: staf\n[E2] stok paku kurang 3\n[E1] barang baut tidak ada\npaku: 3\nPeran: tamu\npaku: 3\n[E3] peran tamu tidak boleh ambil\nE1: 1, E2: 1, E3: 2\nKekurangan total: 3\npaku 3\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر أوامر.", "n سطرًا وسطرا ملخص ثم قائمة المخزون.", "1 ≤ n ≤ 12؛ 1 ≤ الكمية ≤ 9؛ أسماء السلع كلمات مفردة بحروف صغيرة"))

soal("pesanan-atomik", "sedang", "trimmed",
     "BAHAN = ['gula', 'teh', 'kopi', 'susu', 'beras', 'garam']\nm = r.randint(2, 4)\nada = r.sample(BAHAN, m)\nprint(m)\nfor b in ada:\n    print(b, r.randint(1, 9))\nn = r.randint(3, 5)\nprint(n)\nfor _ in range(n):\n    k = r.randint(1, 4)\n    print(k, *[(r.choice(ada) if r.random() < 0.88 else r.choice(BAHAN)) + ' ' + str(r.randint(1, 4)) for _ in range(k)])\n",
     program(r'''
class GalatPesanan : public runtime_error {
public:
    GalatPesanan(const string &pesan) : runtime_error(pesan) {
    }
};

class Gudang {
private:
    map<string, int> stok;

public:
    void isi(const string &nama, int banyak) {
        stok[nama] = banyak;
    }

    void ambil(const string &nama, int banyak) {
        if (stok.count(nama) == 0) {
            throw GalatPesanan("barang " + nama + " tidak ada");
        }
        if (stok[nama] < banyak) {
            throw GalatPesanan("stok " + nama + " kurang");
        }
        stok[nama] -= banyak;
    }

    void kembalikan(const string &nama, int banyak) {
        stok[nama] += banyak;
    }

    void cetak() const {
        for (const auto &p : stok) {
            cout << p.first << " " << p.second << endl;
        }
    }
};

class Reservasi {
private:
    Gudang &gudang;
    vector<pair<string, int>> diambil;
    bool sah;

public:
    Reservasi(Gudang &g) : gudang(g), sah(false) {
    }

    ~Reservasi() {
        if (sah) {
            return;
        }
        while (!diambil.empty()) {
            pair<string, int> butir = diambil.back();
            diambil.pop_back();
            gudang.kembalikan(butir.first, butir.second);
            cout << "kembali " << butir.first << " " << butir.second << endl;
        }
    }

    void ambil(const string &nama, int banyak) {
        gudang.ambil(nama, banyak);
        diambil.push_back(make_pair(nama, banyak));
        cout << "ambil " << nama << " " << banyak << endl;
    }

    void sahkan() {
        sah = true;
    }
};

void proses(Gudang &gudang, const vector<pair<string, int>> &butir) {
    Reservasi reservasi(gudang);
    for (const auto &b : butir) {
        reservasi.ambil(b.first, b.second);
    }
    reservasi.sahkan();
}''', r'''    int m;
    cin >> m;
    Gudang gudang;
    for (int j = 0; j < m; j++) {
        string nama;
        int banyak;
        cin >> nama >> banyak;
        gudang.isi(nama, banyak);
    }
    int n;
    cin >> n;
    for (int j = 1; j <= n; j++) {
        int k;
        cin >> k;
        vector<pair<string, int>> butir(k);
        for (int t = 0; t < k; t++) {
            cin >> butir[t].first >> butir[t].second;
        }
        try {
            proses(gudang, butir);
            cout << "Pesanan " << j << ": berhasil" << endl;
        } catch (const GalatPesanan &e) {
            cout << "Pesanan " << j << ": batal, " << e.what() << endl;
        }
    }
    gudang.cetak();''', "stdexcept", "string", "map", "vector", "utility"), wajib=W3,
     id=("Pesanan Atomik", "Sebuah pesanan berisi beberapa butir. Barangnya diambil dari gudang satu per satu; bila butir ke-3 gagal, butir ke-1 dan ke-2 yang sudah diambil harus **dikembalikan**. Objek RAII mengerjakannya: ia mencatat apa saja yang sudah diambil, dan destruktornya mengembalikan semuanya — kecuali pesanan sudah disahkan.\n\n"
         "- `GalatPesanan` turunan `public runtime_error` (konstruktor menerima pesan).\n- `Gudang` (stok dalam `map<string, int>`): `void ambil(const string &nama, int banyak)` melempar `GalatPesanan` berpesan `barang <nama> tidak ada` atau `stok <nama> kurang`; `void kembalikan(const string &nama, int banyak)`.\n- `Reservasi` (memegang `Gudang &` dan daftar butir yang sudah diambil):\n  - `void ambil(nama, banyak)` — ambil dari gudang; bila berhasil catat dan cetak `ambil <nama> <banyak>`;\n  - `void sahkan()`;\n  - **destruktor** — bila belum disahkan: kembalikan tiap butir yang tercatat, **dari yang terakhir diambil**, sambil mencetak `kembali <nama> <banyak>`.\n\n"
         "Tulis `void proses(Gudang &gudang, const vector<pair<string, int>> &butir)`: buat `Reservasi` lokal, ambil tiap butir berurutan, lalu `sahkan()`.\n\n"
         "Baca m barang (nama, stok), lalu n pesanan; tiap pesanan satu baris: k lalu k pasang `nama banyak` (nama boleh berulang). Sesudah `proses`, cetak `Pesanan <j>: berhasil` atau `Pesanan <j>: batal, <e.what()>`. Di akhir cetak stok menurut abjad (`<nama> <stok>`).\n\n"
         "Contoh: stok `gula 5`, `teh 3`; pesanan `2 gula 2 teh 1`, `3 gula 1 teh 1 teh 2`, `1 kopi 1` →\n\n```\nambil gula 2\nambil teh 1\nPesanan 1: berhasil\nambil gula 1\nambil teh 1\nkembali teh 1\nkembali gula 1\nPesanan 2: batal, stok teh kurang\nPesanan 3: batal, barang kopi tidak ada\ngula 3\nteh 2\n```" + W3_ID,
         "Baris pertama: m. Lalu m baris `nama stok`. Lalu n dan n baris pesanan.", "Baris-baris seperti contoh, lalu daftar stok.", "2 ≤ m ≤ 4; 1 ≤ n ≤ 5; 1 ≤ k ≤ 4; stok awal 1 sampai 9; banyak 1 sampai 4"),
     en=("Atomic Orders", "An order contains several items. The goods are taken from the warehouse one by one; if the 3rd item fails, the 1st and 2nd that were already taken must be **returned**. An RAII object does it: it records what has been taken, and its destructor returns everything — unless the order has been confirmed.\n\n"
         "- `GalatPesanan` (order error) derived from `public runtime_error` (the constructor takes a message).\n- `Gudang` (warehouse; stock in a `map<string, int>`): `void ambil(const string &nama, int banyak)` (take) throws `GalatPesanan` with the message `barang <name> tidak ada` (no such item) or `stok <name> kurang` (not enough stock); `void kembalikan(const string &nama, int banyak)` (return).\n- `Reservasi` (reservation; holds a `Gudang &` and the list of items already taken):\n  - `void ambil(nama, banyak)` — take from the warehouse; on success record it and print `ambil <name> <quantity>`;\n  - `void sahkan()` (confirm);\n  - **destructor** — if not confirmed: return every recorded item, **starting with the one taken last**, printing `kembali <name> <quantity>` for each.\n\n"
         "Write `void proses(Gudang &gudang, const vector<pair<string, int>> &butir)`: create a local `Reservasi`, take each item in order, then `sahkan()`.\n\n"
         "Read m goods (name, stock), then n orders; each order is one line: k and then k pairs `name quantity` (a name may repeat). After `proses`, print `Pesanan <j>: berhasil` (order j: succeeded) or `Pesanan <j>: batal, <e.what()>` (cancelled). At the end print the stock in alphabetical order (`<name> <stock>`).\n\n"
         "Example: stock `gula 5`, `teh 3`; orders `2 gula 2 teh 1`, `3 gula 1 teh 1 teh 2`, `1 kopi 1` →\n\n```\nambil gula 2\nambil teh 1\nPesanan 1: berhasil\nambil gula 1\nambil teh 1\nkembali teh 1\nkembali gula 1\nPesanan 2: batal, stok teh kurang\nPesanan 3: batal, barang kopi tidak ada\ngula 3\nteh 2\n```" + W3_EN,
         "First line: m. Then m lines `name stock`. Then n and n order lines.", "Lines as in the example, then the stock list.", "2 ≤ m ≤ 4; 1 ≤ n ≤ 5; 1 ≤ k ≤ 4; starting stock 1 to 9; quantity 1 to 4"),
     ar=("طلبات ذرّية", "الطلب يضم عدة بنود. تؤخذ البضائع من المستودع واحدًا واحدًا؛ فإذا فشل البند الثالث وجب **إرجاع** الأول والثاني اللذين أُخذا. كائن RAII يتولى ذلك: يسجّل ما أُخذ، وهادمه يعيد كل شيء — إلا إذا أُكِّد الطلب.\n\n"
         "- `GalatPesanan` (خطأ الطلب) مشتق من `public runtime_error` (الباني يستقبل رسالة).\n- `Gudang` (مستودع؛ المخزون في `map<string, int>`): `void ambil(const string &nama, int banyak)` (أخذ) ترمي `GalatPesanan` برسالة `barang <الاسم> tidak ada` (السلعة غير موجودة) أو `stok <الاسم> kurang` (المخزون لا يكفي)؛ و `void kembalikan(const string &nama, int banyak)` (إرجاع).\n- `Reservasi` (حجز؛ يحمل `Gudang &` وقائمة البنود المأخوذة):\n  - `void ambil(nama, banyak)` — خذ من المستودع؛ وعند النجاح سجّل واطبع `ambil <الاسم> <الكمية>`؛\n  - `void sahkan()` (تأكيد)؛\n  - **الهادم** — إن لم يُؤكَّد: أرجع كل بند مسجَّل **بدءًا بآخر ما أُخذ** واطبع لكلٍّ `kembali <الاسم> <الكمية>`.\n\n"
         "اكتب `void proses(Gudang &gudang, const vector<pair<string, int>> &butir)`: أنشئ `Reservasi` محليًّا وخذ كل بند بالترتيب ثم `sahkan()`.\n\n"
         "اقرأ m سلعة (الاسم، المخزون) ثم n طلبًا؛ كل طلب في سطر: k ثم k زوجًا `الاسم الكمية` (قد يتكرر الاسم). بعد `proses` اطبع `Pesanan <j>: berhasil` (الطلب j: نجح) أو `Pesanan <j>: batal, <e.what()>` (أُلغي). وفي النهاية اطبع المخزون بالترتيب الأبجدي (`<الاسم> <المخزون>`).\n\n"
         "مثال: المخزون `gula 5` و `teh 3`؛ الطلبات `2 gula 2 teh 1` و `3 gula 1 teh 1 teh 2` و `1 kopi 1` ←\n\n```\nambil gula 2\nambil teh 1\nPesanan 1: berhasil\nambil gula 1\nambil teh 1\nkembali teh 1\nkembali gula 1\nPesanan 2: batal, stok teh kurang\nPesanan 3: batal, barang kopi tidak ada\ngula 3\nteh 2\n```" + W3_AR,
         "السطر الأول: m. ثم m سطر `الاسم المخزون`. ثم n و n سطر طلبات.", "أسطر كما في المثال ثم قائمة المخزون.", "2 ≤ m ≤ 4؛ 1 ≤ n ≤ 5؛ 1 ≤ k ≤ 4؛ المخزون الابتدائي من 1 إلى 9؛ الكمية من 1 إلى 4"))

soal("urai-rentang-waktu", "sedang", "trimmed",
     "def teks(a, z):\n    return '%02d:%02d-%02d:%02d' % (a // 60, a % 60, z // 60, z % 60)\n\n\nn = r.randint(3, 7)\nprint(n)\nfor k in range(n):\n    a = r.randint(0, 22 * 60)\n    z = r.randint(a + 1, 24 * 60 - 1)\n    t = teks(a, z)\n    j = [0, 2, 5][k] if i == 0 and k < 3 else ([3, 1, 7][k] if i == 1 and k < 3 else r.randint(0, 8))\n    if j == 2:\n        p = r.randint(0, 10)\n        t = t[:p] + r.choice('x:-.5a') + t[p + 1:]\n    elif j == 3:\n        t = t[:r.randint(1, 10)]\n    elif j == 4:\n        t = t + r.choice('05x')\n    elif j == 5:\n        t = ('%02d' % r.randint(24, 99)) + t[2:] if r.random() < 0.5 else t[:6] + ('%02d' % r.randint(24, 99)) + t[8:]\n    elif j == 6:\n        t = t[:3] + str(r.randint(60, 99)) + t[5:] if r.random() < 0.5 else t[:9] + str(r.randint(60, 99))\n    elif j == 7:\n        t = teks(z, r.choice([a, z]))\n    print(t)\n",
     program(r'''
class GalatUrai : public runtime_error {
public:
    GalatUrai(const string &pesan) : runtime_error(pesan) {
    }
};

class GalatFormat : public GalatUrai {
public:
    GalatFormat(int kolom) : GalatUrai("format salah di kolom " + to_string(kolom)) {
    }
};

class GalatNilai : public GalatUrai {
public:
    GalatNilai(const string &pesan) : GalatUrai(pesan) {
    }
};

int urai(const string &teks) {
    string pola = "dd:dd-dd:dd";
    int panjang = (int) teks.size();
    for (int k = 0; k < 11; k++) {
        if (k >= panjang) {
            throw GalatFormat(k + 1);
        }
        char c = teks[k];
        bool cocok = c == pola[k];
        if (pola[k] == 'd') {
            cocok = c >= '0' && c <= '9';
        }
        if (!cocok) {
            throw GalatFormat(k + 1);
        }
    }
    if (panjang > 11) {
        throw GalatFormat(12);
    }
    int waktu[2];
    for (int b = 0; b < 2; b++) {
        string jam = teks.substr(b * 6, 2);
        string menit = teks.substr(b * 6 + 3, 2);
        if (stoi(jam) > 23) {
            throw GalatNilai("jam " + jam + " tidak sah");
        }
        if (stoi(menit) > 59) {
            throw GalatNilai("menit " + menit + " tidak sah");
        }
        waktu[b] = stoi(jam) * 60 + stoi(menit);
    }
    if (waktu[1] <= waktu[0]) {
        throw GalatNilai("akhir tidak setelah awal");
    }
    return waktu[1] - waktu[0];
}''', r'''    int n;
    cin >> n;
    int total = 0;
    int format = 0;
    int nilai = 0;
    for (int j = 0; j < n; j++) {
        string teks;
        cin >> teks;
        try {
            int durasi = urai(teks);
            cout << teks << ": " << durasi << " menit" << endl;
            total += durasi;
        } catch (const GalatFormat &e) {
            cout << teks << ": " << e.what() << endl;
            format++;
        } catch (const GalatUrai &e) {
            cout << teks << ": " << e.what() << endl;
            nilai++;
        }
    }
    cout << "Total: " << total << " menit, galat format: " << format << ", galat nilai: " << nilai << endl;''', "stdexcept", "string"), wajib=W3,
     id=("Mengurai Rentang Waktu", "Pengurai (*parser*) yang baik tidak hanya berkata \"salah\": exception-nya menyebut **di mana** dan **apa** yang salah. Dua macam galat di sini dipisah menjadi dua class supaya pemanggil bisa membedakannya.\n\n"
         "Sebuah rentang waktu ditulis `JJ:MM-JJ:MM`, tepat 11 karakter: kolom 1, 2, 4, 5, 7, 8, 10, 11 angka; kolom 3 dan 9 titik dua; kolom 6 tanda hubung.\n\n"
         "Hierarki: `GalatUrai` turunan `public runtime_error`; `GalatFormat` turunan `GalatUrai`, konstruktor `GalatFormat(int kolom)`, pesan `format salah di kolom <kolom>`; `GalatNilai` turunan `GalatUrai`, konstruktor menerima pesan.\n\n"
         "Tulis `int urai(const string &teks)` yang mengembalikan lama rentang dalam menit. Pemeriksaan berurutan:\n\n1. **Format** — periksa kolom 1 sampai 11 dari kiri; kolom pertama yang karakternya salah, atau yang tidak ada karena teks terlalu pendek, dilaporkan dengan `GalatFormat`. Bila 11 kolom benar tetapi teks lebih panjang: `GalatFormat(12)`.\n2. **Nilai** — untuk waktu awal lalu waktu akhir: jam lebih dari 23 → `GalatNilai` berpesan `jam <JJ> tidak sah`; menit lebih dari 59 → `menit <MM> tidak sah` (JJ dan MM ditulis dua angka seperti di masukan).\n3. Waktu akhir harus sesudah waktu awal; bila tidak: `akhir tidak setelah awal`.\n\n"
         "Untuk tiap teks cetak `<teks>: <durasi> menit` atau `<teks>: <e.what()>`. Sediakan `catch` untuk `GalatFormat` dan untuk `GalatUrai` supaya bisa menghitung keduanya terpisah. Di akhir cetak `Total: <jumlah durasi> menit, galat format: <a>, galat nilai: <b>`.\n\n"
         "Contoh: `08:30-10:15`, `8:30-10:15`, `08:30-10:1`, `25:00-26:00`, `12:60-13:00`, `10:00-09:59`, `08:30-10:155` →\n\n```\n08:30-10:15: 105 menit\n8:30-10:15: format salah di kolom 2\n08:30-10:1: format salah di kolom 11\n25:00-26:00: jam 25 tidak sah\n12:60-13:00: menit 60 tidak sah\n10:00-09:59: akhir tidak setelah awal\n08:30-10:155: format salah di kolom 12\nTotal: 105 menit, galat format: 3, galat nilai: 3\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris, masing-masing satu teks tanpa spasi.", "n baris, lalu satu baris ringkasan.", "1 ≤ n ≤ 7; tiap teks 1 sampai 12 karakter, terdiri atas angka, huruf kecil, `:`, `-`, atau `.`"),
     en=("Parsing a Time Range", "A good parser does not just say \"wrong\": its exception says **where** and **what** is wrong. The two kinds of error here are separated into two classes so that the caller can tell them apart.\n\n"
         "A time range is written `HH:MM-HH:MM`, exactly 11 characters: columns 1, 2, 4, 5, 7, 8, 10, 11 are digits; columns 3 and 9 are colons; column 6 is a hyphen.\n\n"
         "The hierarchy: `GalatUrai` (parse error) derived from `public runtime_error`; `GalatFormat` derived from `GalatUrai`, constructor `GalatFormat(int kolom)`, message `format salah di kolom <column>` (wrong format at column …); `GalatNilai` (value error) derived from `GalatUrai`, the constructor takes a message.\n\n"
         "Write `int urai(const string &teks)` (parse) that returns the length of the range in minutes. The checks, in order:\n\n1. **Format** — check columns 1 to 11 from the left; the first column whose character is wrong, or that is missing because the text is too short, is reported with `GalatFormat`. If the 11 columns are right but the text is longer: `GalatFormat(12)`.\n2. **Values** — for the start time and then the end time: an hour above 23 → `GalatNilai` with the message `jam <HH> tidak sah` (hour not valid); a minute above 59 → `menit <MM> tidak sah` (HH and MM written with two digits as in the input).\n3. The end time must be after the start time; if not: `akhir tidak setelah awal` (end is not after start).\n\n"
         "For each text print `<text>: <duration> menit` or `<text>: <e.what()>`. Provide a `catch` for `GalatFormat` and one for `GalatUrai` so that you can count the two separately. At the end print `Total: <sum of durations> menit, galat format: <a>, galat nilai: <b>`.\n\n"
         "Example: `08:30-10:15`, `8:30-10:15`, `08:30-10:1`, `25:00-26:00`, `12:60-13:00`, `10:00-09:59`, `08:30-10:155` →\n\n```\n08:30-10:15: 105 menit\n8:30-10:15: format salah di kolom 2\n08:30-10:1: format salah di kolom 11\n25:00-26:00: jam 25 tidak sah\n12:60-13:00: menit 60 tidak sah\n10:00-09:59: akhir tidak setelah awal\n08:30-10:155: format salah di kolom 12\nTotal: 105 menit, galat format: 3, galat nilai: 3\n```" + W3_EN,
         "First line: n. Then n lines, each one text without spaces.", "n lines, then one summary line.", "1 ≤ n ≤ 7; each text has 1 to 12 characters, made of digits, lowercase letters, `:`, `-` or `.`"),
     ar=("تحليل مدى زمني", "المحلِّل (*parser*) الجيد لا يكتفي بقول «خطأ»: استثناؤه يذكر **أين** الخطأ و**ما** هو. ونوعا الخطأ هنا مفصولان في صنفين ليتمكن المستدعي من التمييز بينهما.\n\n"
         "يُكتب المدى الزمني `JJ:MM-JJ:MM` في 11 محرفًا بالضبط: الأعمدة 1 و 2 و 4 و 5 و 7 و 8 و 10 و 11 أرقام؛ والعمودان 3 و 9 نقطتان رأسيتان؛ والعمود 6 شرطة.\n\n"
         "الهرم: `GalatUrai` (خطأ التحليل) مشتق من `public runtime_error`؛ و `GalatFormat` مشتق من `GalatUrai` وبانيه `GalatFormat(int kolom)` ورسالته `format salah di kolom <العمود>` (صيغة خاطئة في العمود …)؛ و `GalatNilai` (خطأ القيمة) مشتق من `GalatUrai` وبانيه يستقبل رسالة.\n\n"
         "اكتب `int urai(const string &teks)` (تحليل) تُرجع طول المدى بالدقائق. الفحوص بالترتيب:\n\n1. **الصيغة** — افحص الأعمدة من 1 إلى 11 من اليسار؛ أول عمود محرفه خاطئ، أو مفقود لأن النص قصير، يُبلَّغ عنه بـ `GalatFormat`. وإذا صحّت الأعمدة الأحد عشر لكن النص أطول: `GalatFormat(12)`.\n2. **القيم** — لوقت البداية ثم وقت النهاية: الساعة فوق 23 ← `GalatNilai` برسالة `jam <JJ> tidak sah` (الساعة غير صالحة)؛ والدقيقة فوق 59 ← `menit <MM> tidak sah` (تُكتب JJ و MM برقمين كما في المدخل).\n3. يجب أن يكون وقت النهاية بعد وقت البداية؛ وإلا: `akhir tidak setelah awal` (النهاية ليست بعد البداية).\n\n"
         "لكل نص اطبع `<النص>: <المدة> menit` أو `<النص>: <e.what()>`. ووفّر `catch` لـ `GalatFormat` وأخرى لـ `GalatUrai` لتعدّ النوعين منفصلين. وفي النهاية اطبع `Total: <مجموع المدد> menit, galat format: <a>, galat nilai: <b>`.\n\n"
         "مثال: `08:30-10:15` و `8:30-10:15` و `08:30-10:1` و `25:00-26:00` و `12:60-13:00` و `10:00-09:59` و `08:30-10:155` ←\n\n```\n08:30-10:15: 105 menit\n8:30-10:15: format salah di kolom 2\n08:30-10:1: format salah di kolom 11\n25:00-26:00: jam 25 tidak sah\n12:60-13:00: menit 60 tidak sah\n10:00-09:59: akhir tidak setelah awal\n08:30-10:155: format salah di kolom 12\nTotal: 105 menit, galat format: 3, galat nilai: 3\n```" + W3_AR,
         "السطر الأول: n. ثم n سطرًا في كلٍّ منها نص واحد بلا مسافات.", "n سطرًا ثم سطر ملخص.", "1 ≤ n ≤ 7؛ كل نص من 1 إلى 12 محرفًا من الأرقام والحروف الصغيرة و `:` و `-` و `.`"))

soal("dua-jaminan", "sedang", "trimmed",
     "n = r.randint(3, 5)\nprint(n)\nfor k in range(n):\n    mode = ['longgar', 'ketat'][(i + k) % 2] if k < 2 else r.choice(['longgar', 'ketat'])\n    butir = []\n    for _ in range(r.randint(1, 3)):\n        m = r.randint(0, 22)\n        s = min(24, m + r.randint(1, 4)) if r.random() < 0.9 else r.randint(0, m)\n        butir += [m, s]\n    print(mode, len(butir) // 2, *butir)\n",
     program(r'''
class GalatJadwal : public runtime_error {
public:
    GalatJadwal(const string &pesan) : runtime_error(pesan) {
    }
};

class Jadwal {
private:
    map<int, int> rentang;

public:
    void tambah(int m, int s) {
        string ini = to_string(m) + "-" + to_string(s);
        if (m >= s) {
            throw GalatJadwal("rentang " + ini + " tidak sah");
        }
        for (const auto &p : rentang) {
            if (m < p.second && p.first < s) {
                throw GalatJadwal(ini + " bentrok dengan " + to_string(p.first) + "-" + to_string(p.second));
            }
        }
        rentang[m] = s;
    }

    void tambahSemua(const vector<pair<int, int>> &butir, bool ketat) {
        if (ketat) {
            Jadwal salinan(*this);
            for (const auto &b : butir) {
                salinan.tambah(b.first, b.second);
            }
            rentang.swap(salinan.rentang);
        } else {
            for (const auto &b : butir) {
                tambah(b.first, b.second);
            }
        }
    }

    string teks() const {
        if (rentang.empty()) {
            return " kosong";
        }
        string hasil;
        for (const auto &p : rentang) {
            hasil += " " + to_string(p.first) + "-" + to_string(p.second);
        }
        return hasil;
    }
};''', r'''    int n;
    cin >> n;
    Jadwal jadwal;
    for (int j = 1; j <= n; j++) {
        string mode;
        int k;
        cin >> mode >> k;
        vector<pair<int, int>> butir(k);
        for (int t = 0; t < k; t++) {
            cin >> butir[t].first >> butir[t].second;
        }
        try {
            jadwal.tambahSemua(butir, mode == "ketat");
            cout << "Kelompok " << j << " (" << mode << "): masuk " << k << endl;
        } catch (const GalatJadwal &e) {
            cout << "Kelompok " << j << " (" << mode << "): gagal, " << e.what() << endl;
        }
        cout << "Jadwal:" << jadwal.teks() << endl;
    }''', "stdexcept", "string", "map", "vector", "utility"), wajib=W3,
     id=("Dua Jaminan", "Ketika sebuah operasi gagal di tengah, ada dua tingkat janji yang bisa diberikan sebuah class:\n\n- **jaminan dasar** — objek tetap sah dan tidak ada yang bocor, tetapi sebagian pekerjaan mungkin sudah telanjur terjadi;\n- **jaminan kuat** — objek persis seperti sebelum operasi dimulai.\n\n"
         "Class `Jadwal` menyimpan rentang waktu `[mulai, selesai)` dalam jam yang tidak boleh saling bentrok (misalnya di `map<int, int>`: mulai → selesai).\n\n"
         "- `GalatJadwal` turunan `public runtime_error` (konstruktor menerima pesan).\n- `void tambah(int m, int s)`: bila m ≥ s lempar `GalatJadwal` berpesan `rentang <m>-<s> tidak sah`. Bila bentrok dengan rentang yang sudah ada (a-b bentrok bila m < b dan a < s), pesannya `<m>-<s> bentrok dengan <a>-<b>`, dengan a-b rentang bentrok yang **mulainya paling awal**. Selain itu simpan.\n- `void tambahSemua(const vector<pair<int, int>> &butir, bool ketat)`:\n  - `ketat == false` (jaminan dasar): panggil `tambah` untuk tiap butir berurutan; exception dibiarkan lewat — butir sebelumnya **tetap masuk**;\n  - `ketat == true` (jaminan kuat): kerjakan pada **salinan** jadwal; bila semua berhasil, tukar isinya dengan salinan itu.\n\n"
         "Baca n kelompok, tiap kelompok satu baris: mode (`longgar` atau `ketat`), k, lalu k pasang `mulai selesai`. Cetak `Kelompok <j> (<mode>): masuk <k>` atau `Kelompok <j> (<mode>): gagal, <e.what()>`; lalu **selalu** cetak `Jadwal: <rentang-rentang menurut jam mulai>` (atau `Jadwal: kosong`).\n\n"
         "Contoh: `longgar 2 8 10 13 15`; `ketat 2 10 12 9 11`; `longgar 2 10 12 9 11`; `ketat 1 16 16` →\n\n```\nKelompok 1 (longgar): masuk 2\nJadwal: 8-10 13-15\nKelompok 2 (ketat): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 13-15\nKelompok 3 (longgar): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 10-12 13-15\nKelompok 4 (ketat): gagal, rentang 16-16 tidak sah\nJadwal: 8-10 10-12 13-15\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris kelompok.", "Dua baris untuk tiap kelompok.", "1 ≤ n ≤ 5; 1 ≤ k ≤ 3; 0 ≤ mulai, selesai ≤ 24"),
     en=("Two Guarantees", "When an operation fails half-way, there are two levels of promise a class can make:\n\n- the **basic guarantee** — the object stays valid and nothing leaks, but part of the work may already have happened;\n- the **strong guarantee** — the object is exactly as it was before the operation began.\n\n"
         "The class `Jadwal` (schedule) stores time ranges `[start, end)` in hours that must not overlap (for instance in a `map<int, int>`: start → end).\n\n"
         "- `GalatJadwal` derived from `public runtime_error` (the constructor takes a message).\n- `void tambah(int m, int s)` (add): when m ≥ s throw `GalatJadwal` with the message `rentang <m>-<s> tidak sah` (range not valid). When it overlaps an existing range (a-b overlaps when m < b and a < s), the message is `<m>-<s> bentrok dengan <a>-<b>` (clashes with), where a-b is the overlapping range that **starts earliest**. Otherwise store it.\n- `void tambahSemua(const vector<pair<int, int>> &butir, bool ketat)` (add all; items, strict):\n  - `ketat == false` (basic guarantee): call `tambah` for each item in order; an exception is simply let through — the earlier items **stay in**;\n  - `ketat == true` (strong guarantee): work on a **copy** of the schedule; if everything succeeds, swap the contents with that copy.\n\n"
         "Read n groups, each on one line: the mode (`longgar`, loose, or `ketat`, strict), k, then k pairs `start end`. Print `Kelompok <j> (<mode>): masuk <k>` (group j: k inserted) or `Kelompok <j> (<mode>): gagal, <e.what()>` (failed); then **always** print `Jadwal: <the ranges ordered by start hour>` (or `Jadwal: kosong`, empty).\n\n"
         "Example: `longgar 2 8 10 13 15`; `ketat 2 10 12 9 11`; `longgar 2 10 12 9 11`; `ketat 1 16 16` →\n\n```\nKelompok 1 (longgar): masuk 2\nJadwal: 8-10 13-15\nKelompok 2 (ketat): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 13-15\nKelompok 3 (longgar): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 10-12 13-15\nKelompok 4 (ketat): gagal, rentang 16-16 tidak sah\nJadwal: 8-10 10-12 13-15\n```" + W3_EN,
         "First line: n. Then n group lines.", "Two lines for each group.", "1 ≤ n ≤ 5; 1 ≤ k ≤ 3; 0 ≤ start, end ≤ 24"),
     ar=("ضمانان", "حين تفشل عملية في منتصفها، هناك مستويان من الوعد يمكن أن يقدّمهما الصنف:\n\n- **الضمان الأساسي** — يبقى الكائن صالحًا ولا يتسرب شيء، لكن جزءًا من العمل قد يكون وقع فعلًا؛\n- **الضمان القوي** — الكائن تمامًا كما كان قبل بدء العملية.\n\n"
         "الصنف `Jadwal` (جدول) يحفظ مُدَدًا زمنية `[البداية, النهاية)` بالساعات لا يجوز أن تتعارض (مثلًا في `map<int, int>`: البداية ← النهاية).\n\n"
         "- `GalatJadwal` مشتق من `public runtime_error` (الباني يستقبل رسالة).\n- `void tambah(int m, int s)` (إضافة): إذا كان m ≥ s فارمِ `GalatJadwal` برسالة `rentang <m>-<s> tidak sah` (المدة غير صالحة). وإذا تعارضت مع مدة موجودة (a-b تتعارض إذا كان m < b و a < s) فالرسالة `<m>-<s> bentrok dengan <a>-<b>` (تتعارض مع) حيث a-b هي المدة المتعارضة **الأبكر بدايةً**. وإلا فاحفظها.\n- `void tambahSemua(const vector<pair<int, int>> &butir, bool ketat)` (أضف الكل؛ البنود، صارم):\n  - `ketat == false` (الضمان الأساسي): استدعِ `tambah` لكل بند بالترتيب؛ ويُترك الاستثناء يمر — والبنود السابقة **تبقى**؛\n  - `ketat == true` (الضمان القوي): اعمل على **نسخة** من الجدول؛ فإذا نجح الكل فبدِّل المحتوى بتلك النسخة.\n\n"
         "اقرأ n مجموعة، كلٌّ في سطر: النمط (`longgar` أي متساهل أو `ketat` أي صارم) ثم k ثم k زوجًا `البداية النهاية`. اطبع `Kelompok <j> (<النمط>): masuk <k>` (المجموعة j: دخل k) أو `Kelompok <j> (<النمط>): gagal, <e.what()>` (فشلت)؛ ثم اطبع **دائمًا** `Jadwal: <المدد مرتبة بساعة البداية>` (أو `Jadwal: kosong` أي فارغ).\n\n"
         "مثال: `longgar 2 8 10 13 15`؛ `ketat 2 10 12 9 11`؛ `longgar 2 10 12 9 11`؛ `ketat 1 16 16` ←\n\n```\nKelompok 1 (longgar): masuk 2\nJadwal: 8-10 13-15\nKelompok 2 (ketat): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 13-15\nKelompok 3 (longgar): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 10-12 13-15\nKelompok 4 (ketat): gagal, rentang 16-16 tidak sah\nJadwal: 8-10 10-12 13-15\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر مجموعات.", "سطران لكل مجموعة.", "1 ≤ n ≤ 5؛ 1 ≤ k ≤ 3؛ 0 ≤ البداية، النهاية ≤ 24"))

# ================================== SULIT (4) =================================

soal("bank-paket-transaksi", "sulit", "trimmed",
     NAMA + "ORANG = NAMA[:5]\n\n\ndef perintah():\n    j = r.choice(['buka', 'setor', 'tarik', 'tarik', 'transfer', 'transfer'])\n    if j == 'buka':\n        return 'buka %s %d' % (r.choice(ORANG), r.randint(0, 20) * 10)\n    if j == 'transfer':\n        a, b = r.sample(ORANG, 2)\n        return 'transfer %s %s %d' % (a, b, r.randint(1, 15) * 10)\n    return '%s %s %d' % (j, r.choice(ORANG), r.randint(1, 15) * 10)\n\n\nn = r.randint(5, 9)\nprint(n)\nawal = r.sample(ORANG, 2)\nfor k in range(n):\n    if k < 2:\n        print('buka', awal[k], r.randint(5, 20) * 10)\n    elif r.random() < 0.35 or (i < 2 and k == 2):\n        isi = r.randint(2, 4)\n        print('paket', isi)\n        for _ in range(isi):\n            print(perintah())\n    else:\n        print(perintah())\n",
     program(r'''
class GalatBank : public runtime_error {
private:
    int kode;

public:
    GalatBank(int k, const string &pesan) : runtime_error(pesan), kode(k) {
    }

    int getKode() const {
        return kode;
    }
};

class RekeningTidakAda : public GalatBank {
public:
    RekeningTidakAda(const string &nama) : GalatBank(1, "rekening " + nama + " tidak ada") {
    }
};

class RekeningGanda : public GalatBank {
public:
    RekeningGanda(const string &nama) : GalatBank(2, "rekening " + nama + " sudah ada") {
    }
};

class SaldoKurang : public GalatBank {
public:
    SaldoKurang(const string &nama, int kurang)
        : GalatBank(3, "saldo " + nama + " kurang " + to_string(kurang)) {
    }
};

class Bank {
private:
    map<string, int> saldo;

public:
    void buka(const string &nama, int awal) {
        if (saldo.count(nama) > 0) {
            throw RekeningGanda(nama);
        }
        saldo[nama] = awal;
    }

    void setor(const string &nama, int jumlah) {
        if (saldo.count(nama) == 0) {
            throw RekeningTidakAda(nama);
        }
        saldo[nama] += jumlah;
    }

    void tarik(const string &nama, int jumlah) {
        if (saldo.count(nama) == 0) {
            throw RekeningTidakAda(nama);
        }
        if (saldo[nama] < jumlah) {
            throw SaldoKurang(nama, jumlah - saldo[nama]);
        }
        saldo[nama] -= jumlah;
    }

    void transfer(const string &dari, const string &ke, int jumlah) {
        tarik(dari, jumlah);
        try {
            setor(ke, jumlah);
        } catch (const GalatBank &) {
            saldo[dari] += jumlah;
            throw;
        }
    }

    void tukar(Bank &lain) noexcept {
        saldo.swap(lain.saldo);
    }

    void cetak() const {
        int total = 0;
        for (const auto &p : saldo) {
            cout << p.first << " " << p.second << endl;
            total += p.second;
        }
        cout << "Total: " << total << endl;
    }
};

struct Perintah {
    string jenis;
    string a;
    string b;
    int jumlah;
};

Perintah baca() {
    Perintah p;
    p.jumlah = 0;
    cin >> p.jenis;
    if (p.jenis == "paket") {
        cin >> p.jumlah;
    } else if (p.jenis == "transfer") {
        cin >> p.a >> p.b >> p.jumlah;
    } else {
        cin >> p.a >> p.jumlah;
    }
    return p;
}

void jalankan(Bank &bank, const Perintah &p) {
    if (p.jenis == "buka") {
        bank.buka(p.a, p.jumlah);
    } else if (p.jenis == "setor") {
        bank.setor(p.a, p.jumlah);
    } else if (p.jenis == "tarik") {
        bank.tarik(p.a, p.jumlah);
    } else {
        bank.transfer(p.a, p.b, p.jumlah);
    }
}''', r'''    int n;
    cin >> n;
    Bank bank;
    int hitung[4] = {0, 0, 0, 0};
    for (int j = 0; j < n; j++) {
        Perintah p = baca();
        if (p.jenis == "paket") {
            vector<Perintah> isi;
            for (int k = 0; k < p.jumlah; k++) {
                isi.push_back(baca());
            }
            Bank salinan = bank;
            size_t ke = 0;
            try {
                for (ke = 0; ke < isi.size(); ke++) {
                    jalankan(salinan, isi[ke]);
                }
                bank.tukar(salinan);
                cout << "Paket: berhasil (" << isi.size() << " perintah)" << endl;
            } catch (const GalatBank &e) {
                cout << "Paket: batal di perintah " << ke + 1 << " [E" << e.getKode() << "]: " << e.what() << endl;
                hitung[e.getKode()]++;
            }
        } else {
            try {
                jalankan(bank, p);
                cout << "Berhasil" << endl;
            } catch (const GalatBank &e) {
                cout << "Gagal [E" << e.getKode() << "]: " << e.what() << endl;
                hitung[e.getKode()]++;
            }
        }
    }
    bank.cetak();
    cout << "E1: " << hitung[1] << ", E2: " << hitung[2] << ", E3: " << hitung[3] << endl;''', "stdexcept", "string", "map", "vector"), wajib=W3,
     id=("Bank dengan Paket Transaksi", "Sebuah bank kecil menerima perintah satu per satu, dan juga **paket**: beberapa perintah yang harus berlaku **semuanya atau tidak sama sekali**.\n\n"
         "**Exception.** `GalatBank` turunan `public runtime_error`, konstruktor `(int kode, const string &pesan)`, `int getKode() const`. Turunannya:\n\n- `RekeningTidakAda` — kode 1, pesan `rekening <nama> tidak ada`;\n- `RekeningGanda` — kode 2, pesan `rekening <nama> sudah ada`;\n- `SaldoKurang` — kode 3, pesan `saldo <nama> kurang <k>` (k = jumlah − saldo).\n\n"
         "**Class `Bank`** (saldo dalam `map<string, int>`):\n\n- `buka <nama> <saldo>` — `RekeningGanda` bila sudah ada;\n- `setor <nama> <jumlah>` — `RekeningTidakAda` bila tidak ada;\n- `tarik <nama> <jumlah>` — `RekeningTidakAda`, lalu `SaldoKurang`;\n- `transfer <dari> <ke> <jumlah>` — `tarik(dari)` **lalu** `setor(ke)`; bila `setor` gagal, uang `dari` dikembalikan dan exception dilempar ulang (`throw;`);\n- `void tukar(Bank &lain) noexcept` — menukar isi dua bank.\n\n"
         "**Masukan.** n perintah tingkat atas. Sebuah perintah bisa berupa salah satu dari empat di atas, atau `paket <k>` yang diikuti k baris perintah (bukan paket).\n\n"
         "**Perintah tunggal:** cetak `Berhasil`, atau `Gagal [E<kode>]: <e.what()>`.\n\n"
         "**Paket:** baca dulu k perintahnya. Jalankan berurutan pada **salinan** bank. Bila semuanya berhasil, tukar bank dengan salinannya dan cetak `Paket: berhasil (<k> perintah)`. Bila perintah ke-i melempar, hentikan paket, buang salinannya (bank **tidak berubah**), dan cetak `Paket: batal di perintah <i> [E<kode>]: <e.what()>`.\n\n"
         "Di akhir cetak semua rekening menurut abjad (`<nama> <saldo>`), `Total: <jumlah saldo>`, lalu `E1: <a>, E2: <b>, E3: <c>` — banyak galat tiap kode, termasuk yang membatalkan paket.\n\n"
         "Contoh:\n\n```\n7\nbuka andi 100\nbuka andi 50\nbuka budi 20\ntransfer budi andi 50\npaket 3\nsetor budi 100\ntransfer andi citra 30\ntarik budi 10\npaket 2\nbuka citra 0\ntransfer andi citra 30\ntarik citra 40\n```\n\n→\n\n```\nBerhasil\nGagal [E2]: rekening andi sudah ada\nBerhasil\nGagal [E3]: saldo budi kurang 30\nPaket: batal di perintah 2 [E1]: rekening citra tidak ada\nPaket: berhasil (2 perintah)\nGagal [E3]: saldo citra kurang 10\nandi 70\nbudi 20\ncitra 30\nTotal: 120\nE1: 1, E2: 1, E3: 2\n```" + W3_ID,
         "Baris pertama: n. Lalu perintah-perintahnya; `paket <k>` diikuti k baris.", "Satu baris tiap perintah tingkat atas, lalu daftar rekening, total, dan hitungan galat.", "1 ≤ n ≤ 9; 2 ≤ k ≤ 4; 0 ≤ saldo awal ≤ 200; 10 ≤ jumlah ≤ 150; pada `transfer`, `dari` dan `ke` berbeda"),
     en=("A Bank with Transaction Packages", "A small bank accepts commands one at a time, and also **packages**: several commands that must take effect **all or not at all**.\n\n"
         "**Exceptions.** `GalatBank` derived from `public runtime_error`, constructor `(int kode, const string &pesan)`, `int getKode() const`. Its derived classes:\n\n- `RekeningTidakAda` (no such account) — code 1, message `rekening <name> tidak ada`;\n- `RekeningGanda` (duplicate account) — code 2, message `rekening <name> sudah ada`;\n- `SaldoKurang` (insufficient balance) — code 3, message `saldo <name> kurang <k>` (k = amount − balance).\n\n"
         "**The class `Bank`** (balances in a `map<string, int>`):\n\n- `buka <name> <balance>` (open) — `RekeningGanda` if it already exists;\n- `setor <name> <amount>` (deposit) — `RekeningTidakAda` if absent;\n- `tarik <name> <amount>` (withdraw) — `RekeningTidakAda`, then `SaldoKurang`;\n- `transfer <from> <to> <amount>` — `tarik(from)` **then** `setor(to)`; if `setor` fails, the money of `from` is given back and the exception is rethrown (`throw;`);\n- `void tukar(Bank &lain) noexcept` — swaps the contents of two banks.\n\n"
         "**Input.** n top-level commands. A command is one of the four above, or `paket <k>` followed by k command lines (not packages).\n\n"
         "**A single command:** print `Berhasil` (succeeded), or `Gagal [E<code>]: <e.what()>` (failed).\n\n"
         "**A package:** first read its k commands. Run them in order on a **copy** of the bank. If all succeed, swap the bank with the copy and print `Paket: berhasil (<k> perintah)`. If command number i throws, stop the package, discard the copy (the bank is **unchanged**), and print `Paket: batal di perintah <i> [E<code>]: <e.what()>` (cancelled at command i).\n\n"
         "At the end print all accounts in alphabetical order (`<name> <balance>`), `Total: <sum of balances>`, then `E1: <a>, E2: <b>, E3: <c>` — the number of errors of each code, including those that cancelled a package.\n\n"
         "Example:\n\n```\n7\nbuka andi 100\nbuka andi 50\nbuka budi 20\ntransfer budi andi 50\npaket 3\nsetor budi 100\ntransfer andi citra 30\ntarik budi 10\npaket 2\nbuka citra 0\ntransfer andi citra 30\ntarik citra 40\n```\n\n→\n\n```\nBerhasil\nGagal [E2]: rekening andi sudah ada\nBerhasil\nGagal [E3]: saldo budi kurang 30\nPaket: batal di perintah 2 [E1]: rekening citra tidak ada\nPaket: berhasil (2 perintah)\nGagal [E3]: saldo citra kurang 10\nandi 70\nbudi 20\ncitra 30\nTotal: 120\nE1: 1, E2: 1, E3: 2\n```" + W3_EN,
         "First line: n. Then the commands; `paket <k>` is followed by k lines.", "One line per top-level command, then the account list, the total and the error counts.", "1 ≤ n ≤ 9; 2 ≤ k ≤ 4; 0 ≤ starting balance ≤ 200; 10 ≤ amount ≤ 150; in `transfer`, `from` and `to` differ"),
     ar=("بنك بحزم المعاملات", "بنك صغير يقبل الأوامر واحدًا واحدًا، ويقبل أيضًا **حزمًا**: عدة أوامر يجب أن تسري **كلها أو لا يسري منها شيء**.\n\n"
         "**الاستثناءات.** `GalatBank` مشتق من `public runtime_error`، بانيه `(int kode, const string &pesan)`، و `int getKode() const`. ومشتقاته:\n\n- `RekeningTidakAda` (الحساب غير موجود) — الرمز 1 والرسالة `rekening <الاسم> tidak ada`؛\n- `RekeningGanda` (حساب مكرر) — الرمز 2 والرسالة `rekening <الاسم> sudah ada`؛\n- `SaldoKurang` (الرصيد لا يكفي) — الرمز 3 والرسالة `saldo <الاسم> kurang <k>` (k = المبلغ − الرصيد).\n\n"
         "**الصنف `Bank`** (الأرصدة في `map<string, int>`):\n\n- `buka <الاسم> <الرصيد>` (فتح) — `RekeningGanda` إن كان موجودًا؛\n- `setor <الاسم> <المبلغ>` (إيداع) — `RekeningTidakAda` إن لم يوجد؛\n- `tarik <الاسم> <المبلغ>` (سحب) — `RekeningTidakAda` ثم `SaldoKurang`؛\n- `transfer <من> <إلى> <المبلغ>` — `tarik(من)` **ثم** `setor(إلى)`؛ وإذا فشلت `setor` أُعيد مال `من` وأُعيد رمي الاستثناء (`throw;`)؛\n- `void tukar(Bank &lain) noexcept` — تبدّل محتوى بنكين.\n\n"
         "**المدخل.** n أمرًا من المستوى الأعلى. الأمر أحد الأربعة السابقة، أو `paket <k>` يليه k سطر أوامر (ليست حزمًا).\n\n"
         "**الأمر المفرد:** اطبع `Berhasil` (نجح) أو `Gagal [E<الرمز>]: <e.what()>` (فشل).\n\n"
         "**الحزمة:** اقرأ أوامرها الـ k أولًا. نفّذها بالترتيب على **نسخة** من البنك. إذا نجحت كلها فبدِّل البنك بالنسخة واطبع `Paket: berhasil (<k> perintah)`. وإذا رمى الأمر رقم i فأوقف الحزمة وأهمل النسخة (البنك **لا يتغير**) واطبع `Paket: batal di perintah <i> [E<الرمز>]: <e.what()>` (أُلغيت عند الأمر i).\n\n"
         "وفي النهاية اطبع كل الحسابات بالترتيب الأبجدي (`<الاسم> <الرصيد>`) ثم `Total: <مجموع الأرصدة>` ثم `E1: <a>, E2: <b>, E3: <c>` — عدد أخطاء كل رمز، ومنها ما ألغى حزمة.\n\n"
         "مثال:\n\n```\n7\nbuka andi 100\nbuka andi 50\nbuka budi 20\ntransfer budi andi 50\npaket 3\nsetor budi 100\ntransfer andi citra 30\ntarik budi 10\npaket 2\nbuka citra 0\ntransfer andi citra 30\ntarik citra 40\n```\n\n←\n\n```\nBerhasil\nGagal [E2]: rekening andi sudah ada\nBerhasil\nGagal [E3]: saldo budi kurang 30\nPaket: batal di perintah 2 [E1]: rekening citra tidak ada\nPaket: berhasil (2 perintah)\nGagal [E3]: saldo citra kurang 10\nandi 70\nbudi 20\ncitra 30\nTotal: 120\nE1: 1, E2: 1, E3: 2\n```" + W3_AR,
         "السطر الأول: n. ثم الأوامر؛ و `paket <k>` يليه k سطرًا.", "سطر لكل أمر من المستوى الأعلى ثم قائمة الحسابات والمجموع وعدّ الأخطاء.", "1 ≤ n ≤ 9؛ 2 ≤ k ≤ 4؛ 0 ≤ الرصيد الابتدائي ≤ 200؛ 10 ≤ المبلغ ≤ 150؛ وفي `transfer` يختلف `dari` عن `ke`"))

soal("evaluator-ekspresi", "sulit", "trimmed",
     "def buat(d):\n    if d == 0 or r.random() < 0.3:\n        return str(r.randint(0, 20) if r.random() < 0.8 else r.randint(21, 99))\n    s = buat(d - 1) + r.choice('+-*/') + buat(d - 1)\n    return '(' + s + ')' if r.random() < 0.4 else s\n\n\nn = r.randint(3, 7)\nprint(n)\nfor k in range(n):\n    t = buat(r.randint(1, 3))\n    j = r.randint(0, 9)\n    if i < 2 and k < 2:\n        j = [[0, 5], [6, 9]][i][k]\n    if j >= 5 and len(t) >= 2:\n        p = r.randint(0, len(t) - 1)\n        if j == 5:\n            t = t[:p] + t[p + 1:]\n        elif j == 6:\n            t = t[:p] + r.choice('+*)(/x-') + t[p:]\n        elif j == 7:\n            t = t[:p] + r.choice('+*)(/x-') + t[p + 1:]\n        elif j == 8:\n            t = t[:max(1, p)]\n        else:\n            t = t + '/0'\n    print(t)\n",
     program(r'''
class GalatEkspresi : public runtime_error {
private:
    int kolom;

public:
    GalatEkspresi(int k, const string &pesan) : runtime_error(pesan), kolom(k) {
    }

    int getKolom() const {
        return kolom;
    }
};

class GalatSintaks : public GalatEkspresi {
public:
    GalatSintaks(int k, const string &pesan) : GalatEkspresi(k, pesan) {
    }
};

class GalatHitung : public GalatEkspresi {
public:
    GalatHitung(int k) : GalatEkspresi(k, "pembagian dengan nol") {
    }
};

class Simpul {
public:
    virtual ~Simpul() {
    }

    virtual long long nilai() const = 0;
};

class Angka : public Simpul {
private:
    long long isi;

public:
    Angka(long long v) : isi(v) {
    }

    long long nilai() const override {
        return isi;
    }
};

class Operasi : public Simpul {
private:
    char op;
    int kolom;
    unique_ptr<Simpul> kiri;
    unique_ptr<Simpul> kanan;

public:
    Operasi(char o, int k, unique_ptr<Simpul> a, unique_ptr<Simpul> b)
        : op(o), kolom(k), kiri(move(a)), kanan(move(b)) {
    }

    long long nilai() const override {
        long long a = kiri->nilai();
        long long b = kanan->nilai();
        if (op == '+') {
            return a + b;
        }
        if (op == '-') {
            return a - b;
        }
        if (op == '*') {
            return a * b;
        }
        if (b == 0) {
            throw GalatHitung(kolom);
        }
        return a / b;
    }
};

class Pengurai {
private:
    string teks;
    size_t pos;

    void gagal() const {
        if (pos >= teks.size()) {
            throw GalatSintaks((int) pos + 1, "ekspresi terputus");
        }
        throw GalatSintaks((int) pos + 1, "karakter tak terduga");
    }

    bool lihat(char c) const {
        return pos < teks.size() && teks[pos] == c;
    }

    bool lihatAngka() const {
        return pos < teks.size() && teks[pos] >= '0' && teks[pos] <= '9';
    }

    unique_ptr<Simpul> faktor() {
        if (lihat('(')) {
            pos++;
            unique_ptr<Simpul> dalam = ekspresi();
            if (!lihat(')')) {
                gagal();
            }
            pos++;
            return dalam;
        }
        if (!lihatAngka()) {
            gagal();
        }
        long long v = 0;
        while (lihatAngka()) {
            v = v * 10 + (teks[pos] - '0');
            pos++;
        }
        return make_unique<Angka>(v);
    }

    unique_ptr<Simpul> suku() {
        unique_ptr<Simpul> kiri = faktor();
        while (lihat('*') || lihat('/')) {
            char op = teks[pos];
            int kolom = (int) pos + 1;
            pos++;
            unique_ptr<Simpul> kanan = faktor();
            kiri = make_unique<Operasi>(op, kolom, move(kiri), move(kanan));
        }
        return kiri;
    }

    unique_ptr<Simpul> ekspresi() {
        unique_ptr<Simpul> kiri = suku();
        while (lihat('+') || lihat('-')) {
            char op = teks[pos];
            int kolom = (int) pos + 1;
            pos++;
            unique_ptr<Simpul> kanan = suku();
            kiri = make_unique<Operasi>(op, kolom, move(kiri), move(kanan));
        }
        return kiri;
    }

public:
    Pengurai(const string &t) : teks(t), pos(0) {
    }

    unique_ptr<Simpul> urai() {
        unique_ptr<Simpul> akar = ekspresi();
        if (pos < teks.size()) {
            gagal();
        }
        return akar;
    }
};''', r'''    int n;
    cin >> n;
    int benar = 0;
    int sintaks = 0;
    int hitung = 0;
    for (int j = 0; j < n; j++) {
        string teks;
        cin >> teks;
        try {
            Pengurai pengurai(teks);
            unique_ptr<Simpul> akar = pengurai.urai();
            long long hasil = akar->nilai();
            cout << hasil << endl;
            benar++;
        } catch (const GalatSintaks &e) {
            cout << "Galat sintaks di kolom " << e.getKolom() << ": " << e.what() << endl;
            sintaks++;
        } catch (const GalatHitung &e) {
            cout << "Galat hitung di kolom " << e.getKolom() << ": " << e.what() << endl;
            hitung++;
        }
    }
    cout << "Benar: " << benar << ", galat sintaks: " << sintaks << ", galat hitung: " << hitung << endl;''', "stdexcept", "string", "memory", "utility"), wajib=W3,
     id=("Evaluator Ekspresi", "Tulis evaluator ekspresi bilangan bulat yang melaporkan galat **beserta kolomnya**. Ekspresi ditulis tanpa spasi dengan tata bahasa:\n\n```\nekspresi = suku   { ('+' | '-') suku }\nsuku     = faktor { ('*' | '/') faktor }\nfaktor   = angka | '(' ekspresi ')'\n```\n\n`angka` adalah satu atau lebih digit. `*` dan `/` lebih kuat daripada `+` dan `-`; operator setingkat dikerjakan dari kiri. `/` adalah pembagian bulat C++ (dipotong ke arah nol). Pakai `long long`.\n\n"
         "**Exception.** `GalatEkspresi` turunan `public runtime_error`: konstruktor `(int kolom, const string &pesan)`, `int getKolom() const`. Turunannya `GalatSintaks` (konstruktor sama) dan `GalatHitung` (konstruktor `(int kolom)`, pesan `pembagian dengan nol`). Kolom dihitung dari 1.\n\n"
         "**Galat sintaks.** Baca ekspresi dari kiri. Kolom pertama yang karakternya tidak mungkin melanjutkan ekspresi yang sah adalah kolom galat, dengan pesan `karakter tak terduga`. Bila teks habis padahal ekspresinya belum lengkap, kolomnya **panjang teks + 1** dan pesannya `ekspresi terputus`.\n\n"
         "**Galat hitung.** Hanya untuk ekspresi yang **sintaksnya benar seluruhnya**: periksa sintaks seluruh teks dulu (misalnya dengan membangun pohon ekspresi), baru hitung. Untuk tiap operasi, hitung operan kiri, lalu operan kanan, lalu operasinya; pembagian dengan nol yang pertama ditemui dilaporkan dengan kolom tanda `/`-nya.\n\n"
         "Untuk tiap ekspresi cetak nilainya, atau `Galat sintaks di kolom <k>: <e.what()>`, atau `Galat hitung di kolom <k>: <e.what()>`. Di akhir cetak `Benar: <a>, galat sintaks: <b>, galat hitung: <c>`.\n\n"
         "Contoh: `2+3*4`, `(1-8)/2`, `2+*3`, `(2+3`, `2+3)`, `8/(4-4)`, `1/0+` →\n\n```\n14\n-3\nGalat sintaks di kolom 3: karakter tak terduga\nGalat sintaks di kolom 5: ekspresi terputus\nGalat sintaks di kolom 4: karakter tak terduga\nGalat hitung di kolom 2: pembagian dengan nol\nGalat sintaks di kolom 5: ekspresi terputus\nBenar: 2, galat sintaks: 4, galat hitung: 1\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris, masing-masing satu ekspresi tanpa spasi.", "n baris, lalu satu baris ringkasan.", "1 ≤ n ≤ 7; tiap baris 1 sampai 40 karakter dari `0`–`9`, `+`, `-`, `*`, `/`, `(`, `)`, `x`; seluruh digit dalam satu baris paling banyak 18, sehingga semua nilai antara muat di `long long`"),
     en=("An Expression Evaluator", "Write an evaluator of integer expressions that reports errors **with their column**. An expression is written without spaces, with the grammar:\n\n```\nekspresi = suku   { ('+' | '-') suku }\nsuku     = faktor { ('*' | '/') faktor }\nfaktor   = angka | '(' ekspresi ')'\n```\n\n(`ekspresi` expression, `suku` term, `faktor` factor, `angka` number.) An `angka` is one or more digits. `*` and `/` bind tighter than `+` and `-`; operators of the same level are applied from the left. `/` is C++ integer division (truncated towards zero). Use `long long`.\n\n"
         "**Exceptions.** `GalatEkspresi` derived from `public runtime_error`: constructor `(int kolom, const string &pesan)`, `int getKolom() const`. Its derived classes `GalatSintaks` (syntax error; same constructor) and `GalatHitung` (evaluation error; constructor `(int kolom)`, message `pembagian dengan nol`, division by zero). Columns are counted from 1.\n\n"
         "**Syntax errors.** Read the expression from the left. The first column whose character cannot possibly continue a valid expression is the error column, with the message `karakter tak terduga` (unexpected character). If the text ends while the expression is not complete, the column is **the length of the text + 1** and the message is `ekspresi terputus` (expression cut off).\n\n"
         "**Evaluation errors.** Only for expressions whose **syntax is entirely correct**: check the syntax of the whole text first (for instance by building an expression tree), and only then evaluate. For each operation, evaluate the left operand, then the right operand, then the operation; the first division by zero met is reported with the column of its `/` sign.\n\n"
         "For each expression print its value, or `Galat sintaks di kolom <k>: <e.what()>`, or `Galat hitung di kolom <k>: <e.what()>`. At the end print `Benar: <a>, galat sintaks: <b>, galat hitung: <c>` (correct, syntax errors, evaluation errors).\n\n"
         "Example: `2+3*4`, `(1-8)/2`, `2+*3`, `(2+3`, `2+3)`, `8/(4-4)`, `1/0+` →\n\n```\n14\n-3\nGalat sintaks di kolom 3: karakter tak terduga\nGalat sintaks di kolom 5: ekspresi terputus\nGalat sintaks di kolom 4: karakter tak terduga\nGalat hitung di kolom 2: pembagian dengan nol\nGalat sintaks di kolom 5: ekspresi terputus\nBenar: 2, galat sintaks: 4, galat hitung: 1\n```" + W3_EN,
         "First line: n. Then n lines, each one expression without spaces.", "n lines, then one summary line.", "1 ≤ n ≤ 7; each line has 1 to 40 characters from `0`–`9`, `+`, `-`, `*`, `/`, `(`, `)`, `x`; all digits of one line together are at most 18, so every intermediate value fits in a `long long`"),
     ar=("مقيِّم التعابير", "اكتب مقيِّمًا لتعابير الأعداد الصحيحة يبلّغ عن الأخطاء **مع عمودها**. يُكتب التعبير بلا مسافات وفق القواعد:\n\n```\nekspresi = suku   { ('+' | '-') suku }\nsuku     = faktor { ('*' | '/') faktor }\nfaktor   = angka | '(' ekspresi ')'\n```\n\n(`ekspresi` تعبير، `suku` حدّ، `faktor` عامل، `angka` عدد.) و `angka` رقم واحد أو أكثر. `*` و `/` أقوى من `+` و `-`؛ والعوامل من المستوى نفسه تُطبَّق من اليسار. و `/` قسمة صحيحة كما في C++ (تُقطع نحو الصفر). استعمل `long long`.\n\n"
         "**الاستثناءات.** `GalatEkspresi` مشتق من `public runtime_error`: الباني `(int kolom, const string &pesan)` و `int getKolom() const`. ومشتقاه `GalatSintaks` (خطأ نحوي؛ الباني نفسه) و `GalatHitung` (خطأ حسابي؛ الباني `(int kolom)` والرسالة `pembagian dengan nol` أي القسمة على صفر). تُعدّ الأعمدة من 1.\n\n"
         "**الأخطاء النحوية.** اقرأ التعبير من اليسار. أول عمود لا يمكن لمحرفه أن يكمل تعبيرًا صحيحًا هو عمود الخطأ، والرسالة `karakter tak terduga` (محرف غير متوقع). وإذا انتهى النص والتعبير لم يكتمل فالعمود **طول النص + 1** والرسالة `ekspresi terputus` (تعبير مبتور).\n\n"
         "**الأخطاء الحسابية.** فقط للتعابير **الصحيحة نحويًّا كلها**: افحص نحو النص كله أولًا (مثلًا ببناء شجرة التعبير) ثم احسب. لكل عملية احسب المعامل الأيسر ثم الأيمن ثم العملية؛ وأول قسمة على صفر تُصادَف يُبلَّغ عنها بعمود علامة `/` الخاصة بها.\n\n"
         "لكل تعبير اطبع قيمته، أو `Galat sintaks di kolom <k>: <e.what()>`، أو `Galat hitung di kolom <k>: <e.what()>`. وفي النهاية اطبع `Benar: <a>, galat sintaks: <b>, galat hitung: <c>` (صحيح، أخطاء نحوية، أخطاء حسابية).\n\n"
         "مثال: `2+3*4` و `(1-8)/2` و `2+*3` و `(2+3` و `2+3)` و `8/(4-4)` و `1/0+` ←\n\n```\n14\n-3\nGalat sintaks di kolom 3: karakter tak terduga\nGalat sintaks di kolom 5: ekspresi terputus\nGalat sintaks di kolom 4: karakter tak terduga\nGalat hitung di kolom 2: pembagian dengan nol\nGalat sintaks di kolom 5: ekspresi terputus\nBenar: 2, galat sintaks: 4, galat hitung: 1\n```" + W3_AR,
         "السطر الأول: n. ثم n سطرًا في كلٍّ منها تعبير واحد بلا مسافات.", "n سطرًا ثم سطر ملخص.", "1 ≤ n ≤ 7؛ كل سطر من 1 إلى 40 محرفًا من `0`–`9` و `+` و `-` و `*` و `/` و `(` و `)` و `x`؛ ومجموع أرقام السطر الواحد 18 على الأكثر، فكل القيم الوسيطة يتسع لها `long long`"))

soal("mesin-tumpukan", "sulit", "trimmed",
     "OPS = ['pop', 'tukar', 'tambah', 'kurang', 'kali', 'bagi']\nbaris = []\ndalam = False\npush = 0\nfor _ in range(r.randint(5, 9) if i < 2 else r.randint(8, 24)):\n    x = r.random()\n    if not dalam and x < 0.12:\n        baris.append('mulai')\n        dalam = True\n    elif dalam and x < 0.25:\n        baris.append('sahkan')\n        dalam = False\n    elif x < 0.6 and push < 18:\n        baris.append('push %d' % r.randint(-9, 9))\n        push += 1\n    elif x < 0.97 or i < 2:\n        baris.append(r.choice(OPS))\n    else:\n        baris.append(r.choice(['lompat', 'cetak', 'dup']))\nif dalam:\n    baris.append('sahkan')\nprint(len(baris))\nprint('\\n'.join(baris))\n",
     program(r'''
class GalatMesin : public runtime_error {
public:
    GalatMesin(const string &pesan) : runtime_error(pesan) {
    }
};

class OperanKurang : public GalatMesin {
public:
    OperanKurang() : GalatMesin("operan kurang") {
    }
};

class BagiNol : public GalatMesin {
public:
    BagiNol() : GalatMesin("pembagian dengan nol") {
    }
};

class InstruksiAsing : public GalatMesin {
public:
    InstruksiAsing(const string &nama) : GalatMesin("instruksi " + nama + " tidak dikenal") {
    }
};

class Mesin {
private:
    vector<long long> tumpukan;

    void butuh(size_t banyak) const {
        if (tumpukan.size() < banyak) {
            throw OperanKurang();
        }
    }

public:
    void jalankan(const string &nama, long long arg) {
        size_t n = tumpukan.size();
        if (nama == "push") {
            tumpukan.push_back(arg);
        } else if (nama == "pop") {
            butuh(1);
            tumpukan.pop_back();
        } else if (nama == "tukar") {
            butuh(2);
            swap(tumpukan[n - 1], tumpukan[n - 2]);
        } else if (nama == "tambah" || nama == "kurang" || nama == "kali" || nama == "bagi") {
            butuh(2);
            long long a = tumpukan[n - 2];
            long long b = tumpukan[n - 1];
            long long hasil = 0;
            if (nama == "tambah") {
                hasil = a + b;
            } else if (nama == "kurang") {
                hasil = a - b;
            } else if (nama == "kali") {
                hasil = a * b;
            } else {
                if (b == 0) {
                    throw BagiNol();
                }
                hasil = a / b;
            }
            tumpukan.pop_back();
            tumpukan.back() = hasil;
        } else {
            throw InstruksiAsing(nama);
        }
    }

    vector<long long> potret() const {
        return tumpukan;
    }

    void pulihkan(const vector<long long> &lama) {
        tumpukan = lama;
    }

    string teks() const {
        if (tumpukan.empty()) {
            return " kosong";
        }
        string hasil;
        for (long long x : tumpukan) {
            hasil += " " + to_string(x);
        }
        return hasil;
    }
};''', r'''    int n;
    cin >> n;
    vector<string> nama(n);
    vector<long long> arg(n, 0);
    for (int k = 0; k < n; k++) {
        cin >> nama[k];
        if (nama[k] == "push") {
            cin >> arg[k];
        }
    }
    Mesin mesin;
    vector<long long> potret;
    bool dalam = false;
    bool henti = false;
    int pulih = 0;
    for (int k = 0; k < n && !henti; k++) {
        if (nama[k] == "mulai") {
            dalam = true;
            potret = mesin.potret();
            continue;
        }
        if (nama[k] == "sahkan") {
            dalam = false;
            continue;
        }
        try {
            mesin.jalankan(nama[k], arg[k]);
        } catch (const GalatMesin &e) {
            if (dalam) {
                mesin.pulihkan(potret);
                cout << "Pulih baris " << k + 1 << ": " << e.what() << endl;
                pulih++;
                while (nama[k] != "sahkan") {
                    k++;
                }
                dalam = false;
            } else {
                cout << "Galat baris " << k + 1 << ": " << e.what() << endl;
                henti = true;
            }
        }
    }
    cout << "Tumpukan:" << mesin.teks() << endl;
    cout << "Dipulihkan: " << pulih << endl;''', "stdexcept", "string", "vector", "utility"), wajib=W3,
     id=("Mesin Tumpukan Bertransaksi", "Sebuah mesin tumpukan menjalankan program berisi n instruksi, bernomor 1 … n. Tumpukannya menyimpan `long long`.\n\n"
         "| instruksi | arti |\n|---|---|\n| `push <x>` | taruh x di puncak |\n| `pop` | buang puncak (perlu 1 isi) |\n| `tukar` | tukar dua isi teratas (perlu 2) |\n| `tambah`, `kurang`, `kali`, `bagi` | ambil b (puncak) dan a (di bawahnya), taruh a+b, a−b, a×b, atau a/b (perlu 2; pembagian bulat C++) |\n| `mulai` … `sahkan` | batas sebuah transaksi |\n\n"
         "**Exception.** `GalatMesin` turunan `public runtime_error`; turunannya `OperanKurang` (pesan `operan kurang` — isi tumpukan kurang dari yang diperlukan), `BagiNol` (`pembagian dengan nol`), `InstruksiAsing` (`instruksi <nama> tidak dikenal`). Instruksi yang melempar **tidak mengubah tumpukan** (periksa dulu, baru ubah).\n\n"
         "**Di luar transaksi**, galat menghentikan program: cetak `Galat baris <k>: <e.what()>`; instruksi sesudahnya tidak dijalankan.\n\n"
         "**Di dalam transaksi** (antara `mulai` dan `sahkan`), galat tidak menghentikan program: tumpukan **dikembalikan** ke keadaannya saat `mulai`, cetak `Pulih baris <k>: <e.what()>`, lalu program berlanjut **sesudah** `sahkan` pasangannya (sisa isi transaksi dilewati).\n\n"
         "Di akhir cetak `Tumpukan: <isi dari dasar ke puncak>` (atau `Tumpukan: kosong`), lalu `Dipulihkan: <banyak transaksi yang dipulihkan>`.\n\n"
         "Contoh:\n\n```\n17\npush 6\npush 3\nbagi\nmulai\npush 5\npop\npop\npop\npush 1\nsahkan\npush 0\nmulai\nbagi\nsahkan\npop\nlompat\npush 9\n```\n\n→\n\n```\nPulih baris 8: operan kurang\nPulih baris 13: pembagian dengan nol\nGalat baris 16: instruksi lompat tidak dikenal\nTumpukan: 2\nDipulihkan: 2\n```" + W3_ID,
         "Baris pertama: n. Lalu n baris instruksi.", "Satu baris tiap galat, lalu dua baris akhir.", "1 ≤ n ≤ 30; -9 ≤ x ≤ 9; paling banyak 18 `push`; setiap `mulai` punya `sahkan` sesudahnya dan transaksi tidak bersarang; instruksi tak dikenal berupa satu kata tanpa argumen"),
     en=("A Transactional Stack Machine", "A stack machine runs a program of n instructions, numbered 1 … n. Its stack holds `long long` values.\n\n"
         "| instruction | meaning |\n|---|---|\n| `push <x>` | put x on top |\n| `pop` | discard the top (needs 1 value) |\n| `tukar` | swap the two top values (needs 2) |\n| `tambah`, `kurang`, `kali`, `bagi` | take b (top) and a (below it), put a+b, a−b, a×b, or a/b (needs 2; C++ integer division) |\n| `mulai` … `sahkan` | the limits of a transaction (begin … commit) |\n\n"
         "**Exceptions.** `GalatMesin` (machine error) derived from `public runtime_error`; its derived classes `OperanKurang` (message `operan kurang` — the stack holds fewer values than needed), `BagiNol` (`pembagian dengan nol`, division by zero), `InstruksiAsing` (`instruksi <name> tidak dikenal`, unknown instruction). An instruction that throws **does not change the stack** (check first, then change).\n\n"
         "**Outside a transaction**, an error stops the program: print `Galat baris <k>: <e.what()>` (error at line k); the instructions after it are not run.\n\n"
         "**Inside a transaction** (between `mulai` and `sahkan`), an error does not stop the program: the stack is **put back** to its state at `mulai`, print `Pulih baris <k>: <e.what()>` (recovered at line k), and the program continues **after** the matching `sahkan` (the rest of the transaction is skipped).\n\n"
         "At the end print `Tumpukan: <contents from bottom to top>` (or `Tumpukan: kosong`, empty), then `Dipulihkan: <number of transactions recovered>`.\n\n"
         "Example:\n\n```\n17\npush 6\npush 3\nbagi\nmulai\npush 5\npop\npop\npop\npush 1\nsahkan\npush 0\nmulai\nbagi\nsahkan\npop\nlompat\npush 9\n```\n\n→\n\n```\nPulih baris 8: operan kurang\nPulih baris 13: pembagian dengan nol\nGalat baris 16: instruksi lompat tidak dikenal\nTumpukan: 2\nDipulihkan: 2\n```" + W3_EN,
         "First line: n. Then n instruction lines.", "One line per error, then two final lines.", "1 ≤ n ≤ 30; -9 ≤ x ≤ 9; at most 18 `push`; every `mulai` has a `sahkan` after it and transactions are not nested; an unknown instruction is a single word without arguments"),
     ar=("آلة مكدس بمعاملات", "آلة مكدس تنفّذ برنامجًا من n تعليمة مرقمة 1 … n. ومكدسها يحفظ قيمًا `long long`.\n\n"
         "| التعليمة | المعنى |\n|---|---|\n| `push <x>` | ضع x على القمة |\n| `pop` | أزل القمة (تحتاج قيمة واحدة) |\n| `tukar` | بدِّل القيمتين العلويتين (تحتاج 2) |\n| `tambah` و `kurang` و `kali` و `bagi` | خذ b (القمة) و a (تحتها) وضع a+b أو a−b أو a×b أو a/b (تحتاج 2؛ قسمة صحيحة كما في C++) |\n| `mulai` … `sahkan` | حدّا معاملة (بدء … تأكيد) |\n\n"
         "**الاستثناءات.** `GalatMesin` (خطأ الآلة) مشتق من `public runtime_error`؛ ومشتقاته `OperanKurang` (الرسالة `operan kurang` — في المكدس أقل مما يلزم) و `BagiNol` (`pembagian dengan nol` أي القسمة على صفر) و `InstruksiAsing` (`instruksi <الاسم> tidak dikenal` أي تعليمة غير معروفة). التعليمة التي ترمي **لا تغيّر المكدس** (افحص أولًا ثم غيّر).\n\n"
         "**خارج المعاملة** يوقف الخطأ البرنامج: اطبع `Galat baris <k>: <e.what()>` (خطأ في السطر k)؛ ولا تُنفَّذ التعليمات التي بعده.\n\n"
         "**داخل المعاملة** (بين `mulai` و `sahkan`) لا يوقف الخطأ البرنامج: **يُعاد** المكدس إلى حاله عند `mulai`، واطبع `Pulih baris <k>: <e.what()>` (استُعيد عند السطر k)، ثم يستمر البرنامج **بعد** `sahkan` المقابلة (تُتخطى بقية المعاملة).\n\n"
         "وفي النهاية اطبع `Tumpukan: <المحتوى من القاع إلى القمة>` (أو `Tumpukan: kosong` أي فارغ) ثم `Dipulihkan: <عدد المعاملات المستعادة>`.\n\n"
         "مثال:\n\n```\n17\npush 6\npush 3\nbagi\nmulai\npush 5\npop\npop\npop\npush 1\nsahkan\npush 0\nmulai\nbagi\nsahkan\npop\nlompat\npush 9\n```\n\n←\n\n```\nPulih baris 8: operan kurang\nPulih baris 13: pembagian dengan nol\nGalat baris 16: instruksi lompat tidak dikenal\nTumpukan: 2\nDipulihkan: 2\n```" + W3_AR,
         "السطر الأول: n. ثم n سطر تعليمات.", "سطر لكل خطأ ثم سطران ختاميان.", "1 ≤ n ≤ 30؛ -9 ≤ x ≤ 9؛ 18 `push` على الأكثر؛ لكل `mulai` تعليمة `sahkan` بعدها والمعاملات غير متداخلة؛ والتعليمة غير المعروفة كلمة واحدة بلا معاملات"))

soal("perpustakaan-bertingkat", "sulit", "trimmed",
     NAMA + "ORANG = NAMA[:5]\nBUKU = ['B1', 'B2', 'B3', 'B4', 'B5', 'B6']\nprint(r.randint(1, 2))\nanggota = r.sample(ORANG, r.randint(2, 3))\nbuku = sorted(r.sample(BUKU, r.randint(2, 4)))\nprint(len(anggota), *anggota)\nprint(len(buku), *buku)\n\n\ndef orang():\n    return r.choice(anggota) if r.random() < 0.9 else r.choice(ORANG)\n\n\ndef kode():\n    return r.choice(buku) if r.random() < 0.92 else 'B9'\n\n\nn = r.randint(6, 12)\nprint(n)\nfor k in range(n):\n    p = r.choice(['pinjam'] * 9 + ['kembali'] * 5 + ['alih'] * 5 + ['lain'] * 1)\n    if k < 2:\n        p = 'pinjam'\n    if p == 'alih':\n        a = orang()\n        b = orang()\n        while b == a:\n            b = r.choice(ORANG)\n        print(p, a, b, kode())\n    elif p == 'lain':\n        print(r.choice(['perpanjang', 'pesan', 'denda']), orang(), kode())\n    else:\n        print(p, orang(), kode())\n",
     program(r'''
class GalatPustaka : public runtime_error {
public:
    GalatPustaka(const string &pesan) : runtime_error(pesan) {
    }
};

class GalatAnggota : public GalatPustaka {
public:
    GalatAnggota(const string &pesan) : GalatPustaka(pesan) {
    }
};

class GalatBuku : public GalatPustaka {
public:
    GalatBuku(const string &pesan) : GalatPustaka(pesan) {
    }
};

class AnggotaTidakAda : public GalatAnggota {
public:
    AnggotaTidakAda(const string &nama) : GalatAnggota("anggota " + nama + " tidak terdaftar") {
    }
};

class BatasPinjam : public GalatAnggota {
public:
    BatasPinjam(const string &nama, int batas)
        : GalatAnggota("anggota " + nama + " sudah meminjam " + to_string(batas) + " buku") {
    }
};

class BukuTidakAda : public GalatBuku {
public:
    BukuTidakAda(const string &kode) : GalatBuku("buku " + kode + " tidak ada") {
    }
};

class BukuDipinjam : public GalatBuku {
public:
    BukuDipinjam(const string &kode, const string &oleh)
        : GalatBuku("buku " + kode + " sedang dipinjam " + oleh) {
    }
};

class BukanPeminjam : public GalatBuku {
public:
    BukanPeminjam(const string &kode, const string &nama)
        : GalatBuku("buku " + kode + " tidak dipinjam " + nama) {
    }
};

class Pustaka {
private:
    int batas;
    map<string, int> pinjaman;
    map<string, string> peminjam;

public:
    Pustaka(int b) : batas(b) {
    }

    void daftar(const string &nama) {
        pinjaman[nama] = 0;
    }

    void tambahBuku(const string &kode) {
        peminjam[kode] = "";
    }

    void pinjam(const string &nama, const string &kode) {
        if (pinjaman.count(nama) == 0) {
            throw AnggotaTidakAda(nama);
        }
        if (peminjam.count(kode) == 0) {
            throw BukuTidakAda(kode);
        }
        if (peminjam[kode] != "") {
            throw BukuDipinjam(kode, peminjam[kode]);
        }
        if (pinjaman[nama] >= batas) {
            throw BatasPinjam(nama, batas);
        }
        peminjam[kode] = nama;
        pinjaman[nama]++;
    }

    void kembali(const string &nama, const string &kode) {
        if (pinjaman.count(nama) == 0) {
            throw AnggotaTidakAda(nama);
        }
        if (peminjam.count(kode) == 0) {
            throw BukuTidakAda(kode);
        }
        if (peminjam[kode] != nama) {
            throw BukanPeminjam(kode, nama);
        }
        peminjam[kode] = "";
        pinjaman[nama]--;
    }

    void alih(const string &dari, const string &ke, const string &kode) {
        kembali(dari, kode);
        try {
            pinjam(ke, kode);
        } catch (const GalatPustaka &) {
            peminjam[kode] = dari;
            pinjaman[dari]++;
            throw;
        }
    }

    void cetak() const {
        for (const auto &p : peminjam) {
            if (p.second == "") {
                cout << p.first << ": tersedia" << endl;
            } else {
                cout << p.first << ": " << p.second << endl;
            }
        }
    }
};''', r'''    int batas, a, b, n;
    cin >> batas >> a;
    Pustaka pustaka(batas);
    for (int j = 0; j < a; j++) {
        string nama;
        cin >> nama;
        pustaka.daftar(nama);
    }
    cin >> b;
    for (int j = 0; j < b; j++) {
        string kode;
        cin >> kode;
        pustaka.tambahBuku(kode);
    }
    cin >> n;
    int galatAnggota = 0;
    int galatBuku = 0;
    int galatLain = 0;
    for (int j = 0; j < n; j++) {
        string perintah;
        cin >> perintah;
        try {
            if (perintah == "pinjam") {
                string nama, kode;
                cin >> nama >> kode;
                pustaka.pinjam(nama, kode);
                cout << nama << " meminjam " << kode << endl;
            } else if (perintah == "kembali") {
                string nama, kode;
                cin >> nama >> kode;
                pustaka.kembali(nama, kode);
                cout << nama << " mengembalikan " << kode << endl;
            } else if (perintah == "alih") {
                string dari, ke, kode;
                cin >> dari >> ke >> kode;
                pustaka.alih(dari, ke, kode);
                cout << kode << " beralih dari " << dari << " ke " << ke << endl;
            } else {
                string sisa;
                getline(cin, sisa);
                throw GalatPustaka("perintah " + perintah + " tidak dikenal");
            }
        } catch (const GalatAnggota &e) {
            cout << "[anggota] " << e.what() << endl;
            galatAnggota++;
        } catch (const GalatBuku &e) {
            cout << "[buku] " << e.what() << endl;
            galatBuku++;
        } catch (const GalatPustaka &e) {
            cout << "[lain] " << e.what() << endl;
            galatLain++;
        }
    }
    pustaka.cetak();
    cout << "Galat anggota: " << galatAnggota << ", buku: " << galatBuku << ", lain: " << galatLain << endl;''', "stdexcept", "string", "map"), wajib=W3,
     id=("Perpustakaan dengan Galat Bertingkat", "Hierarki exception boleh lebih dari dua tingkat. Penangan bisa memilih seberapa khusus ia menangkap: satu galat tertentu, satu **kelompok** galat, atau semuanya.\n\n"
         "```\nGalatPustaka (turunan runtime_error)\n├── GalatAnggota\n│   ├── AnggotaTidakAda   anggota <nama> tidak terdaftar\n│   └── BatasPinjam       anggota <nama> sudah meminjam <L> buku\n└── GalatBuku\n    ├── BukuTidakAda      buku <kode> tidak ada\n    ├── BukuDipinjam      buku <kode> sedang dipinjam <nama peminjam>\n    └── BukanPeminjam     buku <kode> tidak dipinjam <nama>\n```\n\n"
         "Class `Pustaka` mengenal anggota, buku, siapa meminjam buku apa, dan batas L (banyak buku paling banyak per anggota).\n\n"
         "- `pinjam <nama> <kode>` — periksa berurutan: anggota terdaftar (`AnggotaTidakAda`); buku ada (`BukuTidakAda`); buku tidak sedang dipinjam (`BukuDipinjam`); anggota belum meminjam L buku (`BatasPinjam`). Berhasil: `<nama> meminjam <kode>`.\n- `kembali <nama> <kode>` — anggota terdaftar; buku ada; buku sedang dipinjam **oleh anggota itu** (`BukanPeminjam`). Berhasil: `<nama> mengembalikan <kode>`.\n- `alih <dari> <ke> <kode>` — memindahkan pinjaman: `kembali(dari, kode)` **lalu** `pinjam(ke, kode)`. Bila `pinjam` gagal, buku itu **kembali dipinjam `dari`** dan exception dilempar ulang (`throw;`). Berhasil: `<kode> beralih dari <dari> ke <ke>`.\n- perintah lain (sisa barisnya dibuang) — lempar `GalatPustaka` berpesan `perintah <kata> tidak dikenal`.\n\n"
         "Sediakan tiga `catch` berurutan: `const GalatAnggota &` → `[anggota] <e.what()>`; `const GalatBuku &` → `[buku] <e.what()>`; `const GalatPustaka &` → `[lain] <e.what()>`.\n\n"
         "Di akhir cetak tiap buku menurut urutan kode: `<kode>: <nama peminjam>` atau `<kode>: tersedia`; lalu `Galat anggota: <a>, buku: <b>, lain: <c>`.\n\n"
         "Contoh:\n\n```\n1\n2 andi budi\n3 B1 B2 B3\n11\npinjam andi B1\npinjam budi B1\npinjam andi B2\npinjam budi B2\nalih andi budi B1\nkembali budi B1\nkembali budi B2\nalih andi budi B1\npinjam citra B3\npinjam andi B9\nperpanjang andi B1\n```\n\n→\n\n```\nandi meminjam B1\n[buku] buku B1 sedang dipinjam andi\n[anggota] anggota andi sudah meminjam 1 buku\nbudi meminjam B2\n[anggota] anggota budi sudah meminjam 1 buku\n[buku] buku B1 tidak dipinjam budi\nbudi mengembalikan B2\nB1 beralih dari andi ke budi\n[anggota] anggota citra tidak terdaftar\n[buku] buku B9 tidak ada\n[lain] perintah perpanjang tidak dikenal\nB1: budi\nB2: tersedia\nB3: tersedia\nGalat anggota: 3, buku: 3, lain: 1\n```" + W3_ID,
         "Baris pertama: L. Baris kedua: banyak anggota lalu nama-namanya. Baris ketiga: banyak buku lalu kode-kodenya. Lalu n dan n baris perintah.", "n baris, daftar buku, lalu satu baris hitungan galat.", "1 ≤ L ≤ 2; 2 sampai 3 anggota; 2 sampai 4 buku; 1 ≤ n ≤ 12; kode buku `B1` … `B9`; pada `alih`, `dari` dan `ke` berbeda"),
     en=("A Library with Layered Errors", "An exception hierarchy may have more than two levels. A handler can choose how specifically it catches: one particular error, one **group** of errors, or all of them.\n\n"
         "```\nGalatPustaka (derived from runtime_error)\n├── GalatAnggota\n│   ├── AnggotaTidakAda   anggota <name> tidak terdaftar\n│   └── BatasPinjam       anggota <name> sudah meminjam <L> buku\n└── GalatBuku\n    ├── BukuTidakAda      buku <code> tidak ada\n    ├── BukuDipinjam      buku <code> sedang dipinjam <borrower's name>\n    └── BukanPeminjam     buku <code> tidak dipinjam <name>\n```\n\n"
         "(`pustaka` library, `anggota` member, `buku` book: member not registered; member has already borrowed L books; no such book; book is on loan to …; book is not on loan to ….)\n\n"
         "The class `Pustaka` knows the members, the books, who has borrowed which book, and the limit L (the most books per member).\n\n"
         "- `pinjam <name> <code>` (borrow) — check in this order: the member is registered (`AnggotaTidakAda`); the book exists (`BukuTidakAda`); the book is not on loan (`BukuDipinjam`); the member has not yet borrowed L books (`BatasPinjam`). Success: `<name> meminjam <code>`.\n- `kembali <name> <code>` (return) — the member is registered; the book exists; the book is on loan **to that member** (`BukanPeminjam`). Success: `<name> mengembalikan <code>`.\n- `alih <from> <to> <code>` (hand over) — moves a loan: `kembali(from, code)` **then** `pinjam(to, code)`. If `pinjam` fails, the book is **on loan to `from` again** and the exception is rethrown (`throw;`). Success: `<code> beralih dari <from> ke <to>`.\n- any other command (the rest of its line is discarded) — throw `GalatPustaka` with the message `perintah <word> tidak dikenal` (unknown command).\n\n"
         "Provide three `catch` blocks in this order: `const GalatAnggota &` → `[anggota] <e.what()>`; `const GalatBuku &` → `[buku] <e.what()>`; `const GalatPustaka &` → `[lain] <e.what()>` (other).\n\n"
         "At the end print each book in order of its code: `<code>: <borrower's name>` or `<code>: tersedia` (available); then `Galat anggota: <a>, buku: <b>, lain: <c>`.\n\n"
         "Example:\n\n```\n1\n2 andi budi\n3 B1 B2 B3\n11\npinjam andi B1\npinjam budi B1\npinjam andi B2\npinjam budi B2\nalih andi budi B1\nkembali budi B1\nkembali budi B2\nalih andi budi B1\npinjam citra B3\npinjam andi B9\nperpanjang andi B1\n```\n\n→\n\n```\nandi meminjam B1\n[buku] buku B1 sedang dipinjam andi\n[anggota] anggota andi sudah meminjam 1 buku\nbudi meminjam B2\n[anggota] anggota budi sudah meminjam 1 buku\n[buku] buku B1 tidak dipinjam budi\nbudi mengembalikan B2\nB1 beralih dari andi ke budi\n[anggota] anggota citra tidak terdaftar\n[buku] buku B9 tidak ada\n[lain] perintah perpanjang tidak dikenal\nB1: budi\nB2: tersedia\nB3: tersedia\nGalat anggota: 3, buku: 3, lain: 1\n```" + W3_EN,
         "First line: L. Second line: the number of members and their names. Third line: the number of books and their codes. Then n and n command lines.", "n lines, the list of books, then one line of error counts.", "1 ≤ L ≤ 2; 2 to 3 members; 2 to 4 books; 1 ≤ n ≤ 12; book codes `B1` … `B9`; in `alih`, `from` and `to` differ"),
     ar=("مكتبة بأخطاء متدرجة", "هرم الاستثناءات قد يزيد على مستويين. وللمعالج أن يختار مدى تخصيص التقاطه: خطأ بعينه، أو **مجموعة** أخطاء، أو الكل.\n\n"
         "```\nGalatPustaka (مشتق من runtime_error)\n├── GalatAnggota\n│   ├── AnggotaTidakAda   anggota <الاسم> tidak terdaftar\n│   └── BatasPinjam       anggota <الاسم> sudah meminjam <L> buku\n└── GalatBuku\n    ├── BukuTidakAda      buku <الرمز> tidak ada\n    ├── BukuDipinjam      buku <الرمز> sedang dipinjam <اسم المستعير>\n    └── BukanPeminjam     buku <الرمز> tidak dipinjam <الاسم>\n```\n\n"
         "(`pustaka` مكتبة، `anggota` عضو، `buku` كتاب: العضو غير مسجَّل؛ العضو استعار L كتابًا؛ الكتاب غير موجود؛ الكتاب معار إلى …؛ الكتاب ليس معارًا إلى ….)\n\n"
         "الصنف `Pustaka` يعرف الأعضاء والكتب ومن استعار أي كتاب والحد L (أكثر عدد كتب للعضو).\n\n"
         "- `pinjam <الاسم> <الرمز>` (استعارة) — افحص بالترتيب: العضو مسجَّل (`AnggotaTidakAda`)؛ الكتاب موجود (`BukuTidakAda`)؛ الكتاب غير معار (`BukuDipinjam`)؛ العضو لم يستعر L كتابًا بعد (`BatasPinjam`). عند النجاح: `<الاسم> meminjam <الرمز>`.\n- `kembali <الاسم> <الرمز>` (إرجاع) — العضو مسجَّل؛ الكتاب موجود؛ الكتاب معار **إلى ذلك العضو** (`BukanPeminjam`). عند النجاح: `<الاسم> mengembalikan <الرمز>`.\n- `alih <من> <إلى> <الرمز>` (نقل) — تنقل الإعارة: `kembali(من, الرمز)` **ثم** `pinjam(إلى, الرمز)`. وإذا فشلت `pinjam` **عاد الكتاب معارًا إلى `من`** وأُعيد رمي الاستثناء (`throw;`). عند النجاح: `<الرمز> beralih dari <من> ke <إلى>`.\n- أي أمر آخر (تُهمل بقية سطره) — ارمِ `GalatPustaka` برسالة `perintah <الكلمة> tidak dikenal` (أمر غير معروف).\n\n"
         "وفّر ثلاث كتل `catch` بهذا الترتيب: `const GalatAnggota &` ← `[anggota] <e.what()>`؛ `const GalatBuku &` ← `[buku] <e.what()>`؛ `const GalatPustaka &` ← `[lain] <e.what()>` (أخرى).\n\n"
         "وفي النهاية اطبع كل كتاب بترتيب رمزه: `<الرمز>: <اسم المستعير>` أو `<الرمز>: tersedia` (متاح)؛ ثم `Galat anggota: <a>, buku: <b>, lain: <c>`.\n\n"
         "مثال:\n\n```\n1\n2 andi budi\n3 B1 B2 B3\n11\npinjam andi B1\npinjam budi B1\npinjam andi B2\npinjam budi B2\nalih andi budi B1\nkembali budi B1\nkembali budi B2\nalih andi budi B1\npinjam citra B3\npinjam andi B9\nperpanjang andi B1\n```\n\n←\n\n```\nandi meminjam B1\n[buku] buku B1 sedang dipinjam andi\n[anggota] anggota andi sudah meminjam 1 buku\nbudi meminjam B2\n[anggota] anggota budi sudah meminjam 1 buku\n[buku] buku B1 tidak dipinjam budi\nbudi mengembalikan B2\nB1 beralih dari andi ke budi\n[anggota] anggota citra tidak terdaftar\n[buku] buku B9 tidak ada\n[lain] perintah perpanjang tidak dikenal\nB1: budi\nB2: tersedia\nB3: tersedia\nGalat anggota: 3, buku: 3, lain: 1\n```" + W3_AR,
         "السطر الأول: L. السطر الثاني: عدد الأعضاء ثم أسماؤهم. السطر الثالث: عدد الكتب ثم رموزها. ثم n و n سطر أوامر.", "n سطرًا وقائمة الكتب ثم سطر عدّ الأخطاء.", "1 ≤ L ≤ 2؛ من 2 إلى 3 أعضاء؛ من 2 إلى 4 كتب؛ 1 ≤ n ≤ 12؛ رموز الكتب `B1` … `B9`؛ وفي `alih` يختلف `dari` عن `ke`"))

tulis(__file__, "PBO301", 14, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
