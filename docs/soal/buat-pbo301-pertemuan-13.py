#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-13.json.

PBO301 pertemuan 13 — Templates bagian 2: specialization, STL, dan generic
container. Konsep yang diizinkan di produksi: 21 konsep dasar, MODERN_CPP,
CLASS_OBJECT, CONSTRUCTOR_DESTRUCTOR, COPY_SEMANTICS, ENCAPSULATION,
KOMPOSISI_AGREGASI, INHERITANCE, POLYMORPHISM, ABSTRACT_CLASS, INTERFACE,
OPERATOR_OVERLOAD, TEMPLATE_FUNGSI, TEMPLATE_CLASS, dan — baru di pertemuan
ini — STL_CONTAINER, STL_ALGORITMA, SMART_POINTER.

Yang BELUM diizinkan dan tidak dipakai solusi referensi: `try` / `throw`
(EXCEPTION, pertemuan 14). Karena itu tidak ada `.at()` yang mengandalkan
exception, dan perilaku pada kontainer kosong selalu ditetapkan pernyataan soal.

Empat kelompok soal:
- spesialisasi template (6): spesialisasi penuh fungsi template (`bool`,
  `char`, `string`, `const char *`), spesialisasi penuh class template
  (`Larik<bool>`), spesialisasi parsial untuk pointer (`Kotak<T *>`) dan untuk
  dua parameter bertipe sama (`Pasangan<T, T>`);
- struktur data SDA sebagai class template (6): tumpukan (larik dan berantai),
  antrean melingkar, daftar berantai, daftar terurut, daftar dengan iterator
  buatan sendiri yang dipakai `for (x : daftar)` dan fungsi template;
- kontainer dan algoritma STL (14): `vector`, `stack`, `queue`, `deque`, `set`,
  `map`, `pair`; `sort` (bawaan, lambda, objek fungsi, `operator<`), `reverse`,
  `find`, `find_if`, `count_if`, `for_each`, `accumulate`, `max_element`,
  `min_element`, `unique`, `binary_search`, `lower_bound`; iterator;
- smart pointer (6): `unique_ptr` dan cakupannya, pemindahan dengan `move`,
  `shared_ptr` dan `use_count()`, `vector<unique_ptr<Bentuk>>`, `weak_ptr`
  (`lock`, `expired`), daftar berantai yang simpulnya dimiliki `unique_ptr`.

Syarat konsep di kode mahasiswa berbeda per kelompok (lihat WK, WA, WF, WC,
WS di bawah). Penganalisis TIDAK membedakan spesialisasi dari template utama:
keduanya dihitung TEMPLATE_FUNGSI / TEMPLATE_CLASS. Jadi syarat itu hanya
menjamin ada template, bukan ada spesialisasi.

Urutan keluaran selalu ditetapkan bahasa atau pernyataan: tidak ada keluaran
menurut urutan `unordered_map`; kunci `sort` yang bisa seri diberi aturan seri;
penghancuran isi `vector` tidak pernah dicetak lewat `clear()` atau akhir
cakupan — elemennya dilepas satu per satu dengan `pop_back()` / `reset()`
(kecuali bila semua elemen menunjuk objek yang sama, sehingga hanya ada satu
baris).

Dilewati dari silabus pertemuan 13 (tidak bisa dinilai dari keluaran): uraian
arsitektur STL; "kapan memakai STL dan kapan menulis kontainer sendiri";
Concepts (C++20); kasus "tidak terkompilasi" (menyalin `unique_ptr`,
`Larik<bool>` tanpa method yang hanya ada di template utama). `std::list`
tidak dipakai soal mana pun (`vector` dan `deque` mewakili kontainer urutan).

    python3 docs/soal/buat-pbo301-pertemuan-13.py
"""
from bangun import program, soal, tulis

SETENGAH_ID = "keluaran yang benar tanpa itu hanya mendapat setengah nilai."
SETENGAH_EN = "correct output without that gets only half the marks."
SETENGAH_AR = "المخرج الصحيح بلا ذلك ينال نصف الدرجة فقط."

# Kontainer STL saja.
WK = ("STL_CONTAINER",)
WK_ID = "\n\n**Kode harus memakai kontainer STL** (misalnya `vector`, `map`, `set`, `stack`, `queue`, `deque`): " + SETENGAH_ID
WK_EN = "\n\n**The code must use an STL container** (for example `vector`, `map`, `set`, `stack`, `queue`, `deque`): " + SETENGAH_EN
WK_AR = "\n\n**يجب أن يستعمل الكود حاوية من STL** (مثل `vector` أو `map` أو `set` أو `stack` أو `queue` أو `deque`): " + SETENGAH_AR

# Kontainer dan algoritma STL.
WA = ("STL_CONTAINER", "STL_ALGORITMA")
WA_ID = "\n\n**Kode harus memakai kontainer STL dan algoritma STL** (fungsi seperti `sort`, `find`, `count_if`, `accumulate`): " + SETENGAH_ID
WA_EN = "\n\n**The code must use an STL container and an STL algorithm** (a function such as `sort`, `find`, `count_if`, `accumulate`): " + SETENGAH_EN
WA_AR = "\n\n**يجب أن يستعمل الكود حاوية من STL وخوارزمية من STL** (دالة مثل `sort` أو `find` أو `count_if` أو `accumulate`): " + SETENGAH_AR

# Fungsi template (spesialisasi fungsi).
WF = ("TEMPLATE_FUNGSI",)
WF_ID = "\n\n**Kode harus memuat fungsi template** (`template <...>` di depan fungsi): " + SETENGAH_ID
WF_EN = "\n\n**The code must contain a function template** (`template <...>` before a function): " + SETENGAH_EN
WF_AR = "\n\n**يجب أن يحتوي الكود على قالب دالة** (`template <...>` قبل دالة): " + SETENGAH_AR

# Class template (spesialisasi class, kontainer generik).
WC = ("CLASS_OBJECT", "TEMPLATE_CLASS")
WC_ID = "\n\n**Kode harus memuat class template** (`template <...>` di depan class): " + SETENGAH_ID
WC_EN = "\n\n**The code must contain a class template** (`template <...>` before a class): " + SETENGAH_EN
WC_AR = "\n\n**يجب أن يحتوي الكود على قالب صنف** (`template <...>` قبل صنف): " + SETENGAH_AR

# Class dan smart pointer (soal kepemilikan).
WS = ("CLASS_OBJECT", "SMART_POINTER")
WS_ID = "\n\n**Kode harus memuat class dan smart pointer** (`unique_ptr`, `shared_ptr`, atau `weak_ptr`): " + SETENGAH_ID
WS_EN = "\n\n**The code must contain a class and a smart pointer** (`unique_ptr`, `shared_ptr` or `weak_ptr`): " + SETENGAH_EN
WS_AR = "\n\n**يجب أن يحتوي الكود على صنف ومؤشر ذكي** (`unique_ptr` أو `shared_ptr` أو `weak_ptr`): " + SETENGAH_AR

NAMA = "NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eko', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kartika', 'Lina']\n"
HEWAN = "HEWAN = ['Belang', 'Oyen', 'Hitam', 'Putih', 'Bruno', 'Molly', 'Rex', 'Kopi', 'Kiki', 'Momo', 'Cemong', 'Gembul']\n"
SATUAN = "SATUAN = ['Alfa', 'Bravo', 'Charlie', 'Delta', 'Elang', 'Garuda', 'Harimau', 'Rajawali', 'Banteng', 'Macan', 'Kobra', 'Hiu']\n"
KATA = "KATA = ['api', 'air', 'tanah', 'angin', 'batu', 'kayu', 'besi', 'emas', 'perak', 'awan', 'hujan', 'petir', 'bulan', 'bintang', 'laut', 'gunung']\n"
HURUF = "HURUF = 'abcdefghijklmnopqrstuvwxyz'\n"

# ============================== MUDAH SEKALI (8) ==============================

soal("tampil-khusus-bool", "mudah_sekali", "trimmed",
     KATA + '''j = ['int', 'bool', 'kata', 'bool'][i % 4]
if j == 'int':
    print(j, r.randint(-999, 999))
elif j == 'bool':
    print(j, (i // 4 + r.randint(0, 1)) % 2)
else:
    print(j, r.choice(KATA))
''',
     program(r'''
template <typename T>
void tampil(const T &nilai) {
    cout << "Nilai: " << nilai << endl;
}

template <>
void tampil<bool>(const bool &nilai) {
    if (nilai) {
        cout << "Nilai: benar" << endl;
    } else {
        cout << "Nilai: salah" << endl;
    }
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "int") {
        int x;
        cin >> x;
        tampil(x);
    } else if (jenis == "bool") {
        int x;
        cin >> x;
        bool b = (x == 1);
        tampil(b);
    } else {
        string s;
        cin >> s;
        tampil(s);
    }''', "string"), wajib=WF,
     id=("Tampil Khusus bool", "Fungsi template `tampil` di bawah bekerja untuk semua tipe, tetapi untuk `bool` hasilnya kurang enak dibaca (`1` atau `0`). **Spesialisasi penuh** memberi satu tipe tertentu implementasinya sendiri; kompiler memilihnya setiap kali `T` adalah tipe itu.\n\n"
         "Tulis fungsi template `template <typename T> void tampil(const T &nilai)` yang mencetak `Nilai: <nilai>`.\n\n"
         "Tambahkan spesialisasinya, `template <> void tampil<bool>(const bool &nilai)`, yang mencetak `Nilai: benar` atau `Nilai: salah`.\n\n"
         "Baca jenis (`int`, `bool`, atau `kata`) dan satu nilai (untuk `bool`: 1 atau 0); simpan di variabel bertipe `int`, `bool`, atau `string`, lalu panggil `tampil`.\n\nContoh: `int 42` → `Nilai: 42`; `bool 1` → `Nilai: benar`; `bool 0` → `Nilai: salah`; `kata api` → `Nilai: api`." + WF_ID,
         "Satu baris: jenis dan nilai.", "Satu baris.", "Bilangan antara −999 dan 999; kata satu kata huruf kecil; nilai `bool` 1 atau 0."),
     en=("A Special Display for bool", "The function template `tampil` (display) below works for every type, but for `bool` the result is not pleasant to read (`1` or `0`). A **full specialisation** gives one particular type its own implementation; the compiler picks it whenever `T` is that type.\n\n"
         "Write the function template `template <typename T> void tampil(const T &nilai)` that prints `Nilai: <value>`.\n\n"
         "Add its specialisation, `template <> void tampil<bool>(const bool &nilai)`, which prints `Nilai: benar` (true) or `Nilai: salah` (false).\n\n"
         "Read the kind (`int`, `bool` or `kata`, a word) and one value (for `bool`: 1 or 0); keep it in a variable of type `int`, `bool` or `string`, then call `tampil`.\n\nExamples: `int 42` → `Nilai: 42`; `bool 1` → `Nilai: benar`; `bool 0` → `Nilai: salah`; `kata api` → `Nilai: api`." + WF_EN,
         "One line: the kind and the value.", "One line.", "Numbers are between −999 and 999; a word is one lowercase word; a `bool` value is 1 or 0."),
     ar=("عرض خاص للنوع bool", "قالب الدالة `tampil` (اعرض) أدناه يعمل مع كل الأنواع، لكن نتيجته مع `bool` غير مريحة للقراءة (`1` أو `0`). **التخصيص الكامل** يعطي نوعًا معيّنًا تنفيذه الخاص؛ ويختاره المترجم كلما كان `T` ذلك النوع.\n\n"
         "اكتب قالب الدالة `template <typename T> void tampil(const T &nilai)` الذي يطبع `Nilai: <القيمة>`.\n\n"
         "أضف تخصيصه `template <> void tampil<bool>(const bool &nilai)` الذي يطبع `Nilai: benar` (صحيح) أو `Nilai: salah` (خطأ).\n\n"
         "اقرأ النوع (`int` أو `bool` أو `kata` أي كلمة) وقيمة واحدة (مع `bool`: 1 أو 0)؛ احفظها في متغير من النوع `int` أو `bool` أو `string` ثم استدعِ `tampil`.\n\nأمثلة: `int 42` ← `Nilai: 42`؛ `bool 1` ← `Nilai: benar`؛ `bool 0` ← `Nilai: salah`؛ `kata api` ← `Nilai: api`." + WF_AR,
         "سطر واحد: النوع والقيمة.", "سطر واحد.", "الأعداد بين −999 و 999؛ الكلمة كلمة واحدة بأحرف صغيرة؛ قيمة `bool` هي 1 أو 0."))

soal("tumpukan-generik", "mudah_sekali", "trimmed",
     KATA + '''n = [3, 4][i] if i < 2 else (1 if i == 2 else r.randint(2, 10))
if i % 2 == 0:
    print('int', n)
    print(*[r.randint(-99, 99) for _ in range(n)])
else:
    print('kata', n)
    print(*[r.choice(KATA) for _ in range(n)])
''',
     program(r'''
template <typename T>
class Tumpukan {
private:
    T data[50];
    int banyak = 0;

public:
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
void proses(int n) {
    Tumpukan<T> tumpukan;
    for (int k = 0; k < n; k++) {
        T x;
        cin >> x;
        tumpukan.dorong(x);
    }
    bool pertama = true;
    while (!tumpukan.kosong()) {
        if (!pertama) {
            cout << " ";
        }
        cout << tumpukan.ambil();
        pertama = false;
    }
    cout << endl;
}''', r'''    string jenis;
    int n;
    cin >> jenis >> n;
    if (jenis == "int") {
        proses<int>(n);
    } else {
        proses<string>(n);
    }''', "string"), wajib=WC,
     id=("Tumpukan Generik", "Di mata kuliah SDA, tumpukan (stack) ditulis untuk satu tipe saja. Sebagai **class template**, satu kode yang sama melayani semua tipe.\n\n"
         "Buat `template <typename T> class Tumpukan` dengan anggota `private` `T data[50]` dan `int banyak`, serta method:\n\n- `void dorong(const T &x)` — menaruh x di puncak;\n- `T ambil()` — mengeluarkan dan mengembalikan elemen puncak;\n- `bool kosong() const`.\n\n"
         "Baca jenis (`int` atau `kata`) dan n, lalu n nilai. Masukkan semuanya ke `Tumpukan<int>` atau `Tumpukan<string>`, lalu keluarkan satu per satu sampai kosong dan cetak dalam satu baris dipisah spasi — urutannya menjadi terbalik.\n\nContoh: `int 3` dengan `5 8 2` → `2 8 5`; `kata 2` dengan `api air` → `air api`." + WC_ID,
         "Baris pertama: jenis dan n. Baris kedua: n nilai.", "Satu baris: nilai-nilai dalam urutan terbalik.", "1 ≤ n ≤ 10; bilangan antara −99 dan 99; kata tanpa spasi."),
     en=("A Generic Stack", "In the data-structures course (SDA) a stack was written for one type only. As a **class template**, the very same code serves every type.\n\n"
         "Make `template <typename T> class Tumpukan` (stack) with `private` members `T data[50]` and `int banyak` (count), and the methods:\n\n- `void dorong(const T &x)` — push x on top;\n- `T ambil()` — remove and return the top element;\n- `bool kosong() const` — is it empty.\n\n"
         "Read the kind (`int` or `kata`, words) and n, then n values. Push them all onto a `Tumpukan<int>` or a `Tumpukan<string>`, then pop one by one until it is empty and print them on one line separated by spaces — the order comes out reversed.\n\nExamples: `int 3` with `5 8 2` → `2 8 5`; `kata 2` with `api air` → `air api`." + WC_EN,
         "First line: the kind and n. Second line: n values.", "One line: the values in reverse order.", "1 ≤ n ≤ 10; numbers between −99 and 99; words contain no spaces."),
     ar=("مكدّس عام", "في مقرر هياكل البيانات (SDA) كُتب المكدّس لنوع واحد فقط. وحين يكون **قالب صنف** يخدم الكودُ نفسه كل الأنواع.\n\n"
         "أنشئ `template <typename T> class Tumpukan` (مكدّس) بعضوين خاصّين `T data[50]` و `int banyak` (العدد)، وبالطرائق:\n\n- `void dorong(const T &x)` — تضع x في القمة؛\n- `T ambil()` — تُخرج عنصر القمة وتُرجعه؛\n- `bool kosong() const` — هل هو فارغ.\n\n"
         "اقرأ النوع (`int` أو `kata` أي كلمات) و n ثم n قيمة. أدخلها كلها في `Tumpukan<int>` أو `Tumpukan<string>` ثم أخرجها واحدة واحدة حتى يفرغ واطبعها في سطر واحد تفصل بينها مسافات — فيخرج الترتيب معكوسًا.\n\nأمثلة: `int 3` مع `5 8 2` ← `2 8 5`؛ `kata 2` مع `api air` ← `air api`." + WC_AR,
         "السطر الأول: النوع و n. السطر الثاني: n قيمة.", "سطر واحد: القيم بترتيب معكوس.", "1 ≤ n ≤ 10؛ الأعداد بين −99 و 99؛ الكلمات بلا مسافات."))

soal("balik-dengan-stack", "mudah_sekali", "trimmed",
     '''n = [3, 5][i] if i < 2 else {2: 0, 3: 1}.get(i, r.randint(2, 10))
print(*([r.choice([-1, 1]) * r.randint(1, 99) for _ in range(n)] + [0]))
''',
     program("", r'''    stack<int> tumpukan;
    int x;
    cin >> x;
    while (x != 0) {
        tumpukan.push(x);
        cin >> x;
    }
    cout << "Banyak: " << tumpukan.size() << endl;
    bool pertama = true;
    while (!tumpukan.empty()) {
        if (!pertama) {
            cout << " ";
        }
        cout << tumpukan.top();
        tumpukan.pop();
        pertama = false;
    }
    if (!pertama) {
        cout << endl;
    }''', "stack"), wajib=WK,
     id=("Balik dengan std::stack", "Pustaka standar sudah menyediakan tumpukan siap pakai: `stack<T>` dari `<stack>`, dengan `push(x)`, `top()` (melihat puncak), `pop()` (membuang puncak, tidak mengembalikan apa-apa), `empty()`, dan `size()`.\n\n"
         "Baca bilangan bulat satu per satu sampai menemukan 0 (angka 0 itu tidak ikut disimpan) dan masukkan ke `stack<int>`. Cetak `Banyak: <banyak bilangan>`. Lalu, pada baris berikutnya, keluarkan isinya dari puncak sampai kosong dan cetak dipisah spasi. Bila tidak ada bilangan sama sekali, baris kedua tidak dicetak.\n\nContoh: `4 7 1 0` →\n\n```\nBanyak: 3\n1 7 4\n```\n\nMasukan `0` → `Banyak: 0`." + WK_ID,
         "Satu baris bilangan bulat yang diakhiri 0.", "Satu atau dua baris seperti contoh.", "Paling banyak 10 bilangan sebelum 0; tiap bilangan antara −99 dan 99, bukan 0."),
     en=("Reversing with std::stack", "The standard library already has a ready-made stack: `stack<T>` from `<stack>`, with `push(x)`, `top()` (look at the top), `pop()` (drop the top; returns nothing), `empty()` and `size()`.\n\n"
         "Read integers one at a time until a 0 is found (that 0 is not stored) and push them onto a `stack<int>`. Print `Banyak: <how many numbers>` (banyak = count). Then, on the next line, pop the contents from the top until empty and print them separated by spaces. If there is no number at all, the second line is not printed.\n\nExample: `4 7 1 0` →\n\n```\nBanyak: 3\n1 7 4\n```\n\nThe input `0` → `Banyak: 0`." + WK_EN,
         "One line of integers ending with 0.", "One or two lines as in the example.", "At most 10 numbers before the 0; each number is between −99 and 99 and is not 0."),
     ar=("العكس باستعمال std::stack", "المكتبة القياسية فيها مكدّس جاهز: `stack<T>` من `<stack>`، وله `push(x)` و `top()` (النظر إلى القمة) و `pop()` (حذف القمة؛ لا تُرجع شيئًا) و `empty()` و `size()`.\n\n"
         "اقرأ أعدادًا صحيحة واحدًا واحدًا حتى تجد 0 (هذا الصفر لا يُخزَّن) وأدخلها في `stack<int>`. اطبع `Banyak: <عدد الأعداد>` (banyak = العدد). ثم في السطر التالي أخرج المحتوى من القمة حتى يفرغ واطبعه مفصولًا بمسافات. وإذا لم يوجد أي عدد فلا يُطبع السطر الثاني.\n\nمثال: `4 7 1 0` ←\n\n```\nBanyak: 3\n1 7 4\n```\n\nالمدخل `0` ← `Banyak: 0`." + WK_AR,
         "سطر واحد من أعداد صحيحة ينتهي بـ 0.", "سطر أو سطران كما في المثال.", "10 أعداد على الأكثر قبل الصفر؛ كل عدد بين −99 و 99 وليس 0."))

soal("urut-naik-turun", "mudah_sekali", "trimmed",
     '''n = [5, 4][i] if i < 2 else (1 if i == 2 else r.randint(2, 12))
print(n)
print(*[r.randint(-50, 50) for _ in range(n)])
''',
     program("", r'''    int n;
    cin >> n;
    vector<int> data(n);
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    sort(data.begin(), data.end());
    cout << "Naik:";
    for (int x : data) {
        cout << " " << x;
    }
    cout << endl;
    reverse(data.begin(), data.end());
    cout << "Turun:";
    for (int x : data) {
        cout << " " << x;
    }
    cout << endl;''', "vector", "algorithm"), wajib=WA,
     id=("Urut Naik dan Turun", "`vector<int>` adalah larik yang ukurannya ditentukan saat program berjalan. Algoritma STL dari `<algorithm>` bekerja pada **rentang iterator**: `sort(data.begin(), data.end())` mengurutkan naik, `reverse(data.begin(), data.end())` membalik urutan.\n\n"
         "Baca n lalu n bilangan bulat ke dalam `vector<int>`. Urutkan dengan `sort` dan cetak `Naik:` diikuti isinya; lalu balik dengan `reverse` dan cetak `Turun:` diikuti isinya. Tiap bilangan didahului satu spasi.\n\nContoh: n = 5, `3 1 4 1 5` →\n\n```\nNaik: 1 1 3 4 5\nTurun: 5 4 3 1 1\n```" + WA_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Dua baris seperti contoh.", "1 ≤ n ≤ 12; tiap bilangan antara −50 dan 50"),
     en=("Sorted Up and Down", "A `vector<int>` is an array whose size is decided while the program runs. The STL algorithms from `<algorithm>` work on an **iterator range**: `sort(data.begin(), data.end())` sorts ascending, `reverse(data.begin(), data.end())` reverses the order.\n\n"
         "Read n and then n integers into a `vector<int>`. Sort it with `sort` and print `Naik:` (ascending) followed by the contents; then reverse it with `reverse` and print `Turun:` (descending) followed by the contents. Each number is preceded by one space.\n\nExample: n = 5, `3 1 4 1 5` →\n\n```\nNaik: 1 1 3 4 5\nTurun: 5 4 3 1 1\n```" + WA_EN,
         "First line: n. Second line: n integers.", "Two lines as in the example.", "1 ≤ n ≤ 12; each number is between −50 and 50"),
     ar=("ترتيب تصاعدي وتنازلي", "`vector<int>` مصفوفة يتحدد حجمها أثناء تشغيل البرنامج. خوارزميات STL من `<algorithm>` تعمل على **مدى من المكرِّرات**: `sort(data.begin(), data.end())` ترتّب تصاعديًا و `reverse(data.begin(), data.end())` تعكس الترتيب.\n\n"
         "اقرأ n ثم n عددًا صحيحًا إلى `vector<int>`. رتّبه بـ `sort` واطبع `Naik:` (تصاعدي) متبوعًا بالمحتوى؛ ثم اعكسه بـ `reverse` واطبع `Turun:` (تنازلي) متبوعًا بالمحتوى. تسبق كل عدد مسافة واحدة.\n\nمثال: n = 5 و `3 1 4 1 5` ←\n\n```\nNaik: 1 1 3 4 5\nTurun: 5 4 3 1 1\n```" + WA_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "سطران كما في المثال.", "1 ≤ n ≤ 12؛ كل عدد بين −50 و 50"))

soal("himpunan-unik", "mudah_sekali", "trimmed",
     '''n = [6, 5][i] if i < 2 else (1 if i == 2 else r.randint(2, 15))
print(n)
if i == 3:
    print(*[r.randint(1, 9)] * n)
else:
    print(*[r.randint(1, 9) for _ in range(n)])
''',
     program("", r'''    int n;
    cin >> n;
    set<int> unik;
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        unik.insert(x);
    }
    cout << "Berbeda: " << unik.size() << endl;
    bool pertama = true;
    for (int x : unik) {
        if (!pertama) {
            cout << " ";
        }
        cout << x;
        pertama = false;
    }
    cout << endl;''', "set"), wajib=WK,
     id=("Himpunan Unik", "`set<int>` dari `<set>` menyimpan setiap nilai **paling banyak satu kali** dan selalu dalam keadaan **terurut naik**: `insert(x)` untuk nilai yang sudah ada tidak mengubah apa-apa, dan `for (int x : unik)` mengunjungi isinya dari yang terkecil.\n\n"
         "Baca n lalu n bilangan bulat dan masukkan semuanya ke `set<int>`. Cetak `Berbeda: <banyak nilai yang berbeda>`, lalu pada baris berikutnya nilai-nilai itu dari yang terkecil, dipisah spasi.\n\nContoh: n = 6, `4 2 4 9 2 4` →\n\n```\nBerbeda: 3\n2 4 9\n```" + WK_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Dua baris seperti contoh.", "1 ≤ n ≤ 15; tiap bilangan antara 1 dan 9"),
     en=("A Set of Distinct Values", "A `set<int>` from `<set>` stores each value **at most once** and is always kept **sorted ascending**: `insert(x)` of a value already present changes nothing, and `for (int x : unik)` visits the contents from the smallest.\n\n"
         "Read n and then n integers and insert them all into a `set<int>`. Print `Berbeda: <number of distinct values>` (berbeda = distinct), then on the next line those values from the smallest, separated by spaces.\n\nExample: n = 6, `4 2 4 9 2 4` →\n\n```\nBerbeda: 3\n2 4 9\n```" + WK_EN,
         "First line: n. Second line: n integers.", "Two lines as in the example.", "1 ≤ n ≤ 15; each number is between 1 and 9"),
     ar=("مجموعة القيم المختلفة", "`set<int>` من `<set>` تخزّن كل قيمة **مرة واحدة على الأكثر** وتبقى دائمًا **مرتبة تصاعديًا**: `insert(x)` لقيمة موجودة لا تغيّر شيئًا، و `for (int x : unik)` تزور المحتوى من الأصغر.\n\n"
         "اقرأ n ثم n عددًا صحيحًا وأدخلها كلها في `set<int>`. اطبع `Berbeda: <عدد القيم المختلفة>` (berbeda = مختلفة) ثم في السطر التالي تلك القيم من الأصغر مفصولة بمسافات.\n\nمثال: n = 6 و `4 2 4 9 2 4` ←\n\n```\nBerbeda: 3\n2 4 9\n```" + WK_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "سطران كما في المثال.", "1 ≤ n ≤ 15؛ كل عدد بين 1 و 9"))

soal("cari-posisi", "mudah_sekali", "trimmed",
     '''n = [5, 4][i] if i < 2 else (1 if i == 2 else r.randint(2, 12))
data = [r.randint(1, 20) for _ in range(n)]
print(n)
print(*data)
print(r.choice(data) if i % 2 == 0 else r.randint(21, 30))
''',
     program("", r'''    int n;
    cin >> n;
    vector<int> data(n);
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    int x;
    cin >> x;
    auto it = find(data.begin(), data.end(), x);
    if (it == data.end()) {
        cout << "Tidak ditemukan" << endl;
    } else {
        cout << "Posisi: " << (it - data.begin() + 1) << endl;
    }''', "vector", "algorithm"), wajib=WA,
     id=("Cari Posisi", "`find(awal, akhir, x)` dari `<algorithm>` mengembalikan **iterator** ke elemen pertama yang sama dengan x. Bila tidak ada, yang dikembalikan adalah iterator `akhir` — pada `vector`, `data.end()`. Selisih dua iterator `vector` (`it - data.begin()`) adalah jarak dalam banyak elemen.\n\n"
         "Baca n, lalu n bilangan ke `vector<int>`, lalu x. Cari x dengan `find`. Cetak `Posisi: <p>`, dengan p posisi kemunculan **pertama** x dihitung dari 1, atau `Tidak ditemukan`.\n\nContoh: `7 3 9 3 1` dan x = 3 → `Posisi: 2`; x = 8 → `Tidak ditemukan`." + WA_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: x.", "Satu baris.", "1 ≤ n ≤ 12; semua bilangan antara 1 dan 30"),
     en=("Find the Position", "`find(first, last, x)` from `<algorithm>` returns an **iterator** to the first element equal to x. If there is none, it returns the iterator `last` — for a `vector`, `data.end()`. The difference of two `vector` iterators (`it - data.begin()`) is a distance in elements.\n\n"
         "Read n, then n numbers into a `vector<int>`, then x. Look for x with `find`. Print `Posisi: <p>`, where p is the position of the **first** occurrence of x counted from 1, or `Tidak ditemukan` (not found).\n\nExamples: `7 3 9 3 1` and x = 3 → `Posisi: 2`; x = 8 → `Tidak ditemukan`." + WA_EN,
         "First line: n. Second line: n integers. Third line: x.", "One line.", "1 ≤ n ≤ 12; all numbers are between 1 and 30"),
     ar=("إيجاد الموضع", "`find(first, last, x)` من `<algorithm>` تُرجع **مكرِّرًا** إلى أول عنصر يساوي x. وإن لم يوجد فتُرجع المكرِّر `last` — وهو في `vector` القيمة `data.end()`. والفرق بين مكرِّرين في `vector` (`it - data.begin()`) مسافة بعدد العناصر.\n\n"
         "اقرأ n ثم n عددًا إلى `vector<int>` ثم x. ابحث عن x بـ `find`. اطبع `Posisi: <p>` حيث p موضع **أول** ظهور لـ x محسوبًا من 1، أو `Tidak ditemukan` (غير موجود).\n\nأمثلة: `7 3 9 3 1` و x = 3 ← `Posisi: 2`؛ x = 8 ← `Tidak ditemukan`." + WA_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: x.", "سطر واحد.", "1 ≤ n ≤ 12؛ كل الأعداد بين 1 و 30"))

soal("statistik-nilai", "mudah_sekali", "trimmed",
     '''n = [4, 5][i] if i < 2 else (1 if i == 2 else r.randint(2, 15))
print(n)
print(*[r.randint(0, 100) for _ in range(n)])
''',
     program("", r'''    int n;
    cin >> n;
    vector<int> nilai(n);
    for (int k = 0; k < n; k++) {
        cin >> nilai[k];
    }
    cout << "Jumlah: " << accumulate(nilai.begin(), nilai.end(), 0) << endl;
    cout << "Tertinggi: " << *max_element(nilai.begin(), nilai.end()) << endl;
    cout << "Terendah: " << *min_element(nilai.begin(), nilai.end()) << endl;''', "vector", "algorithm", "numeric"), wajib=WA,
     id=("Statistik Nilai", "Tiga perulangan yang sering ditulis tangan sudah tersedia sebagai algoritma:\n\n- `accumulate(awal, akhir, 0)` dari `<numeric>` menjumlahkan isi rentang, dimulai dari 0;\n- `max_element(awal, akhir)` dan `min_element(awal, akhir)` dari `<algorithm>` mengembalikan **iterator** ke elemen terbesar / terkecil — nilainya diambil dengan `*`.\n\n"
         "Baca n lalu n nilai ke `vector<int>`. Cetak `Jumlah: <jumlah>`, `Tertinggi: <nilai terbesar>`, dan `Terendah: <nilai terkecil>`, tanpa menulis perulangan pencari sendiri.\n\nContoh: `70 85 60 85` →\n\n```\nJumlah: 300\nTertinggi: 85\nTerendah: 60\n```" + WA_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Tiga baris seperti contoh.", "1 ≤ n ≤ 15; tiap nilai antara 0 dan 100"),
     en=("Score Statistics", "Three loops that are often written by hand already exist as algorithms:\n\n- `accumulate(first, last, 0)` from `<numeric>` adds up a range, starting from 0;\n- `max_element(first, last)` and `min_element(first, last)` from `<algorithm>` return an **iterator** to the largest / smallest element — take its value with `*`.\n\n"
         "Read n and then n scores into a `vector<int>`. Print `Jumlah: <sum>`, `Tertinggi: <largest>` (highest) and `Terendah: <smallest>` (lowest), without writing the searching loops yourself.\n\nExample: `70 85 60 85` →\n\n```\nJumlah: 300\nTertinggi: 85\nTerendah: 60\n```" + WA_EN,
         "First line: n. Second line: n integers.", "Three lines as in the example.", "1 ≤ n ≤ 15; each score is between 0 and 100"),
     ar=("إحصاء الدرجات", "ثلاث حلقات تُكتب يدويًا كثيرًا موجودة أصلًا خوارزمياتٍ:\n\n- `accumulate(first, last, 0)` من `<numeric>` تجمع محتوى المدى بدءًا من 0؛\n- `max_element(first, last)` و `min_element(first, last)` من `<algorithm>` تُرجعان **مكرِّرًا** إلى أكبر / أصغر عنصر — وتؤخذ قيمته بـ `*`.\n\n"
         "اقرأ n ثم n درجة إلى `vector<int>`. اطبع `Jumlah: <المجموع>` و `Tertinggi: <الأكبر>` (الأعلى) و `Terendah: <الأصغر>` (الأدنى) دون أن تكتب حلقات البحث بنفسك.\n\nمثال: `70 85 60 85` ←\n\n```\nJumlah: 300\nTertinggi: 85\nTerendah: 60\n```" + WA_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "ثلاثة أسطر كما في المثال.", "1 ≤ n ≤ 15؛ كل درجة بين 0 و 100"))

soal("pemilik-tunggal", "mudah_sekali", "trimmed",
     HEWAN + "print(*r.sample(HEWAN[:6] if i % 2 == 0 else HEWAN[6:], 2))\n",
     program(r'''
class Hewan {
private:
    string nama;

public:
    Hewan(const string &n) : nama(n) {
        cout << "+" << nama << endl;
    }

    ~Hewan() {
        cout << "-" << nama << endl;
    }

    void bersuara() const {
        cout << nama << " bersuara" << endl;
    }
};''', r'''    string a, b;
    cin >> a >> b;
    unique_ptr<Hewan> pertama = make_unique<Hewan>(a);
    {
        unique_ptr<Hewan> kedua = make_unique<Hewan>(b);
        kedua->bersuara();
        cout << "Akhir blok" << endl;
    }
    pertama->bersuara();
    cout << "Akhir main" << endl;''', "string", "memory"), wajib=WS,
     id=("Pemilik Tunggal", "Objek yang dibuat dengan `new` harus di-`delete` sendiri. **`unique_ptr<T>`** dari `<memory>` mengambil alih tugas itu: ia memiliki objeknya seorang diri dan menghancurkannya saat `unique_ptr` itu sendiri keluar dari cakupan. Objeknya dibuat dengan `make_unique<T>(argumen)` dan dipakai dengan `->` seperti pointer biasa.\n\n"
         "Buat class `Hewan` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`, dan `void bersuara() const` mencetak `<nama> bersuara`.\n\n"
         "Baca dua nama, a dan b. Di `main`, tanpa `new` dan tanpa `delete`:\n\n1. buat `unique_ptr<Hewan> pertama` berisi hewan a;\n2. buka blok `{ ... }`; di dalamnya buat `unique_ptr<Hewan> kedua` berisi hewan b, panggil `kedua->bersuara()`, cetak `Akhir blok`; tutup blok;\n3. panggil `pertama->bersuara()`, cetak `Akhir main`.\n\nUntuk `Oyen Rex`:\n\n```\n+Oyen\n+Rex\nRex bersuara\nAkhir blok\n-Rex\nOyen bersuara\nAkhir main\n-Oyen\n```" + WS_ID,
         "Satu baris: dua nama.", "Delapan baris seperti contoh.", "Kedua nama berbeda, masing-masing satu kata."),
     en=("A Single Owner", "An object created with `new` has to be `delete`d by hand. **`unique_ptr<T>`** from `<memory>` takes that job over: it owns its object alone and destroys it when the `unique_ptr` itself goes out of scope. The object is created with `make_unique<T>(arguments)` and used with `->` like an ordinary pointer.\n\n"
         "Make a class `Hewan` (animal; attribute `string nama`): the constructor prints `+<name>`, the destructor prints `-<name>`, and `void bersuara() const` prints `<name> bersuara` (makes a sound).\n\n"
         "Read two names, a and b. In `main`, with no `new` and no `delete`:\n\n1. make `unique_ptr<Hewan> pertama` holding animal a;\n2. open a block `{ ... }`; inside it make `unique_ptr<Hewan> kedua` holding animal b, call `kedua->bersuara()`, print `Akhir blok` (end of block); close the block;\n3. call `pertama->bersuara()`, print `Akhir main` (end of main).\n\nFor `Oyen Rex`:\n\n```\n+Oyen\n+Rex\nRex bersuara\nAkhir blok\n-Rex\nOyen bersuara\nAkhir main\n-Oyen\n```" + WS_EN,
         "One line: two names.", "Eight lines as in the example.", "The two names differ; each is one word."),
     ar=("مالك وحيد", "الكائن المنشأ بـ `new` يجب حذفه يدويًا بـ `delete`. **`unique_ptr<T>`** من `<memory>` يتولى هذه المهمة: يملك كائنه وحده ويهدمه حين يخرج `unique_ptr` نفسه من النطاق. يُنشأ الكائن بـ `make_unique<T>(المعطيات)` ويُستعمل بـ `->` كالمؤشر العادي.\n\n"
         "أنشئ صنفًا `Hewan` (حيوان؛ الخاصية `string nama`): الباني يطبع `+<الاسم>` والهادم يطبع `-<الاسم>` و `void bersuara() const` تطبع `<الاسم> bersuara` (يُصدر صوتًا).\n\n"
         "اقرأ اسمين a و b. في `main` وبلا `new` وبلا `delete`:\n\n1. أنشئ `unique_ptr<Hewan> pertama` يحمل الحيوان a؛\n2. افتح كتلة `{ ... }`؛ وداخلها أنشئ `unique_ptr<Hewan> kedua` يحمل الحيوان b واستدعِ `kedua->bersuara()` واطبع `Akhir blok` (نهاية الكتلة)؛ ثم أغلق الكتلة؛\n3. استدعِ `pertama->bersuara()` واطبع `Akhir main` (نهاية main).\n\nعند `Oyen Rex`:\n\n```\n+Oyen\n+Rex\nRex bersuara\nAkhir blok\n-Rex\nOyen bersuara\nAkhir main\n-Oyen\n```" + WS_AR,
         "سطر واحد: اسمان.", "ثمانية أسطر كما في المثال.", "الاسمان مختلفان؛ وكل منهما كلمة واحدة."))

# ================================= MUDAH (8) =================================

soal("ubah-ke-teks", "mudah", "trimmed",
     KATA + HURUF + '''n = [4, 3][i] if i < 2 else r.randint(2, 8)
print(n)
for k in range(n):
    j = ['int', 'bool', 'kar', 'kata'][k] if i == 0 else r.choice(['int', 'bool', 'kar', 'kata'])
    if j == 'int':
        print(j, r.randint(-999, 999))
    elif j == 'bool':
        print(j, r.randint(0, 1))
    elif j == 'kar':
        print(j, r.choice(HURUF))
    else:
        print(j, r.choice(KATA))
''',
     program(r'''
template <typename T>
string keTeks(const T &x) {
    return to_string(x);
}

template <>
string keTeks<bool>(const bool &x) {
    if (x) {
        return "ya";
    }
    return "tidak";
}

template <>
string keTeks<char>(const char &x) {
    string hasil = "'";
    hasil += x;
    hasil += "'";
    return hasil;
}

template <>
string keTeks<string>(const string &x) {
    return "\"" + x + "\"";
}''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        string jenis;
        cin >> jenis;
        if (jenis == "int") {
            int x;
            cin >> x;
            cout << keTeks(x) << endl;
        } else if (jenis == "bool") {
            int x;
            cin >> x;
            bool b = (x == 1);
            cout << keTeks(b) << endl;
        } else if (jenis == "kar") {
            char c;
            cin >> c;
            cout << keTeks(c) << endl;
        } else {
            string s;
            cin >> s;
            cout << keTeks(s) << endl;
        }
    }''', "string"), wajib=WF,
     id=("Ubah ke Teks", "Satu fungsi template boleh mempunyai **beberapa** spesialisasi penuh, satu untuk tiap tipe yang perlu perlakuan khusus.\n\n"
         "Tulis `template <typename T> string keTeks(const T &x)` yang mengembalikan `to_string(x)`. Lalu tulis tiga spesialisasinya:\n\n"
         "- `keTeks<bool>` mengembalikan `ya` atau `tidak`;\n- `keTeks<char>` mengembalikan karakter itu di antara tanda petik tunggal, misalnya `'k'`;\n- `keTeks<string>` mengembalikan teks itu di antara tanda petik ganda, misalnya `\"api\"`.\n\n"
         "Baca n, lalu n baris berisi jenis (`int`, `bool`, `kar`, `kata`) dan nilainya (untuk `bool`: 1 atau 0). Simpan nilai di variabel `int`, `bool`, `char`, atau `string`, lalu cetak hasil `keTeks`.\n\n"
         "Contoh: `int 5`, `bool 0`, `kar k`, `kata api` →\n\n```\n5\ntidak\n'k'\n\"api\"\n```" + WF_ID,
         "Baris pertama: n. Lalu n baris: jenis dan nilai.", "n baris.", "1 ≤ n ≤ 8; bilangan antara −999 dan 999; karakter dan kata huruf kecil."),
     en=("Convert to Text", "One function template may have **several** full specialisations, one for each type that needs special treatment.\n\n"
         "Write `template <typename T> string keTeks(const T &x)` (to text) returning `to_string(x)`. Then write three specialisations of it:\n\n"
         "- `keTeks<bool>` returns `ya` (yes) or `tidak` (no);\n- `keTeks<char>` returns the character between single quotes, e.g. `'k'`;\n- `keTeks<string>` returns the text between double quotes, e.g. `\"api\"`.\n\n"
         "Read n, then n lines with a kind (`int`, `bool`, `kar` for a character, `kata` for a word) and its value (for `bool`: 1 or 0). Keep the value in an `int`, `bool`, `char` or `string` variable, then print the result of `keTeks`.\n\n"
         "Example: `int 5`, `bool 0`, `kar k`, `kata api` →\n\n```\n5\ntidak\n'k'\n\"api\"\n```" + WF_EN,
         "First line: n. Then n lines: kind and value.", "n lines.", "1 ≤ n ≤ 8; numbers between −999 and 999; characters and words are lowercase letters."),
     ar=("التحويل إلى نص", "قالب الدالة الواحد يجوز أن يكون له **عدة** تخصيصات كاملة، واحد لكل نوع يحتاج معاملة خاصة.\n\n"
         "اكتب `template <typename T> string keTeks(const T &x)` (إلى نص) تُرجع `to_string(x)`. ثم اكتب ثلاثة تخصيصات لها:\n\n"
         "- `keTeks<bool>` تُرجع `ya` (نعم) أو `tidak` (لا)؛\n- `keTeks<char>` تُرجع الحرف بين علامتي اقتباس مفردتين مثل `'k'`؛\n- `keTeks<string>` تُرجع النص بين علامتي اقتباس مزدوجتين مثل `\"api\"`.\n\n"
         "اقرأ n ثم n سطرًا في كل منها نوع (`int` أو `bool` أو `kar` للحرف أو `kata` للكلمة) وقيمته (مع `bool`: 1 أو 0). احفظ القيمة في متغير `int` أو `bool` أو `char` أو `string` ثم اطبع ناتج `keTeks`.\n\n"
         "مثال: `int 5` و `bool 0` و `kar k` و `kata api` ←\n\n```\n5\ntidak\n'k'\n\"api\"\n```" + WF_AR,
         "السطر الأول: n. ثم n سطرًا: النوع والقيمة.", "n سطرًا.", "1 ≤ n ≤ 8؛ الأعداد بين −999 و 999؛ الأحرف والكلمات بأحرف صغيرة."))

soal("terbesar-cstring", "mudah", "trimmed",
     KATA + HURUF + '''AWALAN = ['buku', 'bukit', 'bukan', 'bulan', 'bula', 'bu']
j = ['teks', 'int', 'kar'][i % 3]
if j == 'int':
    print(j, r.randint(-99, 99), r.randint(-99, 99))
elif j == 'kar':
    print(j, r.choice(HURUF), r.choice(HURUF))
elif i in (3, 9):
    print(j, *r.sample(AWALAN, 2))
elif i == 6:
    print(j, *[r.choice(KATA)] * 2)
else:
    print(j, *r.sample(KATA, 2))
''',
     program(r'''
template <typename T>
T terbesar(T a, T b) {
    if (a < b) {
        return b;
    }
    return a;
}

template <>
const char *terbesar<const char *>(const char *a, const char *b) {
    if (strcmp(a, b) < 0) {
        return b;
    }
    return a;
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "int") {
        int a, b;
        cin >> a >> b;
        cout << "Terbesar: " << terbesar(a, b) << endl;
    } else if (jenis == "kar") {
        char a, b;
        cin >> a >> b;
        cout << "Terbesar: " << terbesar(a, b) << endl;
    } else {
        char a[32], b[32];
        cin >> a >> b;
        const char *pa = a;
        const char *pb = b;
        cout << "Terbesar: " << terbesar(pa, pb) << endl;
    }''', "string", "cstring"), wajib=WF,
     id=("Terbesar untuk const char *", "Fungsi template `terbesar(a, b)` membandingkan dengan `<`. Untuk `int` dan `char` itu benar. Untuk `const char *` (string gaya C), `a < b` membandingkan **alamat**, bukan isi teksnya — hasilnya tidak ada hubungannya dengan urutan abjad. Inilah contoh klasik kapan spesialisasi dibutuhkan.\n\n"
         "Tulis `template <typename T> T terbesar(T a, T b)` yang mengembalikan b bila `a < b`, selain itu a.\n\n"
         "Tulis spesialisasi penuhnya, `template <> const char *terbesar<const char *>(const char *a, const char *b)`, yang membandingkan isi teks dengan `strcmp` dari `<cstring>`: kembalikan b bila `strcmp(a, b) < 0`, selain itu a.\n\n"
         "Baca jenis dan dua nilai: `int` (dua bilangan), `kar` (dua karakter), atau `teks` (dua kata; baca ke `char a[32], b[32]` dan kirim sebagai `const char *`). Cetak `Terbesar: <hasil>`.\n\nContoh: `int 3 9` → `Terbesar: 9`; `kar k c` → `Terbesar: k`; `teks buku bukit` → `Terbesar: buku`." + WF_ID,
         "Satu baris: jenis dan dua nilai.", "Satu baris.", "Bilangan antara −99 dan 99; karakter dan kata huruf kecil; kata paling panjang 20 huruf."),
     en=("The Larger One, for const char *", "The function template `terbesar(a, b)` (largest) compares with `<`. For `int` and `char` that is right. For `const char *` (C-style strings), `a < b` compares **addresses**, not the text — the result has nothing to do with alphabetical order. This is the classic case where a specialisation is needed.\n\n"
         "Write `template <typename T> T terbesar(T a, T b)` returning b if `a < b`, otherwise a.\n\n"
         "Write its full specialisation, `template <> const char *terbesar<const char *>(const char *a, const char *b)`, which compares the text with `strcmp` from `<cstring>`: return b if `strcmp(a, b) < 0`, otherwise a.\n\n"
         "Read a kind and two values: `int` (two numbers), `kar` (two characters) or `teks` (two words; read them into `char a[32], b[32]` and pass them as `const char *`). Print `Terbesar: <result>`.\n\nExamples: `int 3 9` → `Terbesar: 9`; `kar k c` → `Terbesar: k`; `teks buku bukit` → `Terbesar: buku`." + WF_EN,
         "One line: the kind and two values.", "One line.", "Numbers between −99 and 99; characters and words are lowercase letters; a word has at most 20 letters."),
     ar=("الأكبر للنوع const char *", "قالب الدالة `terbesar(a, b)` (الأكبر) يقارن بـ `<`. وهذا صحيح مع `int` و `char`. أما مع `const char *` (نصوص أسلوب C) فإن `a < b` تقارن **العناوين** لا محتوى النص — فلا علاقة للنتيجة بالترتيب الأبجدي. هذا هو المثال المعروف لحاجة التخصيص.\n\n"
         "اكتب `template <typename T> T terbesar(T a, T b)` تُرجع b إذا كان `a < b` وإلا a.\n\n"
         "اكتب تخصيصها الكامل `template <> const char *terbesar<const char *>(const char *a, const char *b)` الذي يقارن محتوى النص بـ `strcmp` من `<cstring>`: أرجِع b إذا كان `strcmp(a, b) < 0` وإلا a.\n\n"
         "اقرأ نوعًا وقيمتين: `int` (عددان) أو `kar` (حرفان) أو `teks` (كلمتان؛ اقرأهما إلى `char a[32], b[32]` ومرِّرهما على أنهما `const char *`). اطبع `Terbesar: <الناتج>`.\n\nأمثلة: `int 3 9` ← `Terbesar: 9`؛ `kar k c` ← `Terbesar: k`؛ `teks buku bukit` ← `Terbesar: buku`." + WF_AR,
         "سطر واحد: النوع وقيمتان.", "سطر واحد.", "الأعداد بين −99 و 99؛ الأحرف والكلمات بأحرف صغيرة؛ الكلمة 20 حرفًا على الأكثر."))

soal("antrean-melingkar", "mudah", "trimmed",
     KATA + '''kap = [2, 3][i] if i < 2 else r.randint(2, 4)
m = [6, 7][i] if i < 2 else r.randint(5, 16)
print('int' if i % 2 == 0 else 'kata', kap)
if i == 2:
    print('keluar')
for _ in range(m):
    if r.random() < 0.6:
        print('masuk', r.randint(1, 99) if i % 2 == 0 else r.choice(KATA))
    else:
        print('keluar')
print('selesai')
''',
     program(r'''
template <typename T>
class Antrean {
private:
    T *data;
    int kapasitas;
    int depan = 0;
    int banyak = 0;

public:
    Antrean(int kap) : data(new T[kap]), kapasitas(kap) {
    }

    ~Antrean() {
        delete[] data;
    }

    bool masuk(const T &x) {
        if (banyak == kapasitas) {
            return false;
        }
        data[(depan + banyak) % kapasitas] = x;
        banyak++;
        return true;
    }

    bool keluar(T &x) {
        if (banyak == 0) {
            return false;
        }
        x = data[depan];
        depan = (depan + 1) % kapasitas;
        banyak--;
        return true;
    }

    int ukuran() const {
        return banyak;
    }
};

template <typename T>
void proses(int kap) {
    Antrean<T> antrean(kap);
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        T x;
        if (perintah == "masuk") {
            cin >> x;
            if (antrean.masuk(x)) {
                cout << "Masuk: " << x << endl;
            } else {
                cout << "Penuh" << endl;
            }
        } else if (antrean.keluar(x)) {
            cout << "Keluar: " << x << endl;
        } else {
            cout << "Kosong" << endl;
        }
        cin >> perintah;
    }
    cout << "Sisa: " << antrean.ukuran() << endl;
}''', r'''    string jenis;
    int kap;
    cin >> jenis >> kap;
    if (jenis == "int") {
        proses<int>(kap);
    } else {
        proses<string>(kap);
    }''', "string"), wajib=WC,
     id=("Antrean Melingkar Generik", "Tulis ulang antrean (queue) melingkar dari SDA sebagai class template.\n\n"
         "`template <typename T> class Antrean` menyimpan elemennya di larik dinamis `T *data` berkapasitas tetap (`new T[kap]` di konstruktor `Antrean(int kap)`, `delete[]` di destruktor), dengan indeks `depan` dan banyak elemen `banyak`. Elemen baru ditaruh di indeks `(depan + banyak) % kapasitas`.\n\n"
         "- `bool masuk(const T &x)` — menambah di belakang; `false` bila penuh;\n- `bool keluar(T &x)` — mengeluarkan elemen terdepan ke x; `false` bila kosong;\n- `int ukuran() const`.\n\n"
         "Baris pertama masukan: jenis (`int` atau `kata`) dan kapasitas. Lalu perintah sampai `selesai`:\n\n- `masuk <x>` → `Masuk: <x>`, atau `Penuh`;\n- `keluar` → `Keluar: <x>`, atau `Kosong`.\n\nTerakhir cetak `Sisa: <banyak elemen>`.\n\n"
         "Contoh: `int 2`; `masuk 5`, `masuk 8`, `masuk 9`, `keluar`, `masuk 9`, `keluar` →\n\n```\nMasuk: 5\nMasuk: 8\nPenuh\nKeluar: 5\nMasuk: 9\nKeluar: 8\nSisa: 1\n```" + WC_ID,
         "Baris pertama: jenis dan kapasitas. Lalu satu perintah per baris, diakhiri `selesai`.", "Satu baris per perintah, lalu baris `Sisa`.", "Kapasitas 2 sampai 4; paling banyak 17 perintah; bilangan 1 sampai 99; kata tanpa spasi."),
     en=("A Generic Circular Queue", "Rewrite the circular queue from the data-structures course as a class template.\n\n"
         "`template <typename T> class Antrean` (queue) keeps its elements in a dynamic array `T *data` of fixed capacity (`new T[kap]` in the constructor `Antrean(int kap)`, `delete[]` in the destructor), with the index `depan` (front) and the element count `banyak`. A new element goes to index `(depan + banyak) % kapasitas`.\n\n"
         "- `bool masuk(const T &x)` — add at the back; `false` if full;\n- `bool keluar(T &x)` — remove the front element into x; `false` if empty;\n- `int ukuran() const` — the size.\n\n"
         "First input line: the kind (`int` or `kata`, words) and the capacity. Then commands until `selesai` (done):\n\n- `masuk <x>` → `Masuk: <x>`, or `Penuh` (full);\n- `keluar` → `Keluar: <x>`, or `Kosong` (empty).\n\nFinally print `Sisa: <number of elements>` (remaining).\n\n"
         "Example: `int 2`; `masuk 5`, `masuk 8`, `masuk 9`, `keluar`, `masuk 9`, `keluar` →\n\n```\nMasuk: 5\nMasuk: 8\nPenuh\nKeluar: 5\nMasuk: 9\nKeluar: 8\nSisa: 1\n```" + WC_EN,
         "First line: the kind and the capacity. Then one command per line, ending with `selesai`.", "One line per command, then the `Sisa` line.", "Capacity 2 to 4; at most 17 commands; numbers 1 to 99; words contain no spaces."),
     ar=("طابور دائري عام", "أعد كتابة الطابور الدائري من مقرر هياكل البيانات على هيئة قالب صنف.\n\n"
         "`template <typename T> class Antrean` (طابور) يحفظ عناصره في مصفوفة ديناميكية `T *data` ثابتة السعة (`new T[kap]` في الباني `Antrean(int kap)` و `delete[]` في الهادم)، مع الفهرس `depan` (المقدمة) وعدد العناصر `banyak`. العنصر الجديد يوضع في الفهرس `(depan + banyak) % kapasitas`.\n\n"
         "- `bool masuk(const T &x)` — تضيف في المؤخرة؛ و `false` إذا امتلأ؛\n- `bool keluar(T &x)` — تُخرج عنصر المقدمة إلى x؛ و `false` إذا كان فارغًا؛\n- `int ukuran() const` — الحجم.\n\n"
         "السطر الأول من المدخل: النوع (`int` أو `kata` أي كلمات) والسعة. ثم أوامر حتى `selesai` (انتهى):\n\n- `masuk <x>` ← `Masuk: <x>` أو `Penuh` (ممتلئ)؛\n- `keluar` ← `Keluar: <x>` أو `Kosong` (فارغ).\n\nوفي النهاية اطبع `Sisa: <عدد العناصر>` (الباقي).\n\n"
         "مثال: `int 2`؛ ثم `masuk 5` و `masuk 8` و `masuk 9` و `keluar` و `masuk 9` و `keluar` ←\n\n```\nMasuk: 5\nMasuk: 8\nPenuh\nKeluar: 5\nMasuk: 9\nKeluar: 8\nSisa: 1\n```" + WC_AR,
         "السطر الأول: النوع والسعة. ثم أمر في كل سطر، وتنتهي بـ `selesai`.", "سطر لكل أمر ثم سطر `Sisa`.", "السعة من 2 إلى 4؛ 17 أمرًا على الأكثر؛ الأعداد من 1 إلى 99؛ الكلمات بلا مسافات."))

soal("frekuensi-kata", "mudah", "trimmed",
     KATA + '''n = [5, 6][i] if i < 2 else (1 if i == 2 else r.randint(2, 15))
pilihan = r.sample(KATA, r.randint(1, 5))
print(n)
print(*[r.choice(pilihan) for _ in range(n)])
''',
     program("", r'''    int n;
    cin >> n;
    map<string, int> banyak;
    for (int k = 0; k < n; k++) {
        string kata;
        cin >> kata;
        banyak[kata]++;
    }
    for (const auto &p : banyak) {
        cout << p.first << ": " << p.second << endl;
    }''', "string", "map"), wajib=WK,
     id=("Frekuensi Kata", "`map<string, int>` dari `<map>` memasangkan kunci dengan nilai. `banyak[kata]` membuat pasangan baru bernilai 0 bila kuncinya belum ada, jadi `banyak[kata]++` langsung menghitung. Perulangan `for (const auto &p : banyak)` mengunjungi pasangan **menurut urutan kunci**; `p.first` kuncinya, `p.second` nilainya.\n\n"
         "Baca n lalu n kata. Cetak setiap kata yang muncul beserta banyak kemunculannya, `<kata>: <banyak>`, menurut urutan abjad.\n\nContoh: `api air api tanah api` →\n\n```\nair: 1\napi: 3\ntanah: 1\n```" + WK_ID,
         "Baris pertama: n. Baris kedua: n kata.", "Satu baris per kata yang berbeda.", "1 ≤ n ≤ 15; kata terdiri atas huruf kecil."),
     en=("Word Frequency", "A `map<string, int>` from `<map>` pairs keys with values. `banyak[kata]` creates a new pair with value 0 if the key is not there yet, so `banyak[kata]++` counts directly. The loop `for (const auto &p : banyak)` visits the pairs **in key order**; `p.first` is the key, `p.second` the value.\n\n"
         "Read n and then n words. Print every word that occurs with its number of occurrences, `<word>: <count>`, in alphabetical order.\n\nExample: `api air api tanah api` →\n\n```\nair: 1\napi: 3\ntanah: 1\n```" + WK_EN,
         "First line: n. Second line: n words.", "One line per distinct word.", "1 ≤ n ≤ 15; words consist of lowercase letters."),
     ar=("تكرار الكلمات", "`map<string, int>` من `<map>` تقرن المفاتيح بالقيم. `banyak[kata]` تنشئ زوجًا جديدًا قيمته 0 إن لم يكن المفتاح موجودًا، ولذلك `banyak[kata]++` تعدّ مباشرة. والحلقة `for (const auto &p : banyak)` تزور الأزواج **بترتيب المفاتيح**؛ و `p.first` المفتاح و `p.second` القيمة.\n\n"
         "اقرأ n ثم n كلمة. اطبع كل كلمة ظهرت مع عدد مرات ظهورها `<الكلمة>: <العدد>` بالترتيب الأبجدي.\n\nمثال: `api air api tanah api` ←\n\n```\nair: 1\napi: 3\ntanah: 1\n```" + WK_AR,
         "السطر الأول: n. السطر الثاني: n كلمة.", "سطر لكل كلمة مختلفة.", "1 ≤ n ≤ 15؛ الكلمات بأحرف صغيرة."))

soal("peringkat-nilai", "mudah", "trimmed",
     NAMA + '''n = [4, 3][i] if i < 2 else (1 if i == 2 else r.randint(2, 8))
print(n)
for nama in r.sample(NAMA, n):
    print(nama, r.choice([60, 70, 80, 90]) if i % 2 == 0 else r.randint(0, 100))
''',
     program("", r'''    int n;
    cin >> n;
    vector<pair<string, int>> daftar;
    for (int k = 0; k < n; k++) {
        string nama;
        int nilai;
        cin >> nama >> nilai;
        daftar.push_back(make_pair(nama, nilai));
    }
    sort(daftar.begin(), daftar.end(), [](const pair<string, int> &a, const pair<string, int> &b) {
        if (a.second != b.second) {
            return a.second > b.second;
        }
        return a.first < b.first;
    });
    for (int k = 0; k < n; k++) {
        cout << k + 1 << ". " << daftar[k].first << " " << daftar[k].second << endl;
    }''', "string", "vector", "utility", "algorithm"), wajib=WA,
     id=("Peringkat Nilai", "`sort` menerima argumen ketiga: fungsi pembanding yang menjawab \"apakah a harus berada di depan b?\". Paling ringkas ditulis sebagai **lambda**: `[](const T &a, const T &b) { return ...; }`.\n\n"
         "Baca n, lalu n baris berisi nama dan nilai. Simpan sebagai `vector<pair<string, int>>` (`first` nama, `second` nilai). Urutkan dengan `sort` dan lambda: nilai **tertinggi dulu**; bila nilainya sama, nama menurut abjad. Cetak `<peringkat>. <nama> <nilai>`.\n\n"
         "Contoh: `Budi 80`, `Andi 90`, `Citra 80` →\n\n```\n1. Andi 90\n2. Budi 80\n3. Citra 80\n```" + WA_ID,
         "Baris pertama: n. Lalu n baris: nama dan nilai.", "n baris.", "1 ≤ n ≤ 8; nama berbeda-beda, satu kata; nilai 0 sampai 100"),
     en=("Ranking the Scores", "`sort` accepts a third argument: a comparison function that answers \"must a come before b?\". It is most briefly written as a **lambda**: `[](const T &a, const T &b) { return ...; }`.\n\n"
         "Read n, then n lines with a name and a score. Keep them as a `vector<pair<string, int>>` (`first` the name, `second` the score). Sort with `sort` and a lambda: **highest** score first; for equal scores, names in alphabetical order. Print `<rank>. <name> <score>`.\n\n"
         "Example: `Budi 80`, `Andi 90`, `Citra 80` →\n\n```\n1. Andi 90\n2. Budi 80\n3. Citra 80\n```" + WA_EN,
         "First line: n. Then n lines: name and score.", "n lines.", "1 ≤ n ≤ 8; all names differ and are one word; scores 0 to 100"),
     ar=("ترتيب الدرجات", "`sort` تقبل معطًى ثالثًا: دالة مقارنة تجيب عن السؤال «هل يجب أن يسبق a العنصرَ b؟». وأوجز كتابة لها **lambda**: `[](const T &a, const T &b) { return ...; }`.\n\n"
         "اقرأ n ثم n سطرًا فيها اسم ودرجة. احفظها في `vector<pair<string, int>>` (`first` الاسم و `second` الدرجة). رتّبها بـ `sort` و lambda: الدرجة **الأعلى أولًا**؛ وعند تساوي الدرجات فالأسماء بالترتيب الأبجدي. اطبع `<المرتبة>. <الاسم> <الدرجة>`.\n\n"
         "مثال: `Budi 80` و `Andi 90` و `Citra 80` ←\n\n```\n1. Andi 90\n2. Budi 80\n3. Citra 80\n```" + WA_AR,
         "السطر الأول: n. ثم n سطرًا: الاسم والدرجة.", "n سطرًا.", "1 ≤ n ≤ 8؛ الأسماء مختلفة وكل منها كلمة واحدة؛ الدرجات من 0 إلى 100"))

soal("antrean-loket", "mudah", "trimmed",
     NAMA + '''m = [6, 7][i] if i < 2 else r.randint(4, 14)
if i == 2:
    print('layani')
for _ in range(m):
    p = r.random()
    if p < 0.5:
        print('datang', r.choice(NAMA))
    elif p < 0.85:
        print('layani')
    else:
        print('jumlah')
print('selesai')
''',
     program("", r'''    queue<string> antrean;
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        if (perintah == "datang") {
            string nama;
            cin >> nama;
            antrean.push(nama);
        } else if (perintah == "layani") {
            if (antrean.empty()) {
                cout << "Antrean kosong" << endl;
            } else {
                cout << "Melayani " << antrean.front() << endl;
                antrean.pop();
            }
        } else {
            cout << "Menunggu: " << antrean.size() << endl;
        }
        cin >> perintah;
    }
    cout << "Sisa: " << antrean.size() << endl;''', "string", "queue"), wajib=WK,
     id=("Antrean Loket", "`queue<T>` dari `<queue>` adalah antrean siap pakai: `push(x)` menambah di belakang, `front()` melihat yang terdepan, `pop()` membuang yang terdepan, `empty()`, `size()`. Memanggil `front()` atau `pop()` pada antrean kosong tidak boleh dilakukan — periksa `empty()` dulu.\n\n"
         "Simulasikan loket dengan `queue<string>`. Perintah dibaca sampai `selesai`:\n\n- `datang <nama>` — orang itu masuk antrean (tidak mencetak apa-apa);\n- `layani` — cetak `Melayani <nama terdepan>` dan keluarkan dia; bila antrean kosong, cetak `Antrean kosong`;\n- `jumlah` — cetak `Menunggu: <banyak orang>`.\n\nTerakhir cetak `Sisa: <banyak orang>`.\n\n"
         "Contoh: `datang Budi`, `datang Citra`, `layani`, `jumlah`, `layani`, `layani` →\n\n```\nMelayani Budi\nMenunggu: 1\nMelayani Citra\nAntrean kosong\nSisa: 0\n```" + WK_ID,
         "Satu perintah per baris, diakhiri `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 15 perintah; nama satu kata (nama yang sama boleh datang lagi)."),
     en=("The Counter Queue", "`queue<T>` from `<queue>` is a ready-made queue: `push(x)` adds at the back, `front()` looks at the first, `pop()` drops the first, `empty()`, `size()`. Calling `front()` or `pop()` on an empty queue is not allowed — check `empty()` first.\n\n"
         "Simulate a service counter with a `queue<string>`. Commands are read until `selesai` (done):\n\n- `datang <name>` (arrive) — that person joins the queue (prints nothing);\n- `layani` (serve) — print `Melayani <first name>` and remove that person; if the queue is empty, print `Antrean kosong` (queue empty);\n- `jumlah` (count) — print `Menunggu: <number of people>` (waiting).\n\nFinally print `Sisa: <number of people>` (remaining).\n\n"
         "Example: `datang Budi`, `datang Citra`, `layani`, `jumlah`, `layani`, `layani` →\n\n```\nMelayani Budi\nMenunggu: 1\nMelayani Citra\nAntrean kosong\nSisa: 0\n```" + WK_EN,
         "One command per line, ending with `selesai`.", "Lines as in the example.", "At most 15 commands; a name is one word (the same name may arrive again)."),
     ar=("طابور الشبّاك", "`queue<T>` من `<queue>` طابور جاهز: `push(x)` تضيف في المؤخرة و `front()` تنظر إلى الأول و `pop()` تحذف الأول و `empty()` و `size()`. لا يجوز استدعاء `front()` أو `pop()` على طابور فارغ — افحص `empty()` أولًا.\n\n"
         "حاكِ شبّاك خدمة بـ `queue<string>`. تُقرأ الأوامر حتى `selesai` (انتهى):\n\n- `datang <الاسم>` (وصل) — ينضم الشخص إلى الطابور (لا يُطبع شيء)؛\n- `layani` (اخدم) — اطبع `Melayani <الاسم الأول>` وأخرجه؛ وإذا كان الطابور فارغًا فاطبع `Antrean kosong` (الطابور فارغ)؛\n- `jumlah` (العدد) — اطبع `Menunggu: <عدد الأشخاص>` (ينتظرون).\n\nوفي النهاية اطبع `Sisa: <عدد الأشخاص>` (الباقي).\n\n"
         "مثال: `datang Budi` و `datang Citra` و `layani` و `jumlah` و `layani` و `layani` ←\n\n```\nMelayani Budi\nMenunggu: 1\nMelayani Citra\nAntrean kosong\nSisa: 0\n```" + WK_AR,
         "أمر في كل سطر، وتنتهي بـ `selesai`.", "أسطر كما في المثال.", "15 أمرًا على الأكثر؛ الاسم كلمة واحدة (قد يصل الاسم نفسه مرة أخرى)."))

soal("pindah-kepemilikan", "mudah", "trimmed",
     SATUAN + '''m = [3, 2][i] if i < 2 else r.randint(1, 6)
print(*r.sample(SATUAN, 2))
print(m)
for _ in range(m):
    print(r.choice(['ke-kanan', 'ke-kiri']))
''',
     program(r'''
class Kunci {
private:
    string nama;

public:
    Kunci(const string &n) : nama(n) {
        cout << "+" << nama << endl;
    }

    ~Kunci() {
        cout << "-" << nama << endl;
    }

    string getNama() const {
        return nama;
    }
};

string isi(const unique_ptr<Kunci> &p) {
    if (p == nullptr) {
        return "kosong";
    }
    return p->getNama();
}''', r'''    string a, b;
    int m;
    cin >> a >> b >> m;
    unique_ptr<Kunci> kiri = make_unique<Kunci>(a);
    unique_ptr<Kunci> kanan = make_unique<Kunci>(b);
    for (int k = 0; k < m; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "ke-kanan") {
            kanan = move(kiri);
        } else {
            kiri = move(kanan);
        }
        cout << "kiri: " << isi(kiri) << ", kanan: " << isi(kanan) << endl;
    }
    cout << "Selesai" << endl;
    kanan.reset();
    kiri.reset();''', "string", "memory", "utility"), wajib=WS,
     id=("Pindah Kepemilikan", "`unique_ptr` tidak bisa disalin — pemiliknya harus tetap satu. Yang bisa dilakukan adalah **memindahkan** kepemilikan: `kanan = move(kiri);`. Sesudah itu `kiri` kosong (`nullptr`). Bila `kanan` sebelumnya memiliki objek lain, objek lama itu **dihancurkan** saat itu juga. Memindahkan dari `unique_ptr` yang kosong membuat tujuannya ikut kosong.\n\n"
         "Buat class `Kunci` (atribut `string nama`, `getNama()`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`.\n\n"
         "Baca dua nama a dan b, lalu m. Buat `unique_ptr<Kunci> kiri` (kunci a), kemudian `unique_ptr<Kunci> kanan` (kunci b). Lalu untuk tiap perintah:\n\n- `ke-kanan` → `kanan = move(kiri);`\n- `ke-kiri` → `kiri = move(kanan);`\n\ndan sesudahnya cetak `kiri: <isi>, kanan: <isi>`, dengan isi berupa nama kunci atau `kosong`.\n\n"
         "Setelah semua perintah, cetak `Selesai`, lalu panggil `kanan.reset();` kemudian `kiri.reset();`.\n\n"
         "Contoh: `Alfa Bravo`, perintah `ke-kanan`, `ke-kanan`, `ke-kiri` →\n\n```\n+Alfa\n+Bravo\n-Bravo\nkiri: kosong, kanan: Alfa\n-Alfa\nkiri: kosong, kanan: kosong\nkiri: kosong, kanan: kosong\nSelesai\n```" + WS_ID,
         "Baris pertama: a dan b. Baris kedua: m. Lalu m baris perintah.", "Baris-baris seperti contoh.", "1 ≤ m ≤ 6; kedua nama berbeda."),
     en=("Moving Ownership", "A `unique_ptr` cannot be copied — there must remain one owner. What can be done is to **move** ownership: `kanan = move(kiri);`. Afterwards `kiri` is empty (`nullptr`). If `kanan` owned another object before, that old object is **destroyed** at that moment. Moving from an empty `unique_ptr` makes the target empty too.\n\n"
         "Make a class `Kunci` (key; attribute `string nama`, `getNama()`): the constructor prints `+<name>`, the destructor prints `-<name>`.\n\n"
         "Read two names a and b, then m. Create `unique_ptr<Kunci> kiri` (left; key a), then `unique_ptr<Kunci> kanan` (right; key b). Then for each command:\n\n- `ke-kanan` (to the right) → `kanan = move(kiri);`\n- `ke-kiri` (to the left) → `kiri = move(kanan);`\n\nand after it print `kiri: <content>, kanan: <content>`, where the content is the key's name or `kosong` (empty).\n\n"
         "After all commands print `Selesai` (done), then call `kanan.reset();` and then `kiri.reset();`.\n\n"
         "Example: `Alfa Bravo`, commands `ke-kanan`, `ke-kanan`, `ke-kiri` →\n\n```\n+Alfa\n+Bravo\n-Bravo\nkiri: kosong, kanan: Alfa\n-Alfa\nkiri: kosong, kanan: kosong\nkiri: kosong, kanan: kosong\nSelesai\n```" + WS_EN,
         "First line: a and b. Second line: m. Then m command lines.", "Lines as in the example.", "1 ≤ m ≤ 6; the two names differ."),
     ar=("نقل الملكية", "`unique_ptr` لا يُنسخ — يجب أن يبقى المالك واحدًا. الممكن هو **نقل** الملكية: `kanan = move(kiri);`. وبعدها يصير `kiri` فارغًا (`nullptr`). وإذا كان `kanan` يملك كائنًا آخر من قبل فإن ذلك الكائن القديم **يُهدم** في تلك اللحظة. والنقل من `unique_ptr` فارغ يجعل الهدف فارغًا أيضًا.\n\n"
         "أنشئ صنفًا `Kunci` (مفتاح؛ الخاصية `string nama` و `getNama()`): الباني يطبع `+<الاسم>` والهادم يطبع `-<الاسم>`.\n\n"
         "اقرأ اسمين a و b ثم m. أنشئ `unique_ptr<Kunci> kiri` (اليسار؛ المفتاح a) ثم `unique_ptr<Kunci> kanan` (اليمين؛ المفتاح b). ثم لكل أمر:\n\n- `ke-kanan` (إلى اليمين) ← `kanan = move(kiri);`\n- `ke-kiri` (إلى اليسار) ← `kiri = move(kanan);`\n\nوبعده اطبع `kiri: <المحتوى>, kanan: <المحتوى>` حيث المحتوى اسم المفتاح أو `kosong` (فارغ).\n\n"
         "بعد كل الأوامر اطبع `Selesai` (انتهى) ثم استدعِ `kanan.reset();` ثم `kiri.reset();`.\n\n"
         "مثال: `Alfa Bravo` والأوامر `ke-kanan` و `ke-kanan` و `ke-kiri` ←\n\n```\n+Alfa\n+Bravo\n-Bravo\nkiri: kosong, kanan: Alfa\n-Alfa\nkiri: kosong, kanan: kosong\nkiri: kosong, kanan: kosong\nSelesai\n```" + WS_AR,
         "السطر الأول: a و b. السطر الثاني: m. ثم m سطر أوامر.", "أسطر كما في المثال.", "1 ≤ m ≤ 6؛ الاسمان مختلفان."))

soal("hitung-pemilik", "mudah", "trimmed",
     '''JUDUL = ['Laporan', 'Skripsi', 'Proposal', 'Notula', 'Kontrak', 'Jurnal']
m = [4, 3][i] if i < 2 else r.randint(1, 8)
perintah = [r.choice(['salin', 'salin', 'salin', 'lepas', 'lepas']) for _ in range(m)]
if i == 2:
    perintah = ['lepas'] + perintah
if i == 3:
    perintah = ['salin', 'salin', 'lepas', 'lepas']
if i == 4:
    perintah = ['salin'] * 3
print(r.choice(JUDUL), len(perintah))
for p in perintah:
    print(p)
''',
     program(r'''
class Dokumen {
private:
    string judul;

public:
    Dokumen(const string &j) : judul(j) {
        cout << "+" << judul << endl;
    }

    ~Dokumen() {
        cout << "-" << judul << endl;
    }
};''', r'''    string judul;
    int m;
    cin >> judul >> m;
    shared_ptr<Dokumen> asli = make_shared<Dokumen>(judul);
    vector<shared_ptr<Dokumen>> salinan;
    for (int k = 0; k < m; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "salin") {
            salinan.push_back(asli);
        } else if (salinan.empty()) {
            cout << "Tidak ada salinan" << endl;
        } else {
            salinan.pop_back();
        }
        cout << "Pemilik: " << asli.use_count() << endl;
    }
    asli.reset();
    cout << "Asli dilepas" << endl;
    cout << "Sisa pemilik: " << salinan.size() << endl;
    salinan.clear();
    cout << "Tamat" << endl;''', "string", "vector", "memory"), wajib=WS,
     id=("Hitung Pemilik", "**`shared_ptr<T>`** boleh disalin: setiap salinan ikut **memiliki** objek yang sama, dan `use_count()` melaporkan banyak pemiliknya. Objek baru dihancurkan ketika pemilik **terakhir** dilepas.\n\n"
         "Buat class `Dokumen` (atribut `string judul`): konstruktor mencetak `+<judul>`, destruktor mencetak `-<judul>`.\n\n"
         "Baca judul dan m. Buat `shared_ptr<Dokumen> asli = make_shared<Dokumen>(judul)` dan `vector<shared_ptr<Dokumen>> salinan` yang kosong. Untuk tiap perintah:\n\n- `salin` → `salinan.push_back(asli);`\n- `lepas` → bila `salinan` kosong cetak `Tidak ada salinan`, selain itu `salinan.pop_back();`\n\nlalu cetak `Pemilik: <asli.use_count()>`.\n\n"
         "Sesudah semua perintah, berurutan: `asli.reset();`, cetak `Asli dilepas`, cetak `Sisa pemilik: <salinan.size()>`, `salinan.clear();`, cetak `Tamat`. Baris `-<judul>` muncul tepat ketika pemilik terakhir hilang.\n\n"
         "Contoh: `Laporan`, perintah `salin`, `salin`, `lepas` →\n\n```\n+Laporan\nPemilik: 2\nPemilik: 3\nPemilik: 2\nAsli dilepas\nSisa pemilik: 1\n-Laporan\nTamat\n```\n\n"
         "Contoh: `Jurnal`, perintah `lepas` →\n\n```\n+Jurnal\nTidak ada salinan\nPemilik: 1\n-Jurnal\nAsli dilepas\nSisa pemilik: 0\nTamat\n```" + WS_ID,
         "Baris pertama: judul dan m. Lalu m baris perintah.", "Baris-baris seperti contoh.", "1 ≤ m ≤ 9; judul satu kata."),
     en=("Counting the Owners", "A **`shared_ptr<T>`** may be copied: every copy **co-owns** the same object, and `use_count()` reports the number of owners. The object is destroyed only when the **last** owner lets go.\n\n"
         "Make a class `Dokumen` (document; attribute `string judul`, the title): the constructor prints `+<title>`, the destructor prints `-<title>`.\n\n"
         "Read the title and m. Create `shared_ptr<Dokumen> asli = make_shared<Dokumen>(judul)` (asli = original) and an empty `vector<shared_ptr<Dokumen>> salinan` (copies). For each command:\n\n- `salin` (copy) → `salinan.push_back(asli);`\n- `lepas` (release) → if `salinan` is empty print `Tidak ada salinan` (no copies), otherwise `salinan.pop_back();`\n\nthen print `Pemilik: <asli.use_count()>` (owners).\n\n"
         "After all commands, in this order: `asli.reset();`, print `Asli dilepas` (original released), print `Sisa pemilik: <salinan.size()>` (owners left), `salinan.clear();`, print `Tamat` (the end). The line `-<title>` appears exactly when the last owner disappears.\n\n"
         "Example: `Laporan`, commands `salin`, `salin`, `lepas` →\n\n```\n+Laporan\nPemilik: 2\nPemilik: 3\nPemilik: 2\nAsli dilepas\nSisa pemilik: 1\n-Laporan\nTamat\n```\n\n"
         "Example: `Jurnal`, command `lepas` →\n\n```\n+Jurnal\nTidak ada salinan\nPemilik: 1\n-Jurnal\nAsli dilepas\nSisa pemilik: 0\nTamat\n```" + WS_EN,
         "First line: the title and m. Then m command lines.", "Lines as in the examples.", "1 ≤ m ≤ 9; the title is one word."),
     ar=("عدّ المالكين", "**`shared_ptr<T>`** يجوز نسخه: كل نسخة **تشارك في ملكية** الكائن نفسه، و `use_count()` تخبر بعدد المالكين. ولا يُهدم الكائن إلا حين يتركه **آخر** مالك.\n\n"
         "أنشئ صنفًا `Dokumen` (مستند؛ الخاصية `string judul` أي العنوان): الباني يطبع `+<العنوان>` والهادم يطبع `-<العنوان>`.\n\n"
         "اقرأ العنوان و m. أنشئ `shared_ptr<Dokumen> asli = make_shared<Dokumen>(judul)` (asli = الأصل) و `vector<shared_ptr<Dokumen>> salinan` (النسخ) فارغًا. لكل أمر:\n\n- `salin` (انسخ) ← `salinan.push_back(asli);`\n- `lepas` (اترك) ← إذا كان `salinan` فارغًا فاطبع `Tidak ada salinan` (لا نسخ) وإلا `salinan.pop_back();`\n\nثم اطبع `Pemilik: <asli.use_count()>` (المالكون).\n\n"
         "بعد كل الأوامر وبهذا الترتيب: `asli.reset();` ثم اطبع `Asli dilepas` (تُرك الأصل) ثم اطبع `Sisa pemilik: <salinan.size()>` (المالكون الباقون) ثم `salinan.clear();` ثم اطبع `Tamat` (النهاية). يظهر السطر `-<العنوان>` لحظة زوال آخر مالك تمامًا.\n\n"
         "مثال: `Laporan` والأوامر `salin` و `salin` و `lepas` ←\n\n```\n+Laporan\nPemilik: 2\nPemilik: 3\nPemilik: 2\nAsli dilepas\nSisa pemilik: 1\n-Laporan\nTamat\n```\n\n"
         "مثال: `Jurnal` والأمر `lepas` ←\n\n```\n+Jurnal\nTidak ada salinan\nPemilik: 1\n-Jurnal\nAsli dilepas\nSisa pemilik: 0\nTamat\n```" + WS_AR,
         "السطر الأول: العنوان و m. ثم m سطر أوامر.", "أسطر كما في المثال.", "1 ≤ m ≤ 9؛ العنوان كلمة واحدة."))

# ============================== MUDAH SEDANG (6) ==============================

soal("larik-bool", "mudah_sedang", "trimmed",
     KATA + '''j = ['bool', 'int', 'bool', 'kata'][i % 4]
n = [6, 4][i] if i < 2 else (1 if i == 2 else r.randint(2, 20))
print(j, n)
if j == 'bool':
    print(*[r.randint(0, 1) for _ in range(n)])
elif j == 'int':
    print(*[r.randint(-99, 99) for _ in range(n)])
else:
    print(*[r.choice(KATA) for _ in range(n)])
''',
     program(r'''
template <typename T>
class Larik {
private:
    T data[20];
    int banyak = 0;

public:
    void tambah(const T &x) {
        data[banyak] = x;
        banyak++;
    }

    int ukuran() const {
        return banyak;
    }

    void cetak() const {
        for (int k = 0; k < banyak; k++) {
            if (k > 0) {
                cout << " ";
            }
            cout << data[k];
        }
        cout << endl;
    }
};

template <>
class Larik<bool> {
private:
    unsigned int bit = 0;
    int banyak = 0;

public:
    void tambah(bool x) {
        if (x) {
            bit = bit | (1u << banyak);
        }
        banyak++;
    }

    int ukuran() const {
        return banyak;
    }

    int hitungBenar() const {
        int hasil = 0;
        for (int k = 0; k < banyak; k++) {
            if (((bit >> k) & 1u) == 1u) {
                hasil++;
            }
        }
        return hasil;
    }

    void cetak() const {
        for (int k = 0; k < banyak; k++) {
            if (((bit >> k) & 1u) == 1u) {
                cout << "1";
            } else {
                cout << "0";
            }
        }
        cout << endl;
    }
};

template <typename T>
void proses(int n) {
    Larik<T> larik;
    for (int k = 0; k < n; k++) {
        T x;
        cin >> x;
        larik.tambah(x);
    }
    larik.cetak();
    cout << "Ukuran: " << larik.ukuran() << endl;
}''', r'''    string jenis;
    int n;
    cin >> jenis >> n;
    if (jenis == "bool") {
        Larik<bool> larik;
        for (int k = 0; k < n; k++) {
            int x;
            cin >> x;
            larik.tambah(x == 1);
        }
        larik.cetak();
        cout << "Ukuran: " << larik.ukuran() << endl;
        cout << "Benar: " << larik.hitungBenar() << endl;
    } else if (jenis == "int") {
        proses<int>(n);
    } else {
        proses<string>(n);
    }''', "string"), wajib=WC,
     id=("Larik Khusus bool", "Sebuah class template juga bisa dispesialisasi penuh: `template <> class Larik<bool> { ... };` adalah class yang **sama sekali terpisah** — isi, penyimpanan, dan method-nya boleh berbeda dari template utamanya. Contoh terkenalnya `vector<bool>`, yang menyimpan tiap nilai dalam satu bit.\n\n"
         "**Template utama** `template <typename T> class Larik`: menyimpan di `T data[20]`; `void tambah(const T &x)`, `int ukuran() const`, dan `void cetak() const` yang mencetak isi dipisah spasi.\n\n"
         "**Spesialisasi** `Larik<bool>`: menyimpan semua nilai dalam **satu** `unsigned int` (nilai ke-k di bit ke-k); `void tambah(bool x)`, `int ukuran() const`, `void cetak() const` yang mencetak `1` / `0` **tanpa spasi**, dan method tambahan `int hitungBenar() const`.\n\n"
         "Baca jenis (`int`, `kata`, atau `bool`) dan n, lalu n nilai (untuk `bool`: 1 atau 0). Masukkan ke `Larik` yang sesuai, panggil `cetak()`, cetak `Ukuran: <ukuran>`; khusus `bool`, cetak juga `Benar: <hitungBenar()>`.\n\n"
         "Contoh: `bool 6` dengan `1 0 1 1 0 0` →\n\n```\n101100\nUkuran: 6\nBenar: 3\n```\n\n`int 4` dengan `7 -2 7 10` →\n\n```\n7 -2 7 10\nUkuran: 4\n```" + WC_ID,
         "Baris pertama: jenis dan n. Baris kedua: n nilai.", "Dua baris, atau tiga untuk `bool`.", "1 ≤ n ≤ 20; bilangan antara −99 dan 99; kata tanpa spasi."),
     en=("An Array Special-Cased for bool", "A class template can be fully specialised too: `template <> class Larik<bool> { ... };` is an **entirely separate** class — its contents, its storage and its methods may differ from the primary template. The well-known example is `vector<bool>`, which keeps each value in one bit.\n\n"
         "**Primary template** `template <typename T> class Larik` (array): stores in `T data[20]`; `void tambah(const T &x)` (add), `int ukuran() const` (size), and `void cetak() const` (print) which prints the contents separated by spaces.\n\n"
         "**Specialisation** `Larik<bool>`: stores all values in **one** `unsigned int` (value number k in bit k); `void tambah(bool x)`, `int ukuran() const`, `void cetak() const` which prints `1` / `0` **without spaces**, and an extra method `int hitungBenar() const` (count the true ones).\n\n"
         "Read the kind (`int`, `kata` for words, or `bool`) and n, then n values (for `bool`: 1 or 0). Put them into the matching `Larik`, call `cetak()`, print `Ukuran: <size>`; for `bool` only, also print `Benar: <hitungBenar()>`.\n\n"
         "Example: `bool 6` with `1 0 1 1 0 0` →\n\n```\n101100\nUkuran: 6\nBenar: 3\n```\n\n`int 4` with `7 -2 7 10` →\n\n```\n7 -2 7 10\nUkuran: 4\n```" + WC_EN,
         "First line: the kind and n. Second line: n values.", "Two lines, or three for `bool`.", "1 ≤ n ≤ 20; numbers between −99 and 99; words contain no spaces."),
     ar=("مصفوفة مخصَّصة للنوع bool", "قالب الصنف يمكن تخصيصه تخصيصًا كاملًا أيضًا: `template <> class Larik<bool> { ... };` صنف **منفصل تمامًا** — محتواه وتخزينه وطرائقه قد تختلف عن القالب الأساسي. والمثال المشهور `vector<bool>` الذي يحفظ كل قيمة في بت واحد.\n\n"
         "**القالب الأساسي** `template <typename T> class Larik` (مصفوفة): يخزّن في `T data[20]`؛ وفيه `void tambah(const T &x)` (أضف) و `int ukuran() const` (الحجم) و `void cetak() const` (اطبع) التي تطبع المحتوى مفصولًا بمسافات.\n\n"
         "**التخصيص** `Larik<bool>`: يخزّن كل القيم في `unsigned int` **واحد** (القيمة رقم k في البت k)؛ وفيه `void tambah(bool x)` و `int ukuran() const` و `void cetak() const` التي تطبع `1` / `0` **بلا مسافات**، وطريقة إضافية `int hitungBenar() const` (عدّ القيم الصحيحة).\n\n"
         "اقرأ النوع (`int` أو `kata` للكلمات أو `bool`) و n ثم n قيمة (مع `bool`: 1 أو 0). أدخلها في `Larik` المناسب واستدعِ `cetak()` واطبع `Ukuran: <الحجم>`؛ ومع `bool` فقط اطبع أيضًا `Benar: <hitungBenar()>`.\n\n"
         "مثال: `bool 6` مع `1 0 1 1 0 0` ←\n\n```\n101100\nUkuran: 6\nBenar: 3\n```\n\n`int 4` مع `7 -2 7 10` ←\n\n```\n7 -2 7 10\nUkuran: 4\n```" + WC_AR,
         "السطر الأول: النوع و n. السطر الثاني: n قيمة.", "سطران، أو ثلاثة مع `bool`.", "1 ≤ n ≤ 20؛ الأعداد بين −99 و 99؛ الكلمات بلا مسافات."))

soal("kotak-pointer", "mudah_sedang", "trimmed",
     '''m = [3, 4][i] if i < 2 else r.randint(1, 6)
perintah = [r.choice(['salinan', 'pointer']) for _ in range(m)]
while perintah.count('pointer') > 4:
    perintah[perintah.index('pointer')] = 'salinan'
if i % 2 == 0:
    print('int', r.randint(1, 50))
else:
    print('kata', r.choice(['ab', 'xy', 'na', 'ha', 'ki', 'tok']))
print(m)
for p in perintah:
    print(p)
''',
     program(r'''
template <typename T>
class Kotak {
private:
    T isi;

public:
    Kotak(const T &x) : isi(x) {
    }

    void gandakan() {
        isi = isi + isi;
    }

    T lihat() const {
        return isi;
    }
};

template <typename T>
class Kotak<T *> {
private:
    T *isi;

public:
    Kotak(T *p) : isi(p) {
    }

    void gandakan() {
        *isi = *isi + *isi;
    }

    T lihat() const {
        return *isi;
    }
};

template <typename T>
void proses() {
    T x;
    int m;
    cin >> x >> m;
    for (int k = 0; k < m; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "salinan") {
            Kotak<T> kotak(x);
            kotak.gandakan();
            cout << "salinan: " << kotak.lihat() << ", x = " << x << endl;
        } else {
            Kotak<T *> kotak(&x);
            kotak.gandakan();
            cout << "pointer: " << kotak.lihat() << ", x = " << x << endl;
        }
    }
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "int") {
        proses<int>();
    } else {
        proses<string>();
    }''', "string"), wajib=WC,
     id=("Kotak untuk Pointer", "**Spesialisasi parsial** tidak menyebut satu tipe tertentu, melainkan satu **pola** tipe. `template <typename T> class Kotak<T *>` dipakai untuk semua tipe pointer — `Kotak<int *>`, `Kotak<string *>`, … — sedangkan tipe lain memakai template utama.\n\n"
         "**Template utama** `template <typename T> class Kotak`: menyimpan **salinan** nilainya (`T isi`); konstruktor `Kotak(const T &x)`; `void gandakan()` menjalankan `isi = isi + isi`; `T lihat() const` mengembalikan `isi`.\n\n"
         "**Spesialisasi parsial** `Kotak<T *>`: menyimpan pointernya (`T *isi`); konstruktor `Kotak(T *p)`; `void gandakan()` menjalankan `*isi = *isi + *isi` — yang berubah adalah variabel **yang ditunjuk**; `T lihat() const` mengembalikan `*isi`.\n\n"
         "Baris pertama: jenis (`int` atau `kata`) dan nilai awal variabel `x`. Lalu m dan m perintah:\n\n- `salinan` → buat `Kotak<T> kotak(x)`, panggil `gandakan()`, cetak `salinan: <kotak.lihat()>, x = <x>`;\n- `pointer` → buat `Kotak<T *> kotak(&x)`, panggil `gandakan()`, cetak `pointer: <kotak.lihat()>, x = <x>`.\n\n(Untuk `string`, `+` menyambung teks.)\n\n"
         "Contoh: `int 5`; `salinan`, `pointer`, `salinan` →\n\n```\nsalinan: 10, x = 5\npointer: 10, x = 10\nsalinan: 20, x = 10\n```\n\n`kata ab`; `pointer` → `pointer: abab, x = abab`." + WC_ID,
         "Baris pertama: jenis dan nilai awal. Baris kedua: m. Lalu m baris perintah.", "m baris.", "1 ≤ m ≤ 6, paling banyak 4 perintah `pointer`; bilangan awal 1 sampai 50; kata awal paling panjang 3 huruf."),
     en=("A Box for Pointers", "A **partial specialisation** does not name one particular type but a **pattern** of types. `template <typename T> class Kotak<T *>` is used for every pointer type — `Kotak<int *>`, `Kotak<string *>`, … — while other types use the primary template.\n\n"
         "**Primary template** `template <typename T> class Kotak` (box): keeps a **copy** of the value (`T isi`); constructor `Kotak(const T &x)`; `void gandakan()` (double) runs `isi = isi + isi`; `T lihat() const` (look) returns `isi`.\n\n"
         "**Partial specialisation** `Kotak<T *>`: keeps the pointer (`T *isi`); constructor `Kotak(T *p)`; `void gandakan()` runs `*isi = *isi + *isi` — what changes is the variable **pointed to**; `T lihat() const` returns `*isi`.\n\n"
         "First line: the kind (`int` or `kata`, a word) and the initial value of the variable `x`. Then m and m commands:\n\n- `salinan` (copy) → make `Kotak<T> kotak(x)`, call `gandakan()`, print `salinan: <kotak.lihat()>, x = <x>`;\n- `pointer` → make `Kotak<T *> kotak(&x)`, call `gandakan()`, print `pointer: <kotak.lihat()>, x = <x>`.\n\n(For `string`, `+` concatenates.)\n\n"
         "Example: `int 5`; `salinan`, `pointer`, `salinan` →\n\n```\nsalinan: 10, x = 5\npointer: 10, x = 10\nsalinan: 20, x = 10\n```\n\n`kata ab`; `pointer` → `pointer: abab, x = abab`." + WC_EN,
         "First line: the kind and the initial value. Second line: m. Then m command lines.", "m lines.", "1 ≤ m ≤ 6, at most 4 `pointer` commands; the initial number is 1 to 50; the initial word has at most 3 letters."),
     ar=("صندوق للمؤشرات", "**التخصيص الجزئي** لا يسمّي نوعًا واحدًا معيّنًا بل **نمطًا** من الأنواع. `template <typename T> class Kotak<T *>` يُستعمل لكل أنواع المؤشرات — `Kotak<int *>` و `Kotak<string *>` … — أما الأنواع الأخرى فتستعمل القالب الأساسي.\n\n"
         "**القالب الأساسي** `template <typename T> class Kotak` (صندوق): يحفظ **نسخة** من القيمة (`T isi`)؛ الباني `Kotak(const T &x)`؛ و `void gandakan()` (ضاعِف) تنفّذ `isi = isi + isi`؛ و `T lihat() const` (انظر) تُرجع `isi`.\n\n"
         "**التخصيص الجزئي** `Kotak<T *>`: يحفظ المؤشر (`T *isi`)؛ الباني `Kotak(T *p)`؛ و `void gandakan()` تنفّذ `*isi = *isi + *isi` — فالذي يتغير هو المتغير **المشار إليه**؛ و `T lihat() const` تُرجع `*isi`.\n\n"
         "السطر الأول: النوع (`int` أو `kata` أي كلمة) والقيمة الابتدائية للمتغير `x`. ثم m و m أمرًا:\n\n- `salinan` (نسخة) ← أنشئ `Kotak<T> kotak(x)` واستدعِ `gandakan()` واطبع `salinan: <kotak.lihat()>, x = <x>`؛\n- `pointer` ← أنشئ `Kotak<T *> kotak(&x)` واستدعِ `gandakan()` واطبع `pointer: <kotak.lihat()>, x = <x>`.\n\n(مع `string` تقوم `+` بوصل النصوص.)\n\n"
         "مثال: `int 5`؛ ثم `salinan` و `pointer` و `salinan` ←\n\n```\nsalinan: 10, x = 5\npointer: 10, x = 10\nsalinan: 20, x = 10\n```\n\n`kata ab`؛ ثم `pointer` ← `pointer: abab, x = abab`." + WC_AR,
         "السطر الأول: النوع والقيمة الابتدائية. السطر الثاني: m. ثم m سطر أوامر.", "m سطرًا.", "1 ≤ m ≤ 6 ومنها 4 أوامر `pointer` على الأكثر؛ العدد الابتدائي من 1 إلى 50؛ الكلمة الابتدائية 3 أحرف على الأكثر."))

soal("daftar-berantai-generik", "mudah_sedang", "trimmed",
     KATA + '''m = [6, 7][i] if i < 2 else r.randint(5, 15)
print('int' if i % 2 == 0 else 'kata')
if i == 2:
    print('hapus')
    print('cetak')
for _ in range(m):
    p = r.random()
    if p < 0.3:
        print('depan', r.randint(1, 99) if i % 2 == 0 else r.choice(KATA))
    elif p < 0.6:
        print('belakang', r.randint(1, 99) if i % 2 == 0 else r.choice(KATA))
    elif p < 0.8:
        print('hapus')
    else:
        print('cetak')
print('selesai')
''',
     program(r'''
template <typename T>
class DaftarBerantai {
private:
    struct Simpul {
        T nilai;
        Simpul *berikut;
    };

    Simpul *kepala = nullptr;
    Simpul *ekor = nullptr;
    int banyak = 0;

public:
    ~DaftarBerantai() {
        while (hapusDepan()) {
        }
    }

    void tambahDepan(const T &x) {
        Simpul *baru = new Simpul{x, kepala};
        kepala = baru;
        if (ekor == nullptr) {
            ekor = baru;
        }
        banyak++;
    }

    void tambahBelakang(const T &x) {
        Simpul *baru = new Simpul{x, nullptr};
        if (ekor == nullptr) {
            kepala = baru;
        } else {
            ekor->berikut = baru;
        }
        ekor = baru;
        banyak++;
    }

    bool hapusDepan() {
        if (kepala == nullptr) {
            return false;
        }
        Simpul *lama = kepala;
        kepala = kepala->berikut;
        if (kepala == nullptr) {
            ekor = nullptr;
        }
        delete lama;
        banyak--;
        return true;
    }

    int ukuran() const {
        return banyak;
    }

    void cetak() const {
        cout << "[";
        for (Simpul *p = kepala; p != nullptr; p = p->berikut) {
            if (p != kepala) {
                cout << " -> ";
            }
            cout << p->nilai;
        }
        cout << "]" << endl;
    }
};

template <typename T>
void proses() {
    DaftarBerantai<T> daftar;
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        if (perintah == "depan") {
            T x;
            cin >> x;
            daftar.tambahDepan(x);
        } else if (perintah == "belakang") {
            T x;
            cin >> x;
            daftar.tambahBelakang(x);
        } else if (perintah == "hapus") {
            if (!daftar.hapusDepan()) {
                cout << "Kosong" << endl;
            }
        } else {
            daftar.cetak();
        }
        cin >> perintah;
    }
    daftar.cetak();
    cout << "Ukuran: " << daftar.ukuran() << endl;
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "int") {
        proses<int>();
    } else {
        proses<string>();
    }''', "string"), wajib=WC,
     id=("Daftar Berantai Generik", "Tulis ulang daftar berantai tunggal (singly linked list) dari SDA sebagai class template, sehingga satu kode yang sama menyimpan `int` maupun `string`.\n\n"
         "`template <typename T> class DaftarBerantai` — simpulnya `struct Simpul { T nilai; Simpul *berikut; };` di bagian `private`, dengan pointer `kepala` dan `ekor`:\n\n"
         "- `void tambahDepan(const T &x)` dan `void tambahBelakang(const T &x)`;\n- `bool hapusDepan()` — menghapus simpul pertama; `false` bila daftar kosong;\n- `int ukuran() const`;\n- `void cetak() const` — mencetak `[a -> b -> c]`; daftar kosong dicetak `[]`;\n- destruktor yang men-`delete` semua simpul.\n\n"
         "Baris pertama: jenis (`int` atau `kata`). Lalu perintah sampai `selesai`: `depan <x>`, `belakang <x>`, `hapus` (mencetak `Kosong` bila tidak ada yang dihapus, selain itu tidak mencetak apa-apa), `cetak`. Setelah `selesai`, panggil `cetak()` sekali lagi dan cetak `Ukuran: <ukuran>`.\n\n"
         "Contoh: `int`; `belakang 5`, `depan 3`, `belakang 8`, `cetak`, `hapus`, `selesai` →\n\n```\n[3 -> 5 -> 8]\n[5 -> 8]\nUkuran: 2\n```" + WC_ID,
         "Baris pertama: jenis. Lalu satu perintah per baris, diakhiri `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 17 perintah; bilangan 1 sampai 99; kata tanpa spasi."),
     en=("A Generic Linked List", "Rewrite the singly linked list from the data-structures course as a class template, so that one and the same code stores `int` as well as `string`.\n\n"
         "`template <typename T> class DaftarBerantai` (linked list) — its node is `struct Simpul { T nilai; Simpul *berikut; };` in the `private` part, with the pointers `kepala` (head) and `ekor` (tail):\n\n"
         "- `void tambahDepan(const T &x)` (add at the front) and `void tambahBelakang(const T &x)` (add at the back);\n- `bool hapusDepan()` — remove the first node; `false` if the list is empty;\n- `int ukuran() const` — the size;\n- `void cetak() const` — print `[a -> b -> c]`; an empty list prints `[]`;\n- a destructor that `delete`s all nodes.\n\n"
         "First line: the kind (`int` or `kata`, words). Then commands until `selesai` (done): `depan <x>`, `belakang <x>`, `hapus` (remove; prints `Kosong`, empty, if nothing was removed, otherwise prints nothing), `cetak`. After `selesai`, call `cetak()` once more and print `Ukuran: <size>`.\n\n"
         "Example: `int`; `belakang 5`, `depan 3`, `belakang 8`, `cetak`, `hapus`, `selesai` →\n\n```\n[3 -> 5 -> 8]\n[5 -> 8]\nUkuran: 2\n```" + WC_EN,
         "First line: the kind. Then one command per line, ending with `selesai`.", "Lines as in the example.", "At most 17 commands; numbers 1 to 99; words contain no spaces."),
     ar=("قائمة مترابطة عامة", "أعد كتابة القائمة المترابطة المفردة من مقرر هياكل البيانات على هيئة قالب صنف، حتى يخزّن الكود نفسه `int` و `string` معًا.\n\n"
         "`template <typename T> class DaftarBerantai` (قائمة مترابطة) — عقدتها `struct Simpul { T nilai; Simpul *berikut; };` في القسم `private`، مع المؤشرين `kepala` (الرأس) و `ekor` (الذيل):\n\n"
         "- `void tambahDepan(const T &x)` (أضف في المقدمة) و `void tambahBelakang(const T &x)` (أضف في المؤخرة)؛\n- `bool hapusDepan()` — تحذف العقدة الأولى؛ و `false` إذا كانت القائمة فارغة؛\n- `int ukuran() const` — الحجم؛\n- `void cetak() const` — تطبع `[a -> b -> c]`؛ والقائمة الفارغة تُطبع `[]`؛\n- هادم يحذف كل العقد بـ `delete`.\n\n"
         "السطر الأول: النوع (`int` أو `kata` أي كلمات). ثم أوامر حتى `selesai` (انتهى): `depan <x>` و `belakang <x>` و `hapus` (احذف؛ تطبع `Kosong` أي فارغ إن لم يُحذف شيء، وإلا لا تطبع شيئًا) و `cetak`. بعد `selesai` استدعِ `cetak()` مرة أخرى واطبع `Ukuran: <الحجم>`.\n\n"
         "مثال: `int`؛ ثم `belakang 5` و `depan 3` و `belakang 8` و `cetak` و `hapus` و `selesai` ←\n\n```\n[3 -> 5 -> 8]\n[5 -> 8]\nUkuran: 2\n```" + WC_AR,
         "السطر الأول: النوع. ثم أمر في كل سطر، وتنتهي بـ `selesai`.", "أسطر كما في المثال.", "17 أمرًا على الأكثر؛ الأعداد من 1 إلى 99؛ الكلمات بلا مسافات."))

soal("jendela-geser", "mudah_sedang", "trimmed",
     '''k = [3, 2][i] if i < 2 else r.randint(2, 4)
n = [5, 4][i] if i < 2 else (1 if i == 2 else r.randint(2, 12))
print(k, n)
print(*[r.randint(-20, 50) for _ in range(n)])
''',
     program("", r'''    int k, n;
    cin >> k >> n;
    deque<int> jendela;
    int jumlah = 0;
    for (int j = 0; j < n; j++) {
        int x;
        cin >> x;
        jendela.push_back(x);
        jumlah += x;
        if ((int) jendela.size() > k) {
            jumlah -= jendela.front();
            jendela.pop_front();
        }
        cout << "[";
        for (size_t p = 0; p < jendela.size(); p++) {
            if (p > 0) {
                cout << " ";
            }
            cout << jendela[p];
        }
        cout << "] jumlah " << jumlah << endl;
    }''', "deque"), wajib=WK,
     id=("Jendela Geser", "`deque<T>` dari `<deque>` adalah antrean berujung dua: menambah dan membuang sama murahnya di depan (`push_front`, `pop_front`, `front()`) maupun di belakang (`push_back`, `pop_back`, `back()`), dan isinya tetap bisa diindeks dengan `[]`.\n\n"
         "Sebuah sensor mengirim n bilangan. Simpan hanya **K bilangan terakhir** di `deque<int>`: setiap bilangan baru masuk di belakang; bila isinya menjadi lebih dari K, buang yang terdepan. Setelah **setiap** bilangan, cetak isi jendela dari depan ke belakang di dalam kurung siku, lalu jumlahnya: `[a b c] jumlah <s>`.\n\n"
         "Contoh: K = 3, bilangan `4 1 7 2 5` →\n\n```\n[4] jumlah 4\n[4 1] jumlah 5\n[4 1 7] jumlah 12\n[1 7 2] jumlah 10\n[7 2 5] jumlah 14\n```" + WK_ID,
         "Baris pertama: K dan n. Baris kedua: n bilangan bulat.", "n baris.", "2 ≤ K ≤ 4; 1 ≤ n ≤ 12; tiap bilangan antara −20 dan 50"),
     en=("A Sliding Window", "`deque<T>` from `<deque>` is a double-ended queue: adding and removing is equally cheap at the front (`push_front`, `pop_front`, `front()`) and at the back (`push_back`, `pop_back`, `back()`), and its contents can still be indexed with `[]`.\n\n"
         "A sensor sends n numbers. Keep only the **last K numbers** in a `deque<int>`: every new number enters at the back; if there are then more than K, drop the front one. After **every** number, print the window from front to back inside square brackets, then its sum: `[a b c] jumlah <s>` (jumlah = sum).\n\n"
         "Example: K = 3, numbers `4 1 7 2 5` →\n\n```\n[4] jumlah 4\n[4 1] jumlah 5\n[4 1 7] jumlah 12\n[1 7 2] jumlah 10\n[7 2 5] jumlah 14\n```" + WK_EN,
         "First line: K and n. Second line: n integers.", "n lines.", "2 ≤ K ≤ 4; 1 ≤ n ≤ 12; each number is between −20 and 50"),
     ar=("النافذة المنزلقة", "`deque<T>` من `<deque>` طابور ذو طرفين: الإضافة والحذف فيه رخيصان في المقدمة (`push_front` و `pop_front` و `front()`) وفي المؤخرة (`push_back` و `pop_back` و `back()`)، ويبقى محتواه قابلًا للفهرسة بـ `[]`.\n\n"
         "مستشعر يرسل n عددًا. احفظ **آخر K عددًا** فقط في `deque<int>`: كل عدد جديد يدخل من المؤخرة؛ وإذا صار المحتوى أكثر من K فاحذف الذي في المقدمة. بعد **كل** عدد اطبع محتوى النافذة من المقدمة إلى المؤخرة بين قوسين مربعين ثم مجموعه: `[a b c] jumlah <s>` (jumlah = المجموع).\n\n"
         "مثال: K = 3 والأعداد `4 1 7 2 5` ←\n\n```\n[4] jumlah 4\n[4 1] jumlah 5\n[4 1 7] jumlah 12\n[1 7 2] jumlah 10\n[7 2 5] jumlah 14\n```" + WK_AR,
         "السطر الأول: K و n. السطر الثاني: n عددًا صحيحًا.", "n سطرًا.", "2 ≤ K ≤ 4؛ 1 ≤ n ≤ 12؛ كل عدد بين −20 و 50"))

soal("katalog-buku", "mudah_sedang", "trimmed",
     '''n = [6, 5][i] if i < 2 else (1 if i == 2 else r.randint(2, 12))
q = 3 if i < 2 else r.randint(1, 6)
data = [r.randint(1, 15) for _ in range(n)]
print(n)
print(*data)
print(q)
print(*[r.choice(data) if r.random() < 0.5 else r.randint(0, 17) for _ in range(q)])
''',
     program("", r'''    int n;
    cin >> n;
    vector<int> katalog(n);
    for (int k = 0; k < n; k++) {
        cin >> katalog[k];
    }
    sort(katalog.begin(), katalog.end());
    katalog.erase(unique(katalog.begin(), katalog.end()), katalog.end());
    cout << "Katalog:";
    for (int x : katalog) {
        cout << " " << x;
    }
    cout << endl;
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        int x;
        cin >> x;
        int kecil = lower_bound(katalog.begin(), katalog.end(), x) - katalog.begin();
        if (binary_search(katalog.begin(), katalog.end(), x)) {
            cout << x << ": ada, urutan " << kecil + 1 << endl;
        } else {
            cout << x << ": tidak ada, " << kecil << " lebih kecil" << endl;
        }
    }''', "vector", "algorithm"), wajib=WA,
     id=("Katalog Buku", "Tiga algoritma yang biasa dipakai bersama pada data terurut:\n\n- `unique(awal, akhir)` menggeser elemen sehingga elemen **bersebelahan** yang sama tinggal satu, dan mengembalikan iterator ke ujung barunya; sisanya dibuang dengan `v.erase(unique(v.begin(), v.end()), v.end());`. Karena hanya melihat yang bersebelahan, `sort` harus dijalankan dulu;\n- `binary_search(awal, akhir, x)` menjawab `true` / `false` apakah x ada di rentang **terurut**;\n- `lower_bound(awal, akhir, x)` mengembalikan iterator ke elemen pertama yang tidak lebih kecil dari x; `lower_bound(...) - v.begin()` adalah banyak elemen yang lebih kecil dari x.\n\n"
         "Baca n nomor buku (boleh kembar) ke `vector<int>`. Urutkan, buang kembarannya, dan cetak `Katalog:` diikuti isinya. Lalu baca q nomor yang ditanyakan; untuk tiap nomor x cetak `<x>: ada, urutan <p>` (p posisi x di katalog, dari 1) atau `<x>: tidak ada, <k> lebih kecil` (k banyak nomor katalog yang lebih kecil dari x).\n\n"
         "Contoh: nomor `8 3 8 12 3 5`; ditanya `5 9 1` →\n\n```\nKatalog: 3 5 8 12\n5: ada, urutan 2\n9: tidak ada, 3 lebih kecil\n1: tidak ada, 0 lebih kecil\n```" + WA_ID,
         "Baris pertama: n. Baris kedua: n nomor. Baris ketiga: q. Baris keempat: q nomor.", "Satu baris katalog, lalu q baris.", "1 ≤ n ≤ 12; 1 ≤ q ≤ 6; nomor buku 1 sampai 15; nomor yang ditanyakan 0 sampai 17"),
     en=("The Book Catalogue", "Three algorithms that are commonly used together on sorted data:\n\n- `unique(first, last)` shifts elements so that **adjacent** equal elements become one, and returns an iterator to the new end; the rest is thrown away with `v.erase(unique(v.begin(), v.end()), v.end());`. As it only looks at neighbours, `sort` has to run first;\n- `binary_search(first, last, x)` answers `true` / `false` whether x is in a **sorted** range;\n- `lower_bound(first, last, x)` returns an iterator to the first element not smaller than x; `lower_bound(...) - v.begin()` is the number of elements smaller than x.\n\n"
         "Read n book numbers (duplicates allowed) into a `vector<int>`. Sort it, remove the duplicates, and print `Katalog:` followed by the contents. Then read q numbers that are asked about; for each number x print `<x>: ada, urutan <p>` (it exists; p is the position of x in the catalogue, from 1) or `<x>: tidak ada, <k> lebih kecil` (it does not exist; k is how many catalogue numbers are smaller than x).\n\n"
         "Example: numbers `8 3 8 12 3 5`; asked `5 9 1` →\n\n```\nKatalog: 3 5 8 12\n5: ada, urutan 2\n9: tidak ada, 3 lebih kecil\n1: tidak ada, 0 lebih kecil\n```" + WA_EN,
         "First line: n. Second line: n numbers. Third line: q. Fourth line: q numbers.", "One catalogue line, then q lines.", "1 ≤ n ≤ 12; 1 ≤ q ≤ 6; book numbers 1 to 15; asked numbers 0 to 17"),
     ar=("فهرس الكتب", "ثلاث خوارزميات تُستعمل معًا عادةً على البيانات المرتبة:\n\n- `unique(first, last)` تزيح العناصر حتى لا يبقى من العناصر المتساوية **المتجاورة** إلا واحد، وتُرجع مكرِّرًا إلى النهاية الجديدة؛ ويُحذف الباقي بـ `v.erase(unique(v.begin(), v.end()), v.end());`. ولأنها لا تنظر إلا إلى المتجاورات يجب تنفيذ `sort` أولًا؛\n- `binary_search(first, last, x)` تجيب بـ `true` / `false` هل x موجود في مدى **مرتب**؛\n- `lower_bound(first, last, x)` تُرجع مكرِّرًا إلى أول عنصر ليس أصغر من x؛ و `lower_bound(...) - v.begin()` هو عدد العناصر الأصغر من x.\n\n"
         "اقرأ n رقم كتاب (قد تتكرر) إلى `vector<int>`. رتّبها واحذف المكرر واطبع `Katalog:` متبوعًا بالمحتوى. ثم اقرأ q رقمًا يُسأل عنها؛ ولكل رقم x اطبع `<x>: ada, urutan <p>` (موجود؛ و p موضع x في الفهرس من 1) أو `<x>: tidak ada, <k> lebih kecil` (غير موجود؛ و k عدد أرقام الفهرس الأصغر من x).\n\n"
         "مثال: الأرقام `8 3 8 12 3 5`؛ والمسؤول عنها `5 9 1` ←\n\n```\nKatalog: 3 5 8 12\n5: ada, urutan 2\n9: tidak ada, 3 lebih kecil\n1: tidak ada, 0 lebih kecil\n```" + WA_AR,
         "السطر الأول: n. السطر الثاني: n رقمًا. السطر الثالث: q. السطر الرابع: q رقمًا.", "سطر الفهرس ثم q سطرًا.", "1 ≤ n ≤ 12؛ 1 ≤ q ≤ 6؛ أرقام الكتب من 1 إلى 15؛ والأرقام المسؤول عنها من 0 إلى 17"))

soal("bentuk-pintar", "mudah_sedang", "trimmed",
     '''n = [3, 2][i] if i < 2 else (1 if i == 2 else r.randint(2, 8))
print(n)
for _ in range(n):
    j = r.choice(['persegi', 'panjang', 'segitiga'])
    if j == 'persegi':
        print(j, r.randint(1, 30))
    elif j == 'panjang':
        print(j, r.randint(1, 30), r.randint(1, 30))
    else:
        print(j, r.randint(1, 15) * 2, r.randint(1, 30))
''',
     program(r'''
class Bentuk {
public:
    virtual ~Bentuk() {
    }

    virtual string nama() const = 0;

    virtual int luas() const = 0;
};

class Persegi : public Bentuk {
private:
    int sisi;

public:
    Persegi(int s) : sisi(s) {
    }

    ~Persegi() override {
        cout << "-persegi " << sisi * sisi << endl;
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

    ~PersegiPanjang() override {
        cout << "-persegi panjang " << panjang * lebar << endl;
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

    ~Segitiga() override {
        cout << "-segitiga " << alas * tinggi / 2 << endl;
    }

    string nama() const override {
        return "segitiga";
    }

    int luas() const override {
        return alas * tinggi / 2;
    }
};

unique_ptr<Bentuk> bacaBentuk() {
    string jenis;
    cin >> jenis;
    if (jenis == "persegi") {
        int s;
        cin >> s;
        return make_unique<Persegi>(s);
    }
    int a, b;
    cin >> a >> b;
    if (jenis == "panjang") {
        return make_unique<PersegiPanjang>(a, b);
    }
    return make_unique<Segitiga>(a, b);
}''', r'''    int n;
    cin >> n;
    vector<unique_ptr<Bentuk>> daftar;
    for (int k = 0; k < n; k++) {
        daftar.push_back(bacaBentuk());
    }
    int total = 0;
    int juaraKe = 0;
    for (int k = 0; k < n; k++) {
        cout << daftar[k]->nama() << ": " << daftar[k]->luas() << endl;
        total += daftar[k]->luas();
        if (daftar[k]->luas() > daftar[juaraKe]->luas()) {
            juaraKe = k;
        }
    }
    cout << "Total: " << total << endl;
    unique_ptr<Bentuk> juara = move(daftar[juaraKe]);
    while (!daftar.empty()) {
        daftar.pop_back();
    }
    cout << "Juara: " << juara->nama() << " " << juara->luas() << endl;''', "string", "vector", "memory", "utility"), wajib=WS,
     id=("Bentuk dengan Pointer Pintar", "Larik `Bentuk *` berisi objek hasil `new` menuntut `delete` satu per satu. Dengan **`vector<unique_ptr<Bentuk>>`** tidak ada `delete` yang perlu ditulis: setiap elemen yang dibuang dari vector menghancurkan objeknya sendiri, dan polimorfisme tetap berjalan lewat `->`.\n\n"
         "Buat class abstrak `Bentuk` (`virtual string nama() const = 0`, `virtual int luas() const = 0`, destruktor virtual) dan turunannya: `Persegi` (sisi; nama `persegi`), `PersegiPanjang` (panjang, lebar; nama `persegi panjang`), `Segitiga` (alas, tinggi; luas `alas * tinggi / 2`; nama `segitiga`). **Destruktor tiap turunan** mencetak `-<nama> <luas>`.\n\n"
         "Baca n bentuk (`persegi <s>`, `panjang <p> <l>`, `segitiga <a> <t>`) ke `vector<unique_ptr<Bentuk>> daftar`; buat objeknya dengan `make_unique`. Lalu:\n\n"
         "1. cetak `<nama>: <luas>` untuk tiap bentuk, kemudian `Total: <jumlah luas>`;\n2. pindahkan bentuk terluas keluar dari vector: `unique_ptr<Bentuk> juara = move(daftar[k]);` (bila ada beberapa yang terluas, ambil yang paling awal);\n3. kosongkan vector dengan `pop_back()` berulang-ulang — bentuk dihancurkan dari yang terakhir; elemen yang sudah dipindahkan tidak mencetak apa-apa;\n4. cetak `Juara: <nama> <luas>`. Juara dihancurkan sendiri di akhir `main`.\n\n"
         "Contoh: `persegi 4`, `panjang 2 5`, `segitiga 6 3` →\n\n```\npersegi: 16\npersegi panjang: 10\nsegitiga: 9\nTotal: 35\n-segitiga 9\n-persegi panjang 10\nJuara: persegi 16\n-persegi 16\n```" + WS_ID,
         "Baris pertama: n. Lalu n baris bentuk.", "Baris-baris seperti contoh.", "1 ≤ n ≤ 8; tiap ukuran antara 1 dan 30; alas segitiga selalu genap"),
     en=("Shapes with Smart Pointers", "An array of `Bentuk *` holding objects made with `new` demands a `delete` for each. With a **`vector<unique_ptr<Bentuk>>`** no `delete` needs to be written: each element removed from the vector destroys its own object, and polymorphism still works through `->`.\n\n"
         "Make an abstract class `Bentuk` (shape; `virtual string nama() const = 0`, `virtual int luas() const = 0` for the area, a virtual destructor) and its derived classes: `Persegi` (square: side; name `persegi`), `PersegiPanjang` (rectangle: length, width; name `persegi panjang`), `Segitiga` (triangle: base, height; area `alas * tinggi / 2`; name `segitiga`). **The destructor of each derived class** prints `-<name> <area>`.\n\n"
         "Read n shapes (`persegi <s>`, `panjang <l> <w>`, `segitiga <b> <h>`) into `vector<unique_ptr<Bentuk>> daftar`; create the objects with `make_unique`. Then:\n\n"
         "1. print `<name>: <area>` for each shape, then `Total: <sum of areas>`;\n2. move the largest shape out of the vector: `unique_ptr<Bentuk> juara = move(daftar[k]);` (juara = champion; if several are largest, take the earliest);\n3. empty the vector with repeated `pop_back()` — the shapes are destroyed from the last one; an element already moved from prints nothing;\n4. print `Juara: <name> <area>`. The champion is destroyed by itself at the end of `main`.\n\n"
         "Example: `persegi 4`, `panjang 2 5`, `segitiga 6 3` →\n\n```\npersegi: 16\npersegi panjang: 10\nsegitiga: 9\nTotal: 35\n-segitiga 9\n-persegi panjang 10\nJuara: persegi 16\n-persegi 16\n```" + WS_EN,
         "First line: n. Then n shape lines.", "Lines as in the example.", "1 ≤ n ≤ 8; each size is between 1 and 30; the base of a triangle is always even"),
     ar=("أشكال بمؤشرات ذكية", "مصفوفة `Bentuk *` التي تحمل كائنات منشأة بـ `new` تتطلب `delete` لكل واحد. أما مع **`vector<unique_ptr<Bentuk>>`** فلا حاجة إلى كتابة أي `delete`: كل عنصر يُزال من المتجه يهدم كائنه بنفسه، ويبقى تعدد الأشكال يعمل عبر `->`.\n\n"
         "أنشئ صنفًا مجردًا `Bentuk` (شكل؛ `virtual string nama() const = 0` و `virtual int luas() const = 0` للمساحة، وهادم افتراضي) ومشتقاته: `Persegi` (مربع: الضلع؛ الاسم `persegi`) و `PersegiPanjang` (مستطيل: الطول والعرض؛ الاسم `persegi panjang`) و `Segitiga` (مثلث: القاعدة والارتفاع؛ المساحة `alas * tinggi / 2`؛ الاسم `segitiga`). **هادم كل صنف مشتق** يطبع `-<الاسم> <المساحة>`.\n\n"
         "اقرأ n شكلًا (`persegi <s>` أو `panjang <p> <l>` أو `segitiga <a> <t>`) إلى `vector<unique_ptr<Bentuk>> daftar`؛ وأنشئ الكائنات بـ `make_unique`. ثم:\n\n"
         "1. اطبع `<الاسم>: <المساحة>` لكل شكل ثم `Total: <مجموع المساحات>`؛\n2. انقل أكبر الأشكال مساحةً إلى خارج المتجه: `unique_ptr<Bentuk> juara = move(daftar[k]);` (juara = البطل؛ وإن تعدد الأكبر فخذ أولها)؛\n3. أفرغ المتجه بتكرار `pop_back()` — تُهدم الأشكال بدءًا من الأخير؛ والعنصر المنقول منه لا يطبع شيئًا؛\n4. اطبع `Juara: <الاسم> <المساحة>`. ويُهدم البطل تلقائيًا في نهاية `main`.\n\n"
         "مثال: `persegi 4` و `panjang 2 5` و `segitiga 6 3` ←\n\n```\npersegi: 16\npersegi panjang: 10\nsegitiga: 9\nTotal: 35\n-segitiga 9\n-persegi panjang 10\nJuara: persegi 16\n-persegi 16\n```" + WS_AR,
         "السطر الأول: n. ثم n سطر أشكال.", "أسطر كما في المثال.", "1 ≤ n ≤ 8؛ كل قياس بين 1 و 30؛ وقاعدة المثلث زوجية دائمًا"))

# ================================= SEDANG (6) =================================

soal("pasangan-khusus", "sedang", "trimmed",
     KATA + HURUF + '''def nilai(t):
    if t == 'int':
        return r.randint(-50, 50)
    if t == 'kar':
        return r.choice(HURUF)
    return r.choice(KATA)

n = [3, 4][i] if i < 2 else r.randint(2, 8)
print(n)
for k in range(n):
    if i == 0:
        a, b = [('int', 'int'), ('kata', 'kata'), ('int', 'kata')][k]
    elif i == 3 and k == 0:
        a, b = 'int', 'int'
    else:
        a, b = r.choice(['int', 'kar', 'kata']), r.choice(['int', 'kar', 'kata'])
    if i == 3 and k == 0:
        x = r.randint(-50, 50)
        print(a, x, b, x)
    else:
        print(a, nilai(a), b, nilai(b))
''',
     program(r'''
template <typename A, typename B>
class Pasangan {
private:
    A pertama;
    B kedua;

public:
    Pasangan(const A &a, const B &b) : pertama(a), kedua(b) {
    }

    void info() const {
        cout << "campuran: " << pertama << " | " << kedua << endl;
    }
};

template <typename T>
class Pasangan<T, T> {
private:
    T pertama;
    T kedua;

public:
    Pasangan(const T &a, const T &b) : pertama(a), kedua(b) {
    }

    void info() const {
        T besar = pertama;
        if (pertama < kedua) {
            besar = kedua;
        }
        cout << "sejenis: " << pertama << " " << kedua << ", terbesar " << besar << endl;
    }
};

template <>
class Pasangan<int, int> {
private:
    int pertama;
    int kedua;

public:
    Pasangan(int a, int b) : pertama(a), kedua(b) {
    }

    void info() const {
        cout << "bilangan: " << pertama << " " << kedua << ", jumlah " << pertama + kedua << endl;
    }
};

template <typename A>
void bacaKedua(const A &a) {
    string tipe;
    cin >> tipe;
    if (tipe == "int") {
        int b;
        cin >> b;
        Pasangan<A, int> p(a, b);
        p.info();
    } else if (tipe == "kar") {
        char b;
        cin >> b;
        Pasangan<A, char> p(a, b);
        p.info();
    } else {
        string b;
        cin >> b;
        Pasangan<A, string> p(a, b);
        p.info();
    }
}''', r'''    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        string tipe;
        cin >> tipe;
        if (tipe == "int") {
            int a;
            cin >> a;
            bacaKedua(a);
        } else if (tipe == "kar") {
            char a;
            cin >> a;
            bacaKedua(a);
        } else {
            string a;
            cin >> a;
            bacaKedua(a);
        }
    }''', "string"), wajib=WC,
     id=("Pasangan dengan Tiga Versi", "Sebuah class template dengan dua parameter bisa mempunyai beberapa versi sekaligus. Kompiler selalu memilih versi yang **paling khusus** yang cocok:\n\n"
         "1. **Template utama** `template <typename A, typename B> class Pasangan` — `info()` mencetak `campuran: <a> | <b>`.\n"
         "2. **Spesialisasi parsial** `template <typename T> class Pasangan<T, T>` — untuk dua tipe yang sama; `info()` mencetak `sejenis: <a> <b>, terbesar <yang lebih besar>` (dibandingkan dengan `<`; bila sama, nilai itu sendiri).\n"
         "3. **Spesialisasi penuh** `template <> class Pasangan<int, int>` — `info()` mencetak `bilangan: <a> <b>, jumlah <a + b>`.\n\n"
         "Ketiganya mempunyai konstruktor dengan dua argumen dan method `void info() const`.\n\n"
         "Baca n, lalu n baris berbentuk `<tipe> <nilai> <tipe> <nilai>`, dengan tipe `int`, `kar` (satu karakter, `char`), atau `kata` (`string`). Buat `Pasangan` dengan dua tipe itu dan panggil `info()`. Kata dibandingkan menurut abjad.\n\n"
         "Contoh: `int 3 int 9`, `kata api kata air`, `int 3 kata api`, `kar b kar k` →\n\n```\nbilangan: 3 9, jumlah 12\nsejenis: api air, terbesar api\ncampuran: 3 | api\nsejenis: b k, terbesar k\n```\n\n"
         "Petunjuk: agar tidak menulis sembilan cabang, baca nilai pertama lalu teruskan ke sebuah fungsi template `template <typename A> void bacaKedua(const A &a)` yang membaca nilai kedua." + WC_ID,
         "Baris pertama: n. Lalu n baris: tipe, nilai, tipe, nilai.", "n baris.", "1 ≤ n ≤ 8; bilangan antara −50 dan 50; karakter dan kata huruf kecil."),
     en=("A Pair in Three Versions", "A class template with two parameters can have several versions at once. The compiler always picks the **most specialised** version that matches:\n\n"
         "1. **Primary template** `template <typename A, typename B> class Pasangan` (pair) — `info()` prints `campuran: <a> | <b>` (campuran = mixed).\n"
         "2. **Partial specialisation** `template <typename T> class Pasangan<T, T>` — for two equal types; `info()` prints `sejenis: <a> <b>, terbesar <the larger one>` (sejenis = same kind; compared with `<`; if equal, that value itself).\n"
         "3. **Full specialisation** `template <> class Pasangan<int, int>` — `info()` prints `bilangan: <a> <b>, jumlah <a + b>` (bilangan = numbers, jumlah = sum).\n\n"
         "All three have a constructor with two arguments and a method `void info() const`.\n\n"
         "Read n, then n lines of the form `<type> <value> <type> <value>`, where a type is `int`, `kar` (one character, `char`) or `kata` (a word, `string`). Make a `Pasangan` of those two types and call `info()`. Words are compared alphabetically.\n\n"
         "Example: `int 3 int 9`, `kata api kata air`, `int 3 kata api`, `kar b kar k` →\n\n```\nbilangan: 3 9, jumlah 12\nsejenis: api air, terbesar api\ncampuran: 3 | api\nsejenis: b k, terbesar k\n```\n\n"
         "Hint: to avoid writing nine branches, read the first value and pass it on to a function template `template <typename A> void bacaKedua(const A &a)` that reads the second value." + WC_EN,
         "First line: n. Then n lines: type, value, type, value.", "n lines.", "1 ≤ n ≤ 8; numbers between −50 and 50; characters and words are lowercase letters."),
     ar=("زوج بثلاث نسخ", "قالب الصنف ذو المعاملين يمكن أن تكون له عدة نسخ معًا. والمترجم يختار دائمًا النسخة **الأكثر تخصيصًا** من المطابِقات:\n\n"
         "1. **القالب الأساسي** `template <typename A, typename B> class Pasangan` (زوج) — `info()` تطبع `campuran: <a> | <b>` (campuran = مختلط).\n"
         "2. **تخصيص جزئي** `template <typename T> class Pasangan<T, T>` — لنوعين متماثلين؛ `info()` تطبع `sejenis: <a> <b>, terbesar <الأكبر>` (sejenis = من نوع واحد؛ والمقارنة بـ `<`؛ وعند التساوي فالقيمة نفسها).\n"
         "3. **تخصيص كامل** `template <> class Pasangan<int, int>` — `info()` تطبع `bilangan: <a> <b>, jumlah <a + b>` (bilangan = أعداد و jumlah = المجموع).\n\n"
         "ولكل من الثلاثة بانٍ بمعطيين وطريقة `void info() const`.\n\n"
         "اقرأ n ثم n سطرًا بالشكل `<النوع> <القيمة> <النوع> <القيمة>` حيث النوع `int` أو `kar` (حرف واحد، `char`) أو `kata` (كلمة، `string`). أنشئ `Pasangan` بهذين النوعين واستدعِ `info()`. تُقارن الكلمات أبجديًا.\n\n"
         "مثال: `int 3 int 9` و `kata api kata air` و `int 3 kata api` و `kar b kar k` ←\n\n```\nbilangan: 3 9, jumlah 12\nsejenis: api air, terbesar api\ncampuran: 3 | api\nsejenis: b k, terbesar k\n```\n\n"
         "تلميح: لتجنب كتابة تسعة فروع، اقرأ القيمة الأولى ثم مرِّرها إلى قالب دالة `template <typename A> void bacaKedua(const A &a)` يقرأ القيمة الثانية." + WC_AR,
         "السطر الأول: n. ثم n سطرًا: نوع، قيمة، نوع، قيمة.", "n سطرًا.", "1 ≤ n ≤ 8؛ الأعداد بين −50 و 50؛ الأحرف والكلمات بأحرف صغيرة."))

soal("daftar-terurut", "sedang", "trimmed",
     KATA + '''m = [7, 8][i] if i < 2 else r.randint(6, 18)
pilihan = r.sample(KATA, 6)
print('int' if i % 2 == 0 else 'kata')

def x():
    return r.randint(1, 12) if i % 2 == 0 else r.choice(pilihan)

if i == 2:
    print('hapus', x())
    print('cetak')
for _ in range(m):
    p = r.random()
    if p < 0.45:
        print('sisip', x())
    elif p < 0.65:
        print('hapus', x())
    elif p < 0.8:
        print('cari', x())
    else:
        print('cetak')
print('selesai')
''',
     program(r'''
template <typename T>
class DaftarTerurut {
private:
    struct Simpul {
        T nilai;
        Simpul *berikut;
    };

    Simpul *kepala = nullptr;
    int banyak = 0;

public:
    ~DaftarTerurut() {
        while (kepala != nullptr) {
            Simpul *lama = kepala;
            kepala = kepala->berikut;
            delete lama;
        }
    }

    void sisip(const T &x) {
        Simpul *baru = new Simpul{x, nullptr};
        banyak++;
        if (kepala == nullptr || !(kepala->nilai < x)) {
            baru->berikut = kepala;
            kepala = baru;
            return;
        }
        Simpul *p = kepala;
        while (p->berikut != nullptr && p->berikut->nilai < x) {
            p = p->berikut;
        }
        baru->berikut = p->berikut;
        p->berikut = baru;
    }

    bool hapus(const T &x) {
        Simpul *sebelum = nullptr;
        Simpul *p = kepala;
        while (p != nullptr && p->nilai < x) {
            sebelum = p;
            p = p->berikut;
        }
        if (p == nullptr || x < p->nilai) {
            return false;
        }
        if (sebelum == nullptr) {
            kepala = p->berikut;
        } else {
            sebelum->berikut = p->berikut;
        }
        delete p;
        banyak--;
        return true;
    }

    bool ada(const T &x) const {
        for (Simpul *p = kepala; p != nullptr; p = p->berikut) {
            if (p->nilai == x) {
                return true;
            }
        }
        return false;
    }

    int ukuran() const {
        return banyak;
    }

    void cetak() const {
        cout << "[";
        for (Simpul *p = kepala; p != nullptr; p = p->berikut) {
            if (p != kepala) {
                cout << ", ";
            }
            cout << p->nilai;
        }
        cout << "]" << endl;
    }
};

template <typename T>
void proses() {
    DaftarTerurut<T> daftar;
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        if (perintah == "cetak") {
            daftar.cetak();
        } else {
            T x;
            cin >> x;
            if (perintah == "sisip") {
                daftar.sisip(x);
            } else if (perintah == "hapus") {
                if (daftar.hapus(x)) {
                    cout << "Dihapus: " << x << endl;
                } else {
                    cout << "Tidak ada: " << x << endl;
                }
            } else if (daftar.ada(x)) {
                cout << "Ada: " << x << endl;
            } else {
                cout << "Tidak ada: " << x << endl;
            }
        }
        cin >> perintah;
    }
    daftar.cetak();
    cout << "Ukuran: " << daftar.ukuran() << endl;
}''', r'''    string jenis;
    cin >> jenis;
    if (jenis == "int") {
        proses<int>();
    } else {
        proses<string>();
    }''', "string"), wajib=WC,
     id=("Daftar Berantai Terurut", "Buat daftar berantai generik yang isinya **selalu terurut naik**. Satu-satunya yang dituntut dari tipe `T` adalah operator `<` dan `==` — karena itu kode yang sama mengurutkan bilangan menurut nilainya dan kata menurut abjad.\n\n"
         "`template <typename T> class DaftarTerurut` (simpul `struct Simpul { T nilai; Simpul *berikut; };`, pointer `kepala`):\n\n"
         "- `void sisip(const T &x)` — menyisipkan x di tempat yang benar; nilai kembar boleh;\n- `bool hapus(const T &x)` — menghapus **satu** simpul bernilai x; `false` bila tidak ada;\n- `bool ada(const T &x) const`;\n- `int ukuran() const`;\n- `void cetak() const` — mencetak `[a, b, c]`; daftar kosong `[]`;\n- destruktor yang men-`delete` semua simpul.\n\n"
         "Baris pertama: jenis (`int` atau `kata`). Lalu perintah sampai `selesai`:\n\n- `sisip <x>` — tidak mencetak apa-apa;\n- `hapus <x>` → `Dihapus: <x>` atau `Tidak ada: <x>`;\n- `cari <x>` → `Ada: <x>` atau `Tidak ada: <x>`;\n- `cetak`.\n\nSetelah `selesai`, panggil `cetak()` dan cetak `Ukuran: <ukuran>`.\n\n"
         "Contoh: `int`; `sisip 7`, `sisip 2`, `sisip 7`, `sisip 5`, `cetak`, `hapus 7`, `hapus 4`, `cari 2`, `selesai` →\n\n```\n[2, 5, 7, 7]\nDihapus: 7\nTidak ada: 4\nAda: 2\n[2, 5, 7]\nUkuran: 3\n```" + WC_ID,
         "Baris pertama: jenis. Lalu satu perintah per baris, diakhiri `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 20 perintah; bilangan 1 sampai 12; kata huruf kecil."),
     en=("A Sorted Linked List", "Make a generic linked list whose contents are **always sorted ascending**. All it asks of the type `T` is the operators `<` and `==` — so the same code orders numbers by value and words alphabetically.\n\n"
         "`template <typename T> class DaftarTerurut` (sorted list; node `struct Simpul { T nilai; Simpul *berikut; };`, pointer `kepala`, the head):\n\n"
         "- `void sisip(const T &x)` — insert x at the right place; duplicates are allowed;\n- `bool hapus(const T &x)` — remove **one** node with value x; `false` if there is none;\n- `bool ada(const T &x) const` — is x present;\n- `int ukuran() const` — the size;\n- `void cetak() const` — print `[a, b, c]`; an empty list prints `[]`;\n- a destructor that `delete`s all nodes.\n\n"
         "First line: the kind (`int` or `kata`, words). Then commands until `selesai` (done):\n\n- `sisip <x>` (insert) — prints nothing;\n- `hapus <x>` (remove) → `Dihapus: <x>` (removed) or `Tidak ada: <x>` (not present);\n- `cari <x>` (search) → `Ada: <x>` (present) or `Tidak ada: <x>`;\n- `cetak` (print).\n\nAfter `selesai`, call `cetak()` and print `Ukuran: <size>`.\n\n"
         "Example: `int`; `sisip 7`, `sisip 2`, `sisip 7`, `sisip 5`, `cetak`, `hapus 7`, `hapus 4`, `cari 2`, `selesai` →\n\n```\n[2, 5, 7, 7]\nDihapus: 7\nTidak ada: 4\nAda: 2\n[2, 5, 7]\nUkuran: 3\n```" + WC_EN,
         "First line: the kind. Then one command per line, ending with `selesai`.", "Lines as in the example.", "At most 20 commands; numbers 1 to 12; words are lowercase letters."),
     ar=("قائمة مترابطة مرتبة", "أنشئ قائمة مترابطة عامة محتواها **مرتب تصاعديًا دائمًا**. كل ما تطلبه من النوع `T` هو المعاملان `<` و `==` — ولذلك يرتّب الكود نفسه الأعداد بحسب قيمتها والكلمات أبجديًا.\n\n"
         "`template <typename T> class DaftarTerurut` (قائمة مرتبة؛ العقدة `struct Simpul { T nilai; Simpul *berikut; };` والمؤشر `kepala` أي الرأس):\n\n"
         "- `void sisip(const T &x)` — تُدرج x في موضعه الصحيح؛ والقيم المكررة مسموحة؛\n- `bool hapus(const T &x)` — تحذف عقدة **واحدة** قيمتها x؛ و `false` إن لم توجد؛\n- `bool ada(const T &x) const` — هل x موجود؛\n- `int ukuran() const` — الحجم؛\n- `void cetak() const` — تطبع `[a, b, c]`؛ والقائمة الفارغة `[]`؛\n- هادم يحذف كل العقد بـ `delete`.\n\n"
         "السطر الأول: النوع (`int` أو `kata` أي كلمات). ثم أوامر حتى `selesai` (انتهى):\n\n- `sisip <x>` (أدرِج) — لا تطبع شيئًا؛\n- `hapus <x>` (احذف) ← `Dihapus: <x>` (حُذف) أو `Tidak ada: <x>` (غير موجود)؛\n- `cari <x>` (ابحث) ← `Ada: <x>` (موجود) أو `Tidak ada: <x>`؛\n- `cetak` (اطبع).\n\nبعد `selesai` استدعِ `cetak()` واطبع `Ukuran: <الحجم>`.\n\n"
         "مثال: `int`؛ ثم `sisip 7` و `sisip 2` و `sisip 7` و `sisip 5` و `cetak` و `hapus 7` و `hapus 4` و `cari 2` و `selesai` ←\n\n```\n[2, 5, 7, 7]\nDihapus: 7\nTidak ada: 4\nAda: 2\n[2, 5, 7]\nUkuran: 3\n```" + WC_AR,
         "السطر الأول: النوع. ثم أمر في كل سطر، وتنتهي بـ `selesai`.", "أسطر كما في المثال.", "20 أمرًا على الأكثر؛ الأعداد من 1 إلى 12؛ الكلمات بأحرف صغيرة."))

soal("tumpukan-dua-tipe", "sedang", "trimmed",
     '''PASANG = {'(': ')', '[': ']', '{': '}'}

def seimbang(sisa):
    if sisa <= 0:
        return ''
    b = r.choice('([{')
    dalam = r.randint(0, sisa - 1)
    return b + seimbang(dalam) + PASANG[b] + seimbang(sisa - 1 - dalam)

pasang = [2, 3][i] if i < 2 else r.randint(1, 8)
kurung = seimbang(pasang)
if i % 2 == 1:
    cara = i % 3 if i > 1 else 0
    huruf = list(kurung)
    if cara == 0:
        k = r.randrange(len(huruf))
        huruf[k] = r.choice([c for c in '()[]{}' if c != huruf[k]])
    elif cara == 1:
        del huruf[r.randrange(len(huruf))]
    else:
        huruf.append(r.choice('([{'))
    kurung = ''.join(huruf)
print(kurung)

operan = [3, 2][i] if i < 2 else (1 if i == 2 else r.randint(2, 6))
token = []
sisa = operan
dalam = 0
while sisa > 0 or dalam > 1:
    if dalam >= 2 and (sisa == 0 or r.random() < 0.5):
        token.append(r.choice('+-*'))
        dalam -= 1
    else:
        token.append(str(r.randint(1, 9)))
        sisa -= 1
        dalam += 1
print(len(token))
print(*token)
''',
     program(r'''
template <typename T>
class Tumpukan {
private:
    struct Simpul {
        T nilai;
        Simpul *bawah;
    };

    Simpul *atas = nullptr;

public:
    ~Tumpukan() {
        while (!kosong()) {
            ambil();
        }
    }

    bool kosong() const {
        return atas == nullptr;
    }

    void dorong(const T &x) {
        atas = new Simpul{x, atas};
    }

    T ambil() {
        Simpul *lama = atas;
        T nilai = lama->nilai;
        atas = lama->bawah;
        delete lama;
        return nilai;
    }
};

bool seimbang(const string &kurung) {
    Tumpukan<char> tumpukan;
    for (char c : kurung) {
        if (c == '(' || c == '[' || c == '{') {
            tumpukan.dorong(c);
        } else {
            if (tumpukan.kosong()) {
                return false;
            }
            char buka = tumpukan.ambil();
            if ((c == ')' && buka != '(') || (c == ']' && buka != '[') || (c == '}' && buka != '{')) {
                return false;
            }
        }
    }
    return tumpukan.kosong();
}

int hitung(int n) {
    Tumpukan<int> tumpukan;
    for (int k = 0; k < n; k++) {
        string token;
        cin >> token;
        if (token == "+" || token == "-" || token == "*") {
            int b = tumpukan.ambil();
            int a = tumpukan.ambil();
            if (token == "+") {
                tumpukan.dorong(a + b);
            } else if (token == "-") {
                tumpukan.dorong(a - b);
            } else {
                tumpukan.dorong(a * b);
            }
        } else {
            tumpukan.dorong(stoi(token));
        }
    }
    return tumpukan.ambil();
}''', r'''    string kurung;
    int n;
    cin >> kurung >> n;
    if (seimbang(kurung)) {
        cout << "Kurung: seimbang" << endl;
    } else {
        cout << "Kurung: tidak seimbang" << endl;
    }
    cout << "Hasil: " << hitung(n) << endl;''', "string"), wajib=WC,
     id=("Satu Tumpukan, Dua Tipe", "Dua tugas klasik dari SDA sama-sama memakai tumpukan, tetapi dengan isi yang berbeda: pemeriksa kurung menyimpan `char`, penghitung ekspresi postfix menyimpan `int`. Dengan class template, tumpukannya cukup ditulis **satu kali**.\n\n"
         "Buat `template <typename T> class Tumpukan` berbentuk **daftar berantai** (simpul `struct Simpul { T nilai; Simpul *bawah; };`, pointer `atas`): `void dorong(const T &x)`, `T ambil()`, `bool kosong() const`, dan destruktor yang men-`delete` simpul yang tersisa.\n\n"
         "**Baris pertama** masukan: deretan kurung dari karakter `( ) [ ] { }`. Dengan `Tumpukan<char>`, tentukan apakah seimbang — setiap kurung tutup berpasangan dengan kurung buka terakhir yang sejenis dan tidak ada yang tersisa. Cetak `Kurung: seimbang` atau `Kurung: tidak seimbang`.\n\n"
         "**Baris kedua**: n. **Baris ketiga**: n token ekspresi postfix (bilangan 1–9 dan operator `+`, `-`, `*`). Dengan `Tumpukan<int>`: bilangan didorong; operator mengambil b lalu a dan mendorong `a op b`. Cetak `Hasil: <nilai akhir>`.\n\n"
         "Contoh: `([]{})`, lalu 5 token `3 4 + 2 *` →\n\n```\nKurung: seimbang\nHasil: 14\n```\n\n`(]`, lalu 3 token `2 9 -` →\n\n```\nKurung: tidak seimbang\nHasil: -7\n```" + WC_ID,
         "Baris pertama: deretan kurung. Baris kedua: n. Baris ketiga: n token.", "Dua baris.", "Deretan kurung 1 sampai 17 karakter; 1 ≤ n ≤ 11; ekspresi postfix selalu sah."),
     en=("One Stack, Two Types", "Two classic data-structures tasks both use a stack, but with different contents: the bracket checker stores `char`, the postfix evaluator stores `int`. With a class template the stack is written **once**.\n\n"
         "Make `template <typename T> class Tumpukan` (stack) as a **linked list** (node `struct Simpul { T nilai; Simpul *bawah; };`, pointer `atas`, the top): `void dorong(const T &x)` (push), `T ambil()` (pop), `bool kosong() const` (empty), and a destructor that `delete`s the nodes left.\n\n"
         "**First line** of input: a sequence of brackets from the characters `( ) [ ] { }`. Using a `Tumpukan<char>`, decide whether it is balanced — every closing bracket pairs with the last opening bracket of the same kind and nothing is left over. Print `Kurung: seimbang` (brackets: balanced) or `Kurung: tidak seimbang` (not balanced).\n\n"
         "**Second line**: n. **Third line**: n tokens of a postfix expression (numbers 1–9 and the operators `+`, `-`, `*`). Using a `Tumpukan<int>`: a number is pushed; an operator pops b and then a and pushes `a op b`. Print `Hasil: <final value>` (result).\n\n"
         "Example: `([]{})`, then the 5 tokens `3 4 + 2 *` →\n\n```\nKurung: seimbang\nHasil: 14\n```\n\n`(]`, then the 3 tokens `2 9 -` →\n\n```\nKurung: tidak seimbang\nHasil: -7\n```" + WC_EN,
         "First line: the bracket sequence. Second line: n. Third line: n tokens.", "Two lines.", "The bracket sequence has 1 to 17 characters; 1 ≤ n ≤ 11; the postfix expression is always valid."),
     ar=("مكدّس واحد ونوعان", "مهمتان معروفتان من هياكل البيانات تستعملان المكدّس كلتاهما لكن بمحتوى مختلف: فاحص الأقواس يخزّن `char` وحاسب التعبير اللاحق (postfix) يخزّن `int`. وبقالب الصنف يُكتب المكدّس **مرة واحدة**.\n\n"
         "أنشئ `template <typename T> class Tumpukan` (مكدّس) على هيئة **قائمة مترابطة** (العقدة `struct Simpul { T nilai; Simpul *bawah; };` والمؤشر `atas` أي القمة): `void dorong(const T &x)` (ادفع) و `T ambil()` (اسحب) و `bool kosong() const` (فارغ) وهادم يحذف العقد الباقية بـ `delete`.\n\n"
         "**السطر الأول** من المدخل: سلسلة أقواس من المحارف `( ) [ ] { }`. باستعمال `Tumpukan<char>` قرّر هل هي متوازنة — كل قوس إغلاق يقترن بآخر قوس فتح من نوعه ولا يبقى شيء. اطبع `Kurung: seimbang` (الأقواس: متوازنة) أو `Kurung: tidak seimbang` (غير متوازنة).\n\n"
         "**السطر الثاني**: n. **السطر الثالث**: n رمزًا من تعبير لاحق (أعداد 1–9 والمعاملات `+` و `-` و `*`). باستعمال `Tumpukan<int>`: العدد يُدفع؛ والمعامل يسحب b ثم a ويدفع `a op b`. اطبع `Hasil: <القيمة النهائية>` (الناتج).\n\n"
         "مثال: `([]{})` ثم الرموز الخمسة `3 4 + 2 *` ←\n\n```\nKurung: seimbang\nHasil: 14\n```\n\n`(]` ثم الرموز الثلاثة `2 9 -` ←\n\n```\nKurung: tidak seimbang\nHasil: -7\n```" + WC_AR,
         "السطر الأول: سلسلة الأقواس. السطر الثاني: n. السطر الثالث: n رمزًا.", "سطران.", "سلسلة الأقواس من 1 إلى 17 محرفًا؛ 1 ≤ n ≤ 11؛ والتعبير اللاحق صحيح دائمًا."))

soal("objek-fungsi", "sedang", "trimmed",
     '''n = [5, 6][i] if i < 2 else (1 if i == 2 else r.randint(2, 12))
print(n)
print(*[r.randint(1, 50) for _ in range(n)])
print(50 if i in (2, 5) else r.randint(10, 45))
''',
     program(r'''
class LebihDari {
private:
    int batas;

public:
    LebihDari(int b) : batas(b) {
    }

    bool operator()(int x) const {
        return x > batas;
    }
};

class Penjumlah {
public:
    int total = 0;

    void operator()(int x) {
        total += x;
    }
};

class Menurun {
public:
    bool operator()(int a, int b) const {
        return a > b;
    }
};''', r'''    int n;
    cin >> n;
    vector<int> data(n);
    for (int k = 0; k < n; k++) {
        cin >> data[k];
    }
    int batas;
    cin >> batas;
    LebihDari syarat(batas);
    cout << "Lebih dari " << batas << ": " << count_if(data.begin(), data.end(), syarat) << endl;
    auto it = find_if(data.begin(), data.end(), syarat);
    if (it == data.end()) {
        cout << "Pertama: tidak ada" << endl;
    } else {
        cout << "Pertama: " << *it << " di posisi " << (it - data.begin() + 1) << endl;
    }
    Penjumlah penjumlah = for_each(data.begin(), data.end(), Penjumlah());
    cout << "Jumlah: " << penjumlah.total << endl;
    cout << "Genap: " << count_if(data.begin(), data.end(), [](int x) { return x % 2 == 0; }) << endl;
    sort(data.begin(), data.end(), Menurun());
    cout << "Menurun:";
    for (int x : data) {
        cout << " " << x;
    }
    cout << endl;''', "vector", "algorithm"), wajib=WA,
     id=("Objek Fungsi", "Algoritma seperti `count_if`, `find_if`, `for_each`, dan `sort` menerima \"sesuatu yang bisa dipanggil\". Selain lambda, itu bisa berupa **objek fungsi** (functor): objek dari class yang meng-overload `operator()`. Berbeda dengan fungsi biasa, objek fungsi bisa **menyimpan keadaan** di atributnya.\n\n"
         "Buat tiga class:\n\n- `LebihDari` — atribut `int batas` (diisi konstruktor); `bool operator()(int x) const` benar bila `x > batas`;\n- `Penjumlah` — atribut publik `int total = 0`; `void operator()(int x)` menambahkan x ke `total`;\n- `Menurun` — `bool operator()(int a, int b) const` benar bila `a > b`.\n\n"
         "Baca n, n bilangan ke `vector<int>`, lalu `batas`. Cetak berurutan:\n\n"
         "1. `Lebih dari <batas>: <banyaknya>` — `count_if` dengan objek `LebihDari`;\n2. `Pertama: <nilai> di posisi <p>` — `find_if` dengan objek yang sama (posisi dari 1), atau `Pertama: tidak ada`;\n3. `Jumlah: <total>` — `for_each` mengembalikan objek fungsinya: `Penjumlah p = for_each(awal, akhir, Penjumlah());`;\n4. `Genap: <banyak bilangan genap>` — `count_if` dengan lambda;\n5. `Menurun:` diikuti isi vector setelah `sort(awal, akhir, Menurun())`.\n\n"
         "Contoh: `12 30 7 45 30`, batas 25 →\n\n```\nLebih dari 25: 3\nPertama: 30 di posisi 2\nJumlah: 124\nGenap: 3\nMenurun: 45 30 30 12 7\n```" + WA_ID,
         "Baris pertama: n. Baris kedua: n bilangan. Baris ketiga: batas.", "Lima baris seperti contoh.", "1 ≤ n ≤ 12; tiap bilangan 1 sampai 50; batas 10 sampai 50"),
     en=("Function Objects", "Algorithms such as `count_if`, `find_if`, `for_each` and `sort` accept \"something callable\". Besides a lambda, that can be a **function object** (functor): an object of a class that overloads `operator()`. Unlike an ordinary function, a function object can **keep state** in its attributes.\n\n"
         "Make three classes:\n\n- `LebihDari` (greater than) — attribute `int batas` (the limit, set by the constructor); `bool operator()(int x) const` is true if `x > batas`;\n- `Penjumlah` (adder) — public attribute `int total = 0`; `void operator()(int x)` adds x to `total`;\n- `Menurun` (descending) — `bool operator()(int a, int b) const` is true if `a > b`.\n\n"
         "Read n, n numbers into a `vector<int>`, then `batas`. Print in this order:\n\n"
         "1. `Lebih dari <batas>: <how many>` — `count_if` with a `LebihDari` object;\n2. `Pertama: <value> di posisi <p>` (first … at position) — `find_if` with the same object (positions from 1), or `Pertama: tidak ada` (none);\n3. `Jumlah: <total>` (sum) — `for_each` returns its function object: `Penjumlah p = for_each(first, last, Penjumlah());`;\n4. `Genap: <how many even numbers>` — `count_if` with a lambda;\n5. `Menurun:` followed by the vector after `sort(first, last, Menurun())`.\n\n"
         "Example: `12 30 7 45 30`, batas 25 →\n\n```\nLebih dari 25: 3\nPertama: 30 di posisi 2\nJumlah: 124\nGenap: 3\nMenurun: 45 30 30 12 7\n```" + WA_EN,
         "First line: n. Second line: n numbers. Third line: batas.", "Five lines as in the example.", "1 ≤ n ≤ 12; each number 1 to 50; batas 10 to 50"),
     ar=("كائنات الدوال", "خوارزميات مثل `count_if` و `find_if` و `for_each` و `sort` تقبل «شيئًا يمكن استدعاؤه». وإلى جانب lambda قد يكون ذلك **كائن دالة** (functor): كائنًا من صنف يحمّل `operator()`. وبخلاف الدالة العادية يستطيع كائن الدالة أن **يحفظ حالة** في خصائصه.\n\n"
         "أنشئ ثلاثة أصناف:\n\n- `LebihDari` (أكبر من) — الخاصية `int batas` (الحد، يملؤها الباني)؛ و `bool operator()(int x) const` صحيحة إذا كان `x > batas`؛\n- `Penjumlah` (الجامع) — الخاصية العامة `int total = 0`؛ و `void operator()(int x)` تضيف x إلى `total`؛\n- `Menurun` (تنازلي) — `bool operator()(int a, int b) const` صحيحة إذا كان `a > b`.\n\n"
         "اقرأ n ثم n عددًا إلى `vector<int>` ثم `batas`. اطبع بهذا الترتيب:\n\n"
         "1. `Lebih dari <batas>: <العدد>` — `count_if` مع كائن `LebihDari`؛\n2. `Pertama: <القيمة> di posisi <p>` (الأول … في الموضع) — `find_if` مع الكائن نفسه (المواضع من 1)، أو `Pertama: tidak ada` (لا يوجد)؛\n3. `Jumlah: <total>` (المجموع) — `for_each` تُرجع كائن دالتها: `Penjumlah p = for_each(first, last, Penjumlah());`؛\n4. `Genap: <عدد الأعداد الزوجية>` — `count_if` مع lambda؛\n5. `Menurun:` متبوعًا بمحتوى المتجه بعد `sort(first, last, Menurun())`.\n\n"
         "مثال: `12 30 7 45 30` و batas 25 ←\n\n```\nLebih dari 25: 3\nPertama: 30 di posisi 2\nJumlah: 124\nGenap: 3\nMenurun: 45 30 30 12 7\n```" + WA_AR,
         "السطر الأول: n. السطر الثاني: n عددًا. السطر الثالث: batas.", "خمسة أسطر كما في المثال.", "1 ≤ n ≤ 12؛ كل عدد من 1 إلى 50؛ و batas من 10 إلى 50"))

soal("nilai-per-mahasiswa", "sedang", "trimmed",
     NAMA + '''n = [5, 6][i] if i < 2 else (1 if i == 2 else r.randint(2, 14))
pilihan = r.sample(NAMA, r.randint(2, 4))
if i == 3:
    n = max(n, 4)
print(n)
if i == 3:
    a, b = pilihan[0], pilihan[1]
    for baris in [(a, 80), (b, 70), (a, 60), (b, 70)]:
        print(*baris)
    for _ in range(n - 4):
        print(r.choice([a, b]), 75)
else:
    for _ in range(n):
        print(r.choice(pilihan), r.randint(50, 100))
''',
     program("", r'''    int n;
    cin >> n;
    map<string, vector<int>> nilai;
    for (int k = 0; k < n; k++) {
        string nama;
        int x;
        cin >> nama >> x;
        nilai[nama].push_back(x);
    }
    string terbaik;
    int totalTerbaik = -1;
    for (const auto &p : nilai) {
        int total = accumulate(p.second.begin(), p.second.end(), 0);
        int tertinggi = *max_element(p.second.begin(), p.second.end());
        cout << p.first << ": " << p.second.size() << " nilai, total " << total << ", tertinggi " << tertinggi << endl;
        if (total > totalTerbaik) {
            totalTerbaik = total;
            terbaik = p.first;
        }
    }
    cout << "Terbaik: " << terbaik << endl;''', "string", "vector", "map", "algorithm", "numeric"), wajib=WA,
     id=("Nilai per Mahasiswa", "Nilai sebuah `map` boleh berupa kontainer lain. `map<string, vector<int>>` mengelompokkan: `nilai[nama].push_back(x)` menambahkan x ke daftar milik `nama`, dan membuat daftar kosong dulu bila nama itu baru.\n\n"
         "Baca n, lalu n baris berisi nama dan satu nilai; nama yang sama bisa muncul beberapa kali. Untuk setiap mahasiswa, **menurut urutan abjad nama**, cetak\n\n`<nama>: <banyak nilai> nilai, total <jumlah>, tertinggi <nilai terbesar>`\n\n"
         "dengan `accumulate` dan `max_element` pada vector miliknya. Terakhir cetak `Terbaik: <nama>`, yaitu mahasiswa dengan total terbesar; bila ada yang sama, yang namanya lebih awal menurut abjad.\n\n"
         "Contoh: `Budi 80`, `Andi 90`, `Budi 70`, `Citra 85`, `Andi 60` →\n\n```\nAndi: 2 nilai, total 150, tertinggi 90\nBudi: 2 nilai, total 150, tertinggi 80\nCitra: 1 nilai, total 85, tertinggi 85\nTerbaik: Andi\n```" + WA_ID,
         "Baris pertama: n. Lalu n baris: nama dan nilai.", "Satu baris per mahasiswa, lalu baris `Terbaik`.", "1 ≤ n ≤ 14; nama satu kata; nilai 50 sampai 100"),
     en=("Scores per Student", "The value of a `map` may be another container. A `map<string, vector<int>>` groups: `nilai[nama].push_back(x)` appends x to the list belonging to `nama`, creating an empty list first if the name is new.\n\n"
         "Read n, then n lines with a name and one score; the same name may occur several times. For each student, **in alphabetical order of name**, print\n\n`<name>: <number of scores> nilai, total <sum>, tertinggi <largest score>`\n\n"
         "(nilai = scores, tertinggi = highest) using `accumulate` and `max_element` on that student's vector. Finally print `Terbaik: <name>` (best), the student with the largest total; if several are equal, the one whose name comes first alphabetically.\n\n"
         "Example: `Budi 80`, `Andi 90`, `Budi 70`, `Citra 85`, `Andi 60` →\n\n```\nAndi: 2 nilai, total 150, tertinggi 90\nBudi: 2 nilai, total 150, tertinggi 80\nCitra: 1 nilai, total 85, tertinggi 85\nTerbaik: Andi\n```" + WA_EN,
         "First line: n. Then n lines: name and score.", "One line per student, then the `Terbaik` line.", "1 ≤ n ≤ 14; a name is one word; scores 50 to 100"),
     ar=("الدرجات لكل طالب", "قيمة `map` يجوز أن تكون حاوية أخرى. `map<string, vector<int>>` تقوم بالتجميع: `nilai[nama].push_back(x)` تضيف x إلى قائمة `nama`، وتنشئ قائمة فارغة أولًا إن كان الاسم جديدًا.\n\n"
         "اقرأ n ثم n سطرًا فيها اسم ودرجة واحدة؛ وقد يتكرر الاسم نفسه. لكل طالب، **بالترتيب الأبجدي للأسماء**، اطبع\n\n`<الاسم>: <عدد الدرجات> nilai, total <المجموع>, tertinggi <أكبر درجة>`\n\n"
         "(nilai = درجات و tertinggi = الأعلى) باستعمال `accumulate` و `max_element` على متجه ذلك الطالب. وفي النهاية اطبع `Terbaik: <الاسم>` (الأفضل) وهو الطالب صاحب أكبر مجموع؛ وعند التساوي فمن يسبق اسمه أبجديًا.\n\n"
         "مثال: `Budi 80` و `Andi 90` و `Budi 70` و `Citra 85` و `Andi 60` ←\n\n```\nAndi: 2 nilai, total 150, tertinggi 90\nBudi: 2 nilai, total 150, tertinggi 80\nCitra: 1 nilai, total 85, tertinggi 85\nTerbaik: Andi\n```" + WA_AR,
         "السطر الأول: n. ثم n سطرًا: الاسم والدرجة.", "سطر لكل طالب ثم سطر `Terbaik`.", "1 ≤ n ≤ 14؛ الاسم كلمة واحدة؛ الدرجات من 50 إلى 100"))

soal("pemantau-lemah", "sedang", "trimmed",
     '''SUMBER = ['log', 'peta', 'kunci', 'data', 'citra', 'suara']
nama = r.sample(SUMBER, 3)
m = [6, 7][i] if i < 2 else r.randint(5, 14)
dibuat = [nama[0]]
print('buat', nama[0])
for _ in range(m):
    p = r.random()
    if p < 0.15 and len(dibuat) < 3:
        dibuat.append(nama[len(dibuat)])
        print('buat', dibuat[-1])
    elif p < 0.45:
        print('pinjam', r.choice(dibuat))
    elif p < 0.8:
        print('kembali', r.choice(dibuat))
    else:
        print('cek', r.choice(dibuat))
print('selesai')
''',
     program(r'''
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
};''', r'''    map<string, vector<shared_ptr<Sumber>>> pemilik;
    map<string, weak_ptr<Sumber>> daftar;
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        string nama;
        cin >> nama;
        if (perintah == "buat") {
            shared_ptr<Sumber> baru = make_shared<Sumber>(nama);
            daftar[nama] = baru;
            pemilik[nama].push_back(baru);
        } else if (perintah == "pinjam") {
            shared_ptr<Sumber> s = daftar[nama].lock();
            if (s == nullptr) {
                cout << nama << " sudah tidak ada" << endl;
            } else {
                pemilik[nama].push_back(s);
                s.reset();
                cout << nama << " dipinjam, pemilik " << daftar[nama].use_count() << endl;
            }
        } else if (perintah == "kembali") {
            if (pemilik[nama].empty()) {
                cout << nama << " sudah tidak ada" << endl;
            } else {
                pemilik[nama].pop_back();
                cout << nama << " dikembalikan, pemilik " << daftar[nama].use_count() << endl;
            }
        } else if (daftar[nama].expired()) {
            cout << nama << ": hilang" << endl;
        } else {
            cout << nama << ": hidup, pemilik " << daftar[nama].use_count() << endl;
        }
        cin >> perintah;
    }
    int hidup = 0;
    for (const auto &p : daftar) {
        if (!p.second.expired()) {
            hidup++;
        }
    }
    cout << "Masih hidup: " << hidup << endl;
    for (auto &p : pemilik) {
        while (!p.second.empty()) {
            p.second.pop_back();
        }
    }''', "string", "vector", "map", "memory"), wajib=WS,
     id=("Pemantau yang Tidak Memiliki", "**`weak_ptr<T>`** menunjuk objek milik `shared_ptr` **tanpa ikut memiliki**: ia tidak menambah `use_count()` dan tidak menahan objek tetap hidup. `expired()` memberi tahu apakah objeknya sudah dihancurkan; `lock()` mengembalikan `shared_ptr` ke objek itu, atau `shared_ptr` kosong bila objeknya sudah tidak ada.\n\n"
         "Buat class `Sumber` (atribut `string nama`): konstruktor mencetak `+<nama>`, destruktor mencetak `-<nama>`.\n\n"
         "Program menyimpan dua tabel: `map<string, vector<shared_ptr<Sumber>>> pemilik` (para pemilik tiap sumber) dan `map<string, weak_ptr<Sumber>> daftar` (katalog yang hanya memantau). Perintah dibaca sampai `selesai`:\n\n"
         "- `buat <nama>` — buat objek dengan `make_shared`, catat di `daftar`, dan simpan satu pemilik di `pemilik[nama]`;\n"
         "- `pinjam <nama>` — ambil `daftar[nama].lock()`. Bila kosong, cetak `<nama> sudah tidak ada`. Selain itu tambahkan `shared_ptr` itu ke `pemilik[nama]` dan cetak `<nama> dipinjam, pemilik <banyak pemilik di pemilik[nama]>`;\n"
         "- `kembali <nama>` — bila `pemilik[nama]` kosong, cetak `<nama> sudah tidak ada`. Selain itu buang satu pemilik (`pop_back`), lalu cetak `<nama> dikembalikan, pemilik <banyak pemilik yang tersisa>`. Bila itu pemilik terakhir, objeknya hancur dan baris `-<nama>` tercetak lebih dulu;\n"
         "- `cek <nama>` — cetak `<nama>: hilang` bila `daftar[nama].expired()`, selain itu `<nama>: hidup, pemilik <banyak pemilik>`.\n\n"
         "Setelah `selesai`, cetak `Masih hidup: <banyak sumber yang belum hancur>`, lalu lepaskan semua pemilik yang tersisa, sumber demi sumber **menurut urutan abjad nama**.\n\n"
         "Contoh: `buat log`, `pinjam log`, `kembali log`, `buat peta`, `kembali log`, `cek log`, `pinjam log`, `selesai` →\n\n```\n+log\nlog dipinjam, pemilik 2\nlog dikembalikan, pemilik 1\n+peta\n-log\nlog dikembalikan, pemilik 0\nlog: hilang\nlog sudah tidak ada\nMasih hidup: 1\n-peta\n```" + WS_ID,
         "Satu perintah per baris, diakhiri `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 15 perintah; setiap nama di-`buat` paling banyak sekali dan selalu sebelum dipakai perintah lain."),
     en=("A Watcher that Does Not Own", "A **`weak_ptr<T>`** points to an object owned by `shared_ptr`s **without co-owning it**: it does not raise `use_count()` and does not keep the object alive. `expired()` tells whether the object has been destroyed; `lock()` returns a `shared_ptr` to the object, or an empty `shared_ptr` if the object is gone.\n\n"
         "Make a class `Sumber` (resource; attribute `string nama`): the constructor prints `+<name>`, the destructor prints `-<name>`.\n\n"
         "The program keeps two tables: `map<string, vector<shared_ptr<Sumber>>> pemilik` (the owners of each resource) and `map<string, weak_ptr<Sumber>> daftar` (a catalogue that only watches). Commands are read until `selesai` (done):\n\n"
         "- `buat <name>` (create) — create the object with `make_shared`, record it in `daftar`, and keep one owner in `pemilik[nama]`;\n"
         "- `pinjam <name>` (borrow) — take `daftar[nama].lock()`. If it is empty, print `<name> sudah tidak ada` (no longer exists). Otherwise append that `shared_ptr` to `pemilik[nama]` and print `<name> dipinjam, pemilik <number of owners in pemilik[nama]>`;\n"
         "- `kembali <name>` (return) — if `pemilik[nama]` is empty, print `<name> sudah tidak ada`. Otherwise drop one owner (`pop_back`), then print `<name> dikembalikan, pemilik <number of owners left>`. If that was the last owner, the object is destroyed and the line `-<name>` is printed first;\n"
         "- `cek <name>` (check) — print `<name>: hilang` (gone) if `daftar[nama].expired()`, otherwise `<name>: hidup, pemilik <number of owners>` (alive).\n\n"
         "After `selesai`, print `Masih hidup: <number of resources not yet destroyed>` (still alive), then release all remaining owners, resource by resource **in alphabetical order of name**.\n\n"
         "Example: `buat log`, `pinjam log`, `kembali log`, `buat peta`, `kembali log`, `cek log`, `pinjam log`, `selesai` →\n\n```\n+log\nlog dipinjam, pemilik 2\nlog dikembalikan, pemilik 1\n+peta\n-log\nlog dikembalikan, pemilik 0\nlog: hilang\nlog sudah tidak ada\nMasih hidup: 1\n-peta\n```" + WS_EN,
         "One command per line, ending with `selesai`.", "Lines as in the example.", "At most 15 commands; each name is created (`buat`) at most once and always before any other command uses it."),
     ar=("مراقب لا يملك", "**`weak_ptr<T>`** يشير إلى كائن تملكه مؤشرات `shared_ptr` **دون أن يشارك في ملكيته**: لا يزيد `use_count()` ولا يُبقي الكائن حيًّا. `expired()` تخبر هل هُدم الكائن؛ و `lock()` تُرجع `shared_ptr` إلى الكائن، أو `shared_ptr` فارغًا إن زال الكائن.\n\n"
         "أنشئ صنفًا `Sumber` (مورد؛ الخاصية `string nama`): الباني يطبع `+<الاسم>` والهادم يطبع `-<الاسم>`.\n\n"
         "يحفظ البرنامج جدولين: `map<string, vector<shared_ptr<Sumber>>> pemilik` (مالكو كل مورد) و `map<string, weak_ptr<Sumber>> daftar` (فهرس يراقب فقط). تُقرأ الأوامر حتى `selesai` (انتهى):\n\n"
         "- `buat <الاسم>` (أنشئ) — أنشئ الكائن بـ `make_shared` وسجّله في `daftar` واحفظ مالكًا واحدًا في `pemilik[nama]`؛\n"
         "- `pinjam <الاسم>` (استعر) — خذ `daftar[nama].lock()`. إذا كان فارغًا فاطبع `<الاسم> sudah tidak ada` (لم يعد موجودًا). وإلا أضف ذلك الـ `shared_ptr` إلى `pemilik[nama]` واطبع `<الاسم> dipinjam, pemilik <عدد المالكين في pemilik[nama]>`؛\n"
         "- `kembali <الاسم>` (أعِد) — إذا كان `pemilik[nama]` فارغًا فاطبع `<الاسم> sudah tidak ada`. وإلا احذف مالكًا واحدًا (`pop_back`) ثم اطبع `<الاسم> dikembalikan, pemilik <عدد المالكين الباقين>`. وإذا كان ذلك آخر مالك فإن الكائن يُهدم ويُطبع السطر `-<الاسم>` أولًا؛\n"
         "- `cek <الاسم>` (افحص) — اطبع `<الاسم>: hilang` (زال) إذا كان `daftar[nama].expired()` وإلا `<الاسم>: hidup, pemilik <عدد المالكين>` (حيّ).\n\n"
         "بعد `selesai` اطبع `Masih hidup: <عدد الموارد التي لم تُهدم>` (ما زال حيًّا) ثم اترك كل المالكين الباقين، موردًا موردًا **بالترتيب الأبجدي للأسماء**.\n\n"
         "مثال: `buat log` و `pinjam log` و `kembali log` و `buat peta` و `kembali log` و `cek log` و `pinjam log` و `selesai` ←\n\n```\n+log\nlog dipinjam, pemilik 2\nlog dikembalikan, pemilik 1\n+peta\n-log\nlog dikembalikan, pemilik 0\nlog: hilang\nlog sudah tidak ada\nMasih hidup: 1\n-peta\n```" + WS_AR,
         "أمر في كل سطر، وتنتهي بـ `selesai`.", "أسطر كما في المثال.", "15 أمرًا على الأكثر؛ كل اسم يُنشأ (`buat`) مرة واحدة على الأكثر ودائمًا قبل أن يستعمله أي أمر آخر."))

# ================================= SULIT (4) =================================

soal("daftar-beriterator", "sulit", "trimmed",
     KATA + '''n = [4, 5][i] if i < 2 else (1 if i == 2 else r.randint(2, 8))
m = [3, 2][i] if i < 2 else (1 if i == 2 else r.randint(2, 6))
angka = [r.randint(1, 12) for _ in range(n)]
kata = [r.choice(KATA) for _ in range(m)]
print(n)
print(*angka)
print(m)
print(*kata)
print(r.randint(3, 5))
print([angka[-1], r.choice(angka), 99][i % 3], [r.choice(kata), 'zebra', kata[-1]][(i // 3) % 3])
''',
     program(r'''
template <typename T>
class Daftar {
private:
    struct Simpul {
        T nilai;
        Simpul *berikut;
    };

    Simpul *kepala = nullptr;
    Simpul *ekor = nullptr;

public:
    class Iterator {
    private:
        Simpul *kini;

    public:
        Iterator(Simpul *s) : kini(s) {
        }

        T &operator*() const {
            return kini->nilai;
        }

        Iterator &operator++() {
            kini = kini->berikut;
            return *this;
        }

        bool operator!=(const Iterator &lain) const {
            return kini != lain.kini;
        }
    };

    ~Daftar() {
        while (kepala != nullptr) {
            Simpul *lama = kepala;
            kepala = kepala->berikut;
            delete lama;
        }
    }

    void tambah(const T &x) {
        Simpul *baru = new Simpul{x, nullptr};
        if (ekor == nullptr) {
            kepala = baru;
        } else {
            ekor->berikut = baru;
        }
        ekor = baru;
    }

    Iterator begin() {
        return Iterator(kepala);
    }

    Iterator end() {
        return Iterator(nullptr);
    }
};

template <typename It, typename Syarat>
int hitungJika(It awal, It akhir, Syarat syarat) {
    int banyak = 0;
    for (It it = awal; it != akhir; ++it) {
        if (syarat(*it)) {
            banyak++;
        }
    }
    return banyak;
}

template <typename It, typename T>
It cari(It awal, It akhir, const T &x) {
    It it = awal;
    while (it != akhir && !(*it == x)) {
        ++it;
    }
    return it;
}

template <typename T>
void bacaDaftar(Daftar<T> &daftar) {
    int n;
    cin >> n;
    for (int k = 0; k < n; k++) {
        T x;
        cin >> x;
        daftar.tambah(x);
    }
}

template <typename T>
void laporCari(Daftar<T> &daftar, const T &x) {
    auto it = cari(daftar.begin(), daftar.end(), x);
    cout << "Cari " << x << ": ";
    if (it != daftar.end()) {
        ++it;
        if (it != daftar.end()) {
            cout << "ada, sesudahnya " << *it << endl;
        } else {
            cout << "ada, di ujung" << endl;
        }
    } else {
        cout << "tidak ada" << endl;
    }
}''', r'''    Daftar<int> angka;
    Daftar<string> kata;
    bacaDaftar(angka);
    bacaDaftar(kata);
    int k;
    int x;
    string w;
    cin >> k >> x >> w;
    cout << "Bilangan:";
    for (int a : angka) {
        cout << " " << a;
    }
    cout << endl;
    cout << "Kata:";
    for (const string &s : kata) {
        cout << " " << s;
    }
    cout << endl;
    cout << "Bilangan > " << k << ": " << hitungJika(angka.begin(), angka.end(), [k](int a) { return a > k; }) << endl;
    cout << "Kata lebih panjang dari " << k << ": "
         << hitungJika(kata.begin(), kata.end(), [k](const string &s) { return (int) s.size() > k; }) << endl;
    laporCari(angka, x);
    laporCari(kata, w);''', "string"), wajib=WC,
     id=("Daftar dengan Iterator Sendiri", "Di STL, **iterator** adalah jembatan antara kontainer dan algoritma: algoritma tidak tahu bentuk kontainernya, ia hanya memakai `*it`, `++it`, dan `it != akhir`. Kontainer buatan sendiri yang menyediakan `begin()` dan `end()` bahkan bisa dipakai di `for (x : daftar)`.\n\n"
         "**`template <typename T> class Daftar`** — daftar berantai tunggal (simpul `struct Simpul { T nilai; Simpul *berikut; };`, pointer `kepala` dan `ekor`) dengan `void tambah(const T &x)` (di belakang), destruktor, dan class bersarang publik **`Iterator`** yang menyimpan `Simpul *`:\n\n"
         "- `T &operator*() const` — nilai simpul yang ditunjuk;\n- `Iterator &operator++()` — maju ke simpul berikutnya;\n- `bool operator!=(const Iterator &lain) const`.\n\n"
         "`begin()` mengembalikan iterator ke `kepala`, `end()` iterator berisi `nullptr`.\n\n"
         "Tulis juga dua **fungsi template** yang hanya mengenal iterator, bukan `Daftar`:\n\n"
         "- `template <typename It, typename Syarat> int hitungJika(It awal, It akhir, Syarat syarat)` — banyak elemen yang memenuhi `syarat`;\n- `template <typename It, typename T> It cari(It awal, It akhir, const T &x)` — iterator ke elemen pertama yang sama dengan x, atau `akhir`.\n\n"
         "Masukan: n dan n bilangan (ke `Daftar<int>`); m dan m kata (ke `Daftar<string>`); k; lalu bilangan x dan kata w. Cetak:\n\n"
         "1. `Bilangan:` diikuti semua bilangan, lalu `Kata:` diikuti semua kata — keduanya dengan `for (… : daftar)`;\n2. `Bilangan > <k>: <banyaknya>` dan `Kata lebih panjang dari <k>: <banyaknya>` — `hitungJika` dengan lambda;\n3. untuk x lalu w, hasil `cari`: `Cari <x>: tidak ada`; atau, bila ditemukan, majukan iteratornya satu langkah: `Cari <x>: ada, sesudahnya <elemen berikutnya>`, atau `Cari <x>: ada, di ujung` bila tidak ada elemen berikutnya.\n\n"
         "Contoh: bilangan `4 9 2 7`; kata `api angin laut`; k = 3; x = 9, w = `laut` →\n\n```\nBilangan: 4 9 2 7\nKata: api angin laut\nBilangan > 3: 3\nKata lebih panjang dari 3: 2\nCari 9: ada, sesudahnya 2\nCari laut: ada, di ujung\n```" + WC_ID,
         "Baris 1: n. Baris 2: n bilangan. Baris 3: m. Baris 4: m kata. Baris 5: k. Baris 6: x dan w.", "Enam baris seperti contoh.", "1 ≤ n ≤ 8; 1 ≤ m ≤ 6; bilangan 1 sampai 99; kata huruf kecil; 3 ≤ k ≤ 5"),
     en=("A List with Its Own Iterator", "In the STL an **iterator** is the bridge between containers and algorithms: an algorithm does not know the shape of the container, it only uses `*it`, `++it` and `it != last`. A home-made container that offers `begin()` and `end()` can even be used in `for (x : list)`.\n\n"
         "**`template <typename T> class Daftar`** (list) — a singly linked list (node `struct Simpul { T nilai; Simpul *berikut; };`, pointers `kepala`, head, and `ekor`, tail) with `void tambah(const T &x)` (add at the back), a destructor, and a public nested class **`Iterator`** that holds a `Simpul *`:\n\n"
         "- `T &operator*() const` — the value of the node pointed to;\n- `Iterator &operator++()` — advance to the next node;\n- `bool operator!=(const Iterator &lain) const`.\n\n"
         "`begin()` returns an iterator to `kepala`, `end()` an iterator holding `nullptr`.\n\n"
         "Also write two **function templates** that know only iterators, not `Daftar`:\n\n"
         "- `template <typename It, typename Syarat> int hitungJika(It awal, It akhir, Syarat syarat)` (count if) — how many elements satisfy `syarat` (the condition);\n- `template <typename It, typename T> It cari(It awal, It akhir, const T &x)` (find) — an iterator to the first element equal to x, or `akhir`.\n\n"
         "Input: n and n numbers (into a `Daftar<int>`); m and m words (into a `Daftar<string>`); k; then a number x and a word w. Print:\n\n"
         "1. `Bilangan:` followed by all the numbers, then `Kata:` followed by all the words — both with `for (… : list)`;\n2. `Bilangan > <k>: <how many>` and `Kata lebih panjang dari <k>: <how many>` (words longer than k letters) — `hitungJika` with a lambda;\n3. for x and then w, the result of `cari`: `Cari <x>: tidak ada` (not present); or, if found, advance the iterator one step: `Cari <x>: ada, sesudahnya <the next element>` (present, followed by), or `Cari <x>: ada, di ujung` (present, at the end) if there is no next element.\n\n"
         "Example: numbers `4 9 2 7`; words `api angin laut`; k = 3; x = 9, w = `laut` →\n\n```\nBilangan: 4 9 2 7\nKata: api angin laut\nBilangan > 3: 3\nKata lebih panjang dari 3: 2\nCari 9: ada, sesudahnya 2\nCari laut: ada, di ujung\n```" + WC_EN,
         "Line 1: n. Line 2: n numbers. Line 3: m. Line 4: m words. Line 5: k. Line 6: x and w.", "Six lines as in the example.", "1 ≤ n ≤ 8; 1 ≤ m ≤ 6; numbers 1 to 99; words are lowercase letters; 3 ≤ k ≤ 5"),
     ar=("قائمة بمكرِّرها الخاص", "في STL يكون **المكرِّر** الجسر بين الحاويات والخوارزميات: الخوارزمية لا تعرف شكل الحاوية، وإنما تستعمل `*it` و `++it` و `it != last` فقط. والحاوية المصنوعة يدويًا التي توفّر `begin()` و `end()` يمكن استعمالها حتى في `for (x : list)`.\n\n"
         "**`template <typename T> class Daftar`** (قائمة) — قائمة مترابطة مفردة (العقدة `struct Simpul { T nilai; Simpul *berikut; };` والمؤشران `kepala` أي الرأس و `ekor` أي الذيل) فيها `void tambah(const T &x)` (أضف في المؤخرة) وهادم وصنف متداخل عام **`Iterator`** يحمل `Simpul *`:\n\n"
         "- `T &operator*() const` — قيمة العقدة المشار إليها؛\n- `Iterator &operator++()` — التقدم إلى العقدة التالية؛\n- `bool operator!=(const Iterator &lain) const`.\n\n"
         "`begin()` تُرجع مكرِّرًا إلى `kepala` و `end()` مكرِّرًا يحمل `nullptr`.\n\n"
         "اكتب أيضًا **قالبَي دالتين** لا يعرفان إلا المكرِّرات، لا `Daftar`:\n\n"
         "- `template <typename It, typename Syarat> int hitungJika(It awal, It akhir, Syarat syarat)` (عُدَّ إذا) — عدد العناصر التي تحقق `syarat` (الشرط)؛\n- `template <typename It, typename T> It cari(It awal, It akhir, const T &x)` (ابحث) — مكرِّر إلى أول عنصر يساوي x، أو `akhir`.\n\n"
         "المدخل: n و n عددًا (إلى `Daftar<int>`)؛ و m و m كلمة (إلى `Daftar<string>`)؛ و k؛ ثم عدد x وكلمة w. اطبع:\n\n"
         "1. `Bilangan:` متبوعًا بكل الأعداد ثم `Kata:` متبوعًا بكل الكلمات — وكلاهما بـ `for (… : list)`؛\n2. `Bilangan > <k>: <العدد>` و `Kata lebih panjang dari <k>: <العدد>` (الكلمات الأطول من k حرفًا) — `hitungJika` مع lambda؛\n3. لـ x ثم w ناتج `cari`: `Cari <x>: tidak ada` (غير موجود)؛ أو إن وُجد فقدِّم المكرِّر خطوة واحدة: `Cari <x>: ada, sesudahnya <العنصر التالي>` (موجود، وبعده)، أو `Cari <x>: ada, di ujung` (موجود، في النهاية) إن لم يكن بعده عنصر.\n\n"
         "مثال: الأعداد `4 9 2 7`؛ والكلمات `api angin laut`؛ و k = 3؛ و x = 9 و w = `laut` ←\n\n```\nBilangan: 4 9 2 7\nKata: api angin laut\nBilangan > 3: 3\nKata lebih panjang dari 3: 2\nCari 9: ada, sesudahnya 2\nCari laut: ada, di ujung\n```" + WC_AR,
         "السطر 1: n. السطر 2: n عددًا. السطر 3: m. السطر 4: m كلمة. السطر 5: k. السطر 6: x و w.", "ستة أسطر كما في المثال.", "1 ≤ n ≤ 8؛ 1 ≤ m ≤ 6؛ الأعداد من 1 إلى 99؛ الكلمات بأحرف صغيرة؛ 3 ≤ k ≤ 5"))

soal("pendaftaran-kuliah", "sulit", "trimmed",
     NAMA + '''MK = ['PBO', 'SDA', 'BD', 'JK']
mhs = r.sample(NAMA, 5)
m = [7, 8][i] if i < 2 else r.randint(6, 18)
print(r.randint(2, 3))
for _ in range(m):
    p = r.random()
    if p < 0.5:
        print('ambil', r.choice(mhs), r.choice(MK))
    elif p < 0.65:
        print('lepas', r.choice(mhs), r.choice(MK))
    elif p < 0.85:
        print('peserta', r.choice(MK))
    else:
        print('bersama', *r.sample(MK, 2))
print('selesai')
''',
     program("", r'''    int kapasitas;
    cin >> kapasitas;
    map<string, set<string>> peserta;
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        if (perintah == "ambil") {
            string mhs, mk;
            cin >> mhs >> mk;
            set<string> &isi = peserta[mk];
            if (isi.find(mhs) != isi.end()) {
                cout << mhs << " sudah di " << mk << endl;
            } else if ((int) isi.size() == kapasitas) {
                cout << mk << " penuh" << endl;
            } else {
                isi.insert(mhs);
                cout << mhs << " masuk " << mk << endl;
            }
        } else if (perintah == "lepas") {
            string mhs, mk;
            cin >> mhs >> mk;
            if (peserta[mk].erase(mhs) > 0) {
                cout << mhs << " keluar " << mk << endl;
            } else {
                cout << mhs << " tidak di " << mk << endl;
            }
        } else if (perintah == "peserta") {
            string mk;
            cin >> mk;
            cout << mk << ":";
            if (peserta[mk].empty()) {
                cout << " kosong";
            }
            for (const string &mhs : peserta[mk]) {
                cout << " " << mhs;
            }
            cout << endl;
        } else {
            string a, b;
            cin >> a >> b;
            set<string> &isiA = peserta[a];
            set<string> &isiB = peserta[b];
            int banyak = 0;
            cout << "Bersama:";
            for (const string &mhs : isiA) {
                if (isiB.find(mhs) != isiB.end()) {
                    cout << " " << mhs;
                    banyak++;
                }
            }
            if (banyak == 0) {
                cout << " tidak ada";
            }
            cout << endl;
        }
        cin >> perintah;
    }
    vector<pair<string, int>> rekap;
    for (const auto &p : peserta) {
        if (!p.second.empty()) {
            rekap.push_back(make_pair(p.first, (int) p.second.size()));
        }
    }
    sort(rekap.begin(), rekap.end(), [](const pair<string, int> &a, const pair<string, int> &b) {
        if (a.second != b.second) {
            return a.second > b.second;
        }
        return a.first < b.first;
    });
    cout << "Rekap:" << endl;
    for (const auto &p : rekap) {
        cout << p.first << " " << p.second << endl;
    }''', "string", "vector", "map", "set", "utility", "algorithm"), wajib=WA,
     id=("Pendaftaran Mata Kuliah", "Kontainer bisa disusun bertingkat: `map<string, set<string>> peserta` memetakan kode mata kuliah ke **himpunan** nama pesertanya. Himpunan menolak nama kembar dengan sendirinya dan selalu terurut menurut abjad.\n\n"
         "Baris pertama: kapasitas K, berlaku untuk setiap mata kuliah. Lalu perintah sampai `selesai`:\n\n"
         "- `ambil <mhs> <mk>` — bila mahasiswa itu sudah terdaftar: `<mhs> sudah di <mk>`; bila tidak dan pesertanya sudah K orang: `<mk> penuh`; selain itu daftarkan dan cetak `<mhs> masuk <mk>`;\n"
         "- `lepas <mhs> <mk>` — `<mhs> keluar <mk>`, atau `<mhs> tidak di <mk>` bila ia tidak terdaftar;\n"
         "- `peserta <mk>` — `<mk>:` diikuti nama peserta menurut abjad, masing-masing didahului spasi; bila tidak ada peserta: `<mk>: kosong`;\n"
         "- `bersama <mk1> <mk2>` — `Bersama:` diikuti nama yang terdaftar di **kedua** mata kuliah, menurut abjad; bila tidak ada: `Bersama: tidak ada`.\n\n"
         "Setelah `selesai`, cetak `Rekap:`, lalu satu baris `<mk> <banyak peserta>` untuk tiap mata kuliah yang masih punya peserta, diurutkan dengan `sort`: peserta terbanyak dulu; bila sama, kode menurut abjad.\n\n"
         "Contoh: K = 2; `ambil Budi PBO`, `ambil Andi PBO`, `ambil Citra PBO`, `ambil Budi SDA`, `ambil Budi PBO`, `bersama PBO SDA`, `lepas Andi SDA`, `peserta PBO`, `peserta BD`, `selesai` →\n\n```\nBudi masuk PBO\nAndi masuk PBO\nPBO penuh\nBudi masuk SDA\nBudi sudah di PBO\nBersama: Budi\nAndi tidak di SDA\nPBO: Andi Budi\nBD: kosong\nRekap:\nPBO 2\nSDA 1\n```" + WA_ID,
         "Baris pertama: K. Lalu satu perintah per baris, diakhiri `selesai`.", "Satu baris per perintah, lalu rekap.", "2 ≤ K ≤ 3; paling banyak 18 perintah; nama dan kode satu kata; pada `bersama` kedua kode berbeda."),
     en=("Course Registration", "Containers can be nested: `map<string, set<string>> peserta` maps a course code to the **set** of names of its participants. A set refuses duplicate names by itself and is always in alphabetical order.\n\n"
         "First line: the capacity K, which holds for every course. Then commands until `selesai` (done):\n\n"
         "- `ambil <student> <course>` (take) — if the student is already registered: `<student> sudah di <course>` (already in); if not and there are already K participants: `<course> penuh` (full); otherwise register and print `<student> masuk <course>` (enters);\n"
         "- `lepas <student> <course>` (drop) — `<student> keluar <course>` (leaves), or `<student> tidak di <course>` (not in) if not registered;\n"
         "- `peserta <course>` (participants) — `<course>:` followed by the participants' names in alphabetical order, each preceded by a space; with no participants: `<course>: kosong` (empty);\n"
         "- `bersama <course1> <course2>` (together) — `Bersama:` followed by the names registered in **both** courses, alphabetically; if none: `Bersama: tidak ada`.\n\n"
         "After `selesai`, print `Rekap:` (summary), then one line `<course> <number of participants>` for each course that still has participants, ordered with `sort`: most participants first; if equal, codes in alphabetical order.\n\n"
         "Example: K = 2; `ambil Budi PBO`, `ambil Andi PBO`, `ambil Citra PBO`, `ambil Budi SDA`, `ambil Budi PBO`, `bersama PBO SDA`, `lepas Andi SDA`, `peserta PBO`, `peserta BD`, `selesai` →\n\n```\nBudi masuk PBO\nAndi masuk PBO\nPBO penuh\nBudi masuk SDA\nBudi sudah di PBO\nBersama: Budi\nAndi tidak di SDA\nPBO: Andi Budi\nBD: kosong\nRekap:\nPBO 2\nSDA 1\n```" + WA_EN,
         "First line: K. Then one command per line, ending with `selesai`.", "One line per command, then the summary.", "2 ≤ K ≤ 3; at most 18 commands; names and codes are one word; in `bersama` the two codes differ."),
     ar=("التسجيل في المقررات", "الحاويات يمكن تركيبها طبقات: `map<string, set<string>> peserta` تربط رمز المقرر بـ**مجموعة** أسماء المشاركين فيه. والمجموعة ترفض الاسم المكرر تلقائيًا وتبقى مرتبة أبجديًا.\n\n"
         "السطر الأول: السعة K وهي لكل مقرر. ثم أوامر حتى `selesai` (انتهى):\n\n"
         "- `ambil <الطالب> <المقرر>` (سجِّل) — إذا كان الطالب مسجَّلًا من قبل: `<الطالب> sudah di <المقرر>` (موجود فيه)؛ وإن لم يكن والمشاركون K: `<المقرر> penuh` (ممتلئ)؛ وإلا سجِّله واطبع `<الطالب> masuk <المقرر>` (دخل)؛\n"
         "- `lepas <الطالب> <المقرر>` (انسحب) — `<الطالب> keluar <المقرر>` (خرج)، أو `<الطالب> tidak di <المقرر>` (ليس فيه) إن لم يكن مسجَّلًا؛\n"
         "- `peserta <المقرر>` (المشاركون) — `<المقرر>:` متبوعًا بأسماء المشاركين أبجديًا وقبل كل اسم مسافة؛ وإن لم يكن فيه أحد: `<المقرر>: kosong` (فارغ)؛\n"
         "- `bersama <المقرر1> <المقرر2>` (معًا) — `Bersama:` متبوعًا بالأسماء المسجَّلة في المقررين **كليهما** أبجديًا؛ وإن لم يوجد أحد: `Bersama: tidak ada`.\n\n"
         "بعد `selesai` اطبع `Rekap:` (الخلاصة) ثم سطرًا `<المقرر> <عدد المشاركين>` لكل مقرر ما زال فيه مشاركون، مرتبة بـ `sort`: الأكثر مشاركين أولًا؛ وعند التساوي فالرموز أبجديًا.\n\n"
         "مثال: K = 2؛ ثم `ambil Budi PBO` و `ambil Andi PBO` و `ambil Citra PBO` و `ambil Budi SDA` و `ambil Budi PBO` و `bersama PBO SDA` و `lepas Andi SDA` و `peserta PBO` و `peserta BD` و `selesai` ←\n\n```\nBudi masuk PBO\nAndi masuk PBO\nPBO penuh\nBudi masuk SDA\nBudi sudah di PBO\nBersama: Budi\nAndi tidak di SDA\nPBO: Andi Budi\nBD: kosong\nRekap:\nPBO 2\nSDA 1\n```" + WA_AR,
         "السطر الأول: K. ثم أمر في كل سطر، وتنتهي بـ `selesai`.", "سطر لكل أمر ثم الخلاصة.", "2 ≤ K ≤ 3؛ 18 أمرًا على الأكثر؛ الأسماء والرموز كلمة واحدة؛ وفي `bersama` الرمزان مختلفان."))

soal("klasemen-liga", "sulit", "trimmed",
     SATUAN + '''tim = r.sample(SATUAN, 3 if i < 2 else r.randint(2, 5))
n = [3, 4][i] if i < 2 else (1 if i == 2 else r.randint(2, 10))
print(n)
for _ in range(n):
    a, b = r.sample(tim, 2)
    if i == 3:
        g = r.randint(0, 2)
        print(a, g, b, g)
    else:
        print(a, r.randint(0, 4), b, r.randint(0, 4))
''',
     program(r'''
class Tim {
private:
    string nama;
    int laga = 0;
    int poin = 0;
    int gol = 0;
    int kebobolan = 0;

public:
    Tim() {
    }

    Tim(const string &n) : nama(n) {
    }

    void catat(int masuk, int kemasukan) {
        laga++;
        gol += masuk;
        kebobolan += kemasukan;
        if (masuk > kemasukan) {
            poin += 3;
        } else if (masuk == kemasukan) {
            poin += 1;
        }
    }

    int selisih() const {
        return gol - kebobolan;
    }

    bool operator<(const Tim &lain) const {
        if (poin != lain.poin) {
            return poin > lain.poin;
        }
        if (selisih() != lain.selisih()) {
            return selisih() > lain.selisih();
        }
        if (gol != lain.gol) {
            return gol > lain.gol;
        }
        return nama < lain.nama;
    }

    void cetak(int urutan) const {
        cout << urutan << ". " << nama << " main " << laga << " poin " << poin << " selisih " << selisih() << " gol " << gol << endl;
    }
};''', r'''    int n;
    cin >> n;
    map<string, Tim> tim;
    for (int k = 0; k < n; k++) {
        string a, b;
        int golA, golB;
        cin >> a >> golA >> b >> golB;
        if (tim.find(a) == tim.end()) {
            tim[a] = Tim(a);
        }
        if (tim.find(b) == tim.end()) {
            tim[b] = Tim(b);
        }
        tim[a].catat(golA, golB);
        tim[b].catat(golB, golA);
    }
    vector<Tim> klasemen;
    for (const auto &p : tim) {
        klasemen.push_back(p.second);
    }
    sort(klasemen.begin(), klasemen.end());
    for (size_t k = 0; k < klasemen.size(); k++) {
        klasemen[k].cetak((int) k + 1);
    }''', "string", "vector", "map", "algorithm"), wajib=WA,
     id=("Klasemen Liga", "`sort` tanpa argumen ketiga membandingkan elemen dengan `<`. Agar objek class sendiri bisa diurutkan, class itu cukup menyediakan **`operator<`** yang menjawab \"apakah objek ini harus berada di depan `lain`?\".\n\n"
         "Buat class `Tim` (nama, banyak laga, poin, gol, kebobolan):\n\n"
         "- `void catat(int masuk, int kemasukan)` — mencatat satu laga: menang 3 poin, seri 1 poin, kalah 0;\n- `int selisih() const` — gol dikurangi kebobolan;\n- `bool operator<(const Tim &lain) const` — urutan klasemen: **poin** lebih banyak dulu; bila sama, **selisih** gol lebih besar; bila sama, **gol** lebih banyak; bila masih sama, **nama** menurut abjad;\n- `void cetak(int urutan) const` — mencetak `<urutan>. <nama> main <laga> poin <poin> selisih <selisih> gol <gol>`.\n\n"
         "Baca n, lalu n hasil laga berbentuk `<tim A> <gol A> <tim B> <gol B>`. Kumpulkan data tiap tim di `map<string, Tim>` (tim dibuat saat pertama kali muncul), salin ke `vector<Tim>`, urutkan dengan `sort(awal, akhir)`, dan cetak klasemennya.\n\n"
         "Contoh: `Garuda 2 Elang 1`, `Elang 3 Macan 3`, `Macan 0 Garuda 0` →\n\n```\n1. Garuda main 2 poin 4 selisih 1 gol 2\n2. Macan main 2 poin 2 selisih 0 gol 3\n3. Elang main 2 poin 1 selisih -1 gol 4\n```" + WA_ID,
         "Baris pertama: n. Lalu n baris hasil laga.", "Satu baris per tim.", "1 ≤ n ≤ 10; paling banyak 5 tim; gol 0 sampai 4; nama tim satu kata; dua tim dalam satu laga selalu berbeda."),
     en=("The League Table", "`sort` without a third argument compares elements with `<`. For objects of your own class to be sortable, the class only has to provide an **`operator<`** that answers \"must this object come before `lain` (the other)?\".\n\n"
         "Make a class `Tim` (team: name, matches played, points, goals scored, goals conceded):\n\n"
         "- `void catat(int masuk, int kemasukan)` (record) — record one match with goals scored and conceded: a win gives 3 points, a draw 1, a loss 0;\n- `int selisih() const` — goal difference: scored minus conceded;\n- `bool operator<(const Tim &lain) const` — the table order: more **points** first; if equal, larger goal **difference**; if equal, more **goals** scored; if still equal, **name** alphabetically;\n- `void cetak(int urutan) const` (print) — prints `<position>. <name> main <matches> poin <points> selisih <difference> gol <goals>`.\n\n"
         "Read n, then n match results of the form `<team A> <goals A> <team B> <goals B>`. Collect each team's data in a `map<string, Tim>` (a team is created when it first appears), copy them into a `vector<Tim>`, sort with `sort(first, last)`, and print the table.\n\n"
         "Example: `Garuda 2 Elang 1`, `Elang 3 Macan 3`, `Macan 0 Garuda 0` →\n\n```\n1. Garuda main 2 poin 4 selisih 1 gol 2\n2. Macan main 2 poin 2 selisih 0 gol 3\n3. Elang main 2 poin 1 selisih -1 gol 4\n```" + WA_EN,
         "First line: n. Then n lines of match results.", "One line per team.", "1 ≤ n ≤ 10; at most 5 teams; goals 0 to 4; a team name is one word; the two teams of a match always differ."),
     ar=("جدول الدوري", "`sort` بلا معطًى ثالث تقارن العناصر بـ `<`. ولكي تُرتَّب كائنات صنفك يكفي أن يوفّر الصنف **`operator<`** يجيب عن السؤال «هل يجب أن يسبق هذا الكائن `lain` (الآخر)؟».\n\n"
         "أنشئ صنفًا `Tim` (فريق: الاسم وعدد المباريات والنقاط والأهداف المسجَّلة والأهداف المستقبَلة):\n\n"
         "- `void catat(int masuk, int kemasukan)` (سجِّل) — تسجّل مباراة واحدة بأهدافها المسجَّلة والمستقبَلة: الفوز 3 نقاط والتعادل نقطة والخسارة 0؛\n- `int selisih() const` — فارق الأهداف: المسجَّلة ناقص المستقبَلة؛\n- `bool operator<(const Tim &lain) const` — ترتيب الجدول: **النقاط** الأكثر أولًا؛ وعند التساوي **الفارق** الأكبر؛ وعند التساوي **الأهداف** الأكثر؛ وإن بقي التساوي فـ**الاسم** أبجديًا؛\n- `void cetak(int urutan) const` (اطبع) — تطبع `<المركز>. <الاسم> main <المباريات> poin <النقاط> selisih <الفارق> gol <الأهداف>`.\n\n"
         "اقرأ n ثم n نتيجة مباراة بالشكل `<الفريق A> <أهداف A> <الفريق B> <أهداف B>`. اجمع بيانات كل فريق في `map<string, Tim>` (يُنشأ الفريق عند أول ظهور له) وانسخها إلى `vector<Tim>` ورتّبها بـ `sort(first, last)` واطبع الجدول.\n\n"
         "مثال: `Garuda 2 Elang 1` و `Elang 3 Macan 3` و `Macan 0 Garuda 0` ←\n\n```\n1. Garuda main 2 poin 4 selisih 1 gol 2\n2. Macan main 2 poin 2 selisih 0 gol 3\n3. Elang main 2 poin 1 selisih -1 gol 4\n```" + WA_AR,
         "السطر الأول: n. ثم n سطر نتائج.", "سطر لكل فريق.", "1 ≤ n ≤ 10؛ 5 فرق على الأكثر؛ الأهداف من 0 إلى 4؛ اسم الفريق كلمة واحدة؛ وفريقا المباراة مختلفان دائمًا."))

soal("rantai-unik", "sulit", "trimmed",
     '''m = [7, 8][i] if i < 2 else r.randint(5, 16)
if i == 2:
    print('hapus')
    print('cetak')
for _ in range(m):
    p = r.random()
    if p < 0.25:
        print('depan', r.randint(1, 99))
    elif p < 0.55:
        print('belakang', r.randint(1, 99))
    elif p < 0.7:
        print('hapus')
    elif p < 0.8:
        print('potong', r.randint(0, 4))
    else:
        print('cetak')
print('selesai')
''',
     program(r'''
class Simpul {
public:
    int nilai;
    unique_ptr<Simpul> berikut;

    Simpul(int n) : nilai(n) {
    }

    ~Simpul() {
        cout << "-" << nilai << endl;
    }
};

class Rantai {
private:
    unique_ptr<Simpul> kepala;

public:
    void tambahDepan(int x) {
        unique_ptr<Simpul> baru = make_unique<Simpul>(x);
        baru->berikut = move(kepala);
        kepala = move(baru);
    }

    void tambahBelakang(int x) {
        if (kepala == nullptr) {
            kepala = make_unique<Simpul>(x);
            return;
        }
        Simpul *p = kepala.get();
        while (p->berikut != nullptr) {
            p = p->berikut.get();
        }
        p->berikut = make_unique<Simpul>(x);
    }

    bool hapusDepan() {
        if (kepala == nullptr) {
            return false;
        }
        kepala = move(kepala->berikut);
        return true;
    }

    void potong(int k) {
        if (k == 0) {
            kepala.reset();
            return;
        }
        Simpul *p = kepala.get();
        for (int j = 1; j < k && p != nullptr; j++) {
            p = p->berikut.get();
        }
        if (p != nullptr) {
            p->berikut.reset();
        }
    }

    void cetak() const {
        cout << "[";
        for (Simpul *p = kepala.get(); p != nullptr; p = p->berikut.get()) {
            if (p != kepala.get()) {
                cout << " ";
            }
            cout << p->nilai;
        }
        cout << "]" << endl;
    }
};''', r'''    Rantai rantai;
    string perintah;
    cin >> perintah;
    while (perintah != "selesai") {
        if (perintah == "depan") {
            int x;
            cin >> x;
            rantai.tambahDepan(x);
        } else if (perintah == "belakang") {
            int x;
            cin >> x;
            rantai.tambahBelakang(x);
        } else if (perintah == "hapus") {
            if (!rantai.hapusDepan()) {
                cout << "Kosong" << endl;
            }
        } else if (perintah == "potong") {
            int k;
            cin >> k;
            rantai.potong(k);
        } else {
            rantai.cetak();
        }
        cin >> perintah;
    }
    cout << "Selesai" << endl;''', "string", "memory", "utility"), wajib=WS,
     id=("Rantai yang Membersihkan Diri", "Daftar berantai dari SDA memerlukan destruktor yang men-`delete` simpul satu per satu. Bila setiap simpul **memiliki** simpul berikutnya lewat `unique_ptr`, pekerjaan itu hilang: menghancurkan satu simpul otomatis menghancurkan semua simpul di belakangnya, berurutan dari depan.\n\n"
         "**`Simpul`** — anggota publik `int nilai` dan `unique_ptr<Simpul> berikut`; konstruktor `Simpul(int n)`; destruktor mencetak `-<nilai>`.\n\n"
         "**`Rantai`** — anggota `private` `unique_ptr<Simpul> kepala`; **tanpa destruktor, tanpa `new`, tanpa `delete`**:\n\n"
         "- `void tambahDepan(int x)` — simpul baru mengambil alih `kepala` lama dengan `move`;\n- `void tambahBelakang(int x)` — berjalan dengan pointer biasa (`get()`) sampai simpul terakhir;\n- `bool hapusDepan()` — `kepala = move(kepala->berikut);`; `false` bila kosong;\n- `void potong(int k)` — menyisakan k simpul pertama: `reset()` pada `berikut` milik simpul ke-k (untuk k = 0, `kepala.reset()`); bila isinya tidak lebih dari k, tidak terjadi apa-apa;\n- `void cetak() const` — `[a b c]`; rantai kosong `[]`.\n\n"
         "Perintah dibaca sampai `selesai`: `depan <x>`, `belakang <x>`, `hapus` (mencetak `Kosong` bila tidak ada yang dihapus), `potong <k>`, `cetak`. Setiap simpul yang hancur mencetak barisnya sendiri. Setelah `selesai` cetak `Selesai`; simpul yang masih ada hancur sendiri di akhir `main`, dari depan ke belakang.\n\n"
         "Contoh: `belakang 5`, `belakang 8`, `depan 3`, `belakang 9`, `cetak`, `hapus`, `potong 1`, `depan 7`, `selesai` →\n\n```\n[3 5 8 9]\n-3\n-8\n-9\nSelesai\n-7\n-5\n```" + WS_ID,
         "Satu perintah per baris, diakhiri `selesai`.", "Baris-baris seperti contoh.", "Paling banyak 18 perintah; nilai 1 sampai 99; k pada `potong` 0 sampai 4"),
     en=("A Chain that Cleans Up after Itself", "The linked list from the data-structures course needs a destructor that `delete`s the nodes one by one. If every node **owns** the next node through a `unique_ptr`, that work disappears: destroying one node automatically destroys all nodes behind it, in order from the front.\n\n"
         "**`Simpul`** (node) — public members `int nilai` and `unique_ptr<Simpul> berikut` (next); constructor `Simpul(int n)`; the destructor prints `-<value>`.\n\n"
         "**`Rantai`** (chain) — `private` member `unique_ptr<Simpul> kepala` (head); **no destructor, no `new`, no `delete`**:\n\n"
         "- `void tambahDepan(int x)` (add at the front) — the new node takes over the old `kepala` with `move`;\n- `void tambahBelakang(int x)` (add at the back) — walk with an ordinary pointer (`get()`) to the last node;\n- `bool hapusDepan()` (remove the front) — `kepala = move(kepala->berikut);`; `false` if empty;\n- `void potong(int k)` (cut) — keep the first k nodes: `reset()` the `berikut` of node number k (for k = 0, `kepala.reset()`); if there are no more than k nodes, nothing happens;\n- `void cetak() const` (print) — `[a b c]`; an empty chain prints `[]`.\n\n"
         "Commands are read until `selesai` (done): `depan <x>`, `belakang <x>`, `hapus` (prints `Kosong`, empty, if nothing was removed), `potong <k>`, `cetak`. Every node that is destroyed prints its own line. After `selesai` print `Selesai`; the nodes still present are destroyed by themselves at the end of `main`, from front to back.\n\n"
         "Example: `belakang 5`, `belakang 8`, `depan 3`, `belakang 9`, `cetak`, `hapus`, `potong 1`, `depan 7`, `selesai` →\n\n```\n[3 5 8 9]\n-3\n-8\n-9\nSelesai\n-7\n-5\n```" + WS_EN,
         "One command per line, ending with `selesai`.", "Lines as in the example.", "At most 18 commands; values 1 to 99; k of `potong` is 0 to 4"),
     ar=("سلسلة تنظّف نفسها", "القائمة المترابطة في مقرر هياكل البيانات تحتاج إلى هادم يحذف العقد واحدة واحدة بـ `delete`. فإذا كانت كل عقدة **تملك** العقدة التالية عبر `unique_ptr` زال ذلك العمل: هدم عقدة يهدم تلقائيًا كل العقد التي خلفها، بالترتيب من المقدمة.\n\n"
         "**`Simpul`** (عقدة) — العضوان العامان `int nilai` و `unique_ptr<Simpul> berikut` (التالي)؛ الباني `Simpul(int n)`؛ والهادم يطبع `-<القيمة>`.\n\n"
         "**`Rantai`** (سلسلة) — العضو الخاص `unique_ptr<Simpul> kepala` (الرأس)؛ **بلا هادم وبلا `new` وبلا `delete`**:\n\n"
         "- `void tambahDepan(int x)` (أضف في المقدمة) — العقدة الجديدة تستلم `kepala` القديم بـ `move`؛\n- `void tambahBelakang(int x)` (أضف في المؤخرة) — امشِ بمؤشر عادي (`get()`) حتى العقدة الأخيرة؛\n- `bool hapusDepan()` (احذف المقدمة) — `kepala = move(kepala->berikut);`؛ و `false` إذا كانت فارغة؛\n- `void potong(int k)` (اقطع) — أبقِ أول k عقدة: `reset()` على `berikut` في العقدة رقم k (وعند k = 0 فـ `kepala.reset()`)؛ وإذا لم يزد المحتوى على k فلا يحدث شيء؛\n- `void cetak() const` (اطبع) — `[a b c]`؛ والسلسلة الفارغة `[]`.\n\n"
         "تُقرأ الأوامر حتى `selesai` (انتهى): `depan <x>` و `belakang <x>` و `hapus` (تطبع `Kosong` أي فارغ إن لم يُحذف شيء) و `potong <k>` و `cetak`. كل عقدة تُهدم تطبع سطرها. بعد `selesai` اطبع `Selesai`؛ والعقد الباقية تُهدم تلقائيًا في نهاية `main` من المقدمة إلى المؤخرة.\n\n"
         "مثال: `belakang 5` و `belakang 8` و `depan 3` و `belakang 9` و `cetak` و `hapus` و `potong 1` و `depan 7` و `selesai` ←\n\n```\n[3 5 8 9]\n-3\n-8\n-9\nSelesai\n-7\n-5\n```" + WS_AR,
         "أمر في كل سطر، وتنتهي بـ `selesai`.", "أسطر كما في المثال.", "18 أمرًا على الأكثر؛ القيم من 1 إلى 99؛ و k في `potong` من 0 إلى 4"))

tulis(__file__, "PBO301", 13, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
