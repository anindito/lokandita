#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-12.json.

DDP101 pertemuan 12 — Struct, Union, dan Typedef. Konsep yang diizinkan:
konsep pertemuan 1–11 ditambah STRUCT (`struct`, `union`, `enum` dengan isi,
`typedef`). Struct di sini murni data: tanpa fungsi anggota, tanpa `public:` /
`private:`, tanpa konstruktor, tanpa induk (semua itu CLASS_OBJECT, pertemuan
13). Tanpa class, berkas, exception, variabel referensi, `nullptr` / `auto`
(MODERN_CPP), kontainer STL. 32 soal: 8 / 8 / 6 / 6 / 4.

Silabus pertemuan 12: definisi dan deklarasi struct, akses member, struct
sebagai parameter fungsi (nilai dan referensi), array of struct, nested struct,
union, typedef dan `using`, enum dan enum class; contoh: data mahasiswa,
inventory, penjadwalan dengan nested struct, union, typedef.

Catatan penting tentang nested struct: penganalisis menghitung anggota yang
bertipe struct BERNAMA lain sebagai KOMPOSISI_AGREGASI (tidak diizinkan di
DDP101). Karena itu di semua solusi referensi struct yang menjadi anggota struct
lain ditulis `typedef struct { … } Nama;` (struct tanpa nama + typedef), yang
tidak dihitung begitu, dan pernyataan soalnya meminta bentuk itu. Simpul linked
list (`Simpul *next` di dalam `Simpul` sendiri) tidak terkena.

Tidak dibuatkan soal:
- `enum class` dan `using X = …` — tidak dipastikan lolos penganalisis sebagai
  STRUCT saja; dipakai `enum` biasa dan `typedef`;
- union untuk "menghemat memori", `sizeof` struct / union — nilainya tergantung
  kompilator, tidak boleh jadi keluaran; union hanya dipakai dengan penanda
  jenis (tulis satu anggota, baca anggota yang sama);
- membaca anggota union yang bukan terakhir ditulis — perilaku tak terdefinisi.

Semua soal mensyaratkan STRUCT di kode mahasiswa (keputusan pemilik): keluaran
benar tanpa struct / typedef / union / enum mendapat CONCEPT_NOT_MET.

    python3 docs/soal/buat-ddp101-pertemuan-12.py
"""
from bangun import program, soal, tulis

S = ("STRUCT",)

W_ID = "\n\n**Kode harus memakai `struct`**: keluaran yang benar tanpa struct hanya mendapat setengah nilai."
W_EN = "\n\n**The code must use a `struct`**: correct output without a struct gets only half the marks."
W_AR = "\n\n**يجب أن يستعمل الكود `struct`**: المخرج الصحيح بلا struct ينال نصف الدرجة فقط."

NAMA = ("NAMA = ['Andi', 'Budi', 'Citra', 'Dewi', 'Eka', 'Fajar', 'Gita', 'Hadi', 'Indah', 'Joko', 'Kiki', 'Lina', "
        "'Made', 'Nanda', 'Okta', 'Putri', 'Rudi', 'Sari', 'Tono', 'Umar', 'Vina', 'Wati', 'Yoga', 'Zahra']\n")
BARANG = ("BARANG = ['pensil', 'buku', 'penggaris', 'tas', 'spidol', 'kertas', 'map', 'lem', 'gunting', 'stapler', "
          "'kalkulator', 'tinta', 'amplop', 'penghapus', 'jangka', 'busur']\n")


def dua(a, m, b):
    """Dua tes contoh (INDEX 0 dan 1) diambil dari dua belahan rentang yang berbeda."""
    return f"(r.randint({a}, {m}) if i % 2 == 0 else r.randint({m + 1}, {b}))"


def cth(masuk, keluar):
    """Contoh masukan–keluaran bertingkat baris, dalam tiga bahasa (id, en, ar)."""
    def blok(t):
        return "\n\n```\n" + t + "\n```"
    return ("\n\nUntuk masukan" + blok(masuk) + "\n\nkeluarannya:" + blok(keluar),
            "\n\nFor the input" + blok(masuk) + "\n\nthe output is:" + blok(keluar),
            "\n\nللمدخل" + blok(masuk) + "\n\nيكون المخرج:" + blok(keluar))


# ============================== MUDAH SEKALI (8) ==============================

soal("titik-di-bidang", "mudah_sekali", "trimmed",
     "x, y = r.randint(-100, 100), r.randint(-100, 100)\nif i == 2:\n    x, y = 0, 0\nif i == 3:\n    x, y = -100, 100\nprint(x, y)\n",
     program(r'''
struct Titik {
    int x;
    int y;
};''', r'''    Titik t;
    cin >> t.x >> t.y;
    int ax = t.x;
    if (ax < 0) {
        ax = -ax;
    }
    int ay = t.y;
    if (ay < 0) {
        ay = -ay;
    }
    cout << "(" << t.x << ", " << t.y << ")" << endl;
    cout << ax + ay << endl;'''), wajib=S,
     id=("Titik di Bidang", "Sebuah titik di bidang punya dua bilangan: x dan y. Dengan `struct`, keduanya bisa disimpan dalam **satu** variabel:\n\n```\nstruct Titik {\n    int x;\n    int y;\n};\n```\n\n"
         "Buat struct `Titik` seperti di atas, buat satu variabel bertipe `Titik`, isi `x` dan `y`-nya dari masukan (anggota dipakai dengan titik: `t.x`), lalu cetak dua baris: titik itu dalam bentuk `(x, y)`, dan jaraknya dari titik (0, 0) bila hanya boleh berjalan mendatar dan tegak, yaitu |x| + |y|.\n\n"
         "Untuk `3 -4` keluarannya `(3, -4)` lalu `7`." + W_ID,
         "Satu baris berisi x dan y.", "Baris pertama: `(x, y)`. Baris kedua: |x| + |y|.", "−100 ≤ x, y ≤ 100"),
     en=("A Point on the Plane", "A point on the plane has two numbers: x and y. With a `struct` both can be kept in **one** variable:\n\n```\nstruct Titik {\n    int x;\n    int y;\n};\n```\n\n"
         "Create the struct `Titik` (point) as above, make one variable of type `Titik`, fill its `x` and `y` from the input (a member is used with a dot: `t.x`), then print two lines: the point in the form `(x, y)`, and its distance from (0, 0) when only horizontal and vertical steps are allowed, that is |x| + |y|.\n\n"
         "For `3 -4` the output is `(3, -4)` and then `7`." + W_EN,
         "One line with x and y.", "First line: `(x, y)`. Second line: |x| + |y|.", "−100 ≤ x, y ≤ 100"),
     ar=("نقطة في المستوي", "للنقطة في المستوي عددان: x و y. باستعمال `struct` يمكن حفظهما في متغير **واحد**:\n\n```\nstruct Titik {\n    int x;\n    int y;\n};\n```\n\n"
         "أنشئ البنية `Titik` (نقطة) كما في الأعلى، وأنشئ متغيرًا واحدًا من النوع `Titik`، واملأ `x` و `y` من المدخل (يُستعمل العضو بالنقطة: `t.x`)، ثم اطبع سطرين: النقطة بالشكل `(x, y)`، ثم بُعدها عن (0, 0) إذا سُمح بالحركة الأفقية والرأسية فقط، أي |x| + |y|.\n\n"
         "عند `3 -4` يكون المخرج `(3, -4)` ثم `7`." + W_AR,
         "سطر واحد فيه x و y.", "السطر الأول: `(x, y)`. السطر الثاني: |x| + |y|.", "−100 ≤ x, y ≤ 100"))

_c = cth("Budi 19 85", "Nama: Budi\nUmur: 19\nNilai: 85\nStatus: lulus")
soal("data-mahasiswa", "mudah_sekali", "trimmed",
     NAMA + "nilai = r.randint(0, 100)\nif i == 2:\n    nilai = 60\nif i == 3:\n    nilai = 59\nprint(NAMA[r.randrange(12) * 2 + i % 2], r.randint(17, 25), nilai)\n",
     program(r'''
struct Mahasiswa {
    string nama;
    int umur;
    int nilai;
};''', r'''    Mahasiswa m;
    cin >> m.nama >> m.umur >> m.nilai;
    cout << "Nama: " << m.nama << endl;
    cout << "Umur: " << m.umur << endl;
    cout << "Nilai: " << m.nilai << endl;
    if (m.nilai >= 60) {
        cout << "Status: lulus" << endl;
    } else {
        cout << "Status: mengulang" << endl;
    }''', "string"), wajib=S,
     id=("Data Mahasiswa", "Anggota sebuah struct boleh berbeda-beda tipenya. Buat struct `Mahasiswa` dengan tiga anggota: `nama` (string, satu kata), `umur` (int) dan `nilai` (int).\n\n"
         "Baca data satu mahasiswa ke dalam satu variabel `Mahasiswa`, lalu cetak empat baris: `Nama: …`, `Umur: …`, `Nilai: …`, dan `Status: lulus` bila nilainya 60 atau lebih, `Status: mengulang` bila kurang." + _c[0] + W_ID,
         "Satu baris: nama, umur, nilai.", "Empat baris seperti contoh.", "Nama satu kata; 17 ≤ umur ≤ 25; 0 ≤ nilai ≤ 100"),
     en=("Student Record", "The members of a struct may have different types. Create a struct `Mahasiswa` (student) with three members: `nama` (name: a string, one word), `umur` (age: int) and `nilai` (mark: int).\n\n"
         "Read the data of one student into one `Mahasiswa` variable, then print four lines: `Nama: …`, `Umur: …`, `Nilai: …`, and `Status: lulus` (passed) when the mark is 60 or more, `Status: mengulang` (repeat) when it is less." + _c[1] + W_EN,
         "One line: name, age, mark.", "Four lines as in the example.", "The name is one word; 17 ≤ age ≤ 25; 0 ≤ mark ≤ 100"),
     ar=("بيانات طالب", "يجوز أن تختلف أنواع أعضاء البنية. أنشئ البنية `Mahasiswa` (طالب) بثلاثة أعضاء: `nama` (الاسم: نص من كلمة واحدة)، و `umur` (العمر: int)، و `nilai` (الدرجة: int).\n\n"
         "اقرأ بيانات طالب واحد في متغير واحد من النوع `Mahasiswa` ثم اطبع أربعة أسطر: `Nama: …` و `Umur: …` و `Nilai: …` ثم `Status: lulus` (ناجح) إذا كانت الدرجة 60 أو أكثر، و `Status: mengulang` (يعيد) إذا كانت أقل." + _c[2] + W_AR,
         "سطر واحد: الاسم ثم العمر ثم الدرجة.", "أربعة أسطر كما في المثال.", "الاسم كلمة واحدة؛ 17 ≤ العمر ≤ 25؛ 0 ≤ الدرجة ≤ 100"))

soal("luas-dan-keliling", "mudah_sekali", "trimmed",
     "p, l = r.randint(1, 1000), r.randint(1, 1000)\nif i == 2:\n    l = p\nif i == 3:\n    p, l = 1000, 1000\nprint(p, l)\n",
     program(r'''
struct PersegiPanjang {
    int panjang;
    int lebar;
};''', r'''    PersegiPanjang p;
    cin >> p.panjang >> p.lebar;
    cout << "Luas: " << p.panjang * p.lebar << endl;
    cout << "Keliling: " << 2 * (p.panjang + p.lebar) << endl;'''), wajib=S,
     id=("Luas dan Keliling", "Buat struct `PersegiPanjang` dengan dua anggota bertipe int: `panjang` dan `lebar`. Baca satu persegi panjang, lalu cetak luas dan kelilingnya.\n\n"
         "Untuk `5 3` keluarannya `Luas: 15` lalu `Keliling: 16`." + W_ID,
         "Satu baris berisi panjang dan lebar.", "Dua baris: `Luas: L` dan `Keliling: K`.", "1 ≤ panjang, lebar ≤ 1000"),
     en=("Area and Perimeter", "Create a struct `PersegiPanjang` (rectangle) with two int members: `panjang` (length) and `lebar` (width). Read one rectangle, then print its area (`Luas`) and its perimeter (`Keliling`).\n\n"
         "For `5 3` the output is `Luas: 15` and then `Keliling: 16`." + W_EN,
         "One line with the length and the width.", "Two lines: `Luas: L` and `Keliling: K`.", "1 ≤ length, width ≤ 1000"),
     ar=("المساحة والمحيط", "أنشئ البنية `PersegiPanjang` (مستطيل) بعضوين من النوع int: `panjang` (الطول) و `lebar` (العرض). اقرأ مستطيلًا واحدًا ثم اطبع مساحته (`Luas`) ومحيطه (`Keliling`).\n\n"
         "عند `5 3` يكون المخرج `Luas: 15` ثم `Keliling: 16`." + W_AR,
         "سطر واحد فيه الطول والعرض.", "سطران: `Luas: L` و `Keliling: K`.", "1 ≤ الطول، العرض ≤ 1000"))

soal("jam-selesai-kuliah", "mudah_sekali", "trimmed", "print({2: 30, 3: 600, 4: 29, 5: 150, 6: 1}.get(i, " + dua(1, 300, 600) + "))\n",
     program(r'''
struct Waktu {
    int jam;
    int menit;
};

void cetak(Waktu w) {
    if (w.jam < 10) {
        cout << "0";
    }
    cout << w.jam << ":";
    if (w.menit < 10) {
        cout << "0";
    }
    cout << w.menit;
}''', r'''    Waktu mulai = {7, 30};
    int d;
    cin >> d;
    Waktu selesai = mulai;
    selesai.menit = selesai.menit + d;
    selesai.jam = selesai.jam + selesai.menit / 60;
    selesai.menit = selesai.menit % 60;
    cout << "Mulai ";
    cetak(mulai);
    cout << endl;
    cout << "Selesai ";
    cetak(selesai);
    cout << endl;'''), wajib=S,
     id=("Jam Selesai Kuliah", "Sebuah struct bisa langsung diberi isi saat dibuat, dengan kurung kurawal dan urutan yang sama dengan urutan anggotanya:\n\n```\nstruct Waktu {\n    int jam;\n    int menit;\n};\n\nWaktu mulai = {7, 30};\n```\n\n"
         "Kuliah pagi selalu mulai pukul 07:30. Buat `mulai` seperti di atas, baca lama kuliah d (dalam menit), hitung waktu selesainya dalam sebuah `Waktu` lain, lalu cetak `Mulai 07:30` dan `Selesai JJ:MM`. Jam dan menit selalu dua digit.\n\n"
         "Untuk d = 100 keluarannya `Mulai 07:30` lalu `Selesai 09:10`." + W_ID,
         "Satu bilangan bulat d.", "Dua baris: `Mulai 07:30` dan `Selesai JJ:MM`.", "1 ≤ d ≤ 600"),
     en=("When the Lecture Ends", "A struct can be given its contents at once when it is created, with braces and in the same order as its members:\n\n```\nstruct Waktu {\n    int jam;\n    int menit;\n};\n\nWaktu mulai = {7, 30};\n```\n\n"
         "(`Waktu` = time, `jam` = hour, `menit` = minute, `mulai` = start.) The morning lecture always starts at 07:30. Create `mulai` as above, read the length of the lecture d (in minutes), compute the finishing time in another `Waktu`, then print `Mulai 07:30` and `Selesai HH:MM` (`selesai` = finished). Hour and minute always have two digits.\n\n"
         "For d = 100 the output is `Mulai 07:30` and then `Selesai 09:10`." + W_EN,
         "One integer d.", "Two lines: `Mulai 07:30` and `Selesai HH:MM`.", "1 ≤ d ≤ 600"),
     ar=("وقت انتهاء المحاضرة", "يمكن إعطاء البنية محتواها مباشرة عند إنشائها، بأقواس معقوفة وبترتيب أعضائها نفسه:\n\n```\nstruct Waktu {\n    int jam;\n    int menit;\n};\n\nWaktu mulai = {7, 30};\n```\n\n"
         "(`Waktu` = وقت، `jam` = ساعة، `menit` = دقيقة، `mulai` = البداية.) المحاضرة الصباحية تبدأ دائمًا عند 07:30. أنشئ `mulai` كما في الأعلى، واقرأ مدة المحاضرة d (بالدقائق)، واحسب وقت الانتهاء في متغير `Waktu` آخر، ثم اطبع `Mulai 07:30` و `Selesai HH:MM` (`selesai` = الانتهاء). الساعة والدقيقة دائمًا برقمين.\n\n"
         "عند d = 100 يكون المخرج `Mulai 07:30` ثم `Selesai 09:10`." + W_AR,
         "عدد صحيح واحد d.", "سطران: `Mulai 07:30` و `Selesai HH:MM`.", "1 ≤ d ≤ 600"))

soal("salinan-struct", "mudah_sekali", "trimmed",
     "v = [r.randint(-50, 50) for _ in range(4)]\nif i == 2:\n    v[2], v[3] = 0, 0\nprint(*v)\n",
     program(r'''
struct Titik {
    int x;
    int y;
};''', r'''    Titik a;
    int dx, dy;
    cin >> a.x >> a.y >> dx >> dy;
    Titik b = a;
    b.x = b.x + dx;
    b.y = b.y + dy;
    cout << "a = (" << a.x << ", " << a.y << ")" << endl;
    cout << "b = (" << b.x << ", " << b.y << ")" << endl;'''), wajib=S,
     id=("Salinan Struct", "Tanda `=` di antara dua struct bertipe sama **menyalin semua anggotanya** sekaligus. Setelah `Titik b = a;`, `b` adalah salinan yang berdiri sendiri: mengubah `b` tidak mengubah `a`.\n\n"
         "Buat struct `Titik` (anggota `x` dan `y`). Baca titik `a`, lalu dx dan dy. Buat `b` sebagai salinan `a`, geser `b` sejauh dx ke arah x dan dy ke arah y, lalu cetak `a` dan `b`.\n\n"
         "Untuk `2 5 3 -1` keluarannya `a = (2, 5)` lalu `b = (5, 4)`." + W_ID,
         "Satu baris: x dan y titik a, lalu dx dan dy.", "Dua baris: `a = (x, y)` dan `b = (x, y)`.", "Semua bilangan di antara −50 dan 50"),
     en=("A Copy of a Struct", "The `=` sign between two structs of the same type **copies all members** at once. After `Titik b = a;`, `b` is an independent copy: changing `b` does not change `a`.\n\n"
         "Create a struct `Titik` (point; members `x` and `y`). Read the point `a`, then dx and dy. Make `b` a copy of `a`, move `b` by dx along x and by dy along y, then print `a` and `b`.\n\n"
         "For `2 5 3 -1` the output is `a = (2, 5)` and then `b = (5, 4)`." + W_EN,
         "One line: x and y of the point a, then dx and dy.", "Two lines: `a = (x, y)` and `b = (x, y)`.", "All numbers are between −50 and 50"),
     ar=("نسخة من بنية", "علامة `=` بين بنيتين من النوع نفسه **تنسخ كل الأعضاء** دفعة واحدة. بعد `Titik b = a;` تصبح `b` نسخة مستقلة: تغيير `b` لا يغيّر `a`.\n\n"
         "أنشئ البنية `Titik` (نقطة؛ عضواها `x` و `y`). اقرأ النقطة `a` ثم dx و dy. اجعل `b` نسخة من `a`، وحرّك `b` بمقدار dx في اتجاه x و dy في اتجاه y، ثم اطبع `a` و `b`.\n\n"
         "عند `2 5 3 -1` يكون المخرج `a = (2, 5)` ثم `b = (5, 4)`." + W_AR,
         "سطر واحد: x و y للنقطة a ثم dx و dy.", "سطران: `a = (x, y)` و `b = (x, y)`.", "كل الأعداد بين −50 و 50"))

_c = cth("Andi 19\nBudi 21", "Budi lebih tua")
soal("siapa-lebih-tua", "mudah_sekali", "trimmed",
     NAMA + "a, b = r.sample(NAMA, 2)\nu, v = r.randint(17, 60), r.randint(17, 60)\nif i == 2:\n    v = u\nif i == 3:\n    u, v = max(u, v) + 1, min(u, v)\nprint(a, u)\nprint(b, v)\n",
     program(r'''
struct Orang {
    string nama;
    int umur;
};''', r'''    Orang a, b;
    cin >> a.nama >> a.umur;
    cin >> b.nama >> b.umur;
    if (a.umur > b.umur) {
        cout << a.nama << " lebih tua" << endl;
    } else if (b.umur > a.umur) {
        cout << b.nama << " lebih tua" << endl;
    } else {
        cout << "sebaya" << endl;
    }''', "string"), wajib=S,
     id=("Siapa Lebih Tua", "Buat struct `Orang` dengan anggota `nama` (string, satu kata) dan `umur` (int). Baca dua orang ke dalam dua variabel `Orang`, lalu cetak nama orang yang lebih tua diikuti ` lebih tua`. Bila umur mereka sama, cetak `sebaya`." + _c[0] + W_ID,
         "Dua baris, masing-masing nama dan umur satu orang.", "Satu baris: `<nama> lebih tua` atau `sebaya`.", "Nama satu kata; 17 ≤ umur ≤ 61"),
     en=("Who is Older", "Create a struct `Orang` (person) with the members `nama` (name: a string, one word) and `umur` (age: int). Read two people into two `Orang` variables, then print the name of the older one followed by ` lebih tua` (is older). If their ages are equal, print `sebaya` (same age)." + _c[1] + W_EN,
         "Two lines, each with the name and the age of one person.", "One line: `<name> lebih tua` or `sebaya`.", "Names are one word; 17 ≤ age ≤ 61"),
     ar=("من الأكبر سنًّا", "أنشئ البنية `Orang` (شخص) بالعضوين `nama` (الاسم: نص من كلمة واحدة) و `umur` (العمر: int). اقرأ شخصين في متغيرين من النوع `Orang` ثم اطبع اسم الأكبر سنًّا متبوعًا بـ ` lebih tua` (أكبر سنًّا). إن تساوى عمراهما فاطبع `sebaya` (في السن نفسها)." + _c[2] + W_AR,
         "سطران، في كل منهما اسم شخص وعمره.", "سطر واحد: `<الاسم> lebih tua` أو `sebaya`.", "الاسم كلمة واحدة؛ 17 ≤ العمر ≤ 61"))

soal("hari-berikutnya", "mudah_sekali", "trimmed",
     "k = r.randrange(7)\nn = r.randint(0, 499) * 2 + i % 2\nif i == 2:\n    n = 0\nif i == 3:\n    k, n = 6, 1\nif i == 4:\n    n = 7 * r.randint(1, 100)\nprint(k, n)\n",
     program(r'''
enum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT, SABTU, MINGGU };

string namaHari(Hari h) {
    switch (h) {
        case SENIN: return "Senin";
        case SELASA: return "Selasa";
        case RABU: return "Rabu";
        case KAMIS: return "Kamis";
        case JUMAT: return "Jumat";
        case SABTU: return "Sabtu";
        default: return "Minggu";
    }
}''', r'''    int k, n;
    cin >> k >> n;
    Hari sekarang = (Hari) k;
    Hari nanti = (Hari) ((k + n) % 7);
    cout << namaHari(sekarang) << endl;
    cout << namaHari(nanti) << endl;''', "string"), wajib=S,
     id=("Hari Berikutnya", "`enum` membuat tipe yang nilainya adalah **nama-nama** yang kita tentukan sendiri. Di balik layar nama itu bernomor 0, 1, 2, …\n\n```\nenum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT, SABTU, MINGGU };\n```\n\n"
         "Di sini `SENIN` bernilai 0 dan `MINGGU` bernilai 6. Bilangan bisa diubah menjadi `Hari` dengan `(Hari) k`.\n\n"
         "Buat enum `Hari` seperti di atas dan fungsi `string namaHari(Hari h)` yang mengembalikan nama hari (`Senin`, `Selasa`, `Rabu`, `Kamis`, `Jumat`, `Sabtu`, `Minggu`), misalnya dengan `switch`. Baca k (nomor hari ini) dan n, lalu cetak nama hari ini dan nama hari n hari kemudian.\n\n"
         "Untuk `2 3` keluarannya `Rabu` lalu `Sabtu`. Untuk `5 9` keluarannya `Sabtu` lalu `Senin`.\n\n**Kode harus memakai `enum` atau `struct`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.",
         "Satu baris berisi k dan n.", "Dua baris: nama hari ini, lalu nama hari n hari kemudian.", "0 ≤ k ≤ 6; 0 ≤ n ≤ 1000"),
     en=("The Day After", "An `enum` creates a type whose values are **names** that we choose ourselves. Behind the scenes the names are numbered 0, 1, 2, …\n\n```\nenum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT, SABTU, MINGGU };\n```\n\n"
         "(`Hari` = day; the names are Monday to Sunday.) Here `SENIN` is 0 and `MINGGU` is 6. A number can be turned into a `Hari` with `(Hari) k`.\n\n"
         "Create the enum `Hari` as above and a function `string namaHari(Hari h)` that returns the name of the day (`Senin`, `Selasa`, `Rabu`, `Kamis`, `Jumat`, `Sabtu`, `Minggu`), for example with a `switch`. Read k (the number of today) and n, then print the name of today and the name of the day n days later.\n\n"
         "For `2 3` the output is `Rabu` and then `Sabtu`. For `5 9` it is `Sabtu` and then `Senin`.\n\n**The code must use an `enum` or a `struct`**: correct output without one gets only half the marks.",
         "One line with k and n.", "Two lines: the name of today, then the name of the day n days later.", "0 ≤ k ≤ 6; 0 ≤ n ≤ 1000"),
     ar=("اليوم التالي", "`enum` ينشئ نوعًا قيمه **أسماء** نختارها نحن. وفي الخفاء تُرقَّم هذه الأسماء 0، 1، 2، …\n\n```\nenum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT, SABTU, MINGGU };\n```\n\n"
         "(`Hari` = يوم؛ والأسماء من الاثنين إلى الأحد.) هنا `SENIN` يساوي 0 و `MINGGU` يساوي 6. يمكن تحويل عدد إلى `Hari` بكتابة `(Hari) k`.\n\n"
         "أنشئ التعداد `Hari` كما في الأعلى ودالة `string namaHari(Hari h)` تُرجع اسم اليوم (`Senin`، `Selasa`، `Rabu`، `Kamis`، `Jumat`، `Sabtu`، `Minggu`)، مثلًا باستعمال `switch`. اقرأ k (رقم اليوم الحالي) و n ثم اطبع اسم اليوم الحالي واسم اليوم بعد n يومًا.\n\n"
         "عند `2 3` يكون المخرج `Rabu` ثم `Sabtu`. وعند `5 9` يكون `Sabtu` ثم `Senin`.\n\n**يجب أن يستعمل الكود `enum` أو `struct`**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط.",
         "سطر واحد فيه k و n.", "سطران: اسم اليوم الحالي ثم اسم اليوم بعد n يومًا.", "0 ≤ k ≤ 6؛ 0 ≤ n ≤ 1000"))

soal("total-harga-barang", "mudah_sekali", "trimmed",
     BARANG + "j = r.randint(1, 100)\nif i == 2:\n    j = 1\nprint(BARANG[r.randrange(8) * 2 + i % 2], r.randint(1, 200) * 500, j)\n",
     program(r'''
typedef int Rupiah;

struct Barang {
    string nama;
    Rupiah harga;
    int jumlah;
};''', r'''    Barang b;
    cin >> b.nama >> b.harga >> b.jumlah;
    Rupiah total = b.harga * b.jumlah;
    cout << b.nama << " x " << b.jumlah << " = " << total << endl;''', "string"), wajib=S,
     id=("Total Harga Barang", "`typedef` memberi **nama lain** untuk tipe yang sudah ada, supaya kode lebih mudah dibaca. Setelah\n\n```\ntypedef int Rupiah;\n```\n\n`Rupiah` bisa dipakai di mana saja `int` bisa dipakai, dan pembaca kode langsung tahu bahwa bilangan itu adalah uang.\n\n"
         "Buat `typedef` di atas dan struct `Barang` dengan anggota `nama` (string, satu kata), `harga` (bertipe `Rupiah`) dan `jumlah` (int). Baca satu barang, hitung total harganya (harga × jumlah) dalam variabel bertipe `Rupiah`, lalu cetak `<nama> x <jumlah> = <total>`.\n\n"
         "Untuk `pensil 2500 4` keluarannya `pensil x 4 = 10000`." + W_ID,
         "Satu baris: nama, harga satuan, jumlah.", "Satu baris: `<nama> x <jumlah> = <total>`.", "Nama satu kata; 500 ≤ harga ≤ 100000; 1 ≤ jumlah ≤ 100"),
     en=("Total Price of an Item", "`typedef` gives **another name** to an existing type, so that code is easier to read. After\n\n```\ntypedef int Rupiah;\n```\n\n`Rupiah` can be used wherever `int` can, and the reader sees at once that the number is money.\n\n"
         "Write the `typedef` above and a struct `Barang` (item) with the members `nama` (name: a string, one word), `harga` (price, of type `Rupiah`) and `jumlah` (quantity: int). Read one item, compute its total price (price × quantity) in a variable of type `Rupiah`, then print `<nama> x <jumlah> = <total>`.\n\n"
         "For `pensil 2500 4` the output is `pensil x 4 = 10000`." + W_EN,
         "One line: name, unit price, quantity.", "One line: `<name> x <quantity> = <total>`.", "The name is one word; 500 ≤ price ≤ 100000; 1 ≤ quantity ≤ 100"),
     ar=("السعر الإجمالي لسلعة", "`typedef` يعطي **اسمًا آخر** لنوع موجود ليسهل قراءة الكود. بعد\n\n```\ntypedef int Rupiah;\n```\n\nيمكن استعمال `Rupiah` حيثما يُستعمل `int`، ويعرف القارئ فورًا أن العدد مبلغ من المال.\n\n"
         "اكتب `typedef` أعلاه والبنية `Barang` (سلعة) بالأعضاء `nama` (الاسم: نص من كلمة واحدة) و `harga` (السعر، من النوع `Rupiah`) و `jumlah` (الكمية: int). اقرأ سلعة واحدة، واحسب سعرها الإجمالي (السعر × الكمية) في متغير من النوع `Rupiah`، ثم اطبع `<nama> x <jumlah> = <total>`.\n\n"
         "عند `pensil 2500 4` يكون المخرج `pensil x 4 = 10000`." + W_AR,
         "سطر واحد: الاسم ثم سعر الوحدة ثم الكمية.", "سطر واحد: `<الاسم> x <الكمية> = <الإجمالي>`.", "الاسم كلمة واحدة؛ 500 ≤ السعر ≤ 100000؛ 1 ≤ الكمية ≤ 100"))

# ================================= MUDAH (8) =================================

_c = cth("1 2\n4 6", "25\n7")
soal("jarak-dua-titik", "mudah", "trimmed",
     "a = [r.randint(-100, 100) for _ in range(4)]\nif i == 2:\n    a[2], a[3] = a[0], a[1]\nif i == 3:\n    a = [-100, -100, 100, 100]\nprint(a[0], a[1])\nprint(a[2], a[3])\n",
     program(r'''
struct Titik {
    int x;
    int y;
};

int jarakKuadrat(Titik a, Titik b) {
    int dx = a.x - b.x;
    int dy = a.y - b.y;
    return dx * dx + dy * dy;
}

int jarakManhattan(Titik a, Titik b) {
    int dx = a.x - b.x;
    int dy = a.y - b.y;
    if (dx < 0) {
        dx = -dx;
    }
    if (dy < 0) {
        dy = -dy;
    }
    return dx + dy;
}''', r'''    Titik a, b;
    cin >> a.x >> a.y;
    cin >> b.x >> b.y;
    cout << jarakKuadrat(a, b) << endl;
    cout << jarakManhattan(a, b) << endl;'''), wajib=S,
     id=("Jarak Dua Titik", "Struct bisa dikirim ke fungsi seperti variabel biasa. Fungsi menerima **salinan**-nya.\n\n"
         "Buat struct `Titik` (anggota `x` dan `y`) dan dua fungsi:\n\n- `int jarakKuadrat(Titik a, Titik b)` — kuadrat jarak lurus kedua titik: (selisih x)² + (selisih y)²;\n- `int jarakManhattan(Titik a, Titik b)` — |selisih x| + |selisih y|.\n\n"
         "Baca dua titik, lalu cetak hasil kedua fungsi itu." + _c[0] + W_ID,
         "Dua baris, masing-masing x dan y satu titik.", "Dua baris: kuadrat jarak, lalu jarak Manhattan.", "−100 ≤ x, y ≤ 100"),
     en=("Distance between Two Points", "A struct can be passed to a function like an ordinary variable. The function receives a **copy**.\n\n"
         "Create a struct `Titik` (point; members `x` and `y`) and two functions:\n\n- `int jarakKuadrat(Titik a, Titik b)` — the square of the straight distance between the points: (difference of x)² + (difference of y)²;\n- `int jarakManhattan(Titik a, Titik b)` — |difference of x| + |difference of y|.\n\n"
         "Read two points, then print the results of both functions." + _c[1] + W_EN,
         "Two lines, each with x and y of one point.", "Two lines: the squared distance, then the Manhattan distance.", "−100 ≤ x, y ≤ 100"),
     ar=("المسافة بين نقطتين", "يمكن إرسال البنية إلى دالة كأي متغير عادي. تستلم الدالة **نسخة** منها.\n\n"
         "أنشئ البنية `Titik` (نقطة؛ عضواها `x` و `y`) ودالتين:\n\n- `int jarakKuadrat(Titik a, Titik b)` — مربع المسافة المستقيمة بين النقطتين: (فرق x)² + (فرق y)²؛\n- `int jarakManhattan(Titik a, Titik b)` — |فرق x| + |فرق y|.\n\n"
         "اقرأ نقطتين ثم اطبع ناتج الدالتين." + _c[2] + W_AR,
         "سطران، في كل منهما x و y لنقطة.", "سطران: مربع المسافة ثم مسافة مانهاتن.", "−100 ≤ x, y ≤ 100"))

_c = cth("0 0\n2\n3 4\n-1 2", "(3, 4)\n(2, 6)")
soal("geser-titik", "mudah", "trimmed",
     "n = {2: 1, 3: 10}.get(i, " + dua(2, 3, 6) + ")\nprint(r.randint(-20, 20), r.randint(-20, 20))\nprint(n)\nfor _ in range(n):\n    print(r.randint(-10, 10), r.randint(-10, 10))\n",
     program(r'''
struct Titik {
    int x;
    int y;
};

void geser(Titik &t, int dx, int dy) {
    t.x = t.x + dx;
    t.y = t.y + dy;
}''', r'''    Titik t;
    cin >> t.x >> t.y;
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int dx, dy;
        cin >> dx >> dy;
        geser(t, dx, dy);
        cout << "(" << t.x << ", " << t.y << ")" << endl;
    }'''), wajib=S,
     id=("Geser Titik", "Fungsi yang menerima struct lewat nilai hanya mengubah salinannya. Supaya fungsi bisa **mengubah struct milik pemanggil**, parameternya dibuat parameter referensi: `Titik &t`.\n\n"
         "Buat struct `Titik` dan fungsi `void geser(Titik &t, int dx, int dy)` yang menambahkan dx ke `t.x` dan dy ke `t.y`. Baca posisi awal sebuah titik, lalu n pergeseran. Setelah setiap pergeseran, cetak posisi titik itu." + _c[0] + W_ID,
         "Baris pertama: x dan y awal. Baris kedua: n. Lalu n baris berisi dx dan dy.", "n baris: posisi `(x, y)` setelah tiap pergeseran.", "1 ≤ n ≤ 10; −20 ≤ x, y ≤ 20; −10 ≤ dx, dy ≤ 10"),
     en=("Moving a Point", "A function that receives a struct by value changes only its copy. For a function to **change the caller's struct**, the parameter is made a reference parameter: `Titik &t`.\n\n"
         "Create a struct `Titik` (point) and a function `void geser(Titik &t, int dx, int dy)` (`geser` = move) that adds dx to `t.x` and dy to `t.y`. Read the starting position of a point, then n moves. After every move print the position of the point." + _c[1] + W_EN,
         "First line: the starting x and y. Second line: n. Then n lines with dx and dy.", "n lines: the position `(x, y)` after each move.", "1 ≤ n ≤ 10; −20 ≤ x, y ≤ 20; −10 ≤ dx, dy ≤ 10"),
     ar=("تحريك نقطة", "الدالة التي تستلم البنية بالقيمة تغيّر نسختها فقط. لكي **تغيّر الدالة بنية المستدعي** يُجعل الوسيط وسيطًا مرجعيًّا: `Titik &t`.\n\n"
         "أنشئ البنية `Titik` (نقطة) ودالة `void geser(Titik &t, int dx, int dy)` (`geser` = حرّك) تضيف dx إلى `t.x` و dy إلى `t.y`. اقرأ الموضع الابتدائي لنقطة ثم n حركة. بعد كل حركة اطبع موضع النقطة." + _c[2] + W_AR,
         "السطر الأول: x و y الابتدائيان. السطر الثاني: n. ثم n سطرًا فيها dx و dy.", "n سطرًا: الموضع `(x, y)` بعد كل حركة.", "1 ≤ n ≤ 10؛ −20 ≤ x, y ≤ 20؛ −10 ≤ dx, dy ≤ 10"))

soal("detik-ke-waktu", "mudah", "trimmed", "print({2: 0, 3: 86399, 4: 3600, 5: 59, 6: 60}.get(i, " + dua(1, 43199, 86399) + "))\n",
     program(r'''
struct Waktu {
    int jam;
    int menit;
    int detik;
};

Waktu dariDetik(int d) {
    Waktu w;
    w.jam = d / 3600;
    w.menit = d % 3600 / 60;
    w.detik = d % 60;
    return w;
}''', r'''    int d;
    cin >> d;
    Waktu w = dariDetik(d);
    cout << w.jam << " jam " << w.menit << " menit " << w.detik << " detik" << endl;'''), wajib=S,
     id=("Detik ke Waktu", "Fungsi hanya bisa mengembalikan satu nilai — tetapi nilai itu boleh berupa struct, sehingga beberapa bilangan bisa dikembalikan sekaligus.\n\n"
         "Buat struct `Waktu` dengan anggota `jam`, `menit`, `detik` (semuanya int) dan fungsi `Waktu dariDetik(int d)` yang mengubah d detik menjadi jam, menit dan detik. Baca d, panggil fungsi itu, lalu cetak hasilnya dalam bentuk `J jam M menit D detik`.\n\n"
         "Untuk 3725 keluarannya `1 jam 2 menit 5 detik`. Untuk 59 keluarannya `0 jam 0 menit 59 detik`." + W_ID,
         "Satu bilangan bulat d.", "Satu baris: `J jam M menit D detik`.", "0 ≤ d ≤ 86399"),
     en=("Seconds to Time", "A function can return only one value — but that value may be a struct, so several numbers can be returned at once.\n\n"
         "Create a struct `Waktu` (time) with the members `jam` (hours), `menit` (minutes), `detik` (seconds), all int, and a function `Waktu dariDetik(int d)` that turns d seconds into hours, minutes and seconds. Read d, call the function, then print the result in the form `J jam M menit D detik`.\n\n"
         "For 3725 the output is `1 jam 2 menit 5 detik`. For 59 it is `0 jam 0 menit 59 detik`." + W_EN,
         "One integer d.", "One line: `J jam M menit D detik`.", "0 ≤ d ≤ 86399"),
     ar=("من الثواني إلى وقت", "الدالة تُرجع قيمة واحدة فقط — لكن هذه القيمة يجوز أن تكون بنية، فتُرجَع عدة أعداد دفعة واحدة.\n\n"
         "أنشئ البنية `Waktu` (وقت) بالأعضاء `jam` (الساعات) و `menit` (الدقائق) و `detik` (الثواني)، وكلها int، ودالة `Waktu dariDetik(int d)` تحوّل d ثانية إلى ساعات ودقائق وثوانٍ. اقرأ d واستدعِ الدالة ثم اطبع الناتج بالشكل `J jam M menit D detik`.\n\n"
         "للعدد 3725 يكون المخرج `1 jam 2 menit 5 detik`. وللعدد 59 يكون `0 jam 0 menit 59 detik`." + W_AR,
         "عدد صحيح واحد d.", "سطر واحد: `J jam M menit D detik`.", "0 ≤ d ≤ 86399"))

# Potongan generator: n baris "nama nilai" dengan nama berbeda-beda.
KELAS = NAMA + "n = {N}\nnama = r.sample(NAMA, n)\nnilai = [r.randint({A}, {B}) for _ in range(n)]\n"
CETAK_KELAS = "print(n)\nfor a, b in zip(nama, nilai):\n    print(a, b)\n"

_c = cth("4\nAndi 70\nBudi 92\nCitra 85\nDewi 92", "Budi 92")
soal("nilai-tertinggi-kelas", "mudah", "trimmed",
     KELAS.format(N="{2: 1, 3: 20}.get(i, " + dua(3, 4, 7) + ")", A=0, B=100)
     + "if i in (4, 5, 6) and n >= 3:\n    nilai[n - 1] = max(nilai)\n    nilai[1] = max(nilai)\n" + CETAK_KELAS,
     program(r'''
struct Mahasiswa {
    string nama;
    int nilai;
};''', r'''    Mahasiswa m[20];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> m[i].nama >> m[i].nilai;
    }
    int terbaik = 0;
    for (int i = 1; i < n; i++) {
        if (m[i].nilai > m[terbaik].nilai) {
            terbaik = i;
        }
    }
    cout << m[terbaik].nama << " " << m[terbaik].nilai << endl;''', "string"), wajib=S,
     id=("Nilai Tertinggi di Kelas", "Struct boleh dijadikan array: `Mahasiswa m[20];` adalah 20 mahasiswa, dan `m[i].nilai` adalah nilai mahasiswa ke-i.\n\n"
         "Buat struct `Mahasiswa` dengan anggota `nama` (string, satu kata) dan `nilai` (int). Baca n mahasiswa ke dalam array of struct, lalu cetak nama dan nilai mahasiswa yang nilainya tertinggi. Bila ada beberapa, cetak yang **paling dulu** muncul di masukan." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi nama dan nilai.", "Satu baris: nama dan nilai tertinggi.", "1 ≤ n ≤ 20; 0 ≤ nilai ≤ 100; nama satu kata"),
     en=("Highest Mark in the Class", "Structs can be put in an array: `Mahasiswa m[20];` is 20 students, and `m[i].nilai` is the mark of student i.\n\n"
         "Create a struct `Mahasiswa` (student) with the members `nama` (name: a string, one word) and `nilai` (mark: int). Read n students into an array of structs, then print the name and the mark of the student with the highest mark. If there are several, print the one that appears **first** in the input." + _c[1] + W_EN,
         "First line: n. Then n lines with a name and a mark.", "One line: the name and the highest mark.", "1 ≤ n ≤ 20; 0 ≤ mark ≤ 100; names are one word"),
     ar=("أعلى درجة في الصف", "يمكن جعل البنى مصفوفة: `Mahasiswa m[20];` هي 20 طالبًا، و `m[i].nilai` درجة الطالب رقم i.\n\n"
         "أنشئ البنية `Mahasiswa` (طالب) بالعضوين `nama` (الاسم: نص من كلمة واحدة) و `nilai` (الدرجة: int). اقرأ n طالبًا في مصفوفة من البنى ثم اطبع اسم ودرجة صاحب أعلى درجة. إن تعددوا فاطبع من يظهر **أولًا** في المدخل." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم ودرجة.", "سطر واحد: الاسم وأعلى درجة.", "1 ≤ n ≤ 20؛ 0 ≤ الدرجة ≤ 100؛ الاسم كلمة واحدة"))

_c = cth("4\nAndi 80\nBudi 70\nCitra 65\nDewi 90", "Rata-rata: 76.25\nDi atas rata-rata: 2")
soal("rata-rata-kelas", "mudah", "trimmed",
     KELAS.format(N="{2: 2, 3: 20, 4: 10}.get(i, 4 if i % 2 == 0 else 5)", A=30, B=100)
     + "if i == 5:\n    nilai = [nilai[0]] * n\n" + CETAK_KELAS,
     program(r'''
struct Mahasiswa {
    string nama;
    int nilai;
};''', r'''    Mahasiswa m[20];
    int n;
    cin >> n;
    int jumlah = 0;
    for (int i = 0; i < n; i++) {
        cin >> m[i].nama >> m[i].nilai;
        jumlah = jumlah + m[i].nilai;
    }
    int diAtas = 0;
    for (int i = 0; i < n; i++) {
        if (m[i].nilai * n > jumlah) {
            diAtas++;
        }
    }
    cout << fixed << setprecision(2);
    cout << "Rata-rata: " << (double) jumlah / n << endl;
    cout << "Di atas rata-rata: " << diAtas << endl;''', "string", "iomanip"), wajib=S,
     id=("Rata-rata Kelas", "Buat struct `Mahasiswa` (anggota `nama` dan `nilai`). Baca n mahasiswa ke dalam array of struct, lalu cetak rata-rata nilai mereka dengan **dua angka di belakang koma**, dan banyak mahasiswa yang nilainya **lebih besar** daripada rata-rata itu.\n\n"
         "Data harus disimpan dulu: banyak mahasiswa di atas rata-rata baru bisa dihitung setelah rata-ratanya diketahui." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi nama dan nilai (bilangan bulat).", "Dua baris: `Rata-rata: R` (dua desimal) dan `Di atas rata-rata: K`.", "n adalah 2, 4, 5, 10 atau 20; 30 ≤ nilai ≤ 100"),
     en=("Class Average", "Create a struct `Mahasiswa` (student; members `nama` = name and `nilai` = mark). Read n students into an array of structs, then print the average of their marks with **two digits after the decimal point**, and how many students have a mark **greater** than that average.\n\n"
         "The data has to be stored first: the number of students above the average can only be counted once the average is known." + _c[1] + W_EN,
         "First line: n. Then n lines with a name and a mark (an integer).", "Two lines: `Rata-rata: R` (two decimals; the average) and `Di atas rata-rata: K` (above the average).", "n is 2, 4, 5, 10 or 20; 30 ≤ mark ≤ 100"),
     ar=("متوسط الصف", "أنشئ البنية `Mahasiswa` (طالب؛ العضوان `nama` = الاسم و `nilai` = الدرجة). اقرأ n طالبًا في مصفوفة من البنى ثم اطبع متوسط درجاتهم **برقمين بعد الفاصلة العشرية**، وعدد الطلاب الذين درجتهم **أكبر** من ذلك المتوسط.\n\n"
         "يجب حفظ البيانات أولًا: لا يمكن عدّ من هم فوق المتوسط إلا بعد معرفة المتوسط." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم ودرجة (عدد صحيح).", "سطران: `Rata-rata: R` (المتوسط برقمين عشريين) و `Di atas rata-rata: K` (فوق المتوسط).", "n هو 2 أو 4 أو 5 أو 10 أو 20؛ 30 ≤ الدرجة ≤ 100"))

_c = cth("3\n2301 Andi\n2317 Budi\n2309 Citra\n3\n2317\n2400\n2301", "Budi\ntidak ada\nAndi")
soal("cari-nim", "mudah", "trimmed",
     NAMA + "n = {2: 1, 3: 20}.get(i, " + dua(3, 4, 7) + ")\nnama = r.sample(NAMA, n)\nnim = r.sample(range(1000, 10000), n + 5)\nq = r.randint(2, 6) if i != 3 else 10\n"
     "print(n)\nfor a, b in zip(nim, nama):\n    print(a, b)\nprint(q)\nfor t in range(q):\n    print(r.choice(nim[:n]) if (t + i) % 3 != 0 else r.choice(nim[n:]))\n",
     program(r'''
struct Mahasiswa {
    int nim;
    string nama;
};

int cari(Mahasiswa m[], int n, int nim) {
    for (int i = 0; i < n; i++) {
        if (m[i].nim == nim) {
            return i;
        }
    }
    return -1;
}''', r'''    Mahasiswa m[20];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> m[i].nim >> m[i].nama;
    }
    int q;
    cin >> q;
    for (int t = 0; t < q; t++) {
        int nim;
        cin >> nim;
        int letak = cari(m, n, nim);
        if (letak == -1) {
            cout << "tidak ada" << endl;
        } else {
            cout << m[letak].nama << endl;
        }
    }''', "string"), wajib=S,
     id=("Cari NIM", "Buat struct `Mahasiswa` dengan anggota `nim` (int) dan `nama` (string, satu kata). Baca n mahasiswa ke dalam array of struct. Lalu ada q pertanyaan, masing-masing sebuah NIM: cetak nama pemilik NIM itu, atau `tidak ada` bila tidak ada mahasiswa dengan NIM itu.\n\n"
         "Tulis pencariannya sebagai fungsi `int cari(Mahasiswa m[], int n, int nim)` yang mengembalikan indeks mahasiswa itu, atau −1 bila tidak ketemu. Semua NIM berbeda." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi NIM dan nama. Lalu q, dan q baris berisi satu NIM.", "q baris: nama, atau `tidak ada`.", "1 ≤ n ≤ 20; 1 ≤ q ≤ 10; 1000 ≤ NIM ≤ 9999"),
     en=("Search by Student Number", "Create a struct `Mahasiswa` (student) with the members `nim` (student number: int) and `nama` (name: a string, one word). Read n students into an array of structs. Then come q questions, each a student number: print the name of its owner, or `tidak ada` (not found) when no student has that number.\n\n"
         "Write the search as a function `int cari(Mahasiswa m[], int n, int nim)` that returns the index of that student, or −1 when there is none. All student numbers are different." + _c[1] + W_EN,
         "First line: n. Then n lines with a student number and a name. Then q, and q lines with one student number each.", "q lines: a name, or `tidak ada`.", "1 ≤ n ≤ 20; 1 ≤ q ≤ 10; 1000 ≤ student number ≤ 9999"),
     ar=("البحث برقم الطالب", "أنشئ البنية `Mahasiswa` (طالب) بالعضوين `nim` (رقم الطالب: int) و `nama` (الاسم: نص من كلمة واحدة). اقرأ n طالبًا في مصفوفة من البنى. ثم تأتي q أسئلة، كل منها رقم طالب: اطبع اسم صاحبه، أو `tidak ada` (غير موجود) إن لم يكن لأي طالب هذا الرقم.\n\n"
         "اكتب البحث دالةً `int cari(Mahasiswa m[], int n, int nim)` تُرجع فهرس ذلك الطالب، أو −1 إن لم يوجد. كل الأرقام مختلفة." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها رقم طالب واسم. ثم q، ثم q سطرًا في كل منها رقم طالب.", "q سطرًا: اسم، أو `tidak ada`.", "1 ≤ n ≤ 20؛ 1 ≤ q ≤ 10؛ 1000 ≤ رقم الطالب ≤ 9999"))

_c = cth("3\n101 1\n102 2\n103 2", "Pesanan 101: dikirim\nPesanan 102: selesai\nPesanan 103: selesai\nSelesai: 2")
soal("status-pesanan", "mudah", "trimmed",
     "n = {2: 1, 3: 15}.get(i, " + dua(2, 4, 7) + ")\nnomor = sorted(r.sample(range(100, 1000), n))\nprint(n)\nfor a in nomor:\n    print(a, 3 if i == 4 else r.randrange(4))\n",
     program(r'''
enum Status { DIPROSES, DIKIRIM, SELESAI, BATAL };

struct Pesanan {
    int nomor;
    Status status;
};

string namaStatus(Status s) {
    switch (s) {
        case DIPROSES: return "diproses";
        case DIKIRIM: return "dikirim";
        case SELESAI: return "selesai";
        default: return "batal";
    }
}''', r'''    Pesanan p[15];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int kode;
        cin >> p[i].nomor >> kode;
        p[i].status = (Status) kode;
    }
    int selesai = 0;
    for (int i = 0; i < n; i++) {
        cout << "Pesanan " << p[i].nomor << ": " << namaStatus(p[i].status) << endl;
        if (p[i].status == SELESAI) {
            selesai++;
        }
    }
    cout << "Selesai: " << selesai << endl;''', "string"), wajib=S,
     id=("Status Pesanan", "Sebuah toko daring mencatat status tiap pesanan dengan kode: 0 = diproses, 1 = dikirim, 2 = selesai, 3 = batal. Di dalam program, kode seperti itu lebih jelas bila ditulis sebagai `enum`:\n\n```\nenum Status { DIPROSES, DIKIRIM, SELESAI, BATAL };\n```\n\n"
         "Buat enum itu, struct `Pesanan` dengan anggota `nomor` (int) dan `status` (bertipe `Status`), dan fungsi `string namaStatus(Status s)` yang mengembalikan `diproses`, `dikirim`, `selesai` atau `batal`. Kode yang dibaca diubah dengan `(Status) kode`.\n\n"
         "Baca n pesanan ke dalam array of struct. Cetak tiap pesanan dalam bentuk `Pesanan <nomor>: <status>`, lalu `Selesai: K` dengan K banyak pesanan yang berstatus selesai." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi nomor pesanan dan kode status.", "n baris `Pesanan <nomor>: <status>`, lalu `Selesai: K`.", "1 ≤ n ≤ 15; 100 ≤ nomor ≤ 999; kode 0 sampai 3"),
     en=("Order Status", "An online shop records the status of every order with a code: 0 = diproses (being processed), 1 = dikirim (shipped), 2 = selesai (completed), 3 = batal (cancelled). Inside a program such codes are clearer when written as an `enum`:\n\n```\nenum Status { DIPROSES, DIKIRIM, SELESAI, BATAL };\n```\n\n"
         "Create that enum, a struct `Pesanan` (order) with the members `nomor` (number: int) and `status` (of type `Status`), and a function `string namaStatus(Status s)` that returns `diproses`, `dikirim`, `selesai` or `batal`. A code that was read is converted with `(Status) kode`.\n\n"
         "Read n orders into an array of structs. Print every order in the form `Pesanan <nomor>: <status>`, then `Selesai: K` where K is the number of completed orders." + _c[1] + W_EN,
         "First line: n. Then n lines with an order number and a status code.", "n lines `Pesanan <number>: <status>`, then `Selesai: K`.", "1 ≤ n ≤ 15; 100 ≤ number ≤ 999; codes 0 to 3"),
     ar=("حالة الطلب", "متجر إلكتروني يسجّل حالة كل طلب برمز: 0 = diproses (قيد المعالجة)، 1 = dikirim (أُرسل)، 2 = selesai (اكتمل)، 3 = batal (أُلغي). داخل البرنامج تكون هذه الرموز أوضح إذا كُتبت `enum`:\n\n```\nenum Status { DIPROSES, DIKIRIM, SELESAI, BATAL };\n```\n\n"
         "أنشئ هذا التعداد، والبنية `Pesanan` (طلب) بالعضوين `nomor` (الرقم: int) و `status` (من النوع `Status`)، ودالة `string namaStatus(Status s)` تُرجع `diproses` أو `dikirim` أو `selesai` أو `batal`. يُحوَّل الرمز المقروء بكتابة `(Status) kode`.\n\n"
         "اقرأ n طلبًا في مصفوفة من البنى. اطبع كل طلب بالشكل `Pesanan <nomor>: <status>` ثم `Selesai: K` حيث K عدد الطلبات المكتملة." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها رقم الطلب ورمز الحالة.", "n سطرًا `Pesanan <الرقم>: <الحالة>` ثم `Selesai: K`.", "1 ≤ n ≤ 15؛ 100 ≤ الرقم ≤ 999؛ الرموز من 0 إلى 3"))

_c = cth("buku 12000\ntas 85000\n5000", "buku 12000\ntas 80000")
soal("diskon-lewat-pointer", "mudah", "trimmed",
     BARANG + "a, b = r.sample(BARANG, 2)\nu, v = r.randint(10, 200) * 500, r.randint(10, 200) * 500\nif i == 2:\n    v = u\nif i == 3:\n    u, v = max(u, v) + 500, min(u, v)\nprint(a, u)\nprint(b, v)\nprint(r.randint(1, 10) * 500)\n",
     program(r'''
struct Barang {
    string nama;
    int harga;
};

void potong(Barang *b, int p) {
    b->harga = b->harga - p;
}''', r'''    Barang a, b;
    cin >> a.nama >> a.harga;
    cin >> b.nama >> b.harga;
    int p;
    cin >> p;
    Barang *mahal = &a;
    if (b.harga > a.harga) {
        mahal = &b;
    }
    potong(mahal, p);
    cout << a.nama << " " << a.harga << endl;
    cout << b.nama << " " << b.harga << endl;''', "string"), wajib=S,
     id=("Diskon lewat Pointer", "Pointer bisa menunjuk ke struct. Anggota struct yang ditunjuk dipakai dengan tanda panah: `p->harga` (sama artinya dengan `(*p).harga`).\n\n"
         "Buat struct `Barang` dengan anggota `nama` (string, satu kata) dan `harga` (int), dan fungsi `void potong(Barang *b, int p)` yang mengurangi harga barang yang ditunjuk `b` sebesar p.\n\n"
         "Baca dua barang, lalu p. Buat pointer `Barang *mahal` yang menunjuk ke barang yang **lebih mahal** (ke barang pertama bila harganya sama), dan potong harganya lewat pointer itu. Cetak kedua barang dalam urutan masukan." + _c[0] + W_ID,
         "Dua baris berisi nama dan harga barang, lalu satu baris berisi p.", "Dua baris: nama dan harga tiap barang setelah potongan.", "5000 ≤ harga ≤ 100500; 500 ≤ p ≤ 5000"),
     en=("A Discount through a Pointer", "A pointer can point to a struct. A member of the struct it points to is used with an arrow: `p->harga` (the same as `(*p).harga`).\n\n"
         "Create a struct `Barang` (item) with the members `nama` (name: a string, one word) and `harga` (price: int), and a function `void potong(Barang *b, int p)` (`potong` = cut) that lowers the price of the item `b` points to by p.\n\n"
         "Read two items, then p. Make a pointer `Barang *mahal` that points to the **more expensive** item (to the first one when the prices are equal), and cut its price through that pointer. Print both items in input order." + _c[1] + W_EN,
         "Two lines with the name and the price of an item, then one line with p.", "Two lines: the name and the price of each item after the discount.", "5000 ≤ price ≤ 100500; 500 ≤ p ≤ 5000"),
     ar=("خصم عبر مؤشر", "يمكن أن يشير المؤشر إلى بنية. يُستعمل عضو البنية المشار إليها بالسهم: `p->harga` (وهو نفسه `(*p).harga`).\n\n"
         "أنشئ البنية `Barang` (سلعة) بالعضوين `nama` (الاسم: نص من كلمة واحدة) و `harga` (السعر: int)، ودالة `void potong(Barang *b, int p)` (`potong` = اخصم) تنقص سعر السلعة التي يشير إليها `b` بمقدار p.\n\n"
         "اقرأ سلعتين ثم p. أنشئ مؤشرًا `Barang *mahal` يشير إلى السلعة **الأغلى** (إلى الأولى إذا تساوى السعران)، واخصم من سعرها عبر هذا المؤشر. اطبع السلعتين بترتيب المدخل." + _c[2] + W_AR,
         "سطران في كل منهما اسم سلعة وسعرها، ثم سطر فيه p.", "سطران: اسم كل سلعة وسعرها بعد الخصم.", "5000 ≤ السعر ≤ 100500؛ 500 ≤ p ≤ 5000"))

# ============================== MUDAH SEDANG (6) ==============================

_c = cth("3\nAndi 5 3 2019\nBudi 17 11 2015\nCitra 2 1 2015", "Citra 02-01-2015\nTahun yang sama: 2")
soal("pegawai-terlama", "mudah_sedang", "trimmed",
     NAMA + r'''n = {2: 1, 3: 15}.get(i, (r.randint(3, 4) if i % 2 == 0 else r.randint(5, 7)))
nama = r.sample(NAMA, n)
tgl = [[r.randint(1, 28), r.randint(1, 12), r.randint(2005, 2024)] for _ in range(n)]
if i in (4, 5):
    for t in tgl:
        t[2] = tgl[0][2]
if i == 5:
    for t in tgl:
        t[1] = tgl[0][1]
if i == 6:
    tgl[n - 1] = list(min(tgl, key=lambda t: (t[2], t[1], t[0])))
print(n)
for a, t in zip(nama, tgl):
    print(a, *t)
''',
     program(r'''
typedef struct {
    int hari;
    int bulan;
    int tahun;
} Tanggal;

struct Pegawai {
    string nama;
    Tanggal masuk;
};

bool lebihAwal(Tanggal a, Tanggal b) {
    if (a.tahun != b.tahun) {
        return a.tahun < b.tahun;
    }
    if (a.bulan != b.bulan) {
        return a.bulan < b.bulan;
    }
    return a.hari < b.hari;
}

void cetakDuaDigit(int x) {
    if (x < 10) {
        cout << "0";
    }
    cout << x;
}''', r'''    Pegawai p[15];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> p[i].nama >> p[i].masuk.hari >> p[i].masuk.bulan >> p[i].masuk.tahun;
    }
    int lama = 0;
    for (int i = 1; i < n; i++) {
        if (lebihAwal(p[i].masuk, p[lama].masuk)) {
            lama = i;
        }
    }
    int sama = 0;
    for (int i = 0; i < n; i++) {
        if (p[i].masuk.tahun == p[lama].masuk.tahun) {
            sama++;
        }
    }
    cout << p[lama].nama << " ";
    cetakDuaDigit(p[lama].masuk.hari);
    cout << "-";
    cetakDuaDigit(p[lama].masuk.bulan);
    cout << "-" << p[lama].masuk.tahun << endl;
    cout << "Tahun yang sama: " << sama << endl;''', "string"), wajib=S,
     id=("Pegawai Terlama", "Anggota sebuah struct boleh berupa struct lain (**struct bersarang**). Tanggal masuk kerja seorang pegawai adalah satu kesatuan — hari, bulan, tahun — jadi pantas dijadikan tipe sendiri. Buat tipe itu dengan `typedef`:\n\n```\ntypedef struct {\n    int hari;\n    int bulan;\n    int tahun;\n} Tanggal;\n\nstruct Pegawai {\n    string nama;\n    Tanggal masuk;\n};\n```\n\n"
         "Anggota di dalam anggota dipakai dengan dua titik: `p.masuk.tahun`.\n\n"
         "Buat juga fungsi `bool lebihAwal(Tanggal a, Tanggal b)` yang benar bila tanggal a jatuh sebelum tanggal b. Baca n pegawai, lalu cetak:\n\n1. nama pegawai yang masuk **paling awal** dan tanggalnya dalam bentuk `HH-BB-TTTT` (hari dan bulan dua digit); bila ada beberapa dengan tanggal yang sama, yang paling dulu muncul di masukan;\n2. `Tahun yang sama: K`, dengan K banyak pegawai (termasuk dia) yang tahun masuknya sama dengan tahun masuk pegawai itu." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris: nama, hari, bulan, tahun.", "Dua baris seperti contoh.", "1 ≤ n ≤ 15; 1 ≤ hari ≤ 28; 1 ≤ bulan ≤ 12; 2005 ≤ tahun ≤ 2024; nama satu kata"),
     en=("The Longest-Serving Employee", "A member of a struct may itself be a struct (a **nested struct**). The date an employee joined is one unit — day, month, year — so it deserves a type of its own. Create that type with `typedef`:\n\n```\ntypedef struct {\n    int hari;\n    int bulan;\n    int tahun;\n} Tanggal;\n\nstruct Pegawai {\n    string nama;\n    Tanggal masuk;\n};\n```\n\n"
         "(`Tanggal` = date with `hari` = day, `bulan` = month, `tahun` = year; `Pegawai` = employee, `masuk` = joined.) A member inside a member is used with two dots: `p.masuk.tahun`.\n\n"
         "Also write a function `bool lebihAwal(Tanggal a, Tanggal b)` that is true when date a falls before date b. Read n employees, then print:\n\n1. the name of the employee who joined **earliest** and the date in the form `DD-MM-YYYY` (day and month with two digits); if several share that date, the one that appears first in the input;\n2. `Tahun yang sama: K` (same year), where K is the number of employees (including that one) who joined in the same year as that employee." + _c[1] + W_EN,
         "First line: n. Then n lines: name, day, month, year.", "Two lines as in the example.", "1 ≤ n ≤ 15; 1 ≤ day ≤ 28; 1 ≤ month ≤ 12; 2005 ≤ year ≤ 2024; names are one word"),
     ar=("أقدم موظف", "يجوز أن يكون عضو البنية بنية أخرى (**بنية متداخلة**). تاريخ التحاق الموظف بالعمل وحدة واحدة — يوم وشهر وسنة — فيستحق نوعًا خاصًّا. أنشئ هذا النوع بـ `typedef`:\n\n```\ntypedef struct {\n    int hari;\n    int bulan;\n    int tahun;\n} Tanggal;\n\nstruct Pegawai {\n    string nama;\n    Tanggal masuk;\n};\n```\n\n"
         "(`Tanggal` = تاريخ، و `hari` = يوم، `bulan` = شهر، `tahun` = سنة؛ `Pegawai` = موظف، `masuk` = الالتحاق.) يُستعمل العضو داخل العضو بنقطتين: `p.masuk.tahun`.\n\n"
         "اكتب أيضًا دالة `bool lebihAwal(Tanggal a, Tanggal b)` تكون صحيحة إذا وقع التاريخ a قبل التاريخ b. اقرأ n موظفًا ثم اطبع:\n\n1. اسم الموظف الذي التحق **أولًا** وتاريخه بالشكل `DD-MM-YYYY` (اليوم والشهر برقمين)؛ وإن اشترك عدة موظفين في التاريخ نفسه فمن يظهر أولًا في المدخل؛\n2. `Tahun yang sama: K` (السنة نفسها) حيث K عدد الموظفين (وهو منهم) الذين التحقوا في سنة التحاقه نفسها." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا: الاسم، اليوم، الشهر، السنة.", "سطران كما في المثال.", "1 ≤ n ≤ 15؛ 1 ≤ اليوم ≤ 28؛ 1 ≤ الشهر ≤ 12؛ 2005 ≤ السنة ≤ 2024؛ الاسم كلمة واحدة"))

_c = cth("0 0 4 3\n4\n2 1\n4 2\n5 5\n0 0", "Luas: 12\ndalam\ntepi\nluar\ntepi")
soal("titik-dalam-persegi-panjang", "mudah_sedang", "trimmed",
     r'''x1, y1 = r.randint(-10, 10), r.randint(-10, 10)
x2, y2 = x1 + r.randint(1, 10), y1 + r.randint(1, 10)
q = {2: 1, 3: 10}.get(i, (r.randint(2, 3) if i % 2 == 0 else r.randint(4, 6)))
print(x1, y1, x2, y2)
print(q)
for _ in range(q):
    print(r.choice([x1 - 1, x1, x2, x2 + 1, r.randint(x1, x2), r.randint(x1, x2)]),
          r.choice([y1 - 1, y1, y2, y2 + 1, r.randint(y1, y2), r.randint(y1, y2)]))
''',
     program(r'''
typedef struct {
    int x;
    int y;
} Titik;

struct PersegiPanjang {
    Titik kiriBawah;
    Titik kananAtas;
};

int luas(PersegiPanjang p) {
    return (p.kananAtas.x - p.kiriBawah.x) * (p.kananAtas.y - p.kiriBawah.y);
}

string letak(PersegiPanjang p, Titik t) {
    if (t.x < p.kiriBawah.x || t.x > p.kananAtas.x || t.y < p.kiriBawah.y || t.y > p.kananAtas.y) {
        return "luar";
    }
    if (t.x > p.kiriBawah.x && t.x < p.kananAtas.x && t.y > p.kiriBawah.y && t.y < p.kananAtas.y) {
        return "dalam";
    }
    return "tepi";
}''', r'''    PersegiPanjang p;
    cin >> p.kiriBawah.x >> p.kiriBawah.y >> p.kananAtas.x >> p.kananAtas.y;
    cout << "Luas: " << luas(p) << endl;
    int q;
    cin >> q;
    for (int i = 0; i < q; i++) {
        Titik t;
        cin >> t.x >> t.y;
        cout << letak(p, t) << endl;
    }''', "string"), wajib=S,
     id=("Titik di Dalam Persegi Panjang", "Persegi panjang yang sisinya sejajar sumbu ditentukan oleh dua titik sudutnya: kiri bawah dan kanan atas. Jadi struct-nya berisi dua struct lain:\n\n```\ntypedef struct {\n    int x;\n    int y;\n} Titik;\n\nstruct PersegiPanjang {\n    Titik kiriBawah;\n    Titik kananAtas;\n};\n```\n\n"
         "Buat kedua tipe itu dan dua fungsi: `int luas(PersegiPanjang p)` dan `string letak(PersegiPanjang p, Titik t)` yang mengembalikan `dalam` bila t benar-benar di dalam persegi panjang, `tepi` bila t tepat di sisi atau sudutnya, dan `luar` bila di luar.\n\n"
         "Baca satu persegi panjang, cetak `Luas: L`, lalu untuk tiap titik dari q titik cetak letaknya." + _c[0] + W_ID,
         "Baris pertama: x dan y sudut kiri bawah, lalu x dan y sudut kanan atas. Baris kedua: q. Lalu q baris berisi x dan y sebuah titik.", "Baris `Luas: L`, lalu q baris: `dalam`, `tepi` atau `luar`.", "Koordinat di antara −11 dan 21; sudut kanan atas selalu di kanan dan di atas sudut kiri bawah; 1 ≤ q ≤ 10"),
     en=("A Point inside a Rectangle", "A rectangle whose sides are parallel to the axes is fixed by two of its corners: bottom left and top right. So its struct contains two other structs:\n\n```\ntypedef struct {\n    int x;\n    int y;\n} Titik;\n\nstruct PersegiPanjang {\n    Titik kiriBawah;\n    Titik kananAtas;\n};\n```\n\n"
         "(`Titik` = point, `PersegiPanjang` = rectangle, `kiriBawah` = bottom left, `kananAtas` = top right.) Create both types and two functions: `int luas(PersegiPanjang p)` (area) and `string letak(PersegiPanjang p, Titik t)` (position) that returns `dalam` when t is strictly inside the rectangle, `tepi` when t is exactly on a side or a corner, and `luar` when it is outside.\n\n"
         "Read one rectangle, print `Luas: L`, then for each of q points print its position." + _c[1] + W_EN,
         "First line: x and y of the bottom-left corner, then x and y of the top-right corner. Second line: q. Then q lines with x and y of a point.", "The line `Luas: L`, then q lines: `dalam`, `tepi` or `luar`.", "Coordinates are between −11 and 21; the top-right corner is always to the right of and above the bottom-left corner; 1 ≤ q ≤ 10"),
     ar=("نقطة داخل مستطيل", "المستطيل الذي أضلاعه توازي المحورين يتحدد بركنين: الأيسر السفلي والأيمن العلوي. فبنيته تحوي بنيتين أخريين:\n\n```\ntypedef struct {\n    int x;\n    int y;\n} Titik;\n\nstruct PersegiPanjang {\n    Titik kiriBawah;\n    Titik kananAtas;\n};\n```\n\n"
         "(`Titik` = نقطة، `PersegiPanjang` = مستطيل، `kiriBawah` = الأيسر السفلي، `kananAtas` = الأيمن العلوي.) أنشئ النوعين ودالتين: `int luas(PersegiPanjang p)` (المساحة) و `string letak(PersegiPanjang p, Titik t)` (الموضع) التي تُرجع `dalam` إذا كانت t داخل المستطيل تمامًا، و `tepi` إذا كانت على ضلع أو ركن بالضبط، و `luar` إذا كانت خارجه.\n\n"
         "اقرأ مستطيلًا واحدًا، واطبع `Luas: L`، ثم اطبع موضع كل نقطة من q نقطة." + _c[2] + W_AR,
         "السطر الأول: x و y للركن الأيسر السفلي ثم x و y للركن الأيمن العلوي. السطر الثاني: q. ثم q سطرًا فيها x و y لنقطة.", "السطر `Luas: L` ثم q سطرًا: `dalam` أو `tepi` أو `luar`.", "الإحداثيات بين −11 و 21؛ الركن الأيمن العلوي دائمًا يمين وفوق الأيسر السفلي؛ 1 ≤ q ≤ 10"))

_c = cth("4\ntas 85000\npensil 2500\nbuku 12000\nlem 7000", "pensil 2500\nlem 7000\nbuku 12000\ntas 85000")
soal("urut-harga", "mudah_sedang", "trimmed",
     BARANG + r'''n = {2: 1, 3: 16}.get(i, (r.randint(3, 4) if i % 2 == 0 else r.randint(5, 7)))
nama = r.sample(BARANG, n)
harga = [h * 500 for h in r.sample(range(1, 201), n)]
if i == 4:
    harga.sort()
if i == 5:
    harga.sort(reverse=True)
print(n)
for a, h in zip(nama, harga):
    print(a, h)
''',
     program(r'''
struct Barang {
    string nama;
    int harga;
};''', r'''    Barang b[16];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> b[i].nama >> b[i].harga;
    }
    for (int i = 0; i < n - 1; i++) {
        int kecil = i;
        for (int j = i + 1; j < n; j++) {
            if (b[j].harga < b[kecil].harga) {
                kecil = j;
            }
        }
        Barang sementara = b[i];
        b[i] = b[kecil];
        b[kecil] = sementara;
    }
    for (int i = 0; i < n; i++) {
        cout << b[i].nama << " " << b[i].harga << endl;
    }''', "string"), wajib=S,
     id=("Urut Harga", "Buat struct `Barang` dengan anggota `nama` (string, satu kata) dan `harga` (int). Baca n barang ke dalam array of struct, urutkan dari yang **termurah** sampai yang termahal, lalu cetak.\n\n"
         "Tulis pengurutannya sendiri (misalnya *selection sort* atau *bubble sort*). Yang dibandingkan hanya `harga`, tetapi yang ditukar adalah **struct-nya utuh**, supaya nama tetap ikut harganya: `Barang sementara = b[i]; b[i] = b[j]; b[j] = sementara;`. Semua harga berbeda." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi nama dan harga.", "n baris: nama dan harga, dari yang termurah.", "1 ≤ n ≤ 16; 500 ≤ harga ≤ 100000; semua harga berbeda"),
     en=("Sort by Price", "Create a struct `Barang` (item) with the members `nama` (name: a string, one word) and `harga` (price: int). Read n items into an array of structs, sort them from the **cheapest** to the most expensive, then print them.\n\n"
         "Write the sorting yourself (for example selection sort or bubble sort). Only `harga` is compared, but what is swapped is the **whole struct**, so that a name stays with its price: `Barang sementara = b[i]; b[i] = b[j]; b[j] = sementara;`. All prices are different." + _c[1] + W_EN,
         "First line: n. Then n lines with a name and a price.", "n lines: name and price, cheapest first.", "1 ≤ n ≤ 16; 500 ≤ price ≤ 100000; all prices are different"),
     ar=("الترتيب بحسب السعر", "أنشئ البنية `Barang` (سلعة) بالعضوين `nama` (الاسم: نص من كلمة واحدة) و `harga` (السعر: int). اقرأ n سلعة في مصفوفة من البنى، ورتّبها من **الأرخص** إلى الأغلى، ثم اطبعها.\n\n"
         "اكتب الترتيب بنفسك (مثلًا الترتيب بالاختيار أو الترتيب الفقاعي). تُقارَن `harga` فقط، لكن الذي يُبدَّل هو **البنية كاملة** ليبقى الاسم مع سعره: `Barang sementara = b[i]; b[i] = b[j]; b[j] = sementara;`. كل الأسعار مختلفة." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم وسعر.", "n سطرًا: الاسم والسعر، من الأرخص.", "1 ≤ n ≤ 16؛ 500 ≤ السعر ≤ 100000؛ كل الأسعار مختلفة"))

_c = cth("4\n1 1\n-6 8\n0 2\n3 -4", "Terjauh: (-6, 8)\nTerdekat: (1, 1)")
soal("titik-terjauh", "mudah_sedang", "trimmed",
     r'''n = {2: 1, 3: 20}.get(i, (r.randint(3, 4) if i % 2 == 0 else r.randint(5, 7)))
p = [[r.randint(-20, 20), r.randint(-20, 20)] for _ in range(n)]
if i in (4, 5) and n >= 3:
    p = [[r.randint(-9, 9), r.randint(-9, 9)] for _ in range(n)]
    p[1], p[n - 1] = [12, 16], [-16, 12]
if i == 5 and n >= 4:
    p[0], p[2] = [0, 1], [-1, 0]
print(n)
for t in p:
    print(*t)
''',
     program(r'''
struct Titik {
    int x;
    int y;
};

int jarakKuadrat(Titik t) {
    return t.x * t.x + t.y * t.y;
}''', r'''    int n;
    cin >> n;
    Titik *t = new Titik[n];
    for (int i = 0; i < n; i++) {
        cin >> t[i].x >> t[i].y;
    }
    int jauh = 0;
    int dekat = 0;
    for (int i = 1; i < n; i++) {
        if (jarakKuadrat(t[i]) > jarakKuadrat(t[jauh])) {
            jauh = i;
        }
        if (jarakKuadrat(t[i]) < jarakKuadrat(t[dekat])) {
            dekat = i;
        }
    }
    cout << "Terjauh: (" << t[jauh].x << ", " << t[jauh].y << ")" << endl;
    cout << "Terdekat: (" << t[dekat].x << ", " << t[dekat].y << ")" << endl;
    delete[] t;'''), wajib=S,
     id=("Titik Terjauh", "Array of struct bisa dibuat sebesar yang dibutuhkan dengan `new`: `Titik *t = new Titik[n];`. Sesudahnya `t[i].x` dipakai seperti biasa, dan di akhir array itu dikembalikan dengan `delete[] t;`.\n\n"
         "Buat struct `Titik`. Baca n, buat array dinamis berisi n titik, isi dari masukan, lalu cetak titik yang **terjauh** dan yang **terdekat** dari titik (0, 0). Bandingkan kuadrat jaraknya, x² + y², supaya tidak perlu akar. Bila ada beberapa titik yang sama jauhnya (atau sama dekatnya), pilih yang paling dulu muncul di masukan." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi x dan y.", "Dua baris: `Terjauh: (x, y)` dan `Terdekat: (x, y)`.", "1 ≤ n ≤ 20; −20 ≤ x, y ≤ 20"),
     en=("The Farthest Point", "An array of structs can be made exactly as large as needed with `new`: `Titik *t = new Titik[n];`. After that `t[i].x` is used as usual, and at the end the array is given back with `delete[] t;`.\n\n"
         "Create a struct `Titik` (point). Read n, create a dynamic array of n points, fill it from the input, then print the point **farthest** from (0, 0) (`Terjauh`) and the **nearest** one (`Terdekat`). Compare the squared distances, x² + y², so that no square root is needed. If several points are equally far (or equally near), choose the one that appears first in the input." + _c[1] + W_EN,
         "First line: n. Then n lines with x and y.", "Two lines: `Terjauh: (x, y)` and `Terdekat: (x, y)`.", "1 ≤ n ≤ 20; −20 ≤ x, y ≤ 20"),
     ar=("أبعد نقطة", "يمكن إنشاء مصفوفة بنى بالحجم المطلوب تمامًا بـ `new`: `Titik *t = new Titik[n];`. بعدها يُستعمل `t[i].x` كالمعتاد، وفي النهاية تُعاد المصفوفة بـ `delete[] t;`.\n\n"
         "أنشئ البنية `Titik` (نقطة). اقرأ n وأنشئ مصفوفة ديناميكية من n نقطة واملأها من المدخل، ثم اطبع **أبعد** نقطة عن (0, 0) (`Terjauh`) و**أقرب** نقطة (`Terdekat`). قارن مربعات المسافات x² + y² حتى لا تحتاج إلى الجذر. إن تساوت عدة نقاط في البعد (أو القرب) فاختر التي تظهر أولًا في المدخل." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها x و y.", "سطران: `Terjauh: (x, y)` و `Terdekat: (x, y)`.", "1 ≤ n ≤ 20؛ −20 ≤ x, y ≤ 20"))

_c = cth("3\nA 85\nH B\nA 39", "angka 85 -> 4\nhuruf B -> 3\nangka 39 -> 0\nTotal bobot: 7")
soal("nilai-angka-atau-huruf", "mudah_sedang", "trimmed",
     r'''n = {2: 1, 3: 12, 4: 8}.get(i, (r.randint(2, 3) if i % 2 == 0 else r.randint(4, 6)))
baris = []
for k in range(n):
    if r.random() < 0.5:
        baris.append('A %d' % r.randint(0, 100))
    else:
        baris.append('H ' + r.choice('ABCDE'))
if i == 4:
    baris = ['A %d' % v for v in (85, 84, 70, 69, 55, 54, 40, 39)]
if i == 5:
    baris = ['H ' + c for c in 'EDCBA'][:n]
print(len(baris))
print('\n'.join(baris))
''',
     program(r'''
enum Jenis { ANGKA, HURUF };

union Isi {
    int angka;
    char huruf;
};

struct Nilai {
    Jenis jenis;
    Isi isi;
};

int bobot(Nilai v) {
    if (v.jenis == ANGKA) {
        if (v.isi.angka >= 85) {
            return 4;
        }
        if (v.isi.angka >= 70) {
            return 3;
        }
        if (v.isi.angka >= 55) {
            return 2;
        }
        if (v.isi.angka >= 40) {
            return 1;
        }
        return 0;
    }
    switch (v.isi.huruf) {
        case 'A': return 4;
        case 'B': return 3;
        case 'C': return 2;
        case 'D': return 1;
        default: return 0;
    }
}''', r'''    Nilai v[12];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        char kode;
        cin >> kode;
        if (kode == 'A') {
            v[i].jenis = ANGKA;
            cin >> v[i].isi.angka;
        } else {
            v[i].jenis = HURUF;
            cin >> v[i].isi.huruf;
        }
    }
    int total = 0;
    for (int i = 0; i < n; i++) {
        if (v[i].jenis == ANGKA) {
            cout << "angka " << v[i].isi.angka;
        } else {
            cout << "huruf " << v[i].isi.huruf;
        }
        cout << " -> " << bobot(v[i]) << endl;
        total = total + bobot(v[i]);
    }
    cout << "Total bobot: " << total << endl;'''), wajib=S,
     id=("Nilai Angka atau Huruf", "Sebagian dosen menulis nilai sebagai angka (0–100), sebagian sebagai huruf (A–E). Satu nilai hanya salah satu dari keduanya, tidak pernah dua-duanya. Untuk data seperti itu ada `union`: semua anggotanya **menempati tempat yang sama**, jadi hanya satu yang berisi pada satu saat.\n\n```\nenum Jenis { ANGKA, HURUF };\n\nunion Isi {\n    int angka;\n    char huruf;\n};\n\nstruct Nilai {\n    Jenis jenis;\n    Isi isi;\n};\n```\n\n"
         "Anggota `jenis` mencatat anggota union mana yang sedang berisi. **Hanya anggota itu yang boleh dibaca**: bila `jenis` adalah `ANGKA` pakai `isi.angka`, bila `HURUF` pakai `isi.huruf`.\n\n"
         "Buat ketiga tipe itu dan fungsi `int bobot(Nilai v)`:\n\n- nilai angka: 85 ke atas → 4, 70 ke atas → 3, 55 ke atas → 2, 40 ke atas → 1, di bawah 40 → 0;\n- nilai huruf: A → 4, B → 3, C → 2, D → 1, E → 0.\n\n"
         "Baca n nilai ke dalam array `Nilai`. Tiap baris masukan berupa `A` diikuti angka, atau `H` diikuti huruf. Setelah semua dibaca, cetak tiap nilai dalam bentuk `angka 85 -> 4` atau `huruf B -> 3`, lalu `Total bobot: T`." + _c[0]
         + "\n\n**Kode harus memakai `struct` atau `union`**: keluaran yang benar tanpa itu hanya mendapat setengah nilai.",
         "Baris pertama: n. Lalu n baris: `A` dan sebuah bilangan bulat, atau `H` dan sebuah huruf.", "n baris nilai beserta bobotnya, lalu `Total bobot: T`.", "1 ≤ n ≤ 12; angka 0 sampai 100; huruf A sampai E"),
     en=("A Mark as a Number or a Letter", "Some lecturers write a mark as a number (0–100), some as a letter (A–E). One mark is only one of the two, never both. For such data there is the `union`: all its members **occupy the same place**, so only one of them holds a value at any moment.\n\n```\nenum Jenis { ANGKA, HURUF };\n\nunion Isi {\n    int angka;\n    char huruf;\n};\n\nstruct Nilai {\n    Jenis jenis;\n    Isi isi;\n};\n```\n\n"
         "(`Jenis` = kind, `angka` = number, `huruf` = letter, `Isi` = content, `Nilai` = mark.) The member `jenis` records which member of the union is in use. **Only that member may be read**: when `jenis` is `ANGKA` use `isi.angka`, when it is `HURUF` use `isi.huruf`.\n\n"
         "Create the three types and a function `int bobot(Nilai v)` (`bobot` = weight):\n\n- a number: 85 and up → 4, 70 and up → 3, 55 and up → 2, 40 and up → 1, below 40 → 0;\n- a letter: A → 4, B → 3, C → 2, D → 1, E → 0.\n\n"
         "Read n marks into an array of `Nilai`. Each input line is `A` followed by a number, or `H` followed by a letter. After everything has been read, print each mark in the form `angka 85 -> 4` or `huruf B -> 3`, then `Total bobot: T`." + _c[1]
         + "\n\n**The code must use a `struct` or a `union`**: correct output without one gets only half the marks.",
         "First line: n. Then n lines: `A` and an integer, or `H` and a letter.", "n lines with a mark and its weight, then `Total bobot: T`.", "1 ≤ n ≤ 12; numbers 0 to 100; letters A to E"),
     ar=("درجة بالأرقام أو بالحروف", "بعض الأساتذة يكتبون الدرجة عددًا (0–100) وبعضهم حرفًا (A–E). الدرجة الواحدة أحد الاثنين فقط، لا كلاهما. لمثل هذه البيانات يوجد `union`: كل أعضائه **تشغل المكان نفسه**، فلا يحمل قيمةً إلا واحد منها في اللحظة الواحدة.\n\n```\nenum Jenis { ANGKA, HURUF };\n\nunion Isi {\n    int angka;\n    char huruf;\n};\n\nstruct Nilai {\n    Jenis jenis;\n    Isi isi;\n};\n```\n\n"
         "(`Jenis` = النوع، `angka` = عدد، `huruf` = حرف، `Isi` = المحتوى، `Nilai` = درجة.) العضو `jenis` يسجّل أي عضو من الاتحاد مستعمل الآن. **لا يُقرأ إلا ذلك العضو**: إذا كان `jenis` هو `ANGKA` فاستعمل `isi.angka`، وإذا كان `HURUF` فاستعمل `isi.huruf`.\n\n"
         "أنشئ الأنواع الثلاثة ودالة `int bobot(Nilai v)` (`bobot` = الوزن):\n\n- العدد: 85 فأكثر → 4، 70 فأكثر → 3، 55 فأكثر → 2، 40 فأكثر → 1، أقل من 40 → 0؛\n- الحرف: A → 4، B → 3، C → 2، D → 1، E → 0.\n\n"
         "اقرأ n درجة في مصفوفة من `Nilai`. كل سطر مدخل هو `A` يليه عدد، أو `H` يليه حرف. بعد قراءة الكل اطبع كل درجة بالشكل `angka 85 -> 4` أو `huruf B -> 3` ثم `Total bobot: T`." + _c[2]
         + "\n\n**يجب أن يستعمل الكود `struct` أو `union`**: المخرج الصحيح بدونهما ينال نصف الدرجة فقط.",
         "السطر الأول: n. ثم n سطرًا: `A` وعدد صحيح، أو `H` وحرف.", "n سطرًا فيها الدرجة ووزنها، ثم `Total bobot: T`.", "1 ≤ n ≤ 12؛ الأعداد من 0 إلى 100؛ الحروف من A إلى E"))

_c = cth("2\n1 50 40\n0 20 30", "2:11:10")
soal("total-durasi", "mudah_sedang", "trimmed",
     r'''n = {2: 1, 3: 20}.get(i, (r.randint(2, 3) if i % 2 == 0 else r.randint(4, 6)))
d = [[r.randint(0, 5), r.randint(0, 59), r.randint(0, 59)] for _ in range(n)]
if i == 4:
    d = [[0, 0, 0] for _ in range(n)]
if i == 5:
    d = [[r.randint(0, 5), 59, 59] for _ in range(n)]
if i == 6:
    d = [[0, r.randint(0, 9), r.randint(0, 9)] for _ in range(n)]
print(n)
for t in d:
    print(*t)
''',
     program(r'''
struct Waktu {
    int jam;
    int menit;
    int detik;
};

Waktu tambah(Waktu a, Waktu b) {
    Waktu c;
    c.detik = a.detik + b.detik;
    c.menit = a.menit + b.menit + c.detik / 60;
    c.detik = c.detik % 60;
    c.jam = a.jam + b.jam + c.menit / 60;
    c.menit = c.menit % 60;
    return c;
}''', r'''    int n;
    cin >> n;
    Waktu total = {0, 0, 0};
    for (int i = 0; i < n; i++) {
        Waktu w;
        cin >> w.jam >> w.menit >> w.detik;
        total = tambah(total, w);
    }
    cout << total.jam << ":";
    if (total.menit < 10) {
        cout << "0";
    }
    cout << total.menit << ":";
    if (total.detik < 10) {
        cout << "0";
    }
    cout << total.detik << endl;'''), wajib=S,
     id=("Total Durasi", "Seorang pelari mencatat lama tiap sesi latihannya sebagai jam, menit dan detik. Hitung lama seluruh latihannya.\n\n"
         "Buat struct `Waktu` (anggota `jam`, `menit`, `detik`) dan fungsi `Waktu tambah(Waktu a, Waktu b)` yang mengembalikan jumlah dua durasi dengan menit dan detik yang sudah dirapikan (selalu 0–59). Mulai dari `Waktu total = {0, 0, 0};`, tambahkan setiap sesi dengan fungsi itu, lalu cetak total dalam bentuk `J:MM:SS` — jam apa adanya, menit dan detik dua digit." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi jam, menit, detik satu sesi.", "Satu baris: `J:MM:SS`.", "1 ≤ n ≤ 20; 0 ≤ jam ≤ 5; 0 ≤ menit, detik ≤ 59"),
     en=("Total Duration", "A runner records the length of every training session as hours, minutes and seconds. Compute the length of all the training together.\n\n"
         "Create a struct `Waktu` (time; members `jam` = hours, `menit` = minutes, `detik` = seconds) and a function `Waktu tambah(Waktu a, Waktu b)` (`tambah` = add) that returns the sum of two durations with tidy minutes and seconds (always 0–59). Start from `Waktu total = {0, 0, 0};`, add every session with that function, then print the total in the form `H:MM:SS` — hours as they are, minutes and seconds with two digits." + _c[1] + W_EN,
         "First line: n. Then n lines with the hours, minutes and seconds of one session.", "One line: `H:MM:SS`.", "1 ≤ n ≤ 20; 0 ≤ hours ≤ 5; 0 ≤ minutes, seconds ≤ 59"),
     ar=("المدة الإجمالية", "عدّاء يسجّل مدة كل حصة تدريب بالساعات والدقائق والثواني. احسب مدة التدريب كله.\n\n"
         "أنشئ البنية `Waktu` (وقت؛ الأعضاء `jam` = الساعات، `menit` = الدقائق، `detik` = الثواني) ودالة `Waktu tambah(Waktu a, Waktu b)` (`tambah` = اجمع) تُرجع مجموع مدتين بدقائق وثوانٍ مرتبة (دائمًا 0–59). ابدأ من `Waktu total = {0, 0, 0};` وأضف كل حصة بهذه الدالة، ثم اطبع المجموع بالشكل `H:MM:SS` — الساعات كما هي، والدقائق والثواني برقمين." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها ساعات ودقائق وثواني حصة واحدة.", "سطر واحد: `H:MM:SS`.", "1 ≤ n ≤ 20؛ 0 ≤ الساعات ≤ 5؛ 0 ≤ الدقائق، الثواني ≤ 59"))

# ================================= SEDANG (6) =================================

_c = cth("4\nDewi 80\nAndi 90\nCitra 80\nBudi 70", "1. Andi 90\n2. Citra 80\n3. Dewi 80\n4. Budi 70")
soal("peringkat-kelas", "sedang", "trimmed",
     NAMA + r'''n = {2: 1, 3: 20}.get(i, (r.randint(3, 4) if i % 2 == 0 else r.randint(5, 7)))
nama = r.sample(NAMA, n)
nilai = [r.randint(50, 100) if i < 2 else r.choice([60, 70, 80, 90]) for _ in range(n)]
if i == 4:
    nilai = [75] * n
print(n)
for a, b in zip(nama, nilai):
    print(a, b)
''',
     program(r'''
struct Mahasiswa {
    string nama;
    int nilai;
};

bool lebihDulu(Mahasiswa a, Mahasiswa b) {
    if (a.nilai != b.nilai) {
        return a.nilai > b.nilai;
    }
    return a.nama < b.nama;
}''', r'''    Mahasiswa m[20];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> m[i].nama >> m[i].nilai;
    }
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (lebihDulu(m[j + 1], m[j])) {
                Mahasiswa sementara = m[j];
                m[j] = m[j + 1];
                m[j + 1] = sementara;
            }
        }
    }
    for (int i = 0; i < n; i++) {
        cout << i + 1 << ". " << m[i].nama << " " << m[i].nilai << endl;
    }''', "string"), wajib=S,
     id=("Peringkat Kelas", "Susun peringkat kelas: nilai **tertinggi** di atas. Mahasiswa yang nilainya sama diurutkan menurut **nama, sesuai abjad** (dua `string` bisa dibandingkan dengan `<`).\n\n"
         "Buat struct `Mahasiswa` (anggota `nama` dan `nilai`) dan fungsi `bool lebihDulu(Mahasiswa a, Mahasiswa b)` yang benar bila a harus berada di atas b. Baca n mahasiswa, urutkan array of struct itu dengan pengurutan tulisan sendiri yang memakai fungsi tersebut, lalu cetak tiap mahasiswa dalam bentuk `<urutan>. <nama> <nilai>`. Semua nama berbeda dan diawali huruf besar." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi nama dan nilai.", "n baris: `<urutan>. <nama> <nilai>`, urutan mulai dari 1.", "1 ≤ n ≤ 20; 50 ≤ nilai ≤ 100; nama satu kata, semuanya berbeda"),
     en=("Class Ranking", "Build the class ranking: the **highest** mark on top. Students with the same mark are ordered by **name, alphabetically** (two `string`s can be compared with `<`).\n\n"
         "Create a struct `Mahasiswa` (student; members `nama` = name and `nilai` = mark) and a function `bool lebihDulu(Mahasiswa a, Mahasiswa b)` that is true when a must come above b. Read n students, sort the array of structs with a sort you write yourself that uses this function, then print every student in the form `<position>. <nama> <nilai>`. All names are different and start with a capital letter." + _c[1] + W_EN,
         "First line: n. Then n lines with a name and a mark.", "n lines: `<position>. <name> <mark>`, positions start at 1.", "1 ≤ n ≤ 20; 50 ≤ mark ≤ 100; names are one word, all different"),
     ar=("ترتيب الصف", "رتّب الصف: **الأعلى** درجةً في الأعلى. الطلاب المتساوون في الدرجة يُرتَّبون بحسب **الاسم أبجديًّا** (يمكن مقارنة نصّين `string` بـ `<`).\n\n"
         "أنشئ البنية `Mahasiswa` (طالب؛ العضوان `nama` = الاسم و `nilai` = الدرجة) ودالة `bool lebihDulu(Mahasiswa a, Mahasiswa b)` تكون صحيحة إذا وجب أن يكون a فوق b. اقرأ n طالبًا، ورتّب مصفوفة البنى بترتيب تكتبه بنفسك يستعمل هذه الدالة، ثم اطبع كل طالب بالشكل `<الترتيب>. <nama> <nilai>`. كل الأسماء مختلفة وتبدأ بحرف كبير." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم ودرجة.", "n سطرًا: `<الترتيب>. <الاسم> <الدرجة>`، والترتيب يبدأ من 1.", "1 ≤ n ≤ 20؛ 50 ≤ الدرجة ≤ 100؛ الاسم كلمة واحدة وكل الأسماء مختلفة"))

soal("hitung-pecahan", "sedang", "trimmed",
     r'''a, c = r.randint(-20, 20), r.randint(-20, 20)
b, d = r.randint(1, 20), r.randint(1, 20)
op = '+-*/'[i % 4]
if i == 8:
    a = 0
if i == 9:
    op, c, d = '*', b, 1
if i == 10:
    op, c, d = '-', a, b
if op == '/' and c == 0:
    c = r.randint(1, 20)
print(a, b, op, c, d)
''',
     program(r'''
struct Pecahan {
    int pembilang;
    int penyebut;
};

int fpb(int a, int b) {
    while (b != 0) {
        int sisa = a % b;
        a = b;
        b = sisa;
    }
    return a;
}

Pecahan sederhana(Pecahan p) {
    if (p.penyebut < 0) {
        p.pembilang = -p.pembilang;
        p.penyebut = -p.penyebut;
    }
    int a = p.pembilang;
    if (a < 0) {
        a = -a;
    }
    int g = fpb(a, p.penyebut);
    p.pembilang = p.pembilang / g;
    p.penyebut = p.penyebut / g;
    return p;
}

Pecahan tambah(Pecahan a, Pecahan b) {
    Pecahan c;
    c.pembilang = a.pembilang * b.penyebut + b.pembilang * a.penyebut;
    c.penyebut = a.penyebut * b.penyebut;
    return sederhana(c);
}

Pecahan kurang(Pecahan a, Pecahan b) {
    Pecahan c;
    c.pembilang = a.pembilang * b.penyebut - b.pembilang * a.penyebut;
    c.penyebut = a.penyebut * b.penyebut;
    return sederhana(c);
}

Pecahan kali(Pecahan a, Pecahan b) {
    Pecahan c;
    c.pembilang = a.pembilang * b.pembilang;
    c.penyebut = a.penyebut * b.penyebut;
    return sederhana(c);
}

Pecahan bagi(Pecahan a, Pecahan b) {
    Pecahan c;
    c.pembilang = a.pembilang * b.penyebut;
    c.penyebut = a.penyebut * b.pembilang;
    return sederhana(c);
}''', r'''    Pecahan a, b;
    char op;
    cin >> a.pembilang >> a.penyebut >> op >> b.pembilang >> b.penyebut;
    Pecahan hasil;
    if (op == '+') {
        hasil = tambah(a, b);
    } else if (op == '-') {
        hasil = kurang(a, b);
    } else if (op == '*') {
        hasil = kali(a, b);
    } else {
        hasil = bagi(a, b);
    }
    if (hasil.penyebut == 1) {
        cout << hasil.pembilang << endl;
    } else {
        cout << hasil.pembilang << "/" << hasil.penyebut << endl;
    }'''), wajib=S,
     id=("Hitung Pecahan", "Buat kalkulator pecahan. Sebuah pecahan disimpan dalam struct `Pecahan` dengan anggota `pembilang` dan `penyebut` (int).\n\n"
         "Tulis fungsi-fungsi ini:\n\n- `Pecahan sederhana(Pecahan p)` — mengembalikan p dalam bentuk paling sederhana: pembilang dan penyebut dibagi FPB-nya, dan penyebut selalu positif (tanda minus ada di pembilang);\n- `Pecahan tambah(Pecahan a, Pecahan b)`, `kurang`, `kali` dan `bagi` — masing-masing mengembalikan hasil yang sudah disederhanakan.\n\n"
         "Masukan berbentuk `a b op c d`, artinya pecahan a/b, operator `+`, `-`, `*` atau `/`, lalu pecahan c/d. Cetak hasilnya sebagai `p/q`. Bila penyebutnya 1, cetak pembilangnya saja.\n\n"
         "Contoh: `1 2 + 1 3` → `5/6`; `2 4 * 2 1` → `1`; `1 2 / -3 4` → `-2/3`; `1 3 - 1 3` → `0`." + W_ID,
         "Satu baris: a, b, operator, c, d, dipisahkan spasi.", "Satu baris: hasil dalam bentuk paling sederhana.", "−20 ≤ a, c ≤ 20; 1 ≤ b, d ≤ 20; pada pembagian c ≠ 0"),
     en=("Fraction Calculator", "Build a fraction calculator. A fraction is kept in a struct `Pecahan` with the members `pembilang` (numerator) and `penyebut` (denominator), both int.\n\n"
         "Write these functions:\n\n- `Pecahan sederhana(Pecahan p)` — returns p in lowest terms: numerator and denominator divided by their greatest common divisor, and the denominator always positive (a minus sign goes to the numerator);\n- `Pecahan tambah(Pecahan a, Pecahan b)` (add), `kurang` (subtract), `kali` (multiply) and `bagi` (divide) — each returns a result already in lowest terms.\n\n"
         "The input has the form `a b op c d`, meaning the fraction a/b, an operator `+`, `-`, `*` or `/`, then the fraction c/d. Print the result as `p/q`. When the denominator is 1, print only the numerator.\n\n"
         "Examples: `1 2 + 1 3` → `5/6`; `2 4 * 2 1` → `1`; `1 2 / -3 4` → `-2/3`; `1 3 - 1 3` → `0`." + W_EN,
         "One line: a, b, the operator, c, d, separated by spaces.", "One line: the result in lowest terms.", "−20 ≤ a, c ≤ 20; 1 ≤ b, d ≤ 20; for a division c ≠ 0"),
     ar=("حاسبة الكسور", "ابنِ حاسبة كسور. يُحفظ الكسر في البنية `Pecahan` بالعضوين `pembilang` (البسط) و `penyebut` (المقام)، وكلاهما int.\n\n"
         "اكتب هذه الدوال:\n\n- `Pecahan sederhana(Pecahan p)` — تُرجع p في أبسط صورة: البسط والمقام مقسومان على قاسمهما المشترك الأكبر، والمقام موجب دائمًا (إشارة السالب في البسط)؛\n- `Pecahan tambah(Pecahan a, Pecahan b)` (الجمع) و `kurang` (الطرح) و `kali` (الضرب) و `bagi` (القسمة) — كل منها تُرجع ناتجًا في أبسط صورة.\n\n"
         "المدخل بالشكل `a b op c d`، أي الكسر a/b ثم عامل `+` أو `-` أو `*` أو `/` ثم الكسر c/d. اطبع الناتج بالشكل `p/q`. وإذا كان المقام 1 فاطبع البسط وحده.\n\n"
         "أمثلة: `1 2 + 1 3` ← `5/6`؛ `2 4 * 2 1` ← `1`؛ `1 2 / -3 4` ← `-2/3`؛ `1 3 - 1 3` ← `0`." + W_AR,
         "سطر واحد: a، b، العامل، c، d، تفصل بينها مسافات.", "سطر واحد: الناتج في أبسط صورة.", "−20 ≤ a, c ≤ 20؛ 1 ≤ b, d ≤ 20؛ في القسمة c ≠ 0"))

_c = cth("2\nbuku 12000\npensil 2500\n4\npensil 3\nbuku 1\ntinta 2\npensil 2", "buku 1 12000\npensil 5 12500\nTotal: 24500\nTerlaris: pensil\nTidak dikenal: 1")
soal("rekap-penjualan", "sedang", "trimmed",
     BARANG + r'''n = {2: 1, 3: 10}.get(i, (r.randint(2, 3) if i % 2 == 0 else r.randint(4, 6)))
nama = r.sample(BARANG, n + 3)
t = r.randint(3, 6) if i < 2 else r.randint(1, 20)
print(n)
for a in nama[:n]:
    print(a, r.randint(1, 40) * 500)
print(t)
for _ in range(t):
    kenal = r.random() < 0.85 and i != 4
    print(r.choice(nama[:n]) if kenal else r.choice(nama[n:]), r.randint(1, 9))
''',
     program(r'''
struct Barang {
    string nama;
    int harga;
    int terjual;
};

int cari(Barang b[], int n, string nama) {
    for (int i = 0; i < n; i++) {
        if (b[i].nama == nama) {
            return i;
        }
    }
    return -1;
}''', r'''    Barang b[10];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> b[i].nama >> b[i].harga;
        b[i].terjual = 0;
    }
    int t;
    cin >> t;
    int asing = 0;
    for (int k = 0; k < t; k++) {
        string nama;
        int jumlah;
        cin >> nama >> jumlah;
        int letak = cari(b, n, nama);
        if (letak == -1) {
            asing++;
        } else {
            b[letak].terjual = b[letak].terjual + jumlah;
        }
    }
    int total = 0;
    int laris = 0;
    for (int i = 0; i < n; i++) {
        int pendapatan = b[i].harga * b[i].terjual;
        cout << b[i].nama << " " << b[i].terjual << " " << pendapatan << endl;
        total = total + pendapatan;
        if (pendapatan > b[laris].harga * b[laris].terjual) {
            laris = i;
        }
    }
    cout << "Total: " << total << endl;
    if (total == 0) {
        cout << "Terlaris: -" << endl;
    } else {
        cout << "Terlaris: " << b[laris].nama << endl;
    }
    cout << "Tidak dikenal: " << asing << endl;''', "string"), wajib=S,
     id=("Rekap Penjualan", "Sebuah koperasi menjual n macam barang. Sepanjang hari kasir mencatat transaksi satu per satu: nama barang dan banyak yang dibeli. Buat rekap hari itu.\n\n"
         "Buat struct `Barang` dengan anggota `nama` (string, satu kata), `harga` (int) dan `terjual` (int, mulai dari 0), dan fungsi `int cari(Barang b[], int n, string nama)` yang mengembalikan indeks barang bernama itu atau −1.\n\n"
         "Untuk tiap transaksi: bila barangnya ada di daftar, tambahkan jumlahnya ke `terjual`; bila tidak ada, transaksi itu diabaikan dan dihitung sebagai tidak dikenal.\n\nCetak:\n\n1. untuk tiap barang, dalam urutan daftar: `<nama> <terjual> <pendapatan>` (pendapatan = harga × terjual);\n2. `Total: T` — jumlah semua pendapatan;\n3. `Terlaris: <nama>` — barang dengan pendapatan terbesar (yang paling dulu di daftar bila sama); bila tidak ada yang terjual sama sekali, `Terlaris: -`;\n4. `Tidak dikenal: K`." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris berisi nama dan harga. Lalu t, dan t baris berisi nama barang dan jumlah.", "n baris rekap barang, lalu baris `Total`, `Terlaris` dan `Tidak dikenal`.", "1 ≤ n ≤ 10; 1 ≤ t ≤ 20; 500 ≤ harga ≤ 20000; 1 ≤ jumlah ≤ 9; nama barang di daftar semuanya berbeda"),
     en=("Sales Summary", "A campus shop sells n kinds of items. During the day the cashier records the transactions one by one: the name of the item and how many were bought. Make the summary of that day.\n\n"
         "Create a struct `Barang` (item) with the members `nama` (name: a string, one word), `harga` (price: int) and `terjual` (sold: int, starting at 0), and a function `int cari(Barang b[], int n, string nama)` that returns the index of the item with that name, or −1.\n\n"
         "For every transaction: when the item is in the list, add the quantity to `terjual`; when it is not, the transaction is ignored and counted as unknown.\n\nPrint:\n\n1. for every item, in list order: `<nama> <terjual> <revenue>` (revenue = price × sold);\n2. `Total: T` — the sum of all revenues;\n3. `Terlaris: <nama>` (best seller) — the item with the largest revenue (the earliest in the list when equal); when nothing at all was sold, `Terlaris: -`;\n4. `Tidak dikenal: K` (unknown)." + _c[1] + W_EN,
         "First line: n. Then n lines with a name and a price. Then t, and t lines with an item name and a quantity.", "n summary lines, then the lines `Total`, `Terlaris` and `Tidak dikenal`.", "1 ≤ n ≤ 10; 1 ≤ t ≤ 20; 500 ≤ price ≤ 20000; 1 ≤ quantity ≤ 9; the item names in the list are all different"),
     ar=("ملخص المبيعات", "متجر تعاوني يبيع n صنفًا. خلال اليوم يسجّل أمين الصندوق العمليات واحدة واحدة: اسم الصنف والكمية المشتراة. أعدّ ملخص ذلك اليوم.\n\n"
         "أنشئ البنية `Barang` (سلعة) بالأعضاء `nama` (الاسم: نص من كلمة واحدة) و `harga` (السعر: int) و `terjual` (المباع: int ويبدأ من 0)، ودالة `int cari(Barang b[], int n, string nama)` تُرجع فهرس السلعة بهذا الاسم أو −1.\n\n"
         "لكل عملية: إذا كانت السلعة في القائمة فأضف الكمية إلى `terjual`؛ وإن لم تكن فتُهمَل العملية وتُعدّ غير معروفة.\n\nاطبع:\n\n1. لكل سلعة بترتيب القائمة: `<nama> <terjual> <الإيراد>` (الإيراد = السعر × المباع)؛\n2. `Total: T` — مجموع كل الإيرادات؛\n3. `Terlaris: <nama>` (الأكثر مبيعًا) — السلعة ذات أكبر إيراد (الأسبق في القائمة عند التساوي)؛ وإذا لم يُبَع شيء إطلاقًا فاطبع `Terlaris: -`؛\n4. `Tidak dikenal: K` (غير معروف)." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم وسعر. ثم t، ثم t سطرًا فيها اسم سلعة وكمية.", "n سطرًا للملخص، ثم الأسطر `Total` و `Terlaris` و `Tidak dikenal`.", "1 ≤ n ≤ 10؛ 1 ≤ t ≤ 20؛ 500 ≤ السعر ≤ 20000؛ 1 ≤ الكمية ≤ 9؛ أسماء السلع في القائمة كلها مختلفة"))

_c = cth("5\n3 4 + 2 *", "14")
soal("kalkulator-postfix", "sedang", "trimmed",
     r'''def buat(k):
    if k == 1:
        return [str(r.randint(0, 20))]
    kiri = r.randint(1, k - 1)
    return buat(kiri) + buat(k - kiri) + [r.choice('+-*')]

token = buat({2: 1, 3: 6, 4: 6}.get(i, (r.randint(2, 3) if i % 2 == 0 else r.randint(4, 5))))
print(len(token))
print(*token)
''',
     program(r'''
struct Tumpukan {
    int data[50];
    int banyak;
};

void push(Tumpukan &t, int x) {
    t.data[t.banyak] = x;
    t.banyak++;
}

int pop(Tumpukan &t) {
    t.banyak--;
    return t.data[t.banyak];
}''', r'''    Tumpukan t;
    t.banyak = 0;
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string token;
        cin >> token;
        if (token == "+" || token == "-" || token == "*") {
            int kanan = pop(t);
            int kiri = pop(t);
            if (token == "+") {
                push(t, kiri + kanan);
            } else if (token == "-") {
                push(t, kiri - kanan);
            } else {
                push(t, kiri * kanan);
            }
        } else {
            push(t, stoi(token));
        }
    }
    cout << pop(t) << endl;''', "string"), wajib=S,
     id=("Kalkulator Postfix", "Dalam notasi *postfix* operator ditulis **sesudah** dua bilangannya: `3 4 +` berarti 3 + 4. Notasi ini tidak butuh tanda kurung: `3 4 + 2 *` berarti (3 + 4) × 2 = 14.\n\n"
         "Cara menghitungnya memakai tumpukan (*stack*). Baca token satu per satu dari kiri:\n\n- bila token itu bilangan, taruh di puncak tumpukan;\n- bila token itu operator, ambil dua bilangan teratas — yang diambil **pertama** adalah operan **kanan**, yang kedua operan kiri — hitung, lalu taruh hasilnya di puncak.\n\nSetelah semua token habis, satu-satunya bilangan di tumpukan adalah jawabannya.\n\n"
         "Simpan tumpukan itu dalam struct yang berisi array dan pencacah:\n\n```\nstruct Tumpukan {\n    int data[50];\n    int banyak;\n};\n```\n\n"
         "dan tulis `void push(Tumpukan &t, int x)` serta `int pop(Tumpukan &t)`. Jangan lupa mengisi `banyak` dengan 0 sebelum dipakai. Token bisa dibaca sebagai `string`; `stoi(token)` mengubahnya menjadi int. Ekspresi di masukan selalu sah.\n\n"
         "Contoh lain: `7 2 -` hasilnya 5 (bukan −5)." + _c[0] + W_ID,
         "Baris pertama: banyak token n. Baris kedua: n token dipisahkan spasi; tiap token adalah bilangan bulat dari 0 sampai 20, atau `+`, `-`, `*`.", "Satu bilangan bulat: nilai ekspresi itu.", "1 ≤ n ≤ 11 (paling banyak 6 bilangan); hasil dan semua nilai antara muat dalam `int`"),
     en=("Postfix Calculator", "In *postfix* notation an operator is written **after** its two numbers: `3 4 +` means 3 + 4. The notation needs no brackets: `3 4 + 2 *` means (3 + 4) × 2 = 14.\n\n"
         "It is evaluated with a stack. Read the tokens one by one from the left:\n\n- when the token is a number, put it on top of the stack;\n- when the token is an operator, take the two top numbers off — the one taken **first** is the **right** operand, the second is the left operand — compute, and put the result on top.\n\nWhen the tokens run out, the only number on the stack is the answer.\n\n"
         "Keep the stack in a struct that holds an array and a counter:\n\n```\nstruct Tumpukan {\n    int data[50];\n    int banyak;\n};\n```\n\n"
         "(`Tumpukan` = stack, `banyak` = how many) and write `void push(Tumpukan &t, int x)` and `int pop(Tumpukan &t)`. Do not forget to set `banyak` to 0 before use. A token can be read as a `string`; `stoi(token)` turns it into an int. The expression in the input is always valid.\n\n"
         "Another example: `7 2 -` gives 5 (not −5)." + _c[1] + W_EN,
         "First line: the number of tokens n. Second line: n tokens separated by spaces; each token is an integer from 0 to 20, or `+`, `-`, `*`.", "One integer: the value of the expression.", "1 ≤ n ≤ 11 (at most 6 numbers); the result and all intermediate values fit in an `int`"),
     ar=("حاسبة الصيغة اللاحقة", "في الصيغة *اللاحقة* (postfix) يُكتب العامل **بعد** عدديه: `3 4 +` تعني 3 + 4. هذه الصيغة لا تحتاج إلى أقواس: `3 4 + 2 *` تعني (3 + 4) × 2 = 14.\n\n"
         "تُحسب باستعمال مكدس (*stack*). اقرأ الرموز واحدًا واحدًا من اليسار:\n\n- إذا كان الرمز عددًا فضعه في قمة المكدس؛\n- إذا كان عاملًا فخذ العددين العلويين — المأخوذ **أولًا** هو المعامل **الأيمن** والثاني هو الأيسر — واحسب، ثم ضع الناتج في القمة.\n\nعند انتهاء الرموز يكون العدد الوحيد في المكدس هو الجواب.\n\n"
         "احفظ المكدس في بنية تحوي مصفوفة وعدّادًا:\n\n```\nstruct Tumpukan {\n    int data[50];\n    int banyak;\n};\n```\n\n"
         "(`Tumpukan` = مكدس، `banyak` = العدد) واكتب `void push(Tumpukan &t, int x)` و `int pop(Tumpukan &t)`. لا تنسَ جعل `banyak` صفرًا قبل الاستعمال. يمكن قراءة الرمز كـ `string`، و `stoi(token)` تحوّله إلى int. التعبير في المدخل صحيح دائمًا.\n\n"
         "مثال آخر: `7 2 -` ناتجه 5 (لا −5)." + _c[2] + W_AR,
         "السطر الأول: عدد الرموز n. السطر الثاني: n رمزًا تفصل بينها مسافات؛ كل رمز عدد صحيح من 0 إلى 20 أو `+` أو `-` أو `*`.", "عدد صحيح واحد: قيمة التعبير.", "1 ≤ n ≤ 11 (ستة أعداد على الأكثر)؛ الناتج وكل القيم الوسيطة تسعها `int`"))

_c = cth("7\ndatang Andi\ndatang Budi\nlayani\njumlah\nlayani\nlayani\ndatang Citra", "Andi\n1\nBudi\nkosong\nsisa: Citra")
soal("antrean-loket", "sedang", "trimmed",
     NAMA + r'''q = (r.randint(5, 7) if i % 2 == 0 else r.randint(8, 10)) if i < 2 else r.randint(5, 30)
p = 0.8 if i in (3, 4) else 0.5
baris = []
for _ in range(q):
    x = r.random()
    if x < p:
        baris.append('datang ' + r.choice(NAMA))
    elif x < p + (1 - p) * 0.7:
        baris.append('layani')
    else:
        baris.append('jumlah')
if i == 2:
    baris[0], baris[1] = 'layani', 'jumlah'
print(q)
print('\n'.join(baris))
''',
     program(r'''
struct Antrean {
    string nama[5];
    int depan;
    int banyak;
};

bool masuk(Antrean &a, string nama) {
    if (a.banyak == 5) {
        return false;
    }
    a.nama[(a.depan + a.banyak) % 5] = nama;
    a.banyak++;
    return true;
}

bool keluar(Antrean &a, string &nama) {
    if (a.banyak == 0) {
        return false;
    }
    nama = a.nama[a.depan];
    a.depan = (a.depan + 1) % 5;
    a.banyak--;
    return true;
}''', r'''    Antrean a;
    a.depan = 0;
    a.banyak = 0;
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "datang") {
            string nama;
            cin >> nama;
            if (!masuk(a, nama)) {
                cout << "penuh" << endl;
            }
        } else if (perintah == "layani") {
            string nama;
            if (keluar(a, nama)) {
                cout << nama << endl;
            } else {
                cout << "kosong" << endl;
            }
        } else {
            cout << a.banyak << endl;
        }
    }
    cout << "sisa:";
    if (a.banyak == 0) {
        cout << " -";
    }
    for (int k = 0; k < a.banyak; k++) {
        cout << " " << a.nama[(a.depan + k) % 5];
    }
    cout << endl;''', "string"), wajib=S,
     id=("Antrean Loket", "Ruang tunggu sebuah loket hanya punya **5 kursi**. Orang dilayani menurut urutan kedatangan (*antrean*, *queue*). Simpan antrean itu dalam satu struct:\n\n```\nstruct Antrean {\n    string nama[5];\n    int depan;\n    int banyak;\n};\n```\n\n"
         "`depan` adalah indeks orang terdepan dan `banyak` banyak orang yang sedang menunggu. Supaya tidak perlu menggeser isi array, tempatnya dipakai **melingkar**: orang baru masuk di indeks `(depan + banyak) % 5`, dan setelah orang terdepan dilayani `depan` menjadi `(depan + 1) % 5`.\n\n"
         "Tulis `bool masuk(Antrean &a, string nama)` (salah bila penuh) dan `bool keluar(Antrean &a, string &nama)` (salah bila kosong; nama orang yang keluar dikirim lewat parameter).\n\nPerintahnya:\n\n- `datang <nama>` — orang itu masuk antrean; bila kursinya penuh ia pulang dan dicetak `penuh`, bila tidak, tidak ada yang dicetak;\n- `layani` — cetak nama orang terdepan dan keluarkan dari antrean; bila tidak ada orang, cetak `kosong`;\n- `jumlah` — cetak banyak orang yang sedang menunggu.\n\n"
         "Setelah semua perintah, cetak `sisa:` diikuti nama-nama yang masih menunggu dari yang terdepan, dipisahkan spasi; bila tidak ada, cetak `sisa: -`." + _c[0] + W_ID,
         "Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.", "Keluaran tiap perintah, lalu baris `sisa: …`.", "1 ≤ q ≤ 30; nama satu kata (nama yang sama boleh datang lebih dari sekali)"),
     en=("The Counter Queue", "The waiting room of a service counter has only **5 chairs**. People are served in order of arrival (a *queue*). Keep the queue in one struct:\n\n```\nstruct Antrean {\n    string nama[5];\n    int depan;\n    int banyak;\n};\n```\n\n"
         "(`Antrean` = queue.) `depan` (front) is the index of the first person and `banyak` the number of people waiting. To avoid shifting the array, the places are used **in a circle**: a new person goes to index `(depan + banyak) % 5`, and after the first person is served `depan` becomes `(depan + 1) % 5`.\n\n"
         "Write `bool masuk(Antrean &a, string nama)` (enter; false when full) and `bool keluar(Antrean &a, string &nama)` (leave; false when empty; the name of the person leaving is passed back through the parameter).\n\nThe commands:\n\n- `datang <nama>` (arrives) — the person joins the queue; when the chairs are full they go home and `penuh` (full) is printed, otherwise nothing is printed;\n- `layani` (serve) — print the name of the first person and remove them from the queue; when nobody is there, print `kosong` (empty);\n- `jumlah` (count) — print the number of people waiting.\n\n"
         "After all commands print `sisa:` (remaining) followed by the names still waiting, first in line first, separated by spaces; when there are none, print `sisa: -`." + _c[1] + W_EN,
         "First line: the number of commands q. Then q lines, one command each.", "The output of each command, then the line `sisa: …`.", "1 ≤ q ≤ 30; names are one word (the same name may arrive more than once)"),
     ar=("طابور الشباك", "في غرفة انتظار أحد الشبابيك **5 كراسٍ** فقط. يُخدَم الناس بترتيب قدومهم (*طابور*، queue). احفظ الطابور في بنية واحدة:\n\n```\nstruct Antrean {\n    string nama[5];\n    int depan;\n    int banyak;\n};\n```\n\n"
         "(`Antrean` = طابور.) `depan` (المقدمة) فهرس أول شخص، و `banyak` عدد المنتظرين. لتجنب إزاحة المصفوفة تُستعمل الأماكن **دائريًّا**: يدخل القادم الجديد في الفهرس `(depan + banyak) % 5`، وبعد خدمة أول شخص يصبح `depan` مساويًا `(depan + 1) % 5`.\n\n"
         "اكتب `bool masuk(Antrean &a, string nama)` (دخول؛ خطأ إذا امتلأ) و `bool keluar(Antrean &a, string &nama)` (خروج؛ خطأ إذا كان فارغًا؛ ويُعاد اسم الخارج عبر الوسيط).\n\nالأوامر:\n\n- `datang <nama>` (قدِم) — ينضم الشخص إلى الطابور؛ إذا امتلأت الكراسي يعود إلى بيته ويُطبع `penuh` (ممتلئ)، وإلا فلا يُطبع شيء؛\n- `layani` (اخدم) — اطبع اسم أول شخص وأخرجه من الطابور؛ إن لم يكن أحد فاطبع `kosong` (فارغ)؛\n- `jumlah` (العدد) — اطبع عدد المنتظرين.\n\n"
         "بعد كل الأوامر اطبع `sisa:` (الباقون) تليها أسماء من ما زالوا ينتظرون بدءًا بالأول، تفصل بينها مسافات؛ وإن لم يبقَ أحد فاطبع `sisa: -`." + _c[2] + W_AR,
         "السطر الأول: عدد الأوامر q. ثم q سطرًا في كل منها أمر واحد.", "مخرج كل أمر، ثم السطر `sisa: …`.", "1 ≤ q ≤ 30؛ الاسم كلمة واحدة (قد يقدم الاسم نفسه أكثر من مرة)"))

_c = cth("3\nKalkulus 0 9 0 100\nAlgoritma 0 7 30 100\nFisika 2 13 0 50", "Senin 07:30-09:10 Algoritma\nSenin 09:00-10:40 Kalkulus\nRabu 13:00-13:50 Fisika\nBentrok: 1")
soal("jadwal-kuliah", "sedang", "trimmed",
     r'''MATKUL = ['Algoritma', 'Kalkulus', 'Fisika', 'Statistika', 'Logika', 'Agama', 'Pancasila', 'Inggris', 'Jaringan', 'Basisdata']
n = {2: 1, 3: 10}.get(i, (r.randint(3, 4) if i % 2 == 0 else r.randint(5, 6)))
print(n)
for a in r.sample(MATKUL, n):
    hari = r.randrange(5) if i not in (4, 5) else 3
    jam = r.randint(7, 15) if i != 5 else 8
    print(a, hari, jam, r.choice([0, 30]), r.choice([50, 100, 150]))
''',
     program(r'''
typedef struct {
    int jam;
    int menit;
} Waktu;

enum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT };

struct Jadwal {
    string matkul;
    Hari hari;
    Waktu mulai;
    Waktu selesai;
};

int keMenit(Waktu w) {
    return w.jam * 60 + w.menit;
}

string namaHari(Hari h) {
    switch (h) {
        case SENIN: return "Senin";
        case SELASA: return "Selasa";
        case RABU: return "Rabu";
        case KAMIS: return "Kamis";
        default: return "Jumat";
    }
}

bool lebihDulu(Jadwal a, Jadwal b) {
    if (a.hari != b.hari) {
        return a.hari < b.hari;
    }
    if (keMenit(a.mulai) != keMenit(b.mulai)) {
        return keMenit(a.mulai) < keMenit(b.mulai);
    }
    return a.matkul < b.matkul;
}

void cetakWaktu(Waktu w) {
    if (w.jam < 10) {
        cout << "0";
    }
    cout << w.jam << ":";
    if (w.menit < 10) {
        cout << "0";
    }
    cout << w.menit;
}''', r'''    Jadwal j[10];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int kode, durasi;
        cin >> j[i].matkul >> kode >> j[i].mulai.jam >> j[i].mulai.menit >> durasi;
        j[i].hari = (Hari) kode;
        int akhir = keMenit(j[i].mulai) + durasi;
        j[i].selesai.jam = akhir / 60;
        j[i].selesai.menit = akhir % 60;
    }
    for (int i = 0; i < n - 1; i++) {
        for (int k = 0; k < n - 1 - i; k++) {
            if (lebihDulu(j[k + 1], j[k])) {
                Jadwal sementara = j[k];
                j[k] = j[k + 1];
                j[k + 1] = sementara;
            }
        }
    }
    int bentrok = 0;
    for (int i = 0; i < n; i++) {
        cout << namaHari(j[i].hari) << " ";
        cetakWaktu(j[i].mulai);
        cout << "-";
        cetakWaktu(j[i].selesai);
        cout << " " << j[i].matkul << endl;
        for (int k = i + 1; k < n; k++) {
            if (j[i].hari == j[k].hari && keMenit(j[i].mulai) < keMenit(j[k].selesai)
                    && keMenit(j[k].mulai) < keMenit(j[i].selesai)) {
                bentrok++;
            }
        }
    }
    cout << "Bentrok: " << bentrok << endl;''', "string"), wajib=S,
     id=("Jadwal Kuliah", "Susun jadwal kuliah seminggu dan periksa apakah ada yang bentrok. Satu jadwal punya nama mata kuliah, hari, waktu mulai dan waktu selesai — dua anggota terakhir itu sendiri struct:\n\n```\ntypedef struct {\n    int jam;\n    int menit;\n} Waktu;\n\nenum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT };\n\nstruct Jadwal {\n    string matkul;\n    Hari hari;\n    Waktu mulai;\n    Waktu selesai;\n};\n```\n\n"
         "Tiap baris masukan berisi nama mata kuliah (satu kata), kode hari (0 = Senin … 4 = Jumat), jam dan menit mulai, lalu lama kuliah dalam menit. Waktu selesai dihitung dari situ.\n\n"
         "Urutkan jadwal menurut **hari**, lalu **waktu mulai**, lalu nama mata kuliah sesuai abjad, dan cetak tiap jadwal dalam bentuk `<Hari> JJ:MM-JJ:MM <matkul>` dengan nama hari `Senin`, `Selasa`, `Rabu`, `Kamis`, `Jumat`. Di baris terakhir cetak `Bentrok: K`, dengan K banyak **pasangan** jadwal yang bentrok: harinya sama dan waktunya bertumpang-tindih. Kuliah yang mulai tepat saat kuliah lain selesai tidak bentrok." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris: nama mata kuliah, kode hari, jam mulai, menit mulai, lama (menit).", "n baris jadwal terurut, lalu `Bentrok: K`.", "1 ≤ n ≤ 10; mulai antara 07:00 dan 15:30; lama 50, 100 atau 150 menit; nama mata kuliah semuanya berbeda"),
     en=("Lecture Timetable", "Arrange a week's lecture timetable and check whether anything clashes. One entry has the name of the course, a day, a starting time and a finishing time — the last two are themselves structs:\n\n```\ntypedef struct {\n    int jam;\n    int menit;\n} Waktu;\n\nenum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT };\n\nstruct Jadwal {\n    string matkul;\n    Hari hari;\n    Waktu mulai;\n    Waktu selesai;\n};\n```\n\n"
         "(`Jadwal` = timetable entry, `matkul` = course, `hari` = day, `mulai` = start, `selesai` = end, `Waktu` = time with `jam` = hour and `menit` = minute.) Each input line has the course name (one word), the day code (0 = Senin/Monday … 4 = Jumat/Friday), the starting hour and minute, then the length of the lecture in minutes. The finishing time is computed from those.\n\n"
         "Sort the entries by **day**, then by **starting time**, then by course name alphabetically, and print each one in the form `<Hari> HH:MM-HH:MM <matkul>` with the day names `Senin`, `Selasa`, `Rabu`, `Kamis`, `Jumat`. On the last line print `Bentrok: K` (clashes), where K is the number of **pairs** of entries that clash: same day and overlapping times. A lecture that starts exactly when another one ends does not clash." + _c[1] + W_EN,
         "First line: n. Then n lines: course name, day code, starting hour, starting minute, length (minutes).", "n sorted timetable lines, then `Bentrok: K`.", "1 ≤ n ≤ 10; starts between 07:00 and 15:30; length 50, 100 or 150 minutes; course names are all different"),
     ar=("جدول المحاضرات", "رتّب جدول محاضرات أسبوع وتحقق من وجود تعارض. لكل موعد اسم المقرر ويوم ووقت بداية ووقت نهاية — والأخيران بنيتان:\n\n```\ntypedef struct {\n    int jam;\n    int menit;\n} Waktu;\n\nenum Hari { SENIN, SELASA, RABU, KAMIS, JUMAT };\n\nstruct Jadwal {\n    string matkul;\n    Hari hari;\n    Waktu mulai;\n    Waktu selesai;\n};\n```\n\n"
         "(`Jadwal` = موعد في الجدول، `matkul` = المقرر، `hari` = اليوم، `mulai` = البداية، `selesai` = النهاية، `Waktu` = وقت فيه `jam` = الساعة و `menit` = الدقيقة.) في كل سطر مدخل اسم المقرر (كلمة واحدة)، ورمز اليوم (0 = Senin/الاثنين … 4 = Jumat/الجمعة)، وساعة ودقيقة البداية، ثم مدة المحاضرة بالدقائق. يُحسب وقت النهاية من ذلك.\n\n"
         "رتّب المواعيد بحسب **اليوم** ثم **وقت البداية** ثم اسم المقرر أبجديًّا، واطبع كل موعد بالشكل `<Hari> HH:MM-HH:MM <matkul>` بأسماء الأيام `Senin`، `Selasa`، `Rabu`، `Kamis`، `Jumat`. وفي السطر الأخير اطبع `Bentrok: K` (تعارض) حيث K عدد **أزواج** المواعيد المتعارضة: اليوم نفسه والأوقات متداخلة. المحاضرة التي تبدأ لحظة انتهاء أخرى لا تتعارض معها." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا: اسم المقرر، رمز اليوم، ساعة البداية، دقيقة البداية، المدة (بالدقائق).", "n سطرًا للجدول المرتب، ثم `Bentrok: K`.", "1 ≤ n ≤ 10؛ البداية بين 07:00 و 15:30؛ المدة 50 أو 100 أو 150 دقيقة؛ أسماء المقررات كلها مختلفة"))

# ================================== SULIT (4) ==================================

_c = cth("7\nmasuk pensil 10\nmasuk buku 4\nkeluar pensil 3\nkeluar buku 9\nkeluar tinta 1\ncek buku\nkeluar buku 4",
         "pensil: 10\nbuku: 4\npensil: 7\nstok buku kurang\ntinta tidak ada\nbuku: 4\nbuku: 0\nLaporan:\npensil 7\nJenis: 1\nTotal: 7")
soal("inventaris-gudang", "sulit", "trimmed",
     BARANG + r'''pool = r.sample(BARANG, 12 if i == 3 else r.randint(3, 5))
q = (r.randint(6, 8) if i % 2 == 0 else r.randint(9, 11)) if i < 2 else r.randint(8, 30)
baris = []
for _ in range(q):
    x = r.random()
    if x < 0.45 or i == 3 and x < 0.8:
        baris.append('masuk %s %d' % (r.choice(pool), r.randint(1, 20)))
    elif x < 0.8:
        baris.append('keluar %s %d' % (r.choice(pool), r.randint(1, 15)))
    else:
        baris.append('cek ' + r.choice(pool))
if i == 2:
    baris[0] = 'keluar %s 1' % pool[0]
    baris[1] = 'cek ' + pool[1]
if i == 4:
    baris = [b for b in baris if not b.startswith('masuk')] or ['cek ' + pool[0]]
print(len(baris))
print('\n'.join(baris))
''',
     program(r'''
struct Barang {
    string nama;
    int stok;
};

int cari(Barang b[], int n, string nama) {
    for (int i = 0; i < n; i++) {
        if (b[i].nama == nama) {
            return i;
        }
    }
    return -1;
}''', r'''    Barang gudang[20];
    int n = 0;
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        string perintah, nama;
        cin >> perintah >> nama;
        int letak = cari(gudang, n, nama);
        if (perintah == "masuk") {
            int jumlah;
            cin >> jumlah;
            if (letak == -1) {
                letak = n;
                gudang[n].nama = nama;
                gudang[n].stok = 0;
                n++;
            }
            gudang[letak].stok = gudang[letak].stok + jumlah;
            cout << nama << ": " << gudang[letak].stok << endl;
        } else if (perintah == "keluar") {
            int jumlah;
            cin >> jumlah;
            if (letak == -1) {
                cout << nama << " tidak ada" << endl;
            } else if (gudang[letak].stok < jumlah) {
                cout << "stok " << nama << " kurang" << endl;
            } else {
                gudang[letak].stok = gudang[letak].stok - jumlah;
                cout << nama << ": " << gudang[letak].stok << endl;
            }
        } else {
            if (letak == -1) {
                cout << nama << " tidak ada" << endl;
            } else {
                cout << nama << ": " << gudang[letak].stok << endl;
            }
        }
    }
    for (int i = 0; i < n - 1; i++) {
        int kecil = i;
        for (int j = i + 1; j < n; j++) {
            if (gudang[j].nama < gudang[kecil].nama) {
                kecil = j;
            }
        }
        Barang sementara = gudang[i];
        gudang[i] = gudang[kecil];
        gudang[kecil] = sementara;
    }
    int jenis = 0;
    int total = 0;
    cout << "Laporan:" << endl;
    for (int i = 0; i < n; i++) {
        if (gudang[i].stok > 0) {
            cout << gudang[i].nama << " " << gudang[i].stok << endl;
            jenis++;
            total = total + gudang[i].stok;
        }
    }
    cout << "Jenis: " << jenis << endl;
    cout << "Total: " << total << endl;''', "string"), wajib=S,
     id=("Inventaris Gudang", "Buat pencatat isi gudang. Gudang mulai kosong dan paling banyak memuat 20 macam barang. Tiap barang disimpan dalam struct `Barang` dengan anggota `nama` (string, satu kata, huruf kecil) dan `stok` (int); seluruh gudang adalah array of struct ditambah satu pencacah banyak macam barang.\n\nPerintahnya:\n\n"
         "- `masuk <nama> <jumlah>` — stok barang itu bertambah. Bila barangnya belum pernah ada, ia ditambahkan ke array dulu dengan stok 0. Cetak `<nama>: <stok>` (stok sesudahnya).\n"
         "- `keluar <nama> <jumlah>` — bila barang itu belum pernah ada: cetak `<nama> tidak ada`. Bila stoknya kurang dari jumlah: cetak `stok <nama> kurang` dan stok tidak berubah. Selain itu stok berkurang dan dicetak `<nama>: <stok>`.\n"
         "- `cek <nama>` — cetak `<nama>: <stok>`, atau `<nama> tidak ada` bila belum pernah ada.\n\n"
         "Barang yang stoknya habis **tetap tercatat** (stoknya 0), jadi `cek` tetap menemukannya.\n\n"
         "Setelah semua perintah, cetak `Laporan:`, lalu semua barang yang stoknya lebih dari 0, **urut nama sesuai abjad**, dalam bentuk `<nama> <stok>`; lalu `Jenis: J` (banyak barang yang stoknya lebih dari 0) dan `Total: T` (jumlah seluruh stok)." + _c[0] + W_ID,
         "Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.", "Satu baris untuk tiap perintah, lalu laporan seperti di atas.", "1 ≤ q ≤ 30; 1 ≤ jumlah ≤ 20; paling banyak 20 macam barang"),
     en=("Warehouse Inventory", "Build a warehouse record keeper. The warehouse starts empty and holds at most 20 kinds of items. Every item is kept in a struct `Barang` (item) with the members `nama` (name: a string, one lowercase word) and `stok` (stock: int); the whole warehouse is an array of structs plus one counter of how many kinds there are.\n\nThe commands:\n\n"
         "- `masuk <nama> <jumlah>` (in) — the stock of that item grows. If the item has never existed, it is first added to the array with stock 0. Print `<nama>: <stok>` (the stock afterwards).\n"
         "- `keluar <nama> <jumlah>` (out) — if the item has never existed: print `<nama> tidak ada` (does not exist). If its stock is less than the quantity: print `stok <nama> kurang` (not enough stock) and the stock does not change. Otherwise the stock is reduced and `<nama>: <stok>` is printed.\n"
         "- `cek <nama>` (check) — print `<nama>: <stok>`, or `<nama> tidak ada` if it has never existed.\n\n"
         "An item whose stock runs out **stays on record** (with stock 0), so `cek` still finds it.\n\n"
         "After all commands print `Laporan:` (report), then every item whose stock is above 0, **sorted by name alphabetically**, in the form `<nama> <stok>`; then `Jenis: J` (the number of items with stock above 0) and `Total: T` (the sum of all stock)." + _c[1] + W_EN,
         "First line: the number of commands q. Then q lines, one command each.", "One line per command, then the report as described.", "1 ≤ q ≤ 30; 1 ≤ quantity ≤ 20; at most 20 kinds of items"),
     ar=("جرد المستودع", "ابنِ مسجّلًا لمحتوى مستودع. يبدأ المستودع فارغًا ويسع 20 صنفًا على الأكثر. يُحفظ كل صنف في البنية `Barang` (سلعة) بالعضوين `nama` (الاسم: كلمة واحدة بحروف صغيرة) و `stok` (المخزون: int)؛ والمستودع كله مصفوفة من البنى مع عدّاد لعدد الأصناف.\n\nالأوامر:\n\n"
         "- `masuk <nama> <jumlah>` (دخول) — يزيد مخزون ذلك الصنف. إن لم يكن الصنف موجودًا من قبل فيُضاف أولًا إلى المصفوفة بمخزون 0. اطبع `<nama>: <stok>` (المخزون بعد العملية).\n"
         "- `keluar <nama> <jumlah>` (خروج) — إن لم يوجد الصنف قط: اطبع `<nama> tidak ada` (غير موجود). وإن كان مخزونه أقل من الكمية: اطبع `stok <nama> kurang` (المخزون لا يكفي) ولا يتغير المخزون. وإلا فينقص المخزون ويُطبع `<nama>: <stok>`.\n"
         "- `cek <nama>` (تحقق) — اطبع `<nama>: <stok>`، أو `<nama> tidak ada` إن لم يوجد قط.\n\n"
         "الصنف الذي ينفد مخزونه **يبقى مسجّلًا** (بمخزون 0)، فيجده `cek`.\n\n"
         "بعد كل الأوامر اطبع `Laporan:` (التقرير)، ثم كل صنف مخزونه أكبر من 0 **مرتبًا بالاسم أبجديًّا** بالشكل `<nama> <stok>`؛ ثم `Jenis: J` (عدد الأصناف التي مخزونها أكبر من 0) و `Total: T` (مجموع المخزون كله)." + _c[2] + W_AR,
         "السطر الأول: عدد الأوامر q. ثم q سطرًا في كل منها أمر واحد.", "سطر لكل أمر، ثم التقرير كما وُصف.", "1 ≤ q ≤ 30؛ 1 ≤ الكمية ≤ 20؛ 20 صنفًا على الأكثر"))

_c = cth("8\nbelakang 5\nbelakang 8\ndepan 3\ncetak\nhapus 5\nhapus 9\ncetak\nhapus 3", "3 -> 5 -> 8\n9 tidak ada\n3 -> 8\ndibebaskan 1")
soal("daftar-berantai", "sulit", "trimmed",
     r'''q = (r.randint(6, 8) if i % 2 == 0 else r.randint(9, 11)) if i < 2 else r.randint(8, 30)
baris = []
for _ in range(q):
    x = r.random()
    if x < 0.25:
        baris.append('depan %d' % r.randint(1, 9))
    elif x < 0.55:
        baris.append('belakang %d' % r.randint(1, 9))
    elif x < 0.8 and i != 3:
        baris.append('hapus %d' % r.randint(1, 9))
    else:
        baris.append('cetak')
if i < 2:
    baris[-1] = 'cetak'
if i == 2:
    baris[0], baris[1] = 'cetak', 'hapus 4'
if i == 4:
    baris = ['belakang 7', 'belakang 7', 'depan 2', 'hapus 7', 'cetak', 'hapus 7', 'hapus 2', 'cetak'] + baris[:r.randint(0, 8)]
print(len(baris))
print('\n'.join(baris))
''',
     program(r'''
struct Simpul {
    int nilai;
    Simpul *next;
};

Simpul *tambahDepan(Simpul *kepala, int x) {
    Simpul *baru = new Simpul;
    baru->nilai = x;
    baru->next = kepala;
    return baru;
}

Simpul *tambahBelakang(Simpul *kepala, int x) {
    Simpul *baru = new Simpul;
    baru->nilai = x;
    baru->next = NULL;
    if (kepala == NULL) {
        return baru;
    }
    Simpul *p = kepala;
    while (p->next != NULL) {
        p = p->next;
    }
    p->next = baru;
    return kepala;
}

Simpul *hapus(Simpul *kepala, int x, bool &ketemu) {
    ketemu = false;
    if (kepala == NULL) {
        return NULL;
    }
    if (kepala->nilai == x) {
        Simpul *sisa = kepala->next;
        delete kepala;
        ketemu = true;
        return sisa;
    }
    Simpul *p = kepala;
    while (p->next != NULL && p->next->nilai != x) {
        p = p->next;
    }
    if (p->next != NULL) {
        Simpul *buang = p->next;
        p->next = buang->next;
        delete buang;
        ketemu = true;
    }
    return kepala;
}

void cetak(Simpul *kepala) {
    if (kepala == NULL) {
        cout << "kosong" << endl;
        return;
    }
    Simpul *p = kepala;
    while (p != NULL) {
        cout << p->nilai;
        if (p->next != NULL) {
            cout << " -> ";
        }
        p = p->next;
    }
    cout << endl;
}''', r'''    Simpul *kepala = NULL;
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        string perintah;
        cin >> perintah;
        if (perintah == "cetak") {
            cetak(kepala);
        } else {
            int x;
            cin >> x;
            if (perintah == "depan") {
                kepala = tambahDepan(kepala, x);
            } else if (perintah == "belakang") {
                kepala = tambahBelakang(kepala, x);
            } else {
                bool ketemu;
                kepala = hapus(kepala, x, ketemu);
                if (!ketemu) {
                    cout << x << " tidak ada" << endl;
                }
            }
        }
    }
    int bebas = 0;
    while (kepala != NULL) {
        Simpul *berikut = kepala->next;
        delete kepala;
        kepala = berikut;
        bebas++;
    }
    cout << "dibebaskan " << bebas << endl;''', "string", "cstddef"), wajib=S,
     id=("Daftar Berantai", "Array harus tahu ukurannya sejak dibuat. **Daftar berantai** (*linked list*) tidak: tiap data disimpan dalam satu *simpul* yang dibuat dengan `new` saat dibutuhkan, dan tiap simpul memegang pointer ke simpul berikutnya.\n\n```\nstruct Simpul {\n    int nilai;\n    Simpul *next;\n};\n```\n\n"
         "Program cukup menyimpan satu pointer `Simpul *kepala` ke simpul pertama (`NULL` bila daftar kosong); `next` simpul terakhir juga `NULL`. Anggota simpul yang ditunjuk pointer dipakai dengan `->`.\n\nPerintahnya:\n\n"
         "- `depan x` — buat simpul baru berisi x di **depan** daftar;\n- `belakang x` — buat simpul baru berisi x di **belakang** daftar;\n- `hapus x` — buang simpul **pertama** (dari depan) yang berisi x dan `delete` simpul itu; bila tidak ada simpul berisi x, cetak `x tidak ada` (x diganti bilangannya);\n- `cetak` — cetak isi daftar dari depan, dipisahkan ` -> `; bila daftar kosong cetak `kosong`.\n\n"
         "`depan`, `belakang` dan `hapus` yang berhasil tidak mencetak apa-apa. Setelah semua perintah, `delete` semua simpul yang tersisa satu per satu dan cetak `dibebaskan N`, dengan N banyak simpul yang dihapus pada langkah terakhir ini." + _c[0] + W_ID,
         "Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.", "Keluaran tiap perintah sesuai aturan di atas, lalu baris `dibebaskan N`.", "1 ≤ q ≤ 30; 1 ≤ x ≤ 9"),
     en=("Linked List", "An array must know its size when it is created. A **linked list** need not: every piece of data is kept in a *node* created with `new` when it is needed, and every node holds a pointer to the next node.\n\n```\nstruct Simpul {\n    int nilai;\n    Simpul *next;\n};\n```\n\n"
         "(`Simpul` = node, `nilai` = value.) The program only keeps one pointer `Simpul *kepala` (head) to the first node (`NULL` when the list is empty); the `next` of the last node is `NULL` too. A member of the node a pointer points to is used with `->`.\n\nThe commands:\n\n"
         "- `depan x` (front) — create a new node holding x at the **front** of the list;\n- `belakang x` (back) — create a new node holding x at the **back** of the list;\n- `hapus x` (remove) — remove the **first** node (from the front) that holds x and `delete` it; if no node holds x, print `x tidak ada` (with the number in place of x);\n- `cetak` (print) — print the contents of the list from the front, separated by ` -> `; if the list is empty print `kosong` (empty).\n\n"
         "`depan`, `belakang` and a successful `hapus` print nothing. After all commands, `delete` all remaining nodes one by one and print `dibebaskan N` (freed), where N is the number of nodes deleted in this final step." + _c[1] + W_EN,
         "First line: the number of commands q. Then q lines, one command each.", "The output of each command by the rules above, then the line `dibebaskan N`.", "1 ≤ q ≤ 30; 1 ≤ x ≤ 9"),
     ar=("القائمة المترابطة", "المصفوفة يجب أن تعرف حجمها عند إنشائها. أما **القائمة المترابطة** (*linked list*) فلا: كل معلومة تُحفظ في *عقدة* تُنشأ بـ `new` عند الحاجة، وكل عقدة تحمل مؤشرًا إلى العقدة التالية.\n\n```\nstruct Simpul {\n    int nilai;\n    Simpul *next;\n};\n```\n\n"
         "(`Simpul` = عقدة، `nilai` = القيمة.) يكفي أن يحفظ البرنامج مؤشرًا واحدًا `Simpul *kepala` (الرأس) إلى العقدة الأولى (`NULL` إذا كانت القائمة فارغة)؛ و `next` في العقدة الأخيرة `NULL` أيضًا. يُستعمل عضو العقدة التي يشير إليها المؤشر بـ `->`.\n\nالأوامر:\n\n"
         "- `depan x` (الأمام) — أنشئ عقدة جديدة فيها x في **مقدمة** القائمة؛\n- `belakang x` (الخلف) — أنشئ عقدة جديدة فيها x في **نهاية** القائمة؛\n- `hapus x` (احذف) — احذف **أول** عقدة (من الأمام) فيها x ونفّذ `delete` لها؛ وإن لم توجد عقدة فيها x فاطبع `x tidak ada` (بوضع العدد مكان x)؛\n- `cetak` (اطبع) — اطبع محتوى القائمة من الأمام مفصولًا بـ ` -> `؛ وإن كانت فارغة فاطبع `kosong` (فارغة).\n\n"
         "الأوامر `depan` و `belakang` و `hapus` الناجح لا تطبع شيئًا. بعد كل الأوامر نفّذ `delete` لكل العقد الباقية واحدة واحدة واطبع `dibebaskan N` (حُرِّرت) حيث N عدد العقد المحذوفة في هذه الخطوة الأخيرة." + _c[2] + W_AR,
         "السطر الأول: عدد الأوامر q. ثم q سطرًا في كل منها أمر واحد.", "مخرج كل أمر بحسب القواعد أعلاه، ثم السطر `dibebaskan N`.", "1 ≤ q ≤ 30؛ 1 ≤ x ≤ 9"))

_c = cth("2\nB01 Laskar 1\nB02 Bumi 2\n7\npinjam Andi B01\npinjam Budi B01\npinjam Andi B01\npinjam Andi B07\nkembali Budi B01\nkembali Andi B01\npinjam Budi B01",
         "ok\nhabis\nsudah pinjam\nbuku tidak ada\ntidak meminjam\nok\nok\nB01 Laskar 0\nB02 Bumi 2\nDipinjam: 1")
soal("pinjam-buku", "sulit", "trimmed",
     NAMA + r'''JUDUL = ['Laskar', 'Bumi', 'Negeri', 'Hujan', 'Pulang', 'Rindu', 'Senja', 'Cantik']
b = 5 if i == 3 else (r.randint(2, 3) if i % 2 == 0 else r.randint(4, 5))
kode = ['B%02d' % k for k in sorted(r.sample(range(1, 30), b))]
judul = r.sample(JUDUL, b)
orang = r.sample(NAMA, 1 if i == 3 else r.randint(2, 3))
q = (r.randint(6, 8) if i % 2 == 0 else r.randint(9, 11)) if i < 2 else r.randint(10, 30)
print(b)
for k, j in zip(kode, judul):
    print(k, j, r.randint(1, 2))
print(q)
for _ in range(q):
    k = r.choice(kode) if r.random() < 0.92 else 'B%02d' % r.randint(30, 40)
    print('pinjam' if r.random() < (0.85 if i == 3 else 0.6) else 'kembali', r.choice(orang), k)
''',
     program(r'''
struct Buku {
    string kode;
    string judul;
    int stok;
};

struct Pinjaman {
    string nama;
    string kode;
    bool aktif;
};

int cariBuku(Buku buku[], int b, string kode) {
    for (int i = 0; i < b; i++) {
        if (buku[i].kode == kode) {
            return i;
        }
    }
    return -1;
}

int cariPinjaman(Pinjaman p[], int n, string nama, string kode) {
    for (int i = 0; i < n; i++) {
        if (p[i].aktif && p[i].nama == nama && p[i].kode == kode) {
            return i;
        }
    }
    return -1;
}

int banyakPinjaman(Pinjaman p[], int n, string nama) {
    int banyak = 0;
    for (int i = 0; i < n; i++) {
        if (p[i].aktif && p[i].nama == nama) {
            banyak++;
        }
    }
    return banyak;
}''', r'''    Buku buku[5];
    Pinjaman pinjaman[30];
    int n = 0;
    int b;
    cin >> b;
    for (int i = 0; i < b; i++) {
        cin >> buku[i].kode >> buku[i].judul >> buku[i].stok;
    }
    int q;
    cin >> q;
    for (int k = 0; k < q; k++) {
        string perintah, nama, kode;
        cin >> perintah >> nama >> kode;
        int letak = cariBuku(buku, b, kode);
        int catatan = cariPinjaman(pinjaman, n, nama, kode);
        if (perintah == "pinjam") {
            if (letak == -1) {
                cout << "buku tidak ada" << endl;
            } else if (catatan != -1) {
                cout << "sudah pinjam" << endl;
            } else if (banyakPinjaman(pinjaman, n, nama) == 2) {
                cout << "batas" << endl;
            } else if (buku[letak].stok == 0) {
                cout << "habis" << endl;
            } else {
                buku[letak].stok--;
                pinjaman[n].nama = nama;
                pinjaman[n].kode = kode;
                pinjaman[n].aktif = true;
                n++;
                cout << "ok" << endl;
            }
        } else {
            if (catatan == -1) {
                cout << "tidak meminjam" << endl;
            } else {
                pinjaman[catatan].aktif = false;
                buku[letak].stok++;
                cout << "ok" << endl;
            }
        }
    }
    int dipinjam = 0;
    for (int i = 0; i < n; i++) {
        if (pinjaman[i].aktif) {
            dipinjam++;
        }
    }
    for (int i = 0; i < b; i++) {
        cout << buku[i].kode << " " << buku[i].judul << " " << buku[i].stok << endl;
    }
    cout << "Dipinjam: " << dipinjam << endl;''', "string"), wajib=S,
     id=("Pinjam Buku", "Buat pencatat peminjaman sebuah perpustakaan kecil. Ada dua macam catatan, masing-masing sebuah struct yang disimpan dalam array:\n\n```\nstruct Buku {\n    string kode;\n    string judul;\n    int stok;\n};\n\nstruct Pinjaman {\n    string nama;\n    string kode;\n    bool aktif;\n};\n```\n\n"
         "`stok` adalah banyak eksemplar yang sedang ada di rak. Sebuah `Pinjaman` mencatat siapa meminjam buku berkode apa; `aktif` menjadi `false` setelah bukunya dikembalikan.\n\n"
         "**`pinjam <nama> <kode>`** — periksa berurutan, dan cetak jawaban **pertama** yang cocok:\n\n1. tidak ada buku berkode itu → `buku tidak ada`;\n2. orang itu sedang meminjam buku itu → `sudah pinjam`;\n3. orang itu sedang meminjam 2 buku → `batas`;\n4. stok buku itu 0 → `habis`;\n5. selain itu: stok berkurang satu, peminjaman dicatat, cetak `ok`.\n\n"
         "**`kembali <nama> <kode>`** — bila orang itu sedang meminjam buku itu: peminjamannya tidak aktif lagi, stok bertambah satu, cetak `ok`. Bila tidak: `tidak meminjam`.\n\n"
         "Setelah semua perintah, cetak tiap buku dalam urutan masukan sebagai `<kode> <judul> <stok>`, lalu `Dipinjam: K` dengan K banyak peminjaman yang masih aktif." + _c[0] + W_ID,
         "Baris pertama: banyak buku b. Lalu b baris: kode, judul (satu kata), stok. Lalu q, dan q baris perintah.", "Satu baris untuk tiap perintah, lalu b baris buku dan baris `Dipinjam: K`.", "1 ≤ b ≤ 5; 1 ≤ q ≤ 30; 1 ≤ stok awal ≤ 2; kode buku semuanya berbeda"),
     en=("Borrowing Books", "Build the loan record of a small library. There are two kinds of records, each a struct kept in an array:\n\n```\nstruct Buku {\n    string kode;\n    string judul;\n    int stok;\n};\n\nstruct Pinjaman {\n    string nama;\n    string kode;\n    bool aktif;\n};\n```\n\n"
         "(`Buku` = book with `kode` = code, `judul` = title, `stok` = stock; `Pinjaman` = loan, `aktif` = active.) `stok` is the number of copies on the shelf right now. A `Pinjaman` records who borrowed the book with which code; `aktif` becomes `false` once the book is returned.\n\n"
         "**`pinjam <nama> <kode>`** (borrow) — check in this order and print the **first** answer that applies:\n\n1. no book has that code → `buku tidak ada` (no such book);\n2. that person is currently borrowing that book → `sudah pinjam` (already borrowed);\n3. that person is currently borrowing 2 books → `batas` (limit);\n4. the stock of that book is 0 → `habis` (none left);\n5. otherwise: the stock goes down by one, the loan is recorded, print `ok`.\n\n"
         "**`kembali <nama> <kode>`** (return) — if that person is currently borrowing that book: the loan is no longer active, the stock goes up by one, print `ok`. If not: `tidak meminjam` (not borrowing).\n\n"
         "After all commands print every book in input order as `<kode> <judul> <stok>`, then `Dipinjam: K` (on loan) where K is the number of loans still active." + _c[1] + W_EN,
         "First line: the number of books b. Then b lines: code, title (one word), stock. Then q, and q command lines.", "One line per command, then b book lines and the line `Dipinjam: K`.", "1 ≤ b ≤ 5; 1 ≤ q ≤ 30; 1 ≤ initial stock ≤ 2; all book codes are different"),
     ar=("استعارة الكتب", "ابنِ سجلّ الإعارة لمكتبة صغيرة. هناك نوعان من السجلات، كل منهما بنية تُحفظ في مصفوفة:\n\n```\nstruct Buku {\n    string kode;\n    string judul;\n    int stok;\n};\n\nstruct Pinjaman {\n    string nama;\n    string kode;\n    bool aktif;\n};\n```\n\n"
         "(`Buku` = كتاب وفيه `kode` = الرمز، `judul` = العنوان، `stok` = المخزون؛ `Pinjaman` = إعارة، `aktif` = فعّالة.) `stok` عدد النسخ الموجودة على الرف الآن. و `Pinjaman` تسجّل من استعار الكتاب ذا الرمز المعيّن؛ ويصبح `aktif` مساويًا `false` بعد إعادة الكتاب.\n\n"
         "**`pinjam <nama> <kode>`** (استعر) — افحص بهذا الترتيب واطبع **أول** جواب ينطبق:\n\n1. لا كتاب بهذا الرمز ← `buku tidak ada` (لا يوجد الكتاب)؛\n2. الشخص يستعير هذا الكتاب حاليًّا ← `sudah pinjam` (مستعار من قبل)؛\n3. الشخص يستعير كتابين حاليًّا ← `batas` (الحد)؛\n4. مخزون الكتاب 0 ← `habis` (نفد)؛\n5. وإلا: ينقص المخزون واحدًا، وتُسجَّل الإعارة، ويُطبع `ok`.\n\n"
         "**`kembali <nama> <kode>`** (أعِد) — إذا كان الشخص يستعير هذا الكتاب حاليًّا: تصبح الإعارة غير فعّالة، ويزيد المخزون واحدًا، ويُطبع `ok`. وإلا: `tidak meminjam` (لا يستعيره).\n\n"
         "بعد كل الأوامر اطبع كل كتاب بترتيب المدخل بالشكل `<kode> <judul> <stok>` ثم `Dipinjam: K` (المعار) حيث K عدد الإعارات التي ما زالت فعّالة." + _c[2] + W_AR,
         "السطر الأول: عدد الكتب b. ثم b سطرًا: الرمز، العنوان (كلمة واحدة)، المخزون. ثم q، ثم q سطر أوامر.", "سطر لكل أمر، ثم b سطرًا للكتب والسطر `Dipinjam: K`.", "1 ≤ b ≤ 5؛ 1 ≤ q ≤ 30؛ 1 ≤ المخزون الابتدائي ≤ 2؛ رموز الكتب كلها مختلفة"))

_c = cth("3\nGaruda\nElang\nCamar\n3\nGaruda 2 1 Elang\nElang 0 0 Camar\nCamar 1 3 Garuda",
         "1. Garuda 2 2-0-0 5:2 6\n2. Elang 2 0-1-1 1:2 1\n3. Camar 2 0-1-1 1:3 1")
soal("klasemen-liga", "sulit", "trimmed",
     r'''TIM = ['Garuda', 'Elang', 'Rajawali', 'Merpati', 'Camar', 'Kutilang', 'Jalak', 'Bangau']
n = (3 if i % 2 == 0 else 4) if i < 2 else r.randint(2, 6)
tim = r.sample(TIM, n)
m = r.randint(3, 4) if i < 2 else r.randint(1, 12)
print(n)
print('\n'.join(tim))
print(m)
for _ in range(m):
    a, b = r.sample(tim, 2)
    ga, gb = r.randint(0, 4), r.randint(0, 4)
    if i == 4:
        ga, gb = 1, 1
    if i == 5:
        ga, gb = r.randint(0, 1), r.randint(0, 1)
    print(a, ga, gb, b)
''',
     program(r'''
struct Tim {
    string nama;
    int tanding;
    int menang;
    int seri;
    int kalah;
    int gol;
    int bobol;
    int poin;
};

int cari(Tim t[], int n, string nama) {
    for (int i = 0; i < n; i++) {
        if (t[i].nama == nama) {
            return i;
        }
    }
    return -1;
}

void catat(Tim *t, int golSendiri, int golLawan) {
    t->tanding++;
    t->gol = t->gol + golSendiri;
    t->bobol = t->bobol + golLawan;
    if (golSendiri > golLawan) {
        t->menang++;
        t->poin = t->poin + 3;
    } else if (golSendiri == golLawan) {
        t->seri++;
        t->poin = t->poin + 1;
    } else {
        t->kalah++;
    }
}

bool lebihDulu(Tim a, Tim b) {
    if (a.poin != b.poin) {
        return a.poin > b.poin;
    }
    if (a.gol - a.bobol != b.gol - b.bobol) {
        return a.gol - a.bobol > b.gol - b.bobol;
    }
    if (a.gol != b.gol) {
        return a.gol > b.gol;
    }
    return a.nama < b.nama;
}''', r'''    int n;
    cin >> n;
    Tim *tim = new Tim[n];
    for (int i = 0; i < n; i++) {
        cin >> tim[i].nama;
        tim[i].tanding = 0;
        tim[i].menang = 0;
        tim[i].seri = 0;
        tim[i].kalah = 0;
        tim[i].gol = 0;
        tim[i].bobol = 0;
        tim[i].poin = 0;
    }
    int m;
    cin >> m;
    for (int k = 0; k < m; k++) {
        string a, b;
        int ga, gb;
        cin >> a >> ga >> gb >> b;
        catat(&tim[cari(tim, n, a)], ga, gb);
        catat(&tim[cari(tim, n, b)], gb, ga);
    }
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - 1 - i; j++) {
            if (lebihDulu(tim[j + 1], tim[j])) {
                Tim sementara = tim[j];
                tim[j] = tim[j + 1];
                tim[j + 1] = sementara;
            }
        }
    }
    for (int i = 0; i < n; i++) {
        cout << i + 1 << ". " << tim[i].nama << " " << tim[i].tanding << " "
             << tim[i].menang << "-" << tim[i].seri << "-" << tim[i].kalah << " "
             << tim[i].gol << ":" << tim[i].bobol << " " << tim[i].poin << endl;
    }
    delete[] tim;''', "string"), wajib=S,
     id=("Klasemen Liga", "Susun klasemen sebuah liga sepak bola kampus dari daftar hasil pertandingan.\n\n"
         "Tiap tim disimpan dalam struct `Tim` dengan anggota `nama`, `tanding` (banyak pertandingan), `menang`, `seri`, `kalah`, `gol` (gol yang dicetak), `bobol` (gol yang diderita) dan `poin`. Banyak tim baru diketahui saat program berjalan, jadi buat array-nya dengan `new Tim[n]` dan kembalikan dengan `delete[]` di akhir.\n\n"
         "Tiap hasil pertandingan ditulis `<timA> <golA> <golB> <timB>`. Menang bernilai 3 poin, seri 1 poin, kalah 0. Tulis fungsi `void catat(Tim *t, int golSendiri, int golLawan)` yang memperbarui satu tim lewat pointer (`t->poin`, …) dan panggil dua kali untuk tiap pertandingan.\n\n"
         "Urutan klasemen, tulis sebagai fungsi `bool lebihDulu(Tim a, Tim b)`:\n\n1. poin lebih banyak di atas;\n2. bila sama: selisih gol (gol − bobol) lebih besar di atas;\n3. bila masih sama: gol lebih banyak di atas;\n4. bila masih sama: nama sesuai abjad.\n\n"
         "Cetak tiap tim sebagai `<urutan>. <nama> <tanding> <menang>-<seri>-<kalah> <gol>:<bobol> <poin>`. Tim yang belum bertanding tetap dicetak." + _c[0] + W_ID,
         "Baris pertama: n. Lalu n baris nama tim (satu kata). Lalu m, dan m baris hasil pertandingan.", "n baris klasemen.", "2 ≤ n ≤ 6; 1 ≤ m ≤ 12; 0 ≤ gol ≤ 4; nama tim semuanya berbeda; dua tim boleh bertemu lebih dari sekali"),
     en=("League Table", "Build the table of a campus football league from a list of match results.\n\n"
         "Every team is kept in a struct `Tim` (team) with the members `nama` (name), `tanding` (matches played), `menang` (won), `seri` (drawn), `kalah` (lost), `gol` (goals scored), `bobol` (goals conceded) and `poin` (points). The number of teams is known only while the program runs, so create the array with `new Tim[n]` and give it back with `delete[]` at the end.\n\n"
         "Every result is written `<teamA> <goalsA> <goalsB> <teamB>`. A win is worth 3 points, a draw 1 point, a loss 0. Write a function `void catat(Tim *t, int golSendiri, int golLawan)` (`catat` = record; own goals scored, opponent's goals) that updates one team through a pointer (`t->poin`, …) and call it twice for every match.\n\n"
         "The order of the table, written as a function `bool lebihDulu(Tim a, Tim b)`:\n\n1. more points come first;\n2. if equal: the larger goal difference (gol − bobol) comes first;\n3. if still equal: more goals scored come first;\n4. if still equal: by name alphabetically.\n\n"
         "Print every team as `<position>. <nama> <tanding> <menang>-<seri>-<kalah> <gol>:<bobol> <poin>`. A team that has not played is still printed." + _c[1] + W_EN,
         "First line: n. Then n lines with a team name (one word). Then m, and m lines with match results.", "n lines of the table.", "2 ≤ n ≤ 6; 1 ≤ m ≤ 12; 0 ≤ goals ≤ 4; team names are all different; two teams may meet more than once"),
     ar=("جدول ترتيب الدوري", "أعدّ جدول ترتيب دوري كرة قدم جامعي من قائمة نتائج المباريات.\n\n"
         "يُحفظ كل فريق في البنية `Tim` (فريق) بالأعضاء `nama` (الاسم) و `tanding` (المباريات الملعوبة) و `menang` (فوز) و `seri` (تعادل) و `kalah` (خسارة) و `gol` (الأهداف المسجّلة) و `bobol` (الأهداف المستقبَلة) و `poin` (النقاط). عدد الفرق لا يُعرف إلا أثناء التشغيل، فأنشئ المصفوفة بـ `new Tim[n]` وأعِدها بـ `delete[]` في النهاية.\n\n"
         "تُكتب كل نتيجة `<الفريق A> <أهداف A> <أهداف B> <الفريق B>`. الفوز بثلاث نقاط، والتعادل بنقطة، والخسارة بصفر. اكتب دالة `void catat(Tim *t, int golSendiri, int golLawan)` (`catat` = سجّل؛ أهداف الفريق ثم أهداف الخصم) تحدّث فريقًا واحدًا عبر مؤشر (`t->poin`، …) واستدعِها مرتين لكل مباراة.\n\n"
         "ترتيب الجدول، ويُكتب دالةً `bool lebihDulu(Tim a, Tim b)`:\n\n1. الأكثر نقاطًا أولًا؛\n2. عند التساوي: الأكبر في فارق الأهداف (gol − bobol) أولًا؛\n3. فإن تساويا: الأكثر تسجيلًا أولًا؛\n4. فإن تساويا: بالاسم أبجديًّا.\n\n"
         "اطبع كل فريق بالشكل `<الترتيب>. <nama> <tanding> <menang>-<seri>-<kalah> <gol>:<bobol> <poin>`. الفريق الذي لم يلعب يُطبع أيضًا." + _c[2] + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم فريق (كلمة واحدة). ثم m، ثم m سطرًا لنتائج المباريات.", "n سطرًا للجدول.", "2 ≤ n ≤ 6؛ 1 ≤ m ≤ 12؛ 0 ≤ الأهداف ≤ 4؛ أسماء الفرق كلها مختلفة؛ قد يلتقي فريقان أكثر من مرة"))

tulis(__file__, "DDP101", 12, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
