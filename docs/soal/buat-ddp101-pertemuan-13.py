#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-13.json.

DDP101 pertemuan 13 — Pengenalan OOP. Konsep yang diizinkan: konsep pertemuan
1–12 ditambah CLASS_OBJECT dan ENCAPSULATION. 32 soal: 8 / 8 / 6 / 6 / 4.

Silabus pertemuan 13: paradigma OOP, class dan object, data members dan member
functions, access specifiers, constructor dan destructor, encapsulation
(getter, setter, data hiding), inheritance dasar, polymorphism dasar.

Yang dibuatkan soal: kelas dan objek, atribut dan metode, beberapa objek dari
satu kelas dengan keadaan terpisah, `public` lalu `private`, getter, setter
yang menolak nilai tidak sah, metode `const`, metode yang mengubah keadaan,
metode yang menerima objek lain dari kelas yang sama, metode yang
mengembalikan objek, array objek, objek sebagai parameter fungsi biasa, dan
simulasi kecil berbasis satu kelas atau dua kelas yang tidak saling memuat.

Tidak dibuatkan soal:
- constructor dan destructor — ada di silabus, tetapi CONSTRUCTOR_DESTRUCTOR
  tidak ada di daftar konsep pertemuan ini di produksi. Semua objek dibuat
  dengan `Kelas obj;` lalu diisi lewat metode (`atur`, `mulai`, setter) atau,
  di soal-soal pertama, lewat atribut publik;
- inheritance dan polymorphism dasar (INHERITANCE, POLYMORPHISM tidak
  diizinkan), termasuk `protected`;
- kelas yang memuat objek kelas lain (KOMPOSISI_AGREGASI tidak diizinkan);
- paradigma OOP vs prosedural dan hal yang hanya tampak sebagai "tidak bisa
  dikompilasi" (mengakses anggota privat dari luar, mengubah atribut di metode
  `const`) — tidak bisa dinilai dari keluaran.

Semua soal mensyaratkan CLASS_OBJECT di kode mahasiswa (keputusan pemilik):
keluaran benar tanpa class mendapat CONCEPT_NOT_MET (setengah nilai).

    python3 docs/soal/buat-ddp101-pertemuan-13.py
"""
from bangun import program, soal, tulis

W = ("CLASS_OBJECT",)

W_ID = "\n\n**Kode harus memakai class** (kelas dengan atribut dan metode, lalu objeknya): keluaran yang benar tanpa class hanya mendapat setengah nilai."
W_EN = "\n\n**The code must use a class** (a class with attributes and methods, and objects of it): correct output without a class gets only half the marks."
W_AR = "\n\n**يجب أن يستعمل الكود صنفًا (class)** (صنف له خصائص وتوابع ثم كائنات منه): المخرج الصحيح بلا صنف ينال نصف الدرجة فقط."

NAMA = ('nama = ["Adi", "Budi", "Citra", "Dewi", "Eko", "Fajar", "Gita", "Hana", "Indra", "Joko", '
        '"Kiki", "Lina", "Made", "Nina", "Oki", "Putri", "Rudi", "Sari", "Tono", "Wati"]\n')

# ============================== MUDAH SEKALI (8) ==============================

soal("luas-persegi-panjang", "mudah_sekali", "trimmed",
     "b = 20 if i < 2 else 1000\nprint(r.randint(1, b), r.randint(1, b))\n",
     program(r'''
class PersegiPanjang {
public:
    int panjang;
    int lebar;

    int luas() {
        return panjang * lebar;
    }

    int keliling() {
        return 2 * (panjang + lebar);
    }
};''', r'''    PersegiPanjang p;
    cin >> p.panjang >> p.lebar;
    cout << "Luas: " << p.luas() << endl;
    cout << "Keliling: " << p.keliling() << endl;'''), wajib=W,
     id=("Kelas Persegi Panjang", "Sebuah **kelas** (*class*) adalah cetakan: ia menyebut data apa yang dimiliki sebuah benda (**atribut**) dan apa yang bisa dilakukannya (**metode**). Benda yang dibuat dari cetakan itu disebut **objek**.\n\n"
         "Tulis kelas `PersegiPanjang` dengan dua atribut `public` bertipe `int`, yaitu `panjang` dan `lebar`, serta dua metode:\n\n- `int luas()` — panjang × lebar;\n- `int keliling()` — 2 × (panjang + lebar).\n\n"
         "Di `main`, buat satu objek dengan `PersegiPanjang p;`, isi `p.panjang` dan `p.lebar` dari masukan, lalu cetak hasil `p.luas()` dan `p.keliling()`.\n\nUntuk masukan `4 3` keluarannya:\n\n```\nLuas: 12\nKeliling: 14\n```" + W_ID,
         "Satu baris: panjang dan lebar.", "Dua baris: `Luas: ` diikuti luasnya, lalu `Keliling: ` diikuti kelilingnya.", "1 ≤ panjang, lebar ≤ 1000"),
     en=("A Rectangle Class", "A **class** is a mould: it says what data a thing has (its **attributes**) and what it can do (its **methods**). A thing made from the mould is an **object**.\n\n"
         "Write a class `PersegiPanjang` (rectangle) with two `public` attributes of type `int`, `panjang` (length) and `lebar` (width), and two methods:\n\n- `int luas()` — the area, panjang × lebar;\n- `int keliling()` — the perimeter, 2 × (panjang + lebar).\n\n"
         "In `main`, create one object with `PersegiPanjang p;`, fill `p.panjang` and `p.lebar` from the input, then print the results of `p.luas()` and `p.keliling()`.\n\nFor the input `4 3` the output is:\n\n```\nLuas: 12\nKeliling: 14\n```" + W_EN,
         "One line: the length and the width.", "Two lines: `Luas: ` followed by the area, then `Keliling: ` followed by the perimeter.", "1 ≤ panjang, lebar ≤ 1000"),
     ar=("صنف المستطيل", "**الصنف** (*class*) قالب: يذكر ما يملكه الشيء من بيانات (**الخصائص**) وما يستطيع فعله (**التوابع**). والشيء المصنوع من القالب يسمى **كائنًا**.\n\n"
         "اكتب الصنف `PersegiPanjang` (مستطيل) وله خاصيتان عامتان `public` من النوع `int` هما `panjang` (الطول) و `lebar` (العرض)، وتابعان:\n\n- `int luas()` — المساحة: panjang × lebar؛\n- `int keliling()` — المحيط: 2 × (panjang + lebar).\n\n"
         "في `main` أنشئ كائنًا واحدًا بالتعليمة `PersegiPanjang p;` واملأ `p.panjang` و `p.lebar` من المدخل، ثم اطبع ناتج `p.luas()` و `p.keliling()`.\n\nللمدخل `4 3` يكون المخرج:\n\n```\nLuas: 12\nKeliling: 14\n```" + W_AR,
         "سطر واحد: الطول والعرض.", "سطران: `Luas: ` تليها المساحة، ثم `Keliling: ` يليها المحيط.", "1 ≤ panjang, lebar ≤ 1000"))

soal("kartu-mahasiswa", "mudah_sekali", "trimmed",
     NAMA + "print(nama[(i * 7 + r.randint(0, 5)) % 20], r.randint(2018, 2026))\n",
     program(r'''
class Mahasiswa {
public:
    string nama;
    int angkatan;

    void perkenalan() {
        cout << "Halo, saya " << nama << ", angkatan " << angkatan << "." << endl;
    }
};''', r'''    Mahasiswa m;
    cin >> m.nama >> m.angkatan;
    m.perkenalan();''', "string"), wajib=W,
     id=("Perkenalan Mahasiswa", "Metode sebuah kelas bisa langsung memakai atribut objeknya sendiri, tanpa parameter.\n\n"
         "Tulis kelas `Mahasiswa` dengan atribut `public` `string nama` dan `int angkatan`, serta metode `void perkenalan()` yang mencetak satu kalimat perkenalan.\n\n"
         "Di `main`, buat satu objek, isi kedua atributnya dari masukan, lalu panggil `perkenalan()`.\n\nUntuk masukan `Budi 2026` keluarannya `Halo, saya Budi, angkatan 2026.`" + W_ID,
         "Satu baris: nama (satu kata) dan tahun angkatan.", "Satu baris: `Halo, saya <nama>, angkatan <angkatan>.`", "Nama paling panjang 20 huruf; 2000 ≤ angkatan ≤ 2100"),
     en=("A Student Introduces Themselves", "A method of a class can use the attributes of its own object directly, without parameters.\n\n"
         "Write a class `Mahasiswa` (student) with the `public` attributes `string nama` (name) and `int angkatan` (year of entry), and a method `void perkenalan()` that prints one sentence of introduction.\n\n"
         "In `main`, create one object, fill both attributes from the input, then call `perkenalan()`.\n\nFor the input `Budi 2026` the output is `Halo, saya Budi, angkatan 2026.` (\"Hello, I am Budi, class of 2026.\")" + W_EN,
         "One line: the name (one word) and the year of entry.", "One line: `Halo, saya <nama>, angkatan <angkatan>.`", "The name has at most 20 letters; 2000 ≤ angkatan ≤ 2100"),
     ar=("طالب يعرّف بنفسه", "يستطيع تابع الصنف أن يستعمل خصائص كائنه مباشرة، بلا وسائط.\n\n"
         "اكتب الصنف `Mahasiswa` (طالب) وله الخاصيتان العامتان `string nama` (الاسم) و `int angkatan` (سنة الالتحاق)، والتابع `void perkenalan()` الذي يطبع جملة تعريف واحدة.\n\n"
         "في `main` أنشئ كائنًا واحدًا واملأ خاصيتيه من المدخل ثم استدعِ `perkenalan()`.\n\nللمدخل `Budi 2026` يكون المخرج `Halo, saya Budi, angkatan 2026.` (أي: «مرحبًا، أنا Budi، دفعة 2026.»)" + W_AR,
         "سطر واحد: الاسم (كلمة واحدة) وسنة الالتحاق.", "سطر واحد: `Halo, saya <nama>, angkatan <angkatan>.`", "طول الاسم 20 حرفًا على الأكثر؛ 2000 ≤ angkatan ≤ 2100"))

soal("dua-persegi", "mudah_sekali", "trimmed",
     "b = 12 if i < 2 else 1000\na = r.randint(1, b)\nc = a if i == 2 else r.randint(1, b)\nprint(a, c)\n",
     program(r'''
class Persegi {
public:
    int sisi;

    int luas() {
        return sisi * sisi;
    }

    int keliling() {
        return 4 * sisi;
    }
};''', r'''    Persegi a, b;
    cin >> a.sisi >> b.sisi;
    cout << "Persegi 1: luas " << a.luas() << ", keliling " << a.keliling() << endl;
    cout << "Persegi 2: luas " << b.luas() << ", keliling " << b.keliling() << endl;'''), wajib=W,
     id=("Dua Persegi", "Dari satu kelas bisa dibuat banyak objek. Setiap objek menyimpan nilai atributnya **sendiri-sendiri**: mengisi `a.sisi` tidak mengubah `b.sisi`.\n\n"
         "Tulis kelas `Persegi` dengan atribut `public` `int sisi` serta metode `int luas()` dan `int keliling()`. Di `main`, buat **dua** objek, isi sisi keduanya dari masukan, lalu cetak luas dan keliling masing-masing.\n\n"
         "Untuk masukan `3 5` keluarannya:\n\n```\nPersegi 1: luas 9, keliling 12\nPersegi 2: luas 25, keliling 20\n```" + W_ID,
         "Satu baris: sisi persegi pertama dan sisi persegi kedua.", "Dua baris, satu untuk tiap persegi, dengan bentuk seperti contoh.", "1 ≤ sisi ≤ 1000"),
     en=("Two Squares", "Many objects can be made from one class. Every object keeps **its own** attribute values: filling `a.sisi` does not change `b.sisi`.\n\n"
         "Write a class `Persegi` (square) with the `public` attribute `int sisi` (side) and the methods `int luas()` (area) and `int keliling()` (perimeter). In `main`, create **two** objects, fill both sides from the input, then print the area and the perimeter of each.\n\n"
         "For the input `3 5` the output is:\n\n```\nPersegi 1: luas 9, keliling 12\nPersegi 2: luas 25, keliling 20\n```" + W_EN,
         "One line: the side of the first square and the side of the second.", "Two lines, one per square, in the form shown in the example.", "1 ≤ sisi ≤ 1000"),
     ar=("مربعان", "يمكن إنشاء كائنات كثيرة من صنف واحد. ويحتفظ كل كائن بقيم خصائصه **الخاصة به**: ملء `a.sisi` لا يغيّر `b.sisi`.\n\n"
         "اكتب الصنف `Persegi` (مربع) وله الخاصية العامة `int sisi` (الضلع) والتابعان `int luas()` (المساحة) و `int keliling()` (المحيط). في `main` أنشئ **كائنين** واملأ ضلعيهما من المدخل ثم اطبع مساحة كل منهما ومحيطه.\n\n"
         "للمدخل `3 5` يكون المخرج:\n\n```\nPersegi 1: luas 9, keliling 12\nPersegi 2: luas 25, keliling 20\n```" + W_AR,
         "سطر واحد: ضلع المربع الأول وضلع المربع الثاني.", "سطران، سطر لكل مربع، بالصيغة المبينة في المثال.", "1 ≤ sisi ≤ 1000"))

soal("pencacah", "mudah_sekali", "trimmed",
     "p = 6 if i < 2 else r.randint(1, 50)\nt = '+' * p if i == 2 else '-' * p if i == 3 else ''.join(r.choice('+-') for _ in range(p))\nprint(r.randint(-100, 100), t)\n",
     program(r'''
class Pencacah {
public:
    int nilai;

    void naik() {
        nilai++;
    }

    void turun() {
        nilai--;
    }
};''', r'''    Pencacah c;
    string tombol;
    cin >> c.nilai >> tombol;
    for (int i = 0; i < (int) tombol.length(); i++) {
        if (tombol[i] == '+') {
            c.naik();
        } else {
            c.turun();
        }
    }
    cout << c.nilai << endl;''', "string"), wajib=W,
     id=("Pencacah", "Metode bisa **mengubah** atribut objeknya. Sebuah alat pencacah punya satu angka dan dua tombol: tombol `+` menaikkan angka itu satu, tombol `-` menurunkannya satu.\n\n"
         "Tulis kelas `Pencacah` dengan atribut `public` `int nilai` serta metode `void naik()` dan `void turun()`. Di `main`, isi `nilai` dengan angka awal, lalu untuk setiap tombol yang ditekan panggil metode yang sesuai. Cetak nilai akhirnya.\n\n"
         "Untuk masukan `5 ++-+` keluarannya `7`." + W_ID,
         "Satu baris: angka awal, lalu deretan tombol yang ditekan (hanya karakter `+` dan `-`, tanpa spasi).", "Satu bilangan bulat: nilai akhir pencacah.", "−100 ≤ angka awal ≤ 100; banyak tombol antara 1 dan 50."),
     en=("A Counter", "A method can **change** the attributes of its object. A tally counter has one number and two buttons: `+` raises the number by one, `-` lowers it by one.\n\n"
         "Write a class `Pencacah` (counter) with the `public` attribute `int nilai` (value) and the methods `void naik()` (up) and `void turun()` (down). In `main`, fill `nilai` with the starting number, then call the matching method for every button pressed. Print the final value.\n\n"
         "For the input `5 ++-+` the output is `7`." + W_EN,
         "One line: the starting number, then the buttons pressed (only the characters `+` and `-`, no spaces).", "One integer: the final value of the counter.", "−100 ≤ starting number ≤ 100; between 1 and 50 buttons."),
     ar=("العدّاد", "يستطيع التابع أن **يغيّر** خصائص كائنه. لعدّاد يدوي رقم واحد وزرّان: الزر `+` يزيد الرقم واحدًا والزر `-` ينقصه واحدًا.\n\n"
         "اكتب الصنف `Pencacah` (عدّاد) وله الخاصية العامة `int nilai` (القيمة) والتابعان `void naik()` (زيادة) و `void turun()` (إنقاص). في `main` املأ `nilai` بالرقم الابتدائي ثم استدعِ التابع المناسب لكل زر مضغوط. اطبع القيمة النهائية.\n\n"
         "للمدخل `5 ++-+` يكون المخرج `7`." + W_AR,
         "سطر واحد: الرقم الابتدائي ثم الأزرار المضغوطة (المحرفان `+` و `-` فقط، بلا مسافات).", "عدد صحيح واحد: القيمة النهائية للعدّاد.", "−100 ≤ الرقم الابتدائي ≤ 100؛ عدد الأزرار بين 1 و 50."))

soal("durasi", "mudah_sekali", "trimmed",
     "print({2: 0, 3: 3600, 4: 59, 5: 359999}.get(i, r.randint(60, 9999) if i < 2 else r.randint(0, 359999)))\n",
     program(r'''
class Durasi {
public:
    int total;

    int jam() {
        return total / 3600;
    }

    int menit() {
        return total % 3600 / 60;
    }

    int detik() {
        return total % 60;
    }
};''', r'''    Durasi d;
    cin >> d.total;
    cout << d.jam() << " jam " << d.menit() << " menit " << d.detik() << " detik" << endl;'''), wajib=W,
     id=("Durasi", "Sebuah objek boleh menyimpan satu data saja dan menyediakan beberapa metode yang menghitung hal lain dari data itu.\n\n"
         "Tulis kelas `Durasi` dengan atribut `public` `int total` (lama waktu dalam detik) dan tiga metode: `int jam()`, `int menit()` dan `int detik()`, yaitu bagian jam, menit (0–59) dan detik (0–59) dari lama waktu itu.\n\n"
         "Baca `total`, lalu cetak hasil ketiga metode. Untuk masukan `3725` keluarannya `1 jam 2 menit 5 detik`." + W_ID,
         "Satu bilangan bulat: lama waktu dalam detik.", "Satu baris: `<jam> jam <menit> menit <detik> detik`.", "0 ≤ total ≤ 359999"),
     en=("Duration", "An object may store a single piece of data and offer several methods that compute other things from it.\n\n"
         "Write a class `Durasi` (duration) with the `public` attribute `int total` (a length of time in seconds) and three methods: `int jam()`, `int menit()` and `int detik()` — the hours, the minutes (0–59) and the seconds (0–59) of that length of time.\n\n"
         "Read `total`, then print the results of the three methods. For the input `3725` the output is `1 jam 2 menit 5 detik` (jam = hours, menit = minutes, detik = seconds)." + W_EN,
         "One integer: the length of time in seconds.", "One line: `<hours> jam <minutes> menit <seconds> detik`.", "0 ≤ total ≤ 359999"),
     ar=("المدة", "يجوز أن يخزّن الكائن معلومة واحدة ويقدّم عدة توابع تحسب أشياء أخرى منها.\n\n"
         "اكتب الصنف `Durasi` (مدة) وله الخاصية العامة `int total` (مدة زمنية بالثواني) وثلاثة توابع: `int jam()` و `int menit()` و `int detik()`، أي الساعات والدقائق (0–59) والثواني (0–59) من تلك المدة.\n\n"
         "اقرأ `total` ثم اطبع نواتج التوابع الثلاثة. للمدخل `3725` يكون المخرج `1 jam 2 menit 5 detik` (jam = ساعة، menit = دقيقة، detik = ثانية)." + W_AR,
         "عدد صحيح واحد: المدة بالثواني.", "سطر واحد: `<الساعات> jam <الدقائق> menit <الثواني> detik`.", "0 ≤ total ≤ 359999"))

soal("titik-pindah", "mudah_sekali", "trimmed",
     "b = 9 if i < 2 else 1000\nn = r.randint(2, 3) if i < 2 else r.randint(1, 10)\nprint(r.randint(-b, b), r.randint(-b, b))\nprint(n)\nfor _ in range(n):\n    print(r.randint(-b, b), r.randint(-b, b))\n",
     program(r'''
class Titik {
public:
    int x;
    int y;

    void pindah(int dx, int dy) {
        x += dx;
        y += dy;
    }

    void tampil() {
        cout << "(" << x << ", " << y << ")" << endl;
    }
};''', r'''    Titik t;
    int n;
    cin >> t.x >> t.y >> n;
    t.tampil();
    for (int i = 0; i < n; i++) {
        int dx, dy;
        cin >> dx >> dy;
        t.pindah(dx, dy);
        t.tampil();
    }'''), wajib=W,
     id=("Titik yang Berpindah", "Metode boleh punya parameter, seperti fungsi biasa.\n\n"
         "Tulis kelas `Titik` dengan atribut `public` `int x` dan `int y`, serta dua metode:\n\n- `void pindah(int dx, int dy)` — menggeser titik: x bertambah dx, y bertambah dy;\n- `void tampil()` — mencetak titik dalam bentuk `(x, y)`.\n\n"
         "Baca posisi awal, cetak, lalu untuk setiap pergeseran panggil `pindah` dan cetak posisi barunya.\n\nContoh masukan:\n\n```\n2 3\n2\n1 -1\n-5 0\n```\n\nKeluarannya:\n\n```\n(2, 3)\n(3, 2)\n(-2, 2)\n```" + W_ID,
         "Baris pertama: x dan y awal. Baris kedua: n. Lalu n baris, masing-masing berisi dx dan dy.", "n + 1 baris: posisi awal, lalu posisi sesudah tiap pergeseran, berbentuk `(x, y)`.", "1 ≤ n ≤ 10; semua bilangan antara −1000 dan 1000."),
     en=("A Moving Point", "A method may have parameters, like an ordinary function.\n\n"
         "Write a class `Titik` (point) with the `public` attributes `int x` and `int y`, and two methods:\n\n- `void pindah(int dx, int dy)` — moves the point: x grows by dx, y grows by dy;\n- `void tampil()` — prints the point in the form `(x, y)`.\n\n"
         "Read the starting position, print it, then for every move call `pindah` and print the new position.\n\nSample input:\n\n```\n2 3\n2\n1 -1\n-5 0\n```\n\nIts output:\n\n```\n(2, 3)\n(3, 2)\n(-2, 2)\n```" + W_EN,
         "First line: the starting x and y. Second line: n. Then n lines, each with dx and dy.", "n + 1 lines: the starting position, then the position after every move, in the form `(x, y)`.", "1 ≤ n ≤ 10; all numbers are between −1000 and 1000."),
     ar=("نقطة تتحرك", "يجوز أن تكون للتابع وسائط، مثل الدالة العادية.\n\n"
         "اكتب الصنف `Titik` (نقطة) وله الخاصيتان العامتان `int x` و `int y`، وتابعان:\n\n- `void pindah(int dx, int dy)` — يحرّك النقطة: يزيد x بمقدار dx ويزيد y بمقدار dy؛\n- `void tampil()` — يطبع النقطة بالصيغة `(x, y)`.\n\n"
         "اقرأ الموضع الابتدائي واطبعه، ثم لكل حركة استدعِ `pindah` واطبع الموضع الجديد.\n\nمثال للمدخل:\n\n```\n2 3\n2\n1 -1\n-5 0\n```\n\nومخرجه:\n\n```\n(2, 3)\n(3, 2)\n(-2, 2)\n```" + W_AR,
         "السطر الأول: x و y الابتدائيان. السطر الثاني: n. ثم n سطرًا في كل منها dx و dy.", "n + 1 سطرًا: الموضع الابتدائي ثم الموضع بعد كل حركة، بالصيغة `(x, y)`.", "1 ≤ n ≤ 10؛ كل الأعداد بين −1000 و 1000."))

soal("lulus-ujian", "mudah_sekali", "trimmed",
     NAMA + "print(nama[(i * 3 + r.randint(0, 9)) % 20], {2: 60, 3: 59, 4: 0, 5: 100}.get(i, r.randint(61, 100) if i % 2 == 0 else r.randint(0, 58)))\n",
     program(r'''
class Ujian {
public:
    string nama;
    int nilai;

    bool lulus() {
        return nilai >= 60;
    }
};''', r'''    Ujian u;
    cin >> u.nama >> u.nilai;
    if (u.lulus()) {
        cout << u.nama << " LULUS" << endl;
    } else {
        cout << u.nama << " TIDAK LULUS" << endl;
    }''', "string"), wajib=W,
     id=("Lulus atau Tidak", "Metode bisa mengembalikan `bool`: jawaban ya atau tidak tentang objeknya.\n\n"
         "Tulis kelas `Ujian` dengan atribut `public` `string nama` dan `int nilai`, serta metode `bool lulus()` yang mengembalikan `true` bila nilainya **60 atau lebih**.\n\n"
         "Baca nama dan nilai seorang peserta, lalu cetak namanya diikuti `LULUS` atau `TIDAK LULUS` menurut hasil `lulus()`.\n\nContoh: `Rina 75` → `Rina LULUS`; `Tono 59` → `Tono TIDAK LULUS`." + W_ID,
         "Satu baris: nama (satu kata) dan nilai.", "Satu baris: nama, lalu `LULUS` atau `TIDAK LULUS`.", "0 ≤ nilai ≤ 100"),
     en=("Pass or Fail", "A method can return `bool`: a yes-or-no answer about its object.\n\n"
         "Write a class `Ujian` (exam) with the `public` attributes `string nama` (name) and `int nilai` (mark), and a method `bool lulus()` that returns `true` when the mark is **60 or more**.\n\n"
         "Read the name and the mark of one participant, then print the name followed by `LULUS` (passed) or `TIDAK LULUS` (not passed) according to `lulus()`.\n\nExamples: `Rina 75` → `Rina LULUS`; `Tono 59` → `Tono TIDAK LULUS`." + W_EN,
         "One line: the name (one word) and the mark.", "One line: the name, then `LULUS` or `TIDAK LULUS`.", "0 ≤ nilai ≤ 100"),
     ar=("ناجح أم لا", "يستطيع التابع أن يُرجع `bool`: جوابًا بنعم أو لا عن كائنه.\n\n"
         "اكتب الصنف `Ujian` (امتحان) وله الخاصيتان العامتان `string nama` (الاسم) و `int nilai` (الدرجة)، والتابع `bool lulus()` الذي يُرجع `true` إذا كانت الدرجة **60 أو أكثر**.\n\n"
         "اقرأ اسم مشارك ودرجته ثم اطبع الاسم تليه `LULUS` (ناجح) أو `TIDAK LULUS` (غير ناجح) بحسب ناتج `lulus()`.\n\nأمثلة: `Rina 75` ← `Rina LULUS`؛ `Tono 59` ← `Tono TIDAK LULUS`." + W_AR,
         "سطر واحد: الاسم (كلمة واحدة) والدرجة.", "سطر واحد: الاسم ثم `LULUS` أو `TIDAK LULUS`.", "0 ≤ nilai ≤ 100"))

soal("dua-dompet", "mudah_sekali", "trimmed",
     "b = 100 if i < 2 else 100000\na = r.randint(1, b)\nx = a if i == 2 else 0 if i == 3 else r.randint(0, a)\nprint(a, r.randint(0, b), x)\n",
     program(r'''
class Dompet {
public:
    int uang;

    void masuk(int x) {
        uang += x;
    }

    void keluar(int x) {
        uang -= x;
    }
};''', r'''    Dompet a, b;
    int x;
    cin >> a.uang >> b.uang >> x;
    a.keluar(x);
    b.masuk(x);
    cout << "Dompet 1: " << a.uang << endl;
    cout << "Dompet 2: " << b.uang << endl;'''), wajib=W,
     id=("Dua Dompet", "Ani dan Beni masing-masing punya dompet. Ani memberi sejumlah uang kepada Beni.\n\n"
         "Tulis kelas `Dompet` dengan atribut `public` `int uang` serta metode `void masuk(int x)` (uang bertambah x) dan `void keluar(int x)` (uang berkurang x). Buat dua objek dompet. Pemberian uang dilakukan dengan memanggil `keluar` pada dompet pertama dan `masuk` pada dompet kedua.\n\n"
         "Untuk masukan `50 20 15` (isi dompet pertama, isi dompet kedua, uang yang diberikan) keluarannya:\n\n```\nDompet 1: 35\nDompet 2: 35\n```" + W_ID,
         "Satu baris: isi dompet pertama, isi dompet kedua, dan x, uang yang diberikan dompet pertama kepada dompet kedua.", "Dua baris: `Dompet 1: ` dan `Dompet 2: `, masing-masing diikuti isinya sesudah pemberian.", "0 ≤ isi tiap dompet ≤ 100000; 0 ≤ x ≤ isi dompet pertama."),
     en=("Two Wallets", "Ani and Beni each have a wallet. Ani gives some money to Beni.\n\n"
         "Write a class `Dompet` (wallet) with the `public` attribute `int uang` (money) and the methods `void masuk(int x)` (the money grows by x) and `void keluar(int x)` (the money shrinks by x). Create two wallet objects. The gift is made by calling `keluar` on the first wallet and `masuk` on the second.\n\n"
         "For the input `50 20 15` (first wallet, second wallet, amount given) the output is:\n\n```\nDompet 1: 35\nDompet 2: 35\n```" + W_EN,
         "One line: the content of the first wallet, the content of the second wallet, and x, the amount the first wallet gives to the second.", "Two lines: `Dompet 1: ` and `Dompet 2: `, each followed by its content after the gift.", "0 ≤ content of each wallet ≤ 100000; 0 ≤ x ≤ content of the first wallet."),
     ar=("محفظتان", "لكل من آني وبيني محفظة. تعطي آني مبلغًا من المال لبيني.\n\n"
         "اكتب الصنف `Dompet` (محفظة) وله الخاصية العامة `int uang` (المال) والتابعان `void masuk(int x)` (يزيد المال بمقدار x) و `void keluar(int x)` (ينقص المال بمقدار x). أنشئ كائنين من المحفظة. يتم الإعطاء باستدعاء `keluar` على المحفظة الأولى و `masuk` على الثانية.\n\n"
         "للمدخل `50 20 15` (المحفظة الأولى، المحفظة الثانية، المبلغ المعطى) يكون المخرج:\n\n```\nDompet 1: 35\nDompet 2: 35\n```" + W_AR,
         "سطر واحد: ما في المحفظة الأولى، وما في المحفظة الثانية، و x وهو المبلغ الذي تعطيه الأولى للثانية.", "سطران: `Dompet 1: ` و `Dompet 2: ` يلي كلًّا منهما ما فيها بعد الإعطاء.", "0 ≤ ما في كل محفظة ≤ 100000؛ 0 ≤ x ≤ ما في المحفظة الأولى."))

# ================================= MUDAH (8) =================================

soal("setter-umur", "mudah", "trimmed",
     "n = 4 if i < 2 else r.randint(3, 10)\nnilai = [r.choice([r.randint(0, 120), r.randint(0, 120), r.randint(-50, -1), r.randint(121, 200)]) for _ in range(n)]\n"
     "if i == 2:\n    nilai = [0, 121, 120, -1] + nilai[:2]\nprint(r.randint(0, 120))\nprint(len(nilai))\nfor v in nilai:\n    print(v)\n",
     program(r'''
class Orang {
private:
    int umur;

public:
    void setUmur(int u) {
        if (u >= 0 && u <= 120) {
            umur = u;
        }
    }

    int getUmur() const {
        return umur;
    }
};''', r'''    Orang o;
    int awal, n;
    cin >> awal >> n;
    o.setUmur(awal);
    for (int i = 0; i < n; i++) {
        int u;
        cin >> u;
        o.setUmur(u);
        cout << o.getUmur() << endl;
    }'''), wajib=W,
     id=("Umur yang Dijaga", "Atribut `public` bisa diisi apa saja dari luar, termasuk nilai yang tidak masuk akal seperti umur −4. Atribut **`private`** hanya bisa disentuh oleh metode kelasnya sendiri, sehingga kelas itu bisa **menjaga** datanya.\n\n"
         "Tulis kelas `Orang` dengan atribut `private` `int umur` dan dua metode `public`:\n\n- `void setUmur(int u)` — mengisi umur dengan u **hanya bila 0 ≤ u ≤ 120**; nilai lain diabaikan dan umur lama dipertahankan;\n- `int getUmur() const` — mengembalikan umur.\n\n"
         "Kata `const` di belakang metode berarti metode itu tidak mengubah objeknya.\n\nMula-mula umur diisi dengan nilai awal (selalu sah). Lalu ada n percobaan mengubah umur; sesudah tiap percobaan cetak umur saat itu.\n\n"
         "Contoh: umur awal 20, lalu percobaan 21, −4, 130, 22 → keluarannya 21, 21, 21, 22 (satu per baris)." + W_ID,
         "Baris pertama: umur awal. Baris kedua: n. Lalu n baris, masing-masing satu nilai yang dicoba.", "n baris: umur sesudah tiap percobaan.", "0 ≤ umur awal ≤ 120; 1 ≤ n ≤ 10; nilai yang dicoba antara −50 dan 200."),
     en=("A Guarded Age", "A `public` attribute can be filled with anything from outside, even a senseless value such as an age of −4. A **`private`** attribute can only be touched by the methods of its own class, so the class can **guard** its data.\n\n"
         "Write a class `Orang` (person) with the `private` attribute `int umur` (age) and two `public` methods:\n\n- `void setUmur(int u)` — sets the age to u **only when 0 ≤ u ≤ 120**; any other value is ignored and the old age is kept;\n- `int getUmur() const` — returns the age.\n\n"
         "The word `const` after a method means the method does not change its object.\n\nFirst the age is set to a starting value (always valid). Then there are n attempts to change it; after every attempt print the current age.\n\n"
         "Example: starting age 20, then the attempts 21, −4, 130, 22 → the output is 21, 21, 21, 22 (one per line)." + W_EN,
         "First line: the starting age. Second line: n. Then n lines, each with one attempted value.", "n lines: the age after every attempt.", "0 ≤ starting age ≤ 120; 1 ≤ n ≤ 10; attempted values are between −50 and 200."),
     ar=("عمر محروس", "الخاصية العامة `public` يمكن ملؤها من الخارج بأي شيء، حتى بقيمة لا معنى لها مثل عمر −4. أما الخاصية **الخاصة `private`** فلا تمسّها إلا توابع صنفها، فيستطيع الصنف أن **يحرس** بياناته.\n\n"
         "اكتب الصنف `Orang` (شخص) وله الخاصية الخاصة `int umur` (العمر) وتابعان عامّان:\n\n- `void setUmur(int u)` — يجعل العمر u **فقط إذا كان 0 ≤ u ≤ 120**؛ وأي قيمة أخرى تُهمل ويبقى العمر القديم؛\n- `int getUmur() const` — يُرجع العمر.\n\n"
         "الكلمة `const` بعد التابع تعني أنه لا يغيّر كائنه.\n\nيُملأ العمر أولًا بقيمة ابتدائية (صالحة دائمًا). ثم تجري n محاولة لتغييره؛ اطبع العمر الحالي بعد كل محاولة.\n\n"
         "مثال: العمر الابتدائي 20 ثم المحاولات 21، −4، 130، 22 ← المخرج 21، 21، 21، 22 (كل قيمة في سطر)." + W_AR,
         "السطر الأول: العمر الابتدائي. السطر الثاني: n. ثم n سطرًا في كل منها قيمة محاولة واحدة.", "n سطرًا: العمر بعد كل محاولة.", "0 ≤ العمر الابتدائي ≤ 120؛ 1 ≤ n ≤ 10؛ قيم المحاولات بين −50 و 200."))

soal("rekening-sederhana", "mudah", "trimmed",
     "s = r.randint(1, 20) * 100\nn = 3 if i < 2 else r.randint(2, 10)\nperintah = [(r.choice(['setor', 'tarik', 'tarik']), r.randint(1, 30) * 100) for _ in range(n)]\n"
     "if i == 2:\n    perintah = [('tarik', s), ('tarik', 100), ('setor', 500), ('tarik', 500)]\nif i == 3:\n    perintah = [('setor', r.randint(1, 9) * 100) for _ in range(3)]\n"
     "print(s)\nprint(len(perintah))\nfor p in perintah:\n    print(p[0], p[1])\n",
     program(r'''
class Rekening {
private:
    int saldo;

public:
    void atur(int s) {
        saldo = s;
    }

    void setor(int x) {
        saldo += x;
    }

    bool tarik(int x) {
        if (x > saldo) {
            return false;
        }
        saldo -= x;
        return true;
    }

    int getSaldo() const {
        return saldo;
    }
};''', r'''    Rekening rek;
    int awal, n;
    cin >> awal >> n;
    rek.atur(awal);
    for (int i = 0; i < n; i++) {
        string perintah;
        int x;
        cin >> perintah >> x;
        if (perintah == "setor") {
            rek.setor(x);
        } else if (!rek.tarik(x)) {
            cout << "Gagal" << endl;
        }
    }
    cout << "Saldo: " << rek.getSaldo() << endl;''', "string"), wajib=W,
     id=("Rekening Sederhana", "Saldo sebuah rekening tidak boleh diubah sembarangan. Karena itu saldo dibuat `private` dan hanya berubah lewat metode.\n\n"
         "Tulis kelas `Rekening` dengan atribut `private` `int saldo` dan metode `public`:\n\n- `void atur(int s)` — mengisi saldo awal;\n- `void setor(int x)` — menambah saldo;\n- `bool tarik(int x)` — mengurangi saldo dan mengembalikan `true`; bila x lebih besar daripada saldo, saldo **tidak berubah** dan metode mengembalikan `false`;\n- `int getSaldo() const`.\n\n"
         "Jalankan n perintah `setor x` atau `tarik x`. Untuk setiap penarikan yang gagal cetak `Gagal`. Di akhir cetak saldonya.\n\nContoh masukan:\n\n```\n1000\n3\nsetor 500\ntarik 2000\ntarik 700\n```\n\nKeluarannya:\n\n```\nGagal\nSaldo: 800\n```" + W_ID,
         "Baris pertama: saldo awal. Baris kedua: n. Lalu n baris berisi `setor x` atau `tarik x`.", "Satu baris `Gagal` untuk tiap penarikan yang gagal, lalu baris terakhir `Saldo: ` diikuti saldo akhir.", "0 ≤ saldo awal ≤ 100000; 1 ≤ n ≤ 10; 1 ≤ x ≤ 100000"),
     en=("A Simple Bank Account", "The balance of an account must not be changed carelessly. So the balance is made `private` and changes only through methods.\n\n"
         "Write a class `Rekening` (account) with the `private` attribute `int saldo` (balance) and the `public` methods:\n\n- `void atur(int s)` — sets the starting balance;\n- `void setor(int x)` — deposits x;\n- `bool tarik(int x)` — withdraws x and returns `true`; when x is larger than the balance, the balance **does not change** and the method returns `false`;\n- `int getSaldo() const`.\n\n"
         "Carry out n commands `setor x` or `tarik x`. For every failed withdrawal print `Gagal` (failed). At the end print the balance.\n\nSample input:\n\n```\n1000\n3\nsetor 500\ntarik 2000\ntarik 700\n```\n\nIts output:\n\n```\nGagal\nSaldo: 800\n```" + W_EN,
         "First line: the starting balance. Second line: n. Then n lines holding `setor x` or `tarik x`.", "One line `Gagal` for every failed withdrawal, then a last line `Saldo: ` followed by the final balance.", "0 ≤ starting balance ≤ 100000; 1 ≤ n ≤ 10; 1 ≤ x ≤ 100000"),
     ar=("حساب مصرفي بسيط", "رصيد الحساب لا يجوز تغييره كيفما اتفق. لذلك يُجعل الرصيد `private` ولا يتغير إلا عبر التوابع.\n\n"
         "اكتب الصنف `Rekening` (حساب) وله الخاصية الخاصة `int saldo` (الرصيد) والتوابع العامة:\n\n- `void atur(int s)` — يضع الرصيد الابتدائي؛\n- `void setor(int x)` — يودع x؛\n- `bool tarik(int x)` — يسحب x ويُرجع `true`؛ وإذا كان x أكبر من الرصيد **لا يتغير** الرصيد ويُرجع التابع `false`؛\n- `int getSaldo() const`.\n\n"
         "نفّذ n أمرًا من `setor x` أو `tarik x`. اطبع `Gagal` (فشل) لكل سحب فاشل. وفي النهاية اطبع الرصيد.\n\nمثال للمدخل:\n\n```\n1000\n3\nsetor 500\ntarik 2000\ntarik 700\n```\n\nومخرجه:\n\n```\nGagal\nSaldo: 800\n```" + W_AR,
         "السطر الأول: الرصيد الابتدائي. السطر الثاني: n. ثم n سطرًا فيها `setor x` أو `tarik x`.", "سطر `Gagal` لكل سحب فاشل، ثم سطر أخير `Saldo: ` يليه الرصيد النهائي.", "0 ≤ الرصيد الابتدائي ≤ 100000؛ 1 ≤ n ≤ 10؛ 1 ≤ x ≤ 100000"))

soal("lebih-luas", "mudah", "trimmed",
     "b = 9 if i < 2 else 1000\nk = r.randint(1, 100)\nu = [r.randint(1, b) for _ in range(4)]\nif i == 2:\n    u = [2 * k, 6 * k, 3 * k, 4 * k]\nif i == 3:\n    u = [u[0], u[1], u[0], u[1]]\nif i == 4:\n    u = [u[0], u[1], u[1], u[0]]\nprint(u[0], u[1])\nprint(u[2], u[3])\n",
     program(r'''
class PersegiPanjang {
private:
    int panjang;
    int lebar;

public:
    void atur(int p, int l) {
        panjang = p;
        lebar = l;
    }

    int luas() const {
        return panjang * lebar;
    }

    bool lebihLuasDari(const PersegiPanjang &lain) const {
        return luas() > lain.luas();
    }
};''', r'''    PersegiPanjang a, b;
    int p, l;
    cin >> p >> l;
    a.atur(p, l);
    cin >> p >> l;
    b.atur(p, l);
    if (a.lebihLuasDari(b)) {
        cout << "Pertama" << endl;
    } else if (b.lebihLuasDari(a)) {
        cout << "Kedua" << endl;
    } else {
        cout << "Sama" << endl;
    }'''), wajib=W,
     id=("Mana yang Lebih Luas", "Sebuah metode boleh menerima **objek lain dari kelas yang sama** sebagai parameter, lalu membandingkan dirinya dengan objek itu.\n\n"
         "Tulis kelas `PersegiPanjang` dengan atribut `private` `panjang` dan `lebar`, serta metode `public`:\n\n- `void atur(int p, int l)` — mengisi kedua atribut;\n- `int luas() const`;\n- `bool lebihLuasDari(const PersegiPanjang &lain) const` — `true` bila luas objek ini lebih besar daripada luas `lain`.\n\n"
         "Baca dua persegi panjang. Cetak `Pertama` bila yang pertama lebih luas, `Kedua` bila yang kedua lebih luas, atau `Sama` bila luasnya sama.\n\nContoh: `4 5` dan `3 6` → `Pertama` (20 lawan 18); `2 6` dan `3 4` → `Sama`." + W_ID,
         "Dua baris; tiap baris berisi panjang dan lebar satu persegi panjang.", "Satu kata: `Pertama`, `Kedua` atau `Sama`.", "1 ≤ panjang, lebar ≤ 1000"),
     en=("Which One Is Larger", "A method may take **another object of the same class** as a parameter and compare itself with that object.\n\n"
         "Write a class `PersegiPanjang` (rectangle) with the `private` attributes `panjang` (length) and `lebar` (width), and the `public` methods:\n\n- `void atur(int p, int l)` — fills both attributes;\n- `int luas() const` — the area;\n- `bool lebihLuasDari(const PersegiPanjang &lain) const` — `true` when the area of this object is larger than the area of `lain` (the other one).\n\n"
         "Read two rectangles. Print `Pertama` (first) when the first has the larger area, `Kedua` (second) when the second has, or `Sama` (same) when the areas are equal.\n\nExamples: `4 5` and `3 6` → `Pertama` (20 against 18); `2 6` and `3 4` → `Sama`." + W_EN,
         "Two lines; each holds the length and the width of one rectangle.", "One word: `Pertama`, `Kedua` or `Sama`.", "1 ≤ panjang, lebar ≤ 1000"),
     ar=("أيهما أوسع", "يجوز أن يستقبل التابع **كائنًا آخر من الصنف نفسه** وسيطًا ثم يقارن نفسه به.\n\n"
         "اكتب الصنف `PersegiPanjang` (مستطيل) وله الخاصيتان الخاصتان `panjang` (الطول) و `lebar` (العرض)، والتوابع العامة:\n\n- `void atur(int p, int l)` — يملأ الخاصيتين؛\n- `int luas() const` — المساحة؛\n- `bool lebihLuasDari(const PersegiPanjang &lain) const` — `true` إذا كانت مساحة هذا الكائن أكبر من مساحة `lain` (الآخر).\n\n"
         "اقرأ مستطيلين. اطبع `Pertama` (الأول) إذا كان الأول أوسع، أو `Kedua` (الثاني) إذا كان الثاني أوسع، أو `Sama` (سواء) إذا تساوت المساحتان.\n\nأمثلة: `4 5` و `3 6` ← `Pertama` (20 مقابل 18)؛ `2 6` و `3 4` ← `Sama`." + W_AR,
         "سطران؛ في كل سطر طول مستطيل وعرضه.", "كلمة واحدة: `Pertama` أو `Kedua` أو `Sama`.", "1 ≤ panjang, lebar ≤ 1000"))

soal("jarak-dua-titik", "mudah", "trimmed",
     "b = 9 if i < 2 else 1000\nu = [r.randint(-b, b) for _ in range(4)]\nif i == 2:\n    u = [u[0], u[1], u[0], u[1]]\nif i == 3:\n    u = [-1000, -1000, 1000, 1000]\nprint(u[0], u[1])\nprint(u[2], u[3])\n",
     program(r'''
class Titik {
private:
    int x;
    int y;

public:
    void atur(int xBaru, int yBaru) {
        x = xBaru;
        y = yBaru;
    }

    int jarakKe(const Titik &lain) const {
        return abs(x - lain.x) + abs(y - lain.y);
    }
};''', r'''    Titik a, b;
    int x, y;
    cin >> x >> y;
    a.atur(x, y);
    cin >> x >> y;
    b.atur(x, y);
    cout << a.jarakKe(b) << endl;''', "cstdlib"), wajib=W,
     id=("Jarak Dua Titik", "Di kota yang jalannya berpetak-petak, jarak dari satu titik ke titik lain dihitung dengan berjalan mendatar lalu tegak: |x₁ − x₂| + |y₁ − y₂|.\n\n"
         "Tulis kelas `Titik` dengan atribut `private` `x` dan `y`, serta metode `public`:\n\n- `void atur(int xBaru, int yBaru)`;\n- `int jarakKe(const Titik &lain) const` — jarak dari titik ini ke titik `lain` menurut rumus di atas.\n\n"
         "Di dalam `jarakKe`, atribut privat `lain.x` dan `lain.y` boleh dibaca, karena `lain` adalah objek dari kelas yang sama.\n\nBaca dua titik dan cetak jaraknya. Untuk titik `1 2` dan `4 -2` jawabannya 3 + 4 = 7." + W_ID,
         "Dua baris; tiap baris berisi x dan y satu titik.", "Satu bilangan bulat: jarak kedua titik.", "Semua koordinat antara −1000 dan 1000."),
     en=("Distance Between Two Points", "In a city whose streets form a grid, the distance from one point to another is walked horizontally and then vertically: |x₁ − x₂| + |y₁ − y₂|.\n\n"
         "Write a class `Titik` (point) with the `private` attributes `x` and `y`, and the `public` methods:\n\n- `void atur(int xBaru, int yBaru)` — sets the point;\n- `int jarakKe(const Titik &lain) const` — the distance from this point to the point `lain` (the other one) by the formula above.\n\n"
         "Inside `jarakKe` the private attributes `lain.x` and `lain.y` may be read, because `lain` is an object of the same class.\n\nRead two points and print their distance. For the points `1 2` and `4 -2` the answer is 3 + 4 = 7." + W_EN,
         "Two lines; each holds the x and y of one point.", "One integer: the distance between the two points.", "All coordinates are between −1000 and 1000."),
     ar=("المسافة بين نقطتين", "في مدينة شوارعها شبكة مربعات تُقطع المسافة من نقطة إلى أخرى أفقيًا ثم رأسيًا: |x₁ − x₂| + |y₁ − y₂|.\n\n"
         "اكتب الصنف `Titik` (نقطة) وله الخاصيتان الخاصتان `x` و `y`، والتابعان العامّان:\n\n- `void atur(int xBaru, int yBaru)` — يحدد النقطة؛\n- `int jarakKe(const Titik &lain) const` — المسافة من هذه النقطة إلى النقطة `lain` (الأخرى) بالصيغة أعلاه.\n\n"
         "داخل `jarakKe` يجوز قراءة الخاصيتين الخاصتين `lain.x` و `lain.y` لأن `lain` كائن من الصنف نفسه.\n\nاقرأ نقطتين واطبع المسافة بينهما. للنقطتين `1 2` و `4 -2` الجواب 3 + 4 = 7." + W_AR,
         "سطران؛ في كل سطر x و y لنقطة واحدة.", "عدد صحيح واحد: المسافة بين النقطتين.", "كل الإحداثيات بين −1000 و 1000."))

soal("jam-maju", "mudah", "trimmed",
     "j, m, t = r.randint(0, 23), r.randint(0, 59), r.randint(1, 90) if i < 2 else r.randint(0, 10000)\nif i == 2:\n    j, m, t = 23, 59, 1\nif i == 3:\n    t = 0\nif i == 4:\n    t = 1440 * r.randint(1, 6)\nif i == 5:\n    j, t = 23, r.randint(60, 200)\nprint(j, m, t)\n",
     program(r'''
class Jam {
private:
    int jam;
    int menit;

public:
    void atur(int j, int m) {
        jam = j;
        menit = m;
    }

    void maju(int t) {
        int total = jam * 60 + menit + t;
        jam = total / 60 % 24;
        menit = total % 60;
    }

    void tampil() const {
        cout << setfill('0') << setw(2) << jam << ":" << setw(2) << menit << endl;
    }
};''', r'''    Jam jam;
    int j, m, t;
    cin >> j >> m >> t;
    jam.atur(j, m);
    jam.maju(t);
    jam.tampil();''', "iomanip"), wajib=W,
     id=("Jam yang Maju", "Tulis kelas `Jam` yang menyimpan waktu sebagai jam (0–23) dan menit (0–59) di atribut `private`, dengan metode `public`:\n\n"
         "- `void atur(int j, int m)` — mengisi waktu;\n- `void maju(int t)` — memajukan waktu sebanyak t menit; sesudah 23:59 jam kembali ke 00:00;\n- `void tampil() const` — mencetak waktu dalam bentuk `JJ:MM`, selalu dua angka.\n\n"
         "Baca waktu awal dan t, majukan jamnya, lalu tampilkan.\n\nContoh: `9 5 30` → `09:35`; `23 50 20` → `00:10`." + W_ID,
         "Satu baris: jam, menit, dan t.", "Satu baris: waktu sesudah dimajukan, berbentuk `JJ:MM`.", "0 ≤ jam ≤ 23; 0 ≤ menit ≤ 59; 0 ≤ t ≤ 10000"),
     en=("A Clock That Moves Forward", "Write a class `Jam` (clock) that stores a time as hours (0–23) and minutes (0–59) in `private` attributes `jam` and `menit`, with the `public` methods:\n\n"
         "- `void atur(int j, int m)` — sets the time;\n- `void maju(int t)` — moves the time forward by t minutes; after 23:59 the clock returns to 00:00;\n- `void tampil() const` — prints the time as `HH:MM`, always two digits each.\n\n"
         "Read the starting time and t, move the clock forward, then show it.\n\nExamples: `9 5 30` → `09:35`; `23 50 20` → `00:10`." + W_EN,
         "One line: the hours, the minutes, and t.", "One line: the time after moving forward, in the form `HH:MM`.", "0 ≤ hours ≤ 23; 0 ≤ minutes ≤ 59; 0 ≤ t ≤ 10000"),
     ar=("ساعة تتقدم", "اكتب الصنف `Jam` (ساعة) الذي يخزّن الوقت ساعاتٍ (0–23) ودقائق (0–59) في الخاصيتين الخاصتين `jam` و `menit`، وله التوابع العامة:\n\n"
         "- `void atur(int j, int m)` — يضبط الوقت؛\n- `void maju(int t)` — يقدّم الوقت t دقيقة؛ وبعد 23:59 تعود الساعة إلى 00:00؛\n- `void tampil() const` — يطبع الوقت بالصيغة `HH:MM`، برقمين دائمًا لكل جزء.\n\n"
         "اقرأ الوقت الابتدائي و t، وقدّم الساعة ثم اعرضها.\n\nأمثلة: `9 5 30` ← `09:35`؛ `23 50 20` ← `00:10`." + W_AR,
         "سطر واحد: الساعات والدقائق و t.", "سطر واحد: الوقت بعد التقديم بالصيغة `HH:MM`.", "0 ≤ الساعات ≤ 23؛ 0 ≤ الدقائق ≤ 59؛ 0 ≤ t ≤ 10000"))

soal("nilai-huruf", "mudah", "trimmed",
     NAMA + "v = {2: [80, 80, 80], 3: [79, 80, 80], 4: [60, 60, 59], 5: [70, 70, 70], 6: [100, 100, 100], 7: [0, 0, 0]}.get(i, [r.randint(40, 100) for _ in range(3)])\nprint(nama[r.randint(0, 19)], v[0], v[1], v[2])\n",
     program(r'''
class Mahasiswa {
private:
    string nama;
    int tugas;
    int uts;
    int uas;

public:
    void atur(string n, int a, int b, int c) {
        nama = n;
        tugas = a;
        uts = b;
        uas = c;
    }

    string getNama() const {
        return nama;
    }

    int rata() const {
        return (tugas + uts + uas) / 3;
    }

    char huruf() const {
        int x = rata();
        if (x >= 80) {
            return 'A';
        }
        if (x >= 70) {
            return 'B';
        }
        if (x >= 60) {
            return 'C';
        }
        return 'D';
    }
};''', r'''    Mahasiswa m;
    string nama;
    int a, b, c;
    cin >> nama >> a >> b >> c;
    m.atur(nama, a, b, c);
    cout << m.getNama() << " " << m.rata() << " " << m.huruf() << endl;''', "string"), wajib=W,
     id=("Nilai Huruf", "Tulis kelas `Mahasiswa` dengan atribut `private` `nama`, `tugas`, `uts` dan `uas`, serta metode `public`:\n\n"
         "- `void atur(string n, int a, int b, int c)` — mengisi nama dan ketiga nilai;\n- `string getNama() const`;\n- `int rata() const` — rata-rata ketiga nilai, **dibulatkan ke bawah** (pembagian bilangan bulat);\n- `char huruf() const` — `A` bila rata-rata 80 atau lebih, `B` bila 70 atau lebih, `C` bila 60 atau lebih, selain itu `D`. Metode ini memanggil `rata()`.\n\n"
         "Baca satu mahasiswa, lalu cetak nama, rata-rata dan nilai hurufnya.\n\nContoh: `Rina 80 75 90` → `Rina 81 A`; `Tono 60 60 59` → `Tono 59 D`." + W_ID,
         "Satu baris: nama (satu kata), nilai tugas, nilai UTS, nilai UAS.", "Satu baris: nama, rata-rata, dan nilai huruf, dipisah satu spasi.", "0 ≤ tiap nilai ≤ 100"),
     en=("Letter Grade", "Write a class `Mahasiswa` (student) with the `private` attributes `nama` (name), `tugas` (assignment mark), `uts` (mid-term mark) and `uas` (final mark), and the `public` methods:\n\n"
         "- `void atur(string n, int a, int b, int c)` — fills the name and the three marks;\n- `string getNama() const`;\n- `int rata() const` — the average of the three marks, **rounded down** (integer division);\n- `char huruf() const` — `A` when the average is 80 or more, `B` when 70 or more, `C` when 60 or more, otherwise `D`. This method calls `rata()`.\n\n"
         "Read one student, then print the name, the average and the letter grade.\n\nExamples: `Rina 80 75 90` → `Rina 81 A`; `Tono 60 60 59` → `Tono 59 D`." + W_EN,
         "One line: the name (one word), the assignment mark, the mid-term mark, the final mark.", "One line: the name, the average and the letter grade, separated by single spaces.", "0 ≤ each mark ≤ 100"),
     ar=("الدرجة الحرفية", "اكتب الصنف `Mahasiswa` (طالب) وله الخصائص الخاصة `nama` (الاسم) و `tugas` (درجة الواجب) و `uts` (درجة منتصف الفصل) و `uas` (درجة نهاية الفصل)، والتوابع العامة:\n\n"
         "- `void atur(string n, int a, int b, int c)` — يملأ الاسم والدرجات الثلاث؛\n- `string getNama() const`؛\n- `int rata() const` — متوسط الدرجات الثلاث **مقرَّبًا إلى الأسفل** (قسمة صحيحة)؛\n- `char huruf() const` — `A` إذا كان المتوسط 80 أو أكثر، و `B` إذا كان 70 أو أكثر، و `C` إذا كان 60 أو أكثر، وإلا `D`. هذا التابع يستدعي `rata()`.\n\n"
         "اقرأ طالبًا واحدًا ثم اطبع اسمه ومتوسطه ودرجته الحرفية.\n\nأمثلة: `Rina 80 75 90` ← `Rina 81 A`؛ `Tono 60 60 59` ← `Tono 59 D`." + W_AR,
         "سطر واحد: الاسم (كلمة واحدة) ثم درجة الواجب ودرجة منتصف الفصل ودرجة نهاية الفصل.", "سطر واحد: الاسم والمتوسط والدرجة الحرفية تفصل بينها مسافة واحدة.", "0 ≤ كل درجة ≤ 100"))

soal("laporan-kotak", "mudah", "trimmed",
     "b = 9 if i < 2 else 100\nn = 2 if i < 2 else r.randint(1, 5)\nprint(n)\nfor _ in range(n):\n    print(r.randint(1, b), r.randint(1, b), r.randint(1, b))\n",
     program(r'''
class Kotak {
private:
    int panjang;
    int lebar;
    int tinggi;

public:
    void atur(int p, int l, int t) {
        panjang = p;
        lebar = l;
        tinggi = t;
    }

    int volume() const {
        return panjang * lebar * tinggi;
    }

    int luasPermukaan() const {
        return 2 * (panjang * lebar + panjang * tinggi + lebar * tinggi);
    }
};

void laporan(const Kotak &k) {
    cout << "Volume: " << k.volume() << ", luas permukaan: " << k.luasPermukaan() << endl;
}''', r'''    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int p, l, t;
        cin >> p >> l >> t;
        Kotak k;
        k.atur(p, l, t);
        laporan(k);
    }'''), wajib=W,
     id=("Laporan Kotak", "Objek bisa dikirim ke **fungsi biasa** (fungsi di luar kelas) seperti nilai lain. Fungsi itu hanya dapat memakai bagian `public` objeknya.\n\n"
         "Tulis kelas `Kotak` dengan atribut `private` `panjang`, `lebar`, `tinggi`, serta metode `public` `void atur(int p, int l, int t)`, `int volume() const` dan `int luasPermukaan() const`. Luas permukaan kotak adalah 2 × (p × l + p × t + l × t).\n\n"
         "Lalu tulis fungsi biasa `void laporan(const Kotak &k)` yang mencetak satu baris tentang kotak itu. Panggil fungsi itu untuk setiap kotak di masukan.\n\n"
         "Untuk kotak `1 2 3` barisnya `Volume: 6, luas permukaan: 22`." + W_ID,
         "Baris pertama: n. Lalu n baris, masing-masing berisi panjang, lebar dan tinggi satu kotak.", "n baris: `Volume: <v>, luas permukaan: <s>` untuk tiap kotak.", "1 ≤ n ≤ 5; 1 ≤ tiap ukuran ≤ 100"),
     en=("Box Report", "An object can be passed to an **ordinary function** (a function outside the class) like any other value. That function can use only the `public` part of the object.\n\n"
         "Write a class `Kotak` (box) with the `private` attributes `panjang` (length), `lebar` (width), `tinggi` (height), and the `public` methods `void atur(int p, int l, int t)`, `int volume() const` and `int luasPermukaan() const`. The surface area of a box is 2 × (p × l + p × t + l × t).\n\n"
         "Then write an ordinary function `void laporan(const Kotak &k)` that prints one line about the box. Call it for every box in the input.\n\n"
         "For the box `1 2 3` the line is `Volume: 6, luas permukaan: 22` (luas permukaan = surface area)." + W_EN,
         "First line: n. Then n lines, each with the length, width and height of one box.", "n lines: `Volume: <v>, luas permukaan: <s>` for every box.", "1 ≤ n ≤ 5; 1 ≤ each size ≤ 100"),
     ar=("تقرير الصندوق", "يمكن تمرير الكائن إلى **دالة عادية** (دالة خارج الصنف) مثل أي قيمة أخرى. ولا تستطيع تلك الدالة أن تستعمل إلا الجزء العام `public` من الكائن.\n\n"
         "اكتب الصنف `Kotak` (صندوق) وله الخصائص الخاصة `panjang` (الطول) و `lebar` (العرض) و `tinggi` (الارتفاع)، والتوابع العامة `void atur(int p, int l, int t)` و `int volume() const` و `int luasPermukaan() const`. مساحة سطح الصندوق هي 2 × (p × l + p × t + l × t).\n\n"
         "ثم اكتب دالة عادية `void laporan(const Kotak &k)` تطبع سطرًا واحدًا عن الصندوق. استدعِها لكل صندوق في المدخل.\n\n"
         "للصندوق `1 2 3` يكون السطر `Volume: 6, luas permukaan: 22` (luas permukaan = مساحة السطح)." + W_AR,
         "السطر الأول: n. ثم n سطرًا في كل منها طول صندوق وعرضه وارتفاعه.", "n سطرًا: `Volume: <v>, luas permukaan: <s>` لكل صندوق.", "1 ≤ n ≤ 5؛ 1 ≤ كل قياس ≤ 100"))

soal("skor-dua-tim", "mudah", "trimmed",
     NAMA + "a, b = r.sample(nama, 2)\nn = 4 if i < 2 else r.randint(1, 20)\nkejadian = [(r.choice([a, b]), r.randint(1, 3)) for _ in range(n)]\nif i == 2:\n    p = r.randint(1, 3)\n    kejadian = [(a, p), (b, 3), (b, p), (a, 3)]\nif i == 3:\n    kejadian = [(b, r.randint(1, 3)) for _ in range(3)]\n"
     "print(a, b)\nprint(len(kejadian))\nfor k in kejadian:\n    print(k[0], k[1])\n",
     program(r'''
class Tim {
private:
    string nama;
    int skor;

public:
    void atur(string n) {
        nama = n;
        skor = 0;
    }

    void tambah(int poin) {
        skor += poin;
    }

    string getNama() const {
        return nama;
    }

    int getSkor() const {
        return skor;
    }
};''', r'''    Tim a, b;
    string namaA, namaB;
    int n;
    cin >> namaA >> namaB >> n;
    a.atur(namaA);
    b.atur(namaB);
    for (int i = 0; i < n; i++) {
        string siapa;
        int poin;
        cin >> siapa >> poin;
        if (siapa == a.getNama()) {
            a.tambah(poin);
        } else {
            b.tambah(poin);
        }
    }
    cout << a.getNama() << " " << a.getSkor() << endl;
    cout << b.getNama() << " " << b.getSkor() << endl;
    if (a.getSkor() > b.getSkor()) {
        cout << "Pemenang: " << a.getNama() << endl;
    } else if (b.getSkor() > a.getSkor()) {
        cout << "Pemenang: " << b.getNama() << endl;
    } else {
        cout << "Seri" << endl;
    }''', "string"), wajib=W,
     id=("Skor Dua Tim", "Dua tim basket bertanding. Setiap kali sebuah tim mencetak angka, papan skor mencatat nama tim dan poinnya (1, 2 atau 3).\n\n"
         "Tulis kelas `Tim` dengan atribut `private` `nama` dan `skor`, serta metode `public`:\n\n- `void atur(string n)` — mengisi nama dan menjadikan skor 0;\n- `void tambah(int poin)`;\n- `string getNama() const` dan `int getSkor() const`.\n\n"
         "Buat dua objek tim, proses semua catatan, lalu cetak nama dan skor kedua tim (urut seperti di masukan) dan pemenangnya. Bila skornya sama, cetak `Seri`.\n\nContoh masukan:\n\n```\nElang Macan\n4\nElang 2\nMacan 3\nElang 2\nElang 1\n```\n\nKeluarannya:\n\n```\nElang 5\nMacan 3\nPemenang: Elang\n```" + W_ID,
         "Baris pertama: nama kedua tim (masing-masing satu kata, berbeda). Baris kedua: n. Lalu n baris berisi nama tim dan poinnya.", "Tiga baris: nama dan skor tim pertama, nama dan skor tim kedua, lalu `Pemenang: <nama>` atau `Seri`.", "1 ≤ n ≤ 20; tiap poin 1, 2 atau 3."),
     en=("Score of Two Teams", "Two basketball teams play. Every time a team scores, the scoreboard records the team's name and the points (1, 2 or 3).\n\n"
         "Write a class `Tim` (team) with the `private` attributes `nama` (name) and `skor` (score), and the `public` methods:\n\n- `void atur(string n)` — sets the name and makes the score 0;\n- `void tambah(int poin)` — adds points;\n- `string getNama() const` and `int getSkor() const`.\n\n"
         "Create two team objects, process all records, then print the name and score of both teams (in input order) and the winner (`Pemenang`). When the scores are equal, print `Seri` (a draw).\n\nSample input:\n\n```\nElang Macan\n4\nElang 2\nMacan 3\nElang 2\nElang 1\n```\n\nIts output:\n\n```\nElang 5\nMacan 3\nPemenang: Elang\n```" + W_EN,
         "First line: the names of the two teams (one word each, different). Second line: n. Then n lines with a team name and its points.", "Three lines: the name and score of the first team, the name and score of the second team, then `Pemenang: <name>` or `Seri`.", "1 ≤ n ≤ 20; each score is 1, 2 or 3 points."),
     ar=("نتيجة فريقين", "يتبارى فريقا كرة سلة. كلما سجّل فريق نقاطًا دوّنت لوحة النتائج اسم الفريق ونقاطه (1 أو 2 أو 3).\n\n"
         "اكتب الصنف `Tim` (فريق) وله الخاصيتان الخاصتان `nama` (الاسم) و `skor` (النتيجة)، والتوابع العامة:\n\n- `void atur(string n)` — يضع الاسم ويجعل النتيجة 0؛\n- `void tambah(int poin)` — يضيف نقاطًا؛\n- `string getNama() const` و `int getSkor() const`.\n\n"
         "أنشئ كائنين للفريقين وعالج كل التدوينات، ثم اطبع اسم كل فريق ونتيجته (بترتيب المدخل) والفائز (`Pemenang`). إذا تساوت النتيجتان فاطبع `Seri` (تعادل).\n\nمثال للمدخل:\n\n```\nElang Macan\n4\nElang 2\nMacan 3\nElang 2\nElang 1\n```\n\nومخرجه:\n\n```\nElang 5\nMacan 3\nPemenang: Elang\n```" + W_AR,
         "السطر الأول: اسما الفريقين (كل اسم كلمة واحدة، وهما مختلفان). السطر الثاني: n. ثم n سطرًا فيها اسم فريق ونقاطه.", "ثلاثة أسطر: اسم الفريق الأول ونتيجته، اسم الفريق الثاني ونتيجته، ثم `Pemenang: <الاسم>` أو `Seri`.", "1 ≤ n ≤ 20؛ كل تسجيل 1 أو 2 أو 3 نقاط."))

# ============================== MUDAH SEDANG (6) ==============================

soal("tangki-bensin", "mudah_sedang", "trimmed",
     "kap = r.randint(3, 8) * 10\nn = 4 if i < 2 else r.randint(3, 12)\nperintah = [('isi', r.randint(1, 40)) if r.randint(0, 2) == 0 else ('jalan', r.randint(1, 30) * 10) for _ in range(n)]\n"
     "if i == 2:\n    perintah = [('isi', 100), ('isi', 5), ('jalan', kap * 10), ('jalan', 10)]\nprint(kap, r.randint(0, kap))\nprint(len(perintah))\nfor p in perintah:\n    print(p[0], p[1])\n",
     program(r'''
class Mobil {
private:
    int kapasitas;
    int bensin;

public:
    void atur(int k, int b) {
        kapasitas = k;
        bensin = b;
    }

    int isiBensin(int liter) {
        int masuk = liter;
        if (bensin + masuk > kapasitas) {
            masuk = kapasitas - bensin;
        }
        bensin += masuk;
        return masuk;
    }

    bool jalan(int km) {
        int perlu = km / 10;
        if (perlu > bensin) {
            return false;
        }
        bensin -= perlu;
        return true;
    }

    int getBensin() const {
        return bensin;
    }
};''', r'''    Mobil mobil;
    int k, b, n;
    cin >> k >> b >> n;
    mobil.atur(k, b);
    int jarak = 0;
    for (int i = 0; i < n; i++) {
        string perintah;
        int x;
        cin >> perintah >> x;
        if (perintah == "isi") {
            cout << "Masuk " << mobil.isiBensin(x) << " liter" << endl;
        } else if (mobil.jalan(x)) {
            jarak += x;
            cout << "Jalan " << x << " km" << endl;
        } else {
            cout << "Bensin kurang" << endl;
        }
    }
    cout << "Sisa: " << mobil.getBensin() << " liter" << endl;
    cout << "Jarak: " << jarak << " km" << endl;''', "string"), wajib=W,
     id=("Tangki Bensin", "Sebuah mobil menghabiskan **1 liter bensin tiap 10 km**. Tangkinya punya kapasitas tertentu.\n\n"
         "Tulis kelas `Mobil` dengan atribut `private` `kapasitas` dan `bensin` (keduanya dalam liter), serta metode `public`:\n\n"
         "- `void atur(int k, int b)` — mengisi kapasitas dan bensin awal;\n- `int isiBensin(int liter)` — mengisi tangki, tetapi tidak melebihi kapasitas; mengembalikan banyak liter yang **benar-benar masuk**;\n"
         "- `bool jalan(int km)` — bila bensin cukup untuk jarak itu, bensin berkurang dan metode mengembalikan `true`; bila tidak cukup, mobil tidak berangkat sama sekali, bensin tidak berubah, dan metode mengembalikan `false`;\n- `int getBensin() const`.\n\n"
         "Jalankan n perintah. Untuk `isi x` cetak `Masuk <y> liter` (y = yang benar-benar masuk). Untuk `jalan k` cetak `Jalan <k> km` atau `Bensin kurang`. Di akhir cetak sisa bensin dan total jarak yang ditempuh; total jarak dihitung oleh program di `main`.\n\n"
         "Contoh masukan:\n\n```\n40 10\n4\njalan 150\nisi 50\njalan 150\njalan 300\n```\n\nKeluarannya:\n\n```\nBensin kurang\nMasuk 30 liter\nJalan 150 km\nBensin kurang\nSisa: 25 liter\nJarak: 150 km\n```" + W_ID,
         "Baris pertama: kapasitas tangki dan bensin awal. Baris kedua: n. Lalu n baris berisi `isi x` (x liter) atau `jalan k` (k km).", "Satu baris untuk tiap perintah, lalu `Sisa: <bensin> liter` dan `Jarak: <total> km`.", "10 ≤ kapasitas ≤ 100; 0 ≤ bensin awal ≤ kapasitas; 1 ≤ n ≤ 12; 1 ≤ x ≤ 100; k kelipatan 10, 10 ≤ k ≤ 1000."),
     en=("Fuel Tank", "A car uses **1 litre of fuel per 10 km**. Its tank has a certain capacity.\n\n"
         "Write a class `Mobil` (car) with the `private` attributes `kapasitas` (capacity) and `bensin` (fuel), both in litres, and the `public` methods:\n\n"
         "- `void atur(int k, int b)` — sets the capacity and the starting fuel;\n- `int isiBensin(int liter)` — fills the tank, but never beyond its capacity; returns how many litres **actually went in**;\n"
         "- `bool jalan(int km)` — when there is enough fuel for that distance, the fuel decreases and the method returns `true`; when there is not, the car does not leave at all, the fuel is unchanged, and the method returns `false`;\n- `int getBensin() const`.\n\n"
         "Carry out n commands. For `isi x` (fill) print `Masuk <y> liter` (y = what actually went in). For `jalan k` (drive) print `Jalan <k> km` or `Bensin kurang` (not enough fuel). At the end print the remaining fuel (`Sisa`) and the total distance driven (`Jarak`); the total distance is counted by the program in `main`.\n\n"
         "Sample input:\n\n```\n40 10\n4\njalan 150\nisi 50\njalan 150\njalan 300\n```\n\nIts output:\n\n```\nBensin kurang\nMasuk 30 liter\nJalan 150 km\nBensin kurang\nSisa: 25 liter\nJarak: 150 km\n```" + W_EN,
         "First line: the tank capacity and the starting fuel. Second line: n. Then n lines holding `isi x` (x litres) or `jalan k` (k km).", "One line per command, then `Sisa: <fuel> liter` and `Jarak: <total> km`.", "10 ≤ capacity ≤ 100; 0 ≤ starting fuel ≤ capacity; 1 ≤ n ≤ 12; 1 ≤ x ≤ 100; k is a multiple of 10, 10 ≤ k ≤ 1000."),
     ar=("خزان الوقود", "تستهلك سيارة **لترًا واحدًا من الوقود لكل 10 كم**. ولخزانها سعة محددة.\n\n"
         "اكتب الصنف `Mobil` (سيارة) وله الخاصيتان الخاصتان `kapasitas` (السعة) و `bensin` (الوقود) باللتر، والتوابع العامة:\n\n"
         "- `void atur(int k, int b)` — يضع السعة والوقود الابتدائي؛\n- `int isiBensin(int liter)` — يملأ الخزان دون تجاوز سعته؛ ويُرجع عدد اللترات التي **دخلت فعلًا**؛\n"
         "- `bool jalan(int km)` — إذا كفى الوقود لتلك المسافة نقص الوقود وأرجع التابع `true`؛ وإن لم يكفِ لم تتحرك السيارة إطلاقًا وبقي الوقود كما هو وأرجع التابع `false`؛\n- `int getBensin() const`.\n\n"
         "نفّذ n أمرًا. للأمر `isi x` (تعبئة) اطبع `Masuk <y> liter` (y = ما دخل فعلًا). وللأمر `jalan k` (سير) اطبع `Jalan <k> km` أو `Bensin kurang` (الوقود لا يكفي). وفي النهاية اطبع الوقود المتبقي (`Sisa`) ومجموع المسافة المقطوعة (`Jarak`)؛ ومجموع المسافة يحسبه البرنامج في `main`.\n\n"
         "مثال للمدخل:\n\n```\n40 10\n4\njalan 150\nisi 50\njalan 150\njalan 300\n```\n\nومخرجه:\n\n```\nBensin kurang\nMasuk 30 liter\nJalan 150 km\nBensin kurang\nSisa: 25 liter\nJarak: 150 km\n```" + W_AR,
         "السطر الأول: سعة الخزان والوقود الابتدائي. السطر الثاني: n. ثم n سطرًا فيها `isi x` (x لترًا) أو `jalan k` (k كم).", "سطر لكل أمر، ثم `Sisa: <الوقود> liter` و `Jarak: <المجموع> km`.", "10 ≤ السعة ≤ 100؛ 0 ≤ الوقود الابتدائي ≤ السعة؛ 1 ≤ n ≤ 12؛ 1 ≤ x ≤ 100؛ k من مضاعفات 10، 10 ≤ k ≤ 1000."))

soal("nilai-tertinggi", "mudah_sedang", "trimmed",
     NAMA + "n = 4 if i < 2 else 1 if i == 3 else r.randint(2, 20)\norang = r.sample(nama, n)\nv = [r.randint(0, 100) for _ in range(n)]\nif i == 2:\n    v = [v[0]] * n\nif i == 4:\n    v[-1] = v[0] = 100\nprint(n)\nfor a, b in zip(orang, v):\n    print(a, b)\n",
     program(r'''
class Mahasiswa {
private:
    string nama;
    int nilai;

public:
    void atur(string n, int v) {
        nama = n;
        nilai = v;
    }

    string getNama() const {
        return nama;
    }

    int getNilai() const {
        return nilai;
    }
};''', r'''    Mahasiswa daftar[20];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string nama;
        int nilai;
        cin >> nama >> nilai;
        daftar[i].atur(nama, nilai);
    }
    int terbaik = 0;
    int total = 0;
    for (int i = 0; i < n; i++) {
        total += daftar[i].getNilai();
        if (daftar[i].getNilai() > daftar[terbaik].getNilai()) {
            terbaik = i;
        }
    }
    int diAtas = 0;
    for (int i = 0; i < n; i++) {
        if (daftar[i].getNilai() * n > total) {
            diAtas++;
        }
    }
    cout << "Tertinggi: " << daftar[terbaik].getNama() << " " << daftar[terbaik].getNilai() << endl;
    cout << "Total: " << total << endl;
    cout << "Di atas rata-rata: " << diAtas << endl;''', "string"), wajib=W,
     id=("Nilai Tertinggi di Kelas", "Objek bisa disimpan di dalam array, misalnya `Mahasiswa daftar[20];`. Tiap elemen adalah satu objek, dan metodenya dipanggil dengan `daftar[i].getNilai()`.\n\n"
         "Tulis kelas `Mahasiswa` dengan atribut `private` `nama` dan `nilai`, serta metode `public` `void atur(string n, int v)`, `string getNama() const` dan `int getNilai() const`.\n\n"
         "Baca n mahasiswa ke dalam array objek, lalu cetak:\n\n- mahasiswa dengan nilai tertinggi (bila ada beberapa, yang **paling awal** di masukan);\n- jumlah semua nilai;\n- banyak mahasiswa yang nilainya **lebih besar** daripada rata-rata kelas. Supaya tidak perlu pecahan: nilai lebih besar daripada rata-rata tepat bila nilai × n > jumlah semua nilai.\n\n"
         "Contoh masukan:\n\n```\n4\nAdi 70\nBudi 90\nCitra 90\nDewi 50\n```\n\nKeluarannya:\n\n```\nTertinggi: Budi 90\nTotal: 300\nDi atas rata-rata: 2\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi nama (satu kata) dan nilai.", "Tiga baris seperti contoh: `Tertinggi: <nama> <nilai>`, `Total: <jumlah>`, `Di atas rata-rata: <banyak>`.", "1 ≤ n ≤ 20; 0 ≤ nilai ≤ 100"),
     en=("Highest Mark in the Class", "Objects can be stored in an array, for example `Mahasiswa daftar[20];`. Every element is one object, and its methods are called with `daftar[i].getNilai()`.\n\n"
         "Write a class `Mahasiswa` (student) with the `private` attributes `nama` (name) and `nilai` (mark), and the `public` methods `void atur(string n, int v)`, `string getNama() const` and `int getNilai() const`.\n\n"
         "Read n students into an array of objects, then print:\n\n- the student with the highest mark (`Tertinggi`; when several share it, the **earliest** in the input);\n- the sum of all marks (`Total`);\n- how many students have a mark **greater** than the class average (`Di atas rata-rata`). To avoid fractions: a mark is greater than the average exactly when mark × n > the sum of all marks.\n\n"
         "Sample input:\n\n```\n4\nAdi 70\nBudi 90\nCitra 90\nDewi 50\n```\n\nIts output:\n\n```\nTertinggi: Budi 90\nTotal: 300\nDi atas rata-rata: 2\n```" + W_EN,
         "First line: n. Then n lines with a name (one word) and a mark.", "Three lines as in the example: `Tertinggi: <name> <mark>`, `Total: <sum>`, `Di atas rata-rata: <count>`.", "1 ≤ n ≤ 20; 0 ≤ nilai ≤ 100"),
     ar=("أعلى درجة في الصف", "يمكن تخزين الكائنات في مصفوفة، مثل `Mahasiswa daftar[20];`. كل عنصر كائن واحد، وتُستدعى توابعه هكذا: `daftar[i].getNilai()`.\n\n"
         "اكتب الصنف `Mahasiswa` (طالب) وله الخاصيتان الخاصتان `nama` (الاسم) و `nilai` (الدرجة)، والتوابع العامة `void atur(string n, int v)` و `string getNama() const` و `int getNilai() const`.\n\n"
         "اقرأ n طالبًا في مصفوفة كائنات ثم اطبع:\n\n- الطالب صاحب أعلى درجة (`Tertinggi`؛ وإن تعددوا **فأولهم** في المدخل)؛\n- مجموع كل الدرجات (`Total`)؛\n- عدد الطلاب الذين درجتهم **أكبر** من متوسط الصف (`Di atas rata-rata`). ولتجنب الكسور: تكون الدرجة أكبر من المتوسط تمامًا إذا كان الدرجة × n > مجموع الدرجات.\n\n"
         "مثال للمدخل:\n\n```\n4\nAdi 70\nBudi 90\nCitra 90\nDewi 50\n```\n\nومخرجه:\n\n```\nTertinggi: Budi 90\nTotal: 300\nDi atas rata-rata: 2\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها اسم (كلمة واحدة) ودرجة.", "ثلاثة أسطر كما في المثال: `Tertinggi: <الاسم> <الدرجة>` و `Total: <المجموع>` و `Di atas rata-rata: <العدد>`.", "1 ≤ n ≤ 20؛ 0 ≤ nilai ≤ 100"))

soal("pecahan-sederhana", "mudah_sedang", "trimmed",
     "g = r.randint(1, 5) if i < 2 else r.randint(1, 20)\nb = r.randint(2, 9) if i < 2 else r.randint(1, 50)\na = r.randint(1, 9) if i < 2 else r.randint(-50, 50)\nif i == 2:\n    a = 0\nif i == 3:\n    a, g = b * r.randint(-9, 9), r.randint(1, 2)\nif i == 4:\n    a = -abs(a) if a != 0 else -7\nprint(a * g, b * g)\n",
     program(r'''
class Pecahan {
private:
    int pembilang;
    int penyebut;

public:
    void atur(int a, int b) {
        pembilang = a;
        penyebut = b;
    }

    void sederhanakan() {
        int x = abs(pembilang);
        int y = penyebut;
        while (y != 0) {
            int sisa = x % y;
            x = y;
            y = sisa;
        }
        pembilang /= x;
        penyebut /= x;
    }

    void tampil() const {
        if (penyebut == 1) {
            cout << pembilang << endl;
        } else {
            cout << pembilang << "/" << penyebut << endl;
        }
    }
};''', r'''    Pecahan p;
    int a, b;
    cin >> a >> b;
    p.atur(a, b);
    p.sederhanakan();
    p.tampil();''', "cstdlib"), wajib=W,
     id=("Pecahan Paling Sederhana", "Tulis kelas `Pecahan` dengan atribut `private` `pembilang` dan `penyebut`, serta metode `public`:\n\n"
         "- `void atur(int a, int b)` — mengisi pecahan a/b;\n- `void sederhanakan()` — membagi pembilang dan penyebut dengan faktor persekutuan terbesarnya (FPB), sehingga pecahan menjadi paling sederhana;\n"
         "- `void tampil() const` — mencetak `pembilang/penyebut`; bila penyebutnya 1, cukup pembilangnya saja.\n\n"
         "FPB dihitung dari nilai mutlak pembilang dan penyebut; FPB dari 0 dan b adalah b.\n\n"
         "Baca a dan b, sederhanakan, lalu tampilkan.\n\nContoh: `6 8` → `3/4`; `10 5` → `2`; `-4 6` → `-2/3`; `0 7` → `0`." + W_ID,
         "Satu baris: a dan b.", "Satu baris: pecahan paling sederhana, atau satu bilangan bulat bila penyebutnya 1.", "−1000 ≤ a ≤ 1000; 1 ≤ b ≤ 1000"),
     en=("A Fraction in Lowest Terms", "Write a class `Pecahan` (fraction) with the `private` attributes `pembilang` (numerator) and `penyebut` (denominator), and the `public` methods:\n\n"
         "- `void atur(int a, int b)` — sets the fraction a/b;\n- `void sederhanakan()` — divides the numerator and the denominator by their greatest common divisor (GCD), so the fraction is in lowest terms;\n"
         "- `void tampil() const` — prints `numerator/denominator`; when the denominator is 1, the numerator alone.\n\n"
         "The GCD is taken of the absolute value of the numerator and the denominator; the GCD of 0 and b is b.\n\n"
         "Read a and b, simplify, then show the fraction.\n\nExamples: `6 8` → `3/4`; `10 5` → `2`; `-4 6` → `-2/3`; `0 7` → `0`." + W_EN,
         "One line: a and b.", "One line: the fraction in lowest terms, or a single integer when the denominator is 1.", "−1000 ≤ a ≤ 1000; 1 ≤ b ≤ 1000"),
     ar=("كسر في أبسط صورة", "اكتب الصنف `Pecahan` (كسر) وله الخاصيتان الخاصتان `pembilang` (البسط) و `penyebut` (المقام)، والتوابع العامة:\n\n"
         "- `void atur(int a, int b)` — يضع الكسر a/b؛\n- `void sederhanakan()` — يقسم البسط والمقام على قاسمهما المشترك الأكبر، فيصير الكسر في أبسط صورة؛\n"
         "- `void tampil() const` — يطبع `البسط/المقام`؛ وإذا كان المقام 1 طبع البسط وحده.\n\n"
         "يُحسب القاسم المشترك الأكبر من القيمة المطلقة للبسط ومن المقام؛ والقاسم المشترك الأكبر للعددين 0 و b هو b.\n\n"
         "اقرأ a و b وبسّط الكسر ثم اعرضه.\n\nأمثلة: `6 8` ← `3/4`؛ `10 5` ← `2`؛ `-4 6` ← `-2/3`؛ `0 7` ← `0`." + W_AR,
         "سطر واحد: a و b.", "سطر واحد: الكسر في أبسط صورة، أو عدد صحيح واحد إذا كان المقام 1.", "−1000 ≤ a ≤ 1000؛ 1 ≤ b ≤ 1000"))

soal("tambah-waktu", "mudah_sedang", "trimmed",
     "b = 9 if i < 2 else 40\nw = [r.randint(0, b), r.randint(0, 59), r.randint(0, 59), r.randint(0, b), r.randint(0, 59), r.randint(0, 59)]\nif i == 2:\n    w = [w[0], 59, 59, 0, 0, 1]\nif i == 3:\n    w = [0, 0, 0, 0, 0, 0]\nif i == 4:\n    w[1], w[4], w[2], w[5] = 30, 30, 30, 30\nprint(w[0], w[1], w[2])\nprint(w[3], w[4], w[5])\n",
     program(r'''
class Waktu {
private:
    int jam;
    int menit;
    int detik;

public:
    void atur(int j, int m, int d) {
        jam = j;
        menit = m;
        detik = d;
    }

    Waktu tambah(const Waktu &lain) const {
        int total = (jam + lain.jam) * 3600 + (menit + lain.menit) * 60 + detik + lain.detik;
        Waktu hasil;
        hasil.atur(total / 3600, total % 3600 / 60, total % 60);
        return hasil;
    }

    void tampil() const {
        cout << setfill('0') << setw(2) << jam << ":" << setw(2) << menit << ":" << setw(2) << detik << endl;
    }
};''', r'''    Waktu a, b;
    int j, m, d;
    cin >> j >> m >> d;
    a.atur(j, m, d);
    cin >> j >> m >> d;
    b.atur(j, m, d);
    Waktu jumlah = a.tambah(b);
    jumlah.tampil();''', "iomanip"), wajib=W,
     id=("Menjumlahkan Dua Lama Waktu", "Sebuah metode boleh **mengembalikan objek baru** dari kelasnya sendiri.\n\n"
         "Tulis kelas `Waktu` yang menyimpan lama waktu sebagai `jam`, `menit` (0–59) dan `detik` (0–59) di atribut `private`, dengan metode `public`:\n\n"
         "- `void atur(int j, int m, int d)`;\n- `Waktu tambah(const Waktu &lain) const` — mengembalikan objek `Waktu` baru yang berisi jumlah kedua lama waktu; menit dan detiknya tetap di antara 0 dan 59. Kedua objek asal tidak berubah;\n"
         "- `void tampil() const` — mencetak `JJ:MM:DD`, tiap bagian paling sedikit dua angka.\n\n"
         "Baca dua lama waktu, lalu tampilkan jumlahnya. Jam tidak kembali ke 0 sesudah 23, karena ini lama waktu, bukan waktu pada jam dinding.\n\nContoh: `1 50 40` ditambah `0 15 30` → `02:06:10`." + W_ID,
         "Dua baris; tiap baris berisi jam, menit dan detik.", "Satu baris: jumlahnya dalam bentuk `JJ:MM:DD`.", "0 ≤ jam ≤ 40; 0 ≤ menit, detik ≤ 59"),
     en=("Adding Two Lengths of Time", "A method may **return a new object** of its own class.\n\n"
         "Write a class `Waktu` (time) that stores a length of time as `jam` (hours), `menit` (minutes, 0–59) and `detik` (seconds, 0–59) in `private` attributes, with the `public` methods:\n\n"
         "- `void atur(int j, int m, int d)` — sets the three parts;\n- `Waktu tambah(const Waktu &lain) const` — returns a new `Waktu` object holding the sum of the two lengths of time; its minutes and seconds stay between 0 and 59. Neither original object changes;\n"
         "- `void tampil() const` — prints `HH:MM:SS`, every part with at least two digits.\n\n"
         "Read two lengths of time, then show their sum. The hours do not return to 0 after 23, because this is a length of time, not the time on a clock.\n\nExample: `1 50 40` plus `0 15 30` → `02:06:10`." + W_EN,
         "Two lines; each holds hours, minutes and seconds.", "One line: the sum in the form `HH:MM:SS`.", "0 ≤ hours ≤ 40; 0 ≤ minutes, seconds ≤ 59"),
     ar=("جمع مدتين زمنيتين", "يجوز أن **يُرجع التابع كائنًا جديدًا** من صنفه نفسه.\n\n"
         "اكتب الصنف `Waktu` (وقت) الذي يخزّن مدة زمنية في الخصائص الخاصة `jam` (الساعات) و `menit` (الدقائق، 0–59) و `detik` (الثواني، 0–59)، وله التوابع العامة:\n\n"
         "- `void atur(int j, int m, int d)` — يضع الأجزاء الثلاثة؛\n- `Waktu tambah(const Waktu &lain) const` — يُرجع كائن `Waktu` جديدًا فيه مجموع المدتين؛ وتبقى دقائقه وثوانيه بين 0 و 59. ولا يتغير أيٌّ من الكائنين الأصليين؛\n"
         "- `void tampil() const` — يطبع `HH:MM:SS`، كل جزء برقمين على الأقل.\n\n"
         "اقرأ مدتين ثم اعرض مجموعهما. لا تعود الساعات إلى 0 بعد 23 لأن هذه مدة زمنية لا وقت على ساعة الحائط.\n\nمثال: `1 50 40` زائد `0 15 30` ← `02:06:10`." + W_AR,
         "سطران؛ في كل سطر الساعات والدقائق والثواني.", "سطر واحد: المجموع بالصيغة `HH:MM:SS`.", "0 ≤ الساعات ≤ 40؛ 0 ≤ الدقائق، الثواني ≤ 59"))

soal("setter-produk", "mudah_sedang", "trimmed",
     "n = 4 if i < 2 else r.randint(3, 12)\nperintah = [('harga', r.randint(-4, 20) * 500) if r.randint(0, 1) == 0 else ('stok', r.randint(-10, 30)) for _ in range(n)]\n"
     "if i == 2:\n    perintah = [('harga', 0), ('stok', 0), ('harga', -500), ('stok', -1), ('harga', 1)]\nif i == 3:\n    perintah = [('harga', -500 * r.randint(1, 9)), ('stok', -r.randint(1, 9))]\n"
     "print(r.randint(1, 20) * 500, r.randint(0, 30))\nprint(len(perintah))\nfor p in perintah:\n    print(p[0], p[1])\n",
     program(r'''
class Produk {
private:
    int harga;
    int stok;

public:
    bool setHarga(int h) {
        if (h <= 0) {
            return false;
        }
        harga = h;
        return true;
    }

    bool setStok(int s) {
        if (s < 0) {
            return false;
        }
        stok = s;
        return true;
    }

    int getHarga() const {
        return harga;
    }

    int getStok() const {
        return stok;
    }
};''', r'''    Produk p;
    int h, s, n;
    cin >> h >> s >> n;
    p.setHarga(h);
    p.setStok(s);
    int ditolak = 0;
    for (int i = 0; i < n; i++) {
        string apa;
        int x;
        cin >> apa >> x;
        bool diterima;
        if (apa == "harga") {
            diterima = p.setHarga(x);
        } else {
            diterima = p.setStok(x);
        }
        if (!diterima) {
            ditolak++;
        }
    }
    cout << "Harga: " << p.getHarga() << endl;
    cout << "Stok: " << p.getStok() << endl;
    cout << "Ditolak: " << ditolak << endl;''', "string"), wajib=W,
     id=("Setter yang Menolak", "Setter yang baik memberi tahu pemanggilnya apakah nilai baru diterima.\n\n"
         "Tulis kelas `Produk` dengan atribut `private` `harga` dan `stok`, serta metode `public`:\n\n"
         "- `bool setHarga(int h)` — harga harus **lebih besar dari 0**;\n- `bool setStok(int s)` — stok **tidak boleh negatif** (0 boleh);\n- `int getHarga() const` dan `int getStok() const`.\n\n"
         "Kedua setter mengembalikan `true` bila nilainya diterima. Bila ditolak, nilai lama dipertahankan dan setter mengembalikan `false`.\n\n"
         "Mula-mula harga dan stok diisi dengan nilai awal (selalu sah). Lalu ada n perubahan `harga x` atau `stok x`. Di akhir cetak harga, stok, dan banyak perubahan yang ditolak; hitungan itu dicatat oleh program di `main` dari nilai kembalian setter.\n\n"
         "Contoh masukan:\n\n```\n5000 10\n4\nharga 6000\nharga 0\nstok -3\nstok 7\n```\n\nKeluarannya:\n\n```\nHarga: 6000\nStok: 7\nDitolak: 2\n```" + W_ID,
         "Baris pertama: harga awal dan stok awal. Baris kedua: n. Lalu n baris berisi `harga x` atau `stok x`.", "Tiga baris: `Harga: <harga>`, `Stok: <stok>`, `Ditolak: <banyak>`.", "1 ≤ n ≤ 12; semua bilangan antara −100000 dan 100000."),
     en=("Setters That Refuse", "A good setter tells its caller whether the new value was accepted.\n\n"
         "Write a class `Produk` (product) with the `private` attributes `harga` (price) and `stok` (stock), and the `public` methods:\n\n"
         "- `bool setHarga(int h)` — the price must be **greater than 0**;\n- `bool setStok(int s)` — the stock **must not be negative** (0 is fine);\n- `int getHarga() const` and `int getStok() const`.\n\n"
         "Both setters return `true` when the value is accepted. When it is refused, the old value is kept and the setter returns `false`.\n\n"
         "First the price and the stock are set to starting values (always valid). Then there are n changes `harga x` or `stok x`. At the end print the price, the stock, and how many changes were refused (`Ditolak`); that count is kept by the program in `main` from the setters' return values.\n\n"
         "Sample input:\n\n```\n5000 10\n4\nharga 6000\nharga 0\nstok -3\nstok 7\n```\n\nIts output:\n\n```\nHarga: 6000\nStok: 7\nDitolak: 2\n```" + W_EN,
         "First line: the starting price and the starting stock. Second line: n. Then n lines holding `harga x` or `stok x`.", "Three lines: `Harga: <price>`, `Stok: <stock>`, `Ditolak: <count>`.", "1 ≤ n ≤ 12; all numbers are between −100000 and 100000."),
     ar=("توابع ضبط ترفض", "تابع الضبط الجيد يخبر مستدعيه هل قُبلت القيمة الجديدة.\n\n"
         "اكتب الصنف `Produk` (منتج) وله الخاصيتان الخاصتان `harga` (السعر) و `stok` (المخزون)، والتوابع العامة:\n\n"
         "- `bool setHarga(int h)` — يجب أن يكون السعر **أكبر من 0**؛\n- `bool setStok(int s)` — **لا يجوز أن يكون المخزون سالبًا** (الصفر مقبول)؛\n- `int getHarga() const` و `int getStok() const`.\n\n"
         "يُرجع كلٌّ من تابعي الضبط `true` إذا قُبلت القيمة. وإذا رُفضت بقيت القيمة القديمة وأرجع التابع `false`.\n\n"
         "يُملأ السعر والمخزون أولًا بقيمتين ابتدائيتين (صالحتين دائمًا). ثم تجري n تغييرًا من `harga x` أو `stok x`. وفي النهاية اطبع السعر والمخزون وعدد التغييرات المرفوضة (`Ditolak`)؛ وهذا العدد يحسبه البرنامج في `main` من القيم التي يُرجعها تابعا الضبط.\n\n"
         "مثال للمدخل:\n\n```\n5000 10\n4\nharga 6000\nharga 0\nstok -3\nstok 7\n```\n\nومخرجه:\n\n```\nHarga: 6000\nStok: 7\nDitolak: 2\n```" + W_AR,
         "السطر الأول: السعر الابتدائي والمخزون الابتدائي. السطر الثاني: n. ثم n سطرًا فيها `harga x` أو `stok x`.", "ثلاثة أسطر: `Harga: <السعر>` و `Stok: <المخزون>` و `Ditolak: <العدد>`.", "1 ≤ n ≤ 12؛ كل الأعداد بين −100000 و 100000."))

soal("titik-terjauh", "mudah_sedang", "trimmed",
     "n = 4 if i < 2 else 2 if i == 3 else r.randint(3, 20)\nb = 5 if i < 2 else 3 if i == 2 else 1000\nprint(n)\nfor _ in range(n):\n    print(r.randint(-b, b), r.randint(-b, b))\n",
     program(r'''
class Titik {
private:
    int x;
    int y;

public:
    void atur(int xBaru, int yBaru) {
        x = xBaru;
        y = yBaru;
    }

    int jarakKe(const Titik &lain) const {
        return abs(x - lain.x) + abs(y - lain.y);
    }
};''', r'''    Titik titik[20];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int x, y;
        cin >> x >> y;
        titik[i].atur(x, y);
    }
    int terjauh = 1;
    for (int i = 2; i < n; i++) {
        if (titik[0].jarakKe(titik[i]) > titik[0].jarakKe(titik[terjauh])) {
            terjauh = i;
        }
    }
    cout << "Titik " << terjauh + 1 << ": jarak " << titik[0].jarakKe(titik[terjauh]) << endl;''', "cstdlib"), wajib=W,
     id=("Titik Terjauh dari Rumah", "Titik pertama di masukan adalah rumah. Titik-titik berikutnya adalah tempat yang ingin dikunjungi. Tempat mana yang paling jauh dari rumah?\n\n"
         "Jarak dihitung seperti berjalan di kota berpetak: |x₁ − x₂| + |y₁ − y₂|.\n\n"
         "Tulis kelas `Titik` dengan atribut `private` `x` dan `y`, serta metode `public` `void atur(int xBaru, int yBaru)` dan `int jarakKe(const Titik &lain) const`. Simpan semua titik dalam **array objek**, lalu cari titik (nomor 2 sampai n) yang jaraknya dari titik 1 paling besar. Bila ada beberapa, pilih yang nomornya paling kecil.\n\n"
         "Contoh masukan:\n\n```\n4\n0 0\n1 1\n-3 0\n2 -1\n```\n\nJaraknya 2, 3 dan 3, jadi keluarannya `Titik 3: jarak 3`." + W_ID,
         "Baris pertama: n. Lalu n baris berisi x dan y; baris pertama di antaranya adalah rumah (titik 1).", "Satu baris: `Titik <nomor>: jarak <jarak>`.", "2 ≤ n ≤ 20; semua koordinat antara −1000 dan 1000."),
     en=("The Point Farthest from Home", "The first point in the input is home. The points after it are places to visit. Which place is farthest from home?\n\n"
         "Distance is measured as when walking in a grid city: |x₁ − x₂| + |y₁ − y₂|.\n\n"
         "Write a class `Titik` (point) with the `private` attributes `x` and `y`, and the `public` methods `void atur(int xBaru, int yBaru)` and `int jarakKe(const Titik &lain) const` (the distance to another point). Store all points in an **array of objects**, then find the point (number 2 to n) whose distance from point 1 is the largest. When several share it, choose the smallest number.\n\n"
         "Sample input:\n\n```\n4\n0 0\n1 1\n-3 0\n2 -1\n```\n\nThe distances are 2, 3 and 3, so the output is `Titik 3: jarak 3` (jarak = distance)." + W_EN,
         "First line: n. Then n lines with x and y; the first of them is home (point 1).", "One line: `Titik <number>: jarak <distance>`.", "2 ≤ n ≤ 20; all coordinates are between −1000 and 1000."),
     ar=("أبعد نقطة عن البيت", "النقطة الأولى في المدخل هي البيت. والنقاط التي بعدها أماكن يُراد زيارتها. أيّ مكان هو الأبعد عن البيت؟\n\n"
         "تُحسب المسافة كالمشي في مدينة شبكية: |x₁ − x₂| + |y₁ − y₂|.\n\n"
         "اكتب الصنف `Titik` (نقطة) وله الخاصيتان الخاصتان `x` و `y`، والتابعان العامّان `void atur(int xBaru, int yBaru)` و `int jarakKe(const Titik &lain) const` (المسافة إلى نقطة أخرى). خزّن كل النقاط في **مصفوفة كائنات** ثم ابحث عن النقطة (من الرقم 2 إلى n) التي مسافتها عن النقطة 1 هي الكبرى. وإن تعددت فاختر أصغرها رقمًا.\n\n"
         "مثال للمدخل:\n\n```\n4\n0 0\n1 1\n-3 0\n2 -1\n```\n\nالمسافات 2 و 3 و 3، فالمخرج `Titik 3: jarak 3` (jarak = المسافة)." + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها x و y؛ أولها البيت (النقطة 1).", "سطر واحد: `Titik <الرقم>: jarak <المسافة>`.", "2 ≤ n ≤ 20؛ كل الإحداثيات بين −1000 و 1000."))

# ================================ SEDANG (6) ================================

soal("rekening-riwayat", "sedang", "trimmed",
     "s = r.randint(0, 20) * 100\nn = 4 if i < 2 else r.randint(3, 50)\nperintah = [(r.choice(['setor', 'tarik', 'tarik']), r.randint(1, 30) * 50) for _ in range(n)]\n"
     "if i == 2:\n    perintah = [('tarik', s + 50), ('tarik', s + 100)]\nif i == 3:\n    perintah = [('setor', 50), ('tarik', s + 50), ('tarik', 50)]\n"
     "print(s)\nprint(len(perintah))\nfor p in perintah:\n    print(p[0], p[1])\n",
     program(r'''
class Rekening {
private:
    int saldo;
    int riwayat[50];
    int banyak;

public:
    void mulai(int s) {
        saldo = s;
        banyak = 0;
    }

    void setor(int x) {
        saldo += x;
        riwayat[banyak] = x;
        banyak++;
    }

    bool tarik(int x) {
        if (x > saldo) {
            return false;
        }
        saldo -= x;
        riwayat[banyak] = -x;
        banyak++;
        return true;
    }

    int getSaldo() const {
        return saldo;
    }

    int getBanyak() const {
        return banyak;
    }

    void cetakRiwayat() const {
        for (int i = 0; i < banyak; i++) {
            if (riwayat[i] > 0) {
                cout << "+";
            }
            cout << riwayat[i] << endl;
        }
    }
};''', r'''    Rekening rek;
    int awal, n;
    cin >> awal >> n;
    rek.mulai(awal);
    for (int i = 0; i < n; i++) {
        string perintah;
        int x;
        cin >> perintah >> x;
        if (perintah == "setor") {
            rek.setor(x);
        } else if (!rek.tarik(x)) {
            cout << "Saldo tidak cukup" << endl;
        }
    }
    cout << "Saldo akhir: " << rek.getSaldo() << endl;
    cout << "Transaksi berhasil: " << rek.getBanyak() << endl;
    rek.cetakRiwayat();''', "string"), wajib=W,
     id=("Rekening dengan Riwayat", "Rekening bank mencatat setiap transaksi yang berhasil. Catatan itu disimpan **di dalam objeknya**, dalam sebuah array bilangan.\n\n"
         "Tulis kelas `Rekening` dengan atribut `private` `int saldo`, `int riwayat[50]` dan `int banyak` (banyak transaksi tercatat), serta metode `public`:\n\n"
         "- `void mulai(int s)` — mengisi saldo awal dan mengosongkan riwayat;\n- `void setor(int x)` — menambah saldo dan mencatat `+x`;\n- `bool tarik(int x)` — bila x tidak lebih besar daripada saldo: mengurangi saldo, mencatat `-x`, mengembalikan `true`; bila lebih besar: tidak mengubah apa pun, tidak mencatat, mengembalikan `false`;\n"
         "- `int getSaldo() const` dan `int getBanyak() const`;\n- `void cetakRiwayat() const` — mencetak semua catatan, satu per baris, urut dari yang paling awal; setoran dengan tanda `+`, penarikan dengan tanda `-`.\n\n"
         "Jalankan n perintah. Untuk penarikan yang gagal cetak `Saldo tidak cukup`. Di akhir cetak saldo, banyak transaksi yang berhasil, lalu riwayatnya.\n\n"
         "Contoh masukan:\n\n```\n1000\n4\nsetor 500\ntarik 2000\ntarik 300\nsetor 50\n```\n\nKeluarannya:\n\n```\nSaldo tidak cukup\nSaldo akhir: 1250\nTransaksi berhasil: 3\n+500\n-300\n+50\n```" + W_ID,
         "Baris pertama: saldo awal. Baris kedua: n. Lalu n baris berisi `setor x` atau `tarik x`.", "`Saldo tidak cukup` untuk tiap penarikan yang gagal; lalu `Saldo akhir: <saldo>`, `Transaksi berhasil: <banyak>`, dan satu baris untuk tiap transaksi yang berhasil.", "0 ≤ saldo awal ≤ 100000; 1 ≤ n ≤ 50; 1 ≤ x ≤ 100000"),
     en=("An Account with a History", "A bank account records every successful transaction. The record is kept **inside the object**, in an array of numbers.\n\n"
         "Write a class `Rekening` (account) with the `private` attributes `int saldo` (balance), `int riwayat[50]` (history) and `int banyak` (how many transactions are recorded), and the `public` methods:\n\n"
         "- `void mulai(int s)` — sets the starting balance and empties the history;\n- `void setor(int x)` — deposits x and records `+x`;\n- `bool tarik(int x)` — when x is not larger than the balance: withdraws x, records `-x`, returns `true`; when it is larger: changes nothing, records nothing, returns `false`;\n"
         "- `int getSaldo() const` and `int getBanyak() const`;\n- `void cetakRiwayat() const` — prints all records, one per line, earliest first; deposits with a `+` sign, withdrawals with a `-` sign.\n\n"
         "Carry out n commands. For a failed withdrawal print `Saldo tidak cukup` (insufficient balance). At the end print the balance (`Saldo akhir`), the number of successful transactions (`Transaksi berhasil`), then the history.\n\n"
         "Sample input:\n\n```\n1000\n4\nsetor 500\ntarik 2000\ntarik 300\nsetor 50\n```\n\nIts output:\n\n```\nSaldo tidak cukup\nSaldo akhir: 1250\nTransaksi berhasil: 3\n+500\n-300\n+50\n```" + W_EN,
         "First line: the starting balance. Second line: n. Then n lines holding `setor x` or `tarik x`.", "`Saldo tidak cukup` for every failed withdrawal; then `Saldo akhir: <balance>`, `Transaksi berhasil: <count>`, and one line per successful transaction.", "0 ≤ starting balance ≤ 100000; 1 ≤ n ≤ 50; 1 ≤ x ≤ 100000"),
     ar=("حساب له سجل", "يدوّن الحساب المصرفي كل عملية ناجحة. ويُحفظ السجل **داخل الكائن نفسه** في مصفوفة أعداد.\n\n"
         "اكتب الصنف `Rekening` (حساب) وله الخصائص الخاصة `int saldo` (الرصيد) و `int riwayat[50]` (السجل) و `int banyak` (عدد العمليات المدوّنة)، والتوابع العامة:\n\n"
         "- `void mulai(int s)` — يضع الرصيد الابتدائي ويفرّغ السجل؛\n- `void setor(int x)` — يودع x ويدوّن `+x`؛\n- `bool tarik(int x)` — إذا لم يكن x أكبر من الرصيد: يسحب x ويدوّن `-x` ويُرجع `true`؛ وإذا كان أكبر: لا يغيّر شيئًا ولا يدوّن شيئًا ويُرجع `false`؛\n"
         "- `int getSaldo() const` و `int getBanyak() const`؛\n- `void cetakRiwayat() const` — يطبع كل التدوينات، كل واحدة في سطر، من الأقدم؛ الإيداع بإشارة `+` والسحب بإشارة `-`.\n\n"
         "نفّذ n أمرًا. اطبع `Saldo tidak cukup` (الرصيد لا يكفي) لكل سحب فاشل. وفي النهاية اطبع الرصيد (`Saldo akhir`) وعدد العمليات الناجحة (`Transaksi berhasil`) ثم السجل.\n\n"
         "مثال للمدخل:\n\n```\n1000\n4\nsetor 500\ntarik 2000\ntarik 300\nsetor 50\n```\n\nومخرجه:\n\n```\nSaldo tidak cukup\nSaldo akhir: 1250\nTransaksi berhasil: 3\n+500\n-300\n+50\n```" + W_AR,
         "السطر الأول: الرصيد الابتدائي. السطر الثاني: n. ثم n سطرًا فيها `setor x` أو `tarik x`.", "`Saldo tidak cukup` لكل سحب فاشل؛ ثم `Saldo akhir: <الرصيد>` و `Transaksi berhasil: <العدد>` وسطر لكل عملية ناجحة.", "0 ≤ الرصيد الابتدائي ≤ 100000؛ 1 ≤ n ≤ 50؛ 1 ≤ x ≤ 100000"))

soal("tumpukan", "sedang", "trimmed",
     "n = 7 if i < 2 else r.randint(5, 100)\nperintah = [r.choice(['push', 'push', 'pop', 'puncak', 'ukuran']) for _ in range(n)]\nif i == 2:\n    perintah = ['pop', 'puncak', 'ukuran', 'push', 'pop', 'pop']\nif i == 3:\n    perintah = ['push'] * 100\n"
     "print(len(perintah))\nfor p in perintah:\n    print(p, r.randint(-99, 99)) if p == 'push' else print(p)\n",
     program(r'''
class Tumpukan {
private:
    int data[100];
    int banyak;

public:
    void mulai() {
        banyak = 0;
    }

    void push(int x) {
        data[banyak] = x;
        banyak++;
    }

    int pop() {
        banyak--;
        return data[banyak];
    }

    int puncak() const {
        return data[banyak - 1];
    }

    bool kosong() const {
        return banyak == 0;
    }

    int ukuran() const {
        return banyak;
    }
};''', r'''    Tumpukan t;
    t.mulai();
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string perintah;
        cin >> perintah;
        if (perintah == "push") {
            int x;
            cin >> x;
            t.push(x);
        } else if (perintah == "ukuran") {
            cout << t.ukuran() << endl;
        } else if (t.kosong()) {
            cout << "Kosong" << endl;
        } else if (perintah == "pop") {
            cout << t.pop() << endl;
        } else {
            cout << t.puncak() << endl;
        }
    }
    cout << "Sisa: " << t.ukuran() << endl;''', "string"), wajib=W,
     id=("Kelas Tumpukan", "**Tumpukan** (*stack*) bekerja seperti tumpukan piring: yang terakhir ditaruh adalah yang pertama diambil.\n\n"
         "Tulis kelas `Tumpukan` yang menyimpan isinya di atribut `private` `int data[100]` dan `int banyak`, dengan metode `public`:\n\n"
         "- `void mulai()` — menjadikan tumpukan kosong;\n- `void push(int x)` — menaruh x di puncak;\n- `int pop()` — mengambil bilangan di puncak dan mengembalikannya;\n- `int puncak() const` — mengembalikan bilangan di puncak tanpa mengambilnya;\n- `bool kosong() const` dan `int ukuran() const`.\n\n"
         "Program di `main` tidak pernah menyentuh array itu; ia hanya memanggil metode. Sebelum memanggil `pop` atau `puncak`, periksa dulu dengan `kosong()`.\n\n"
         "Jalankan n perintah:\n\n- `push x` — tidak mencetak apa-apa;\n- `pop` — cetak bilangan yang diambil, atau `Kosong`;\n- `puncak` — cetak bilangan di puncak, atau `Kosong`;\n- `ukuran` — cetak banyak isi tumpukan.\n\nDi akhir cetak `Sisa: ` diikuti banyak isi tumpukan.\n\n"
         "Contoh masukan:\n\n```\n7\npush 5\npush 8\npuncak\npop\npop\npop\nukuran\n```\n\nKeluarannya:\n\n```\n8\n8\n5\nKosong\n0\nSisa: 0\n```" + W_ID,
         "Baris pertama: n. Lalu n baris, masing-masing satu perintah.", "Satu baris untuk tiap perintah selain `push`, lalu `Sisa: <banyak>`.", "1 ≤ n ≤ 100; −99 ≤ x ≤ 99"),
     en=("A Stack Class", "A **stack** (`Tumpukan`) works like a pile of plates: the last one put on is the first one taken off.\n\n"
         "Write a class `Tumpukan` that keeps its contents in the `private` attributes `int data[100]` and `int banyak` (how many), with the `public` methods:\n\n"
         "- `void mulai()` — makes the stack empty;\n- `void push(int x)` — puts x on top;\n- `int pop()` — takes the number on top and returns it;\n- `int puncak() const` — returns the number on top without taking it;\n- `bool kosong() const` (is it empty?) and `int ukuran() const` (its size).\n\n"
         "The program in `main` never touches the array; it only calls methods. Before calling `pop` or `puncak`, check with `kosong()` first.\n\n"
         "Carry out n commands:\n\n- `push x` — prints nothing;\n- `pop` — print the number taken, or `Kosong` (empty);\n- `puncak` — print the number on top, or `Kosong`;\n- `ukuran` — print how many numbers the stack holds.\n\nAt the end print `Sisa: ` (remaining) followed by the size of the stack.\n\n"
         "Sample input:\n\n```\n7\npush 5\npush 8\npuncak\npop\npop\npop\nukuran\n```\n\nIts output:\n\n```\n8\n8\n5\nKosong\n0\nSisa: 0\n```" + W_EN,
         "First line: n. Then n lines, one command each.", "One line for every command other than `push`, then `Sisa: <size>`.", "1 ≤ n ≤ 100; −99 ≤ x ≤ 99"),
     ar=("صنف المكدّس", "**المكدّس** (`Tumpukan`) يعمل مثل كومة أطباق: آخر ما وُضع هو أول ما يُؤخذ.\n\n"
         "اكتب الصنف `Tumpukan` الذي يحفظ محتواه في الخاصيتين الخاصتين `int data[100]` و `int banyak` (العدد)، وله التوابع العامة:\n\n"
         "- `void mulai()` — يجعل المكدّس فارغًا؛\n- `void push(int x)` — يضع x في القمة؛\n- `int pop()` — يأخذ العدد الذي في القمة ويُرجعه؛\n- `int puncak() const` — يُرجع العدد الذي في القمة دون أخذه؛\n- `bool kosong() const` (هل هو فارغ؟) و `int ukuran() const` (حجمه).\n\n"
         "البرنامج في `main` لا يمسّ المصفوفة أبدًا؛ إنما يستدعي التوابع فقط. قبل استدعاء `pop` أو `puncak` تحقق أولًا بالتابع `kosong()`.\n\n"
         "نفّذ n أمرًا:\n\n- `push x` — لا يطبع شيئًا؛\n- `pop` — اطبع العدد المأخوذ، أو `Kosong` (فارغ)؛\n- `puncak` — اطبع العدد الذي في القمة، أو `Kosong`؛\n- `ukuran` — اطبع عدد ما في المكدّس.\n\nوفي النهاية اطبع `Sisa: ` (المتبقي) يليها حجم المكدّس.\n\n"
         "مثال للمدخل:\n\n```\n7\npush 5\npush 8\npuncak\npop\npop\npop\nukuran\n```\n\nومخرجه:\n\n```\n8\n8\n5\nKosong\n0\nSisa: 0\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا في كل منها أمر واحد.", "سطر لكل أمر غير `push`، ثم `Sisa: <الحجم>`.", "1 ≤ n ≤ 100؛ −99 ≤ x ≤ 99"))

soal("antrean-loket", "sedang", "trimmed",
     "k = r.randint(2, 3) if i < 2 else r.randint(1, 10)\nn = 6 if i < 2 else r.randint(5, 50)\nperintah = [r.choice(['datang', 'datang', 'layani']) for _ in range(n)]\nif i == 2:\n    perintah = ['layani'] + ['datang'] * (k + 2) + ['layani'] * (k + 1)\nif i == 3:\n    k = 1\nif i == 4:\n    perintah = (['datang'] * 3 + ['layani'] * 2) * 10\n"
     "print(k, len(perintah))\nnomor = r.randint(1, 50)\nfor p in perintah:\n    if p == 'datang':\n        print(p, nomor)\n        nomor += r.randint(1, 3)\n    else:\n        print(p)\n",
     program(r'''
class Antrean {
private:
    int data[10];
    int kapasitas;
    int depan;
    int banyak;

public:
    void mulai(int k) {
        kapasitas = k;
        depan = 0;
        banyak = 0;
    }

    bool masuk(int x) {
        if (banyak == kapasitas) {
            return false;
        }
        data[(depan + banyak) % kapasitas] = x;
        banyak++;
        return true;
    }

    int keluar() {
        int x = data[depan];
        depan = (depan + 1) % kapasitas;
        banyak--;
        return x;
    }

    bool kosong() const {
        return banyak == 0;
    }

    int ukuran() const {
        return banyak;
    }
};''', r'''    Antrean antre;
    int k, n;
    cin >> k >> n;
    antre.mulai(k);
    for (int i = 0; i < n; i++) {
        string perintah;
        cin >> perintah;
        if (perintah == "datang") {
            int x;
            cin >> x;
            if (!antre.masuk(x)) {
                cout << "Penuh" << endl;
            }
        } else if (antre.kosong()) {
            cout << "Kosong" << endl;
        } else {
            cout << "Melayani " << antre.keluar() << endl;
        }
    }
    cout << "Sisa: " << antre.ukuran() << endl;''', "string"), wajib=W,
     id=("Antrean Loket", "Ruang tunggu sebuah loket hanya muat K orang. Orang yang datang membawa nomor dan masuk ke belakang antrean; bila ruang tunggu penuh, ia pulang. Loket selalu melayani orang yang **paling depan** (yang paling lama menunggu).\n\n"
         "Tulis kelas `Antrean` yang menyimpan nomor-nomor itu di atribut `private` `int data[10]` (ditambah atribut lain yang diperlukan), dengan metode `public`:\n\n"
         "- `void mulai(int k)` — antrean kosong dengan kapasitas k;\n- `bool masuk(int x)` — menambahkan x di belakang; mengembalikan `false` (dan tidak menambahkan) bila antrean penuh;\n- `int keluar()` — mengeluarkan nomor paling depan dan mengembalikannya;\n- `bool kosong() const` dan `int ukuran() const`.\n\n"
         "Yang menunggu paling banyak K orang, tetapi yang datang sepanjang hari bisa jauh lebih banyak. Jadi tempat di array harus dipakai ulang: geser isinya setiap kali ada yang keluar, atau pakai indeks yang berputar dengan `%`.\n\n"
         "Jalankan n perintah:\n\n- `datang x` — bila penuh cetak `Penuh`; bila tidak, tidak mencetak apa-apa;\n- `layani` — cetak `Melayani <nomor>`, atau `Kosong` bila tidak ada yang menunggu.\n\nDi akhir cetak `Sisa: ` diikuti banyak orang yang masih menunggu.\n\n"
         "Contoh masukan:\n\n```\n2 6\ndatang 11\ndatang 12\ndatang 13\nlayani\nlayani\nlayani\n```\n\nKeluarannya:\n\n```\nPenuh\nMelayani 11\nMelayani 12\nKosong\nSisa: 0\n```" + W_ID,
         "Baris pertama: K dan n. Lalu n baris, masing-masing satu perintah.", "Baris-baris hasil perintah seperti dijelaskan, lalu `Sisa: <banyak>`.", "1 ≤ K ≤ 10; 1 ≤ n ≤ 50; 1 ≤ x ≤ 1000"),
     en=("Queue at the Counter", "The waiting room of a counter holds only K people. A person who arrives carries a number and joins the back of the queue; when the room is full, they go home. The counter always serves the person **at the front** (who has waited longest).\n\n"
         "Write a class `Antrean` (queue) that keeps those numbers in the `private` attribute `int data[10]` (plus whatever other attributes are needed), with the `public` methods:\n\n"
         "- `void mulai(int k)` — an empty queue with capacity k;\n- `bool masuk(int x)` — adds x at the back; returns `false` (and adds nothing) when the queue is full;\n- `int keluar()` — removes the number at the front and returns it;\n- `bool kosong() const` (is it empty?) and `int ukuran() const` (its size).\n\n"
         "At most K people wait at once, but many more may arrive during the day. So places in the array have to be reused: shift the contents whenever someone leaves, or use an index that wraps around with `%`.\n\n"
         "Carry out n commands:\n\n- `datang x` (x arrives) — when full print `Penuh` (full); otherwise print nothing;\n- `layani` (serve) — print `Melayani <number>` (serving), or `Kosong` (empty) when nobody is waiting.\n\nAt the end print `Sisa: ` (remaining) followed by how many people are still waiting.\n\n"
         "Sample input:\n\n```\n2 6\ndatang 11\ndatang 12\ndatang 13\nlayani\nlayani\nlayani\n```\n\nIts output:\n\n```\nPenuh\nMelayani 11\nMelayani 12\nKosong\nSisa: 0\n```" + W_EN,
         "First line: K and n. Then n lines, one command each.", "The lines produced by the commands as described, then `Sisa: <count>`.", "1 ≤ K ≤ 10; 1 ≤ n ≤ 50; 1 ≤ x ≤ 1000"),
     ar=("طابور الشبّاك", "قاعة الانتظار أمام شبّاك لا تتسع إلا لـ K شخصًا. يحمل القادم رقمًا ويقف في آخر الطابور؛ وإذا كانت القاعة ممتلئة انصرف. ويخدم الشبّاك دائمًا من هو **في المقدمة** (أطولهم انتظارًا).\n\n"
         "اكتب الصنف `Antrean` (طابور) الذي يحفظ تلك الأرقام في الخاصية الخاصة `int data[10]` (مع ما يلزم من خصائص أخرى)، وله التوابع العامة:\n\n"
         "- `void mulai(int k)` — طابور فارغ سعته k؛\n- `bool masuk(int x)` — يضيف x في الآخر؛ ويُرجع `false` (ولا يضيف شيئًا) إذا كان الطابور ممتلئًا؛\n- `int keluar()` — يُخرج الرقم الذي في المقدمة ويُرجعه؛\n- `bool kosong() const` (هل هو فارغ؟) و `int ukuran() const` (حجمه).\n\n"
         "ينتظر K شخصًا على الأكثر في وقت واحد، لكن القادمين طوال اليوم قد يكونون أكثر بكثير. لذلك يجب إعادة استعمال مواضع المصفوفة: أزِح المحتوى كلما خرج أحد، أو استعمل فهرسًا يدور بالعامل `%`.\n\n"
         "نفّذ n أمرًا:\n\n- `datang x` (قدوم x) — إذا كان ممتلئًا اطبع `Penuh` (ممتلئ)؛ وإلا فلا تطبع شيئًا؛\n- `layani` (اخدم) — اطبع `Melayani <الرقم>` (خدمة)، أو `Kosong` (فارغ) إذا لم يكن أحد ينتظر.\n\nوفي النهاية اطبع `Sisa: ` (المتبقي) يليها عدد من ما زالوا ينتظرون.\n\n"
         "مثال للمدخل:\n\n```\n2 6\ndatang 11\ndatang 12\ndatang 13\nlayani\nlayani\nlayani\n```\n\nومخرجه:\n\n```\nPenuh\nMelayani 11\nMelayani 12\nKosong\nSisa: 0\n```" + W_AR,
         "السطر الأول: K و n. ثم n سطرًا في كل منها أمر واحد.", "الأسطر الناتجة عن الأوامر كما وُصف، ثم `Sisa: <العدد>`.", "1 ≤ K ≤ 10؛ 1 ≤ n ≤ 50؛ 1 ≤ x ≤ 1000"))

soal("transfer-rekening", "sedang", "trimmed",
     "m = 3 if i < 2 else r.randint(2, 10)\nn = 4 if i < 2 else r.randint(3, 30)\nprint(m)\nprint(*[r.randint(0, 20) * 10 for _ in range(m)])\nprint(n)\nfor _ in range(n):\n    jenis = r.choice(['setor', 'tarik', 'transfer', 'transfer'])\n    x = r.randint(1, 25) * 10\n"
     "    if jenis == 'transfer':\n        a, b = r.sample(range(1, m + 1), 2)\n        print(jenis, a, b, x)\n    else:\n        print(jenis, r.randint(1, m), x)\n",
     program(r'''
class Rekening {
private:
    int saldo;

public:
    void atur(int s) {
        saldo = s;
    }

    void setor(int x) {
        saldo += x;
    }

    bool tarik(int x) {
        if (x > saldo) {
            return false;
        }
        saldo -= x;
        return true;
    }

    bool transferKe(Rekening &tujuan, int x) {
        if (!tarik(x)) {
            return false;
        }
        tujuan.setor(x);
        return true;
    }

    int getSaldo() const {
        return saldo;
    }
};''', r'''    Rekening rek[10];
    int m, n;
    cin >> m;
    for (int i = 0; i < m; i++) {
        int s;
        cin >> s;
        rek[i].atur(s);
    }
    cin >> n;
    int gagal = 0;
    for (int i = 0; i < n; i++) {
        string perintah;
        int a, b, x;
        bool berhasil = true;
        cin >> perintah >> a;
        if (perintah == "setor") {
            cin >> x;
            rek[a - 1].setor(x);
        } else if (perintah == "tarik") {
            cin >> x;
            berhasil = rek[a - 1].tarik(x);
        } else {
            cin >> b >> x;
            berhasil = rek[a - 1].transferKe(rek[b - 1], x);
        }
        if (!berhasil) {
            cout << "Gagal" << endl;
            gagal++;
        }
    }
    for (int i = 0; i < m; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << rek[i].getSaldo();
    }
    cout << endl;
    cout << "Gagal: " << gagal << endl;''', "string"), wajib=W,
     id=("Transfer Antarrekening", "Sebuah bank kecil punya m rekening, bernomor 1 sampai m. Transfer memindahkan uang dari satu objek rekening ke objek rekening **lain**: metode sebuah objek mengubah objek kedua yang diterimanya sebagai parameter referensi.\n\n"
         "Tulis kelas `Rekening` dengan atribut `private` `int saldo` dan metode `public`:\n\n"
         "- `void atur(int s)`, `void setor(int x)`, `int getSaldo() const`;\n- `bool tarik(int x)` — gagal (mengembalikan `false`, saldo tetap) bila x lebih besar daripada saldo;\n- `bool transferKe(Rekening &tujuan, int x)` — menarik x dari rekening ini dan menyetorkannya ke `tujuan`; bila saldo tidak cukup, **kedua** rekening tidak berubah dan metode mengembalikan `false`.\n\n"
         "Simpan rekening dalam array objek dan jalankan n perintah:\n\n- `setor a x` — setor x ke rekening a;\n- `tarik a x` — tarik x dari rekening a;\n- `transfer a b x` — transfer x dari rekening a ke rekening b.\n\n"
         "Untuk tiap perintah yang gagal cetak `Gagal`. Di akhir cetak saldo semua rekening dalam satu baris, lalu banyak perintah yang gagal.\n\n"
         "Contoh masukan:\n\n```\n3\n100 50 0\n4\ntransfer 1 3 70\ntarik 2 80\ntransfer 1 2 40\nsetor 3 5\n```\n\nKeluarannya:\n\n```\nGagal\nGagal\n30 50 75\nGagal: 2\n```" + W_ID,
         "Baris pertama: m. Baris kedua: m saldo awal. Baris ketiga: n. Lalu n baris perintah.", "`Gagal` untuk tiap perintah yang gagal; lalu satu baris berisi m saldo akhir dipisah spasi; lalu `Gagal: <banyak>`.", "2 ≤ m ≤ 10; 1 ≤ n ≤ 30; 0 ≤ saldo awal ≤ 100000; 1 ≤ x ≤ 100000; pada transfer a ≠ b."),
     en=("Transfers Between Accounts", "A small bank has m accounts, numbered 1 to m. A transfer moves money from one account object to **another** account object: a method of one object changes a second object that it receives as a reference parameter.\n\n"
         "Write a class `Rekening` (account) with the `private` attribute `int saldo` (balance) and the `public` methods:\n\n"
         "- `void atur(int s)` (set), `void setor(int x)` (deposit), `int getSaldo() const`;\n- `bool tarik(int x)` — withdraw; fails (returns `false`, balance unchanged) when x is larger than the balance;\n- `bool transferKe(Rekening &tujuan, int x)` — withdraws x from this account and deposits it into `tujuan` (the destination); when the balance is not enough, **neither** account changes and the method returns `false`.\n\n"
         "Keep the accounts in an array of objects and carry out n commands:\n\n- `setor a x` — deposit x into account a;\n- `tarik a x` — withdraw x from account a;\n- `transfer a b x` — transfer x from account a to account b.\n\n"
         "For every failed command print `Gagal` (failed). At the end print the balances of all accounts on one line, then the number of failed commands.\n\n"
         "Sample input:\n\n```\n3\n100 50 0\n4\ntransfer 1 3 70\ntarik 2 80\ntransfer 1 2 40\nsetor 3 5\n```\n\nIts output:\n\n```\nGagal\nGagal\n30 50 75\nGagal: 2\n```" + W_EN,
         "First line: m. Second line: the m starting balances. Third line: n. Then n command lines.", "`Gagal` for every failed command; then one line with the m final balances separated by spaces; then `Gagal: <count>`.", "2 ≤ m ≤ 10; 1 ≤ n ≤ 30; 0 ≤ starting balance ≤ 100000; 1 ≤ x ≤ 100000; in a transfer a ≠ b."),
     ar=("تحويلات بين الحسابات", "لمصرف صغير m حسابًا مرقّمة من 1 إلى m. ينقل التحويل المال من كائن حساب إلى كائن حساب **آخر**: تابع كائنٍ يغيّر كائنًا ثانيًا يستقبله وسيطًا بالمرجع.\n\n"
         "اكتب الصنف `Rekening` (حساب) وله الخاصية الخاصة `int saldo` (الرصيد) والتوابع العامة:\n\n"
         "- `void atur(int s)` (ضبط) و `void setor(int x)` (إيداع) و `int getSaldo() const`؛\n- `bool tarik(int x)` — سحب؛ يفشل (يُرجع `false` ويبقى الرصيد) إذا كان x أكبر من الرصيد؛\n- `bool transferKe(Rekening &tujuan, int x)` — يسحب x من هذا الحساب ويودعه في `tujuan` (الوجهة)؛ وإذا لم يكفِ الرصيد لم يتغير **أيٌّ** من الحسابين وأرجع التابع `false`.\n\n"
         "احفظ الحسابات في مصفوفة كائنات ونفّذ n أمرًا:\n\n- `setor a x` — إيداع x في الحساب a؛\n- `tarik a x` — سحب x من الحساب a؛\n- `transfer a b x` — تحويل x من الحساب a إلى الحساب b.\n\n"
         "اطبع `Gagal` (فشل) لكل أمر فاشل. وفي النهاية اطبع أرصدة كل الحسابات في سطر واحد ثم عدد الأوامر الفاشلة.\n\n"
         "مثال للمدخل:\n\n```\n3\n100 50 0\n4\ntransfer 1 3 70\ntarik 2 80\ntransfer 1 2 40\nsetor 3 5\n```\n\nومخرجه:\n\n```\nGagal\nGagal\n30 50 75\nGagal: 2\n```" + W_AR,
         "السطر الأول: m. السطر الثاني: m رصيدًا ابتدائيًا. السطر الثالث: n. ثم n سطر أوامر.", "`Gagal` لكل أمر فاشل؛ ثم سطر فيه m رصيدًا نهائيًا تفصل بينها مسافات؛ ثم `Gagal: <العدد>`.", "2 ≤ m ≤ 10؛ 1 ≤ n ≤ 30؛ 0 ≤ الرصيد الابتدائي ≤ 100000؛ 1 ≤ x ≤ 100000؛ وفي التحويل a ≠ b."))

soal("inventaris-toko", "sedang", "trimmed",
     "barang = ['Pensil', 'Buku', 'Pulpen', 'Penghapus', 'Penggaris', 'Spidol', 'Kertas', 'Lem', 'Gunting', 'Map', 'Amplop', 'Stapler']\nn = 2 if i < 2 else r.randint(1, 12)\nq = 5 if i < 2 else r.randint(4, 25)\nnama = r.sample(barang, n)\nprint(n)\nfor j in range(n):\n    print('B%02d' % (j + 1), nama[j], r.randint(0, 20), r.randint(1, 20) * 500)\n"
     "print(q)\nfor _ in range(q):\n    kode = 'B%02d' % (r.randint(1, n) if r.randint(0, 5) > 0 else r.randint(n + 1, 20))\n    print(r.choice(['jual', 'jual', 'tambah']), kode, r.randint(1, 12))\n",
     program(r'''
class Barang {
private:
    string kode;
    string nama;
    int stok;
    int harga;

public:
    void atur(string k, string n, int s, int h) {
        kode = k;
        nama = n;
        stok = s;
        harga = h;
    }

    string getKode() const {
        return kode;
    }

    string getNama() const {
        return nama;
    }

    int getStok() const {
        return stok;
    }

    int getHarga() const {
        return harga;
    }

    void tambahStok(int jumlah) {
        stok += jumlah;
    }

    bool jual(int jumlah) {
        if (jumlah > stok) {
            return false;
        }
        stok -= jumlah;
        return true;
    }
};

int cari(Barang daftar[], int n, string kode) {
    for (int i = 0; i < n; i++) {
        if (daftar[i].getKode() == kode) {
            return i;
        }
    }
    return -1;
}''', r'''    Barang daftar[20];
    int n, q;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string kode, nama;
        int stok, harga;
        cin >> kode >> nama >> stok >> harga;
        daftar[i].atur(kode, nama, stok, harga);
    }
    cin >> q;
    int pendapatan = 0;
    for (int i = 0; i < q; i++) {
        string perintah, kode;
        int jumlah;
        cin >> perintah >> kode >> jumlah;
        int p = cari(daftar, n, kode);
        if (p == -1) {
            cout << "Tidak ada" << endl;
        } else if (perintah == "tambah") {
            daftar[p].tambahStok(jumlah);
            cout << "Stok " << daftar[p].getNama() << ": " << daftar[p].getStok() << endl;
        } else if (daftar[p].jual(jumlah)) {
            int total = jumlah * daftar[p].getHarga();
            pendapatan += total;
            cout << "Terjual: " << total << endl;
        } else {
            cout << "Stok kurang" << endl;
        }
    }
    cout << "Pendapatan: " << pendapatan << endl;''', "string"), wajib=W,
     id=("Inventaris Toko", "Sebuah toko alat tulis menyimpan daftar barangnya dalam array objek.\n\n"
         "Tulis kelas `Barang` dengan atribut `private` `kode`, `nama`, `stok` dan `harga`, serta metode `public`:\n\n"
         "- `void atur(string k, string n, int s, int h)`;\n- `string getKode() const`, `string getNama() const`, `int getStok() const`, `int getHarga() const`;\n- `void tambahStok(int jumlah)`;\n- `bool jual(int jumlah)` — mengurangi stok dan mengembalikan `true`; bila jumlah lebih besar daripada stok, stok tidak berubah dan metode mengembalikan `false`.\n\n"
         "Tulis juga fungsi biasa `int cari(Barang daftar[], int n, string kode)` yang mengembalikan indeks barang berkode itu, atau −1 bila tidak ada.\n\n"
         "Sesudah membaca n barang, jalankan q perintah:\n\n- `jual kode jumlah` — cetak `Terjual: <jumlah × harga>`, atau `Stok kurang`;\n- `tambah kode jumlah` — cetak `Stok <nama>: <stok baru>`.\n\n"
         "Bila kodenya tidak ada di daftar, cetak `Tidak ada` untuk perintah mana pun. Di akhir cetak `Pendapatan: ` diikuti jumlah semua penjualan yang berhasil.\n\n"
         "Contoh masukan:\n\n```\n2\nB01 Pensil 10 2000\nB02 Buku 3 5000\n5\njual B01 4\njual B02 5\njual B09 1\ntambah B02 10\njual B02 5\n```\n\nKeluarannya:\n\n```\nTerjual: 8000\nStok kurang\nTidak ada\nStok Buku: 13\nTerjual: 25000\nPendapatan: 33000\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi kode, nama (satu kata), stok dan harga. Lalu q, diikuti q baris perintah.", "Satu baris untuk tiap perintah, lalu `Pendapatan: <jumlah>`.", "1 ≤ n ≤ 20; 1 ≤ q ≤ 25; 0 ≤ stok ≤ 100; 1 ≤ harga ≤ 10000; 1 ≤ jumlah ≤ 100; semua kode barang berbeda."),
     en=("Shop Inventory", "A stationery shop keeps its list of goods in an array of objects.\n\n"
         "Write a class `Barang` (item) with the `private` attributes `kode` (code), `nama` (name), `stok` (stock) and `harga` (price), and the `public` methods:\n\n"
         "- `void atur(string k, string n, int s, int h)`;\n- `string getKode() const`, `string getNama() const`, `int getStok() const`, `int getHarga() const`;\n- `void tambahStok(int jumlah)` — adds stock;\n- `bool jual(int jumlah)` — sells: reduces the stock and returns `true`; when the quantity is larger than the stock, the stock does not change and the method returns `false`.\n\n"
         "Also write an ordinary function `int cari(Barang daftar[], int n, string kode)` that returns the index of the item with that code, or −1 when there is none.\n\n"
         "After reading n items, carry out q commands:\n\n- `jual kode jumlah` (sell) — print `Terjual: <quantity × price>` (sold), or `Stok kurang` (not enough stock);\n- `tambah kode jumlah` (add) — print `Stok <name>: <new stock>`.\n\n"
         "When the code is not in the list, print `Tidak ada` (not found) for either command. At the end print `Pendapatan: ` (income) followed by the sum of all successful sales.\n\n"
         "Sample input:\n\n```\n2\nB01 Pensil 10 2000\nB02 Buku 3 5000\n5\njual B01 4\njual B02 5\njual B09 1\ntambah B02 10\njual B02 5\n```\n\nIts output:\n\n```\nTerjual: 8000\nStok kurang\nTidak ada\nStok Buku: 13\nTerjual: 25000\nPendapatan: 33000\n```" + W_EN,
         "First line: n. Then n lines with code, name (one word), stock and price. Then q, followed by q command lines.", "One line per command, then `Pendapatan: <sum>`.", "1 ≤ n ≤ 20; 1 ≤ q ≤ 25; 0 ≤ stock ≤ 100; 1 ≤ price ≤ 10000; 1 ≤ quantity ≤ 100; all item codes are different."),
     ar=("جرد المتجر", "يحفظ متجر قرطاسية قائمة بضائعه في مصفوفة كائنات.\n\n"
         "اكتب الصنف `Barang` (بضاعة) وله الخصائص الخاصة `kode` (الرمز) و `nama` (الاسم) و `stok` (المخزون) و `harga` (السعر)، والتوابع العامة:\n\n"
         "- `void atur(string k, string n, int s, int h)`؛\n- `string getKode() const` و `string getNama() const` و `int getStok() const` و `int getHarga() const`؛\n- `void tambahStok(int jumlah)` — يزيد المخزون؛\n- `bool jual(int jumlah)` — بيع: ينقص المخزون ويُرجع `true`؛ وإذا كانت الكمية أكبر من المخزون لم يتغير المخزون وأرجع التابع `false`.\n\n"
         "اكتب أيضًا دالة عادية `int cari(Barang daftar[], int n, string kode)` تُرجع فهرس البضاعة ذات ذلك الرمز، أو −1 إن لم توجد.\n\n"
         "بعد قراءة n بضاعة نفّذ q أمرًا:\n\n- `jual kode jumlah` (بيع) — اطبع `Terjual: <الكمية × السعر>` (بيع)، أو `Stok kurang` (المخزون لا يكفي)؛\n- `tambah kode jumlah` (إضافة) — اطبع `Stok <الاسم>: <المخزون الجديد>`.\n\n"
         "إذا لم يكن الرمز في القائمة فاطبع `Tidak ada` (غير موجود) أيًّا كان الأمر. وفي النهاية اطبع `Pendapatan: ` (الدخل) يليها مجموع كل المبيعات الناجحة.\n\n"
         "مثال للمدخل:\n\n```\n2\nB01 Pensil 10 2000\nB02 Buku 3 5000\n5\njual B01 4\njual B02 5\njual B09 1\ntambah B02 10\njual B02 5\n```\n\nومخرجه:\n\n```\nTerjual: 8000\nStok kurang\nTidak ada\nStok Buku: 13\nTerjual: 25000\nPendapatan: 33000\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها الرمز والاسم (كلمة واحدة) والمخزون والسعر. ثم q تليها q سطر أوامر.", "سطر لكل أمر، ثم `Pendapatan: <المجموع>`.", "1 ≤ n ≤ 20؛ 1 ≤ q ≤ 25؛ 0 ≤ المخزون ≤ 100؛ 1 ≤ السعر ≤ 10000؛ 1 ≤ الكمية ≤ 100؛ كل رموز البضائع مختلفة."))

soal("stopwatch", "sedang", "trimmed",
     "n = 6 if i < 2 else r.randint(4, 20)\nlangkah = 40 if i < 2 else 250\nperintah = [r.choice(['mulai', 'mulai', 'berhenti', 'berhenti', 'lihat', 'lihat', 'reset']) for _ in range(n - 1)] + ['lihat']\nif i == 2:\n    perintah = ['lihat', 'berhenti', 'mulai', 'mulai', 'reset', 'lihat', 'mulai', 'lihat']\n"
     "print(len(perintah))\nt = 0\nfor p in perintah:\n    t += r.randint(0, langkah)\n    print(p, t)\n",
     program(r'''
class Stopwatch {
private:
    int total;
    int mulaiPada;
    bool berjalan;

public:
    void nol() {
        total = 0;
        mulaiPada = 0;
        berjalan = false;
    }

    bool mulai(int t) {
        if (berjalan) {
            return false;
        }
        berjalan = true;
        mulaiPada = t;
        return true;
    }

    bool berhenti(int t) {
        if (!berjalan) {
            return false;
        }
        total += t - mulaiPada;
        berjalan = false;
        return true;
    }

    int lihat(int t) const {
        if (berjalan) {
            return total + t - mulaiPada;
        }
        return total;
    }
};''', r'''    Stopwatch s;
    s.nol();
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        string perintah;
        int t;
        cin >> perintah >> t;
        if (perintah == "mulai") {
            if (!s.mulai(t)) {
                cout << "Sudah berjalan" << endl;
            }
        } else if (perintah == "berhenti") {
            if (!s.berhenti(t)) {
                cout << "Belum berjalan" << endl;
            }
        } else if (perintah == "reset") {
            s.nol();
        } else {
            int d = s.lihat(t);
            cout << setfill('0') << setw(2) << d / 60 << ":" << setw(2) << d % 60 << endl;
        }
    }''', "string", "iomanip"), wajib=W,
     id=("Stopwatch", "Sebuah stopwatch menjumlahkan lama waktu selama ia berjalan. Ia bisa dijalankan dan dihentikan berkali-kali; waktunya terus bertambah dari yang sudah terkumpul, sampai di-*reset*.\n\n"
         "Setiap perintah disertai t, yaitu detik saat tombol ditekan (dihitung dari suatu waktu awal). Nilai t tidak pernah turun dari satu perintah ke perintah berikutnya.\n\n"
         "Tulis kelas `Stopwatch` dengan atribut `private` (misalnya waktu yang sudah terkumpul, detik saat terakhir dijalankan, dan apakah sedang berjalan) serta metode `public`:\n\n"
         "- `void nol()` — waktu terkumpul 0 dan stopwatch berhenti;\n- `bool mulai(int t)` — menjalankan; mengembalikan `false` bila memang sedang berjalan (tidak ada yang berubah);\n- `bool berhenti(int t)` — menghentikan dan menambahkan lama berjalan ke waktu terkumpul; mengembalikan `false` bila sedang tidak berjalan;\n- `int lihat(int t) const` — waktu terkumpul sampai detik t, termasuk bagian yang sedang berjalan.\n\n"
         "Mula-mula stopwatch nol dan berhenti. Jalankan n perintah:\n\n- `mulai t` — bila gagal cetak `Sudah berjalan`;\n- `berhenti t` — bila gagal cetak `Belum berjalan`;\n- `reset t` — memanggil `nol()`, tidak mencetak apa-apa;\n- `lihat t` — cetak waktu terkumpul dalam bentuk `MM:DD` (menit dan detik, masing-masing dua angka).\n\n"
         "Contoh masukan:\n\n```\n6\nmulai 10\nlihat 25\nmulai 30\nberhenti 70\nberhenti 80\nlihat 200\n```\n\nKeluarannya:\n\n```\n00:15\nSudah berjalan\nBelum berjalan\n01:00\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi satu perintah dan t. Perintah terakhir selalu `lihat`.", "Baris-baris hasil perintah seperti dijelaskan.", "1 ≤ n ≤ 20; 0 ≤ t ≤ 5999; t tidak pernah turun."),
     en=("Stopwatch", "A stopwatch adds up the time during which it runs. It can be started and stopped many times; its time keeps growing from what has been collected, until it is reset.\n\n"
         "Every command comes with t, the second at which the button was pressed (counted from some starting moment). The value of t never decreases from one command to the next.\n\n"
         "Write a class `Stopwatch` with `private` attributes (for example the time collected so far, the second at which it was last started, and whether it is running) and the `public` methods:\n\n"
         "- `void nol()` — collected time 0 and the stopwatch stopped;\n- `bool mulai(int t)` — starts it; returns `false` when it is already running (nothing changes);\n- `bool berhenti(int t)` — stops it and adds the running time to the collected time; returns `false` when it is not running;\n- `int lihat(int t) const` — the time collected up to second t, including the part still running.\n\n"
         "At first the stopwatch is at zero and stopped. Carry out n commands:\n\n- `mulai t` (start) — on failure print `Sudah berjalan` (already running);\n- `berhenti t` (stop) — on failure print `Belum berjalan` (not running);\n- `reset t` — calls `nol()`, prints nothing;\n- `lihat t` (look) — print the collected time as `MM:SS` (minutes and seconds, two digits each).\n\n"
         "Sample input:\n\n```\n6\nmulai 10\nlihat 25\nmulai 30\nberhenti 70\nberhenti 80\nlihat 200\n```\n\nIts output:\n\n```\n00:15\nSudah berjalan\nBelum berjalan\n01:00\n```" + W_EN,
         "First line: n. Then n lines with one command and t. The last command is always `lihat`.", "The lines produced by the commands as described.", "1 ≤ n ≤ 20; 0 ≤ t ≤ 5999; t never decreases."),
     ar=("ساعة الإيقاف", "تجمع ساعة الإيقاف الزمن الذي تعمل خلاله. يمكن تشغيلها وإيقافها مرات كثيرة؛ ويظل زمنها يزداد على ما تجمّع، إلى أن تُصفَّر.\n\n"
         "يصحب كلَّ أمر العددُ t، وهو الثانية التي ضُغط فيها الزر (محسوبةً من لحظة بداية ما). ولا تنقص قيمة t من أمر إلى الذي يليه.\n\n"
         "اكتب الصنف `Stopwatch` بخصائص خاصة `private` (مثل الزمن المتجمّع، والثانية التي شُغّلت فيها آخر مرة، وهل هي تعمل) والتوابع العامة:\n\n"
         "- `void nol()` — الزمن المتجمّع 0 والساعة متوقفة؛\n- `bool mulai(int t)` — يشغّلها؛ ويُرجع `false` إذا كانت تعمل أصلًا (لا يتغير شيء)؛\n- `bool berhenti(int t)` — يوقفها ويضيف مدة العمل إلى الزمن المتجمّع؛ ويُرجع `false` إذا لم تكن تعمل؛\n- `int lihat(int t) const` — الزمن المتجمّع حتى الثانية t، ومنه الجزء الجاري.\n\n"
         "في البداية الساعة عند الصفر ومتوقفة. نفّذ n أمرًا:\n\n- `mulai t` (تشغيل) — عند الفشل اطبع `Sudah berjalan` (تعمل أصلًا)؛\n- `berhenti t` (إيقاف) — عند الفشل اطبع `Belum berjalan` (لا تعمل)؛\n- `reset t` — يستدعي `nol()` ولا يطبع شيئًا؛\n- `lihat t` (نظر) — اطبع الزمن المتجمّع بالصيغة `MM:SS` (دقائق وثوانٍ، برقمين لكل منهما).\n\n"
         "مثال للمدخل:\n\n```\n6\nmulai 10\nlihat 25\nmulai 30\nberhenti 70\nberhenti 80\nlihat 200\n```\n\nومخرجه:\n\n```\n00:15\nSudah berjalan\nBelum berjalan\n01:00\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا في كل منها أمر و t. الأمر الأخير دائمًا `lihat`.", "الأسطر الناتجة عن الأوامر كما وُصف.", "1 ≤ n ≤ 20؛ 0 ≤ t ≤ 5999؛ t لا ينقص أبدًا."))

# ================================= SULIT (4) =================================

soal("papan-tic-tac-toe", "sulit", "trimmed",
     "sel = [(a, b) for a in range(1, 4) for b in range(1, 4)]\nr.shuffle(sel)\nlangkah = []\nfor s in sel[:r.randint(5, 9)]:\n    if langkah and r.randint(0, 3) == 0:\n        langkah.append(r.choice(langkah))\n    langkah.append(s)\nlangkah = langkah[:12]\n"
     "if i == 2:\n    langkah = sel\nif i == 3:\n    langkah = [(1, 1), (2, 2), (1, 3), (1, 2), (3, 2), (2, 1), (2, 3), (3, 3), (3, 1)]\nif i == 4:\n    langkah = sel[:r.randint(1, 4)]\n"
     "print(len(langkah))\nfor s in langkah:\n    print(s[0], s[1])\n",
     program(r'''
class Papan {
private:
    char petak[3][3];

public:
    void kosongkan() {
        for (int b = 0; b < 3; b++) {
            for (int k = 0; k < 3; k++) {
                petak[b][k] = '.';
            }
        }
    }

    bool taruh(int b, int k, char simbol) {
        if (petak[b][k] != '.') {
            return false;
        }
        petak[b][k] = simbol;
        return true;
    }

    char pemenang() const {
        for (int i = 0; i < 3; i++) {
            if (petak[i][0] != '.' && petak[i][0] == petak[i][1] && petak[i][1] == petak[i][2]) {
                return petak[i][0];
            }
            if (petak[0][i] != '.' && petak[0][i] == petak[1][i] && petak[1][i] == petak[2][i]) {
                return petak[0][i];
            }
        }
        if (petak[1][1] != '.') {
            if (petak[0][0] == petak[1][1] && petak[1][1] == petak[2][2]) {
                return petak[1][1];
            }
            if (petak[0][2] == petak[1][1] && petak[1][1] == petak[2][0]) {
                return petak[1][1];
            }
        }
        return '.';
    }

    bool penuh() const {
        for (int b = 0; b < 3; b++) {
            for (int k = 0; k < 3; k++) {
                if (petak[b][k] == '.') {
                    return false;
                }
            }
        }
        return true;
    }

    void tampil() const {
        for (int b = 0; b < 3; b++) {
            for (int k = 0; k < 3; k++) {
                cout << petak[b][k];
            }
            cout << endl;
        }
    }
};''', r'''    Papan papan;
    papan.kosongkan();
    int n;
    cin >> n;
    char giliran = 'X';
    bool selesai = false;
    for (int i = 0; i < n; i++) {
        int b, k;
        cin >> b >> k;
        if (selesai) {
            continue;
        }
        if (!papan.taruh(b - 1, k - 1, giliran)) {
            cout << "Petak terisi" << endl;
        } else if (papan.pemenang() != '.' || papan.penuh()) {
            selesai = true;
        } else if (giliran == 'X') {
            giliran = 'O';
        } else {
            giliran = 'X';
        }
    }
    papan.tampil();
    if (papan.pemenang() != '.') {
        cout << "Pemenang: " << papan.pemenang() << endl;
    } else if (papan.penuh()) {
        cout << "Seri" << endl;
    } else {
        cout << "Belum selesai" << endl;
    }'''), wajib=W,
     id=("Papan Tic-Tac-Toe", "Tic-tac-toe dimainkan di papan 3 × 3. Pemain `X` dan `O` bergantian menaruh simbolnya di petak kosong; `X` jalan lebih dulu. Pemain yang lebih dulu mengisi tiga petak segaris (satu baris, satu kolom, atau satu diagonal) menang. Bila papan penuh tanpa pemenang, hasilnya seri.\n\n"
         "Tulis kelas `Papan` yang menyimpan petak-petaknya di atribut `private` `char petak[3][3]` (petak kosong berisi `.`), dengan metode `public`:\n\n"
         "- `void kosongkan()` — mengisi semua petak dengan `.`;\n- `bool taruh(int b, int k, char simbol)` — menaruh simbol di baris b kolom k; bila petak itu sudah terisi, papan tidak berubah dan metode mengembalikan `false`;\n"
         "- `char pemenang() const` — `X` atau `O` bila ada yang menang, selain itu `.`;\n- `bool penuh() const`;\n- `void tampil() const` — mencetak papan: tiga baris, masing-masing tiga karakter tanpa spasi.\n\n"
         "Masukan berisi n langkah, masing-masing baris dan kolom (1 sampai 3). Jalankan satu per satu:\n\n- bila petaknya sudah terisi, cetak `Petak terisi`; giliran **tidak** berpindah, langkah berikutnya milik pemain yang sama;\n- bila berhasil, giliran berpindah ke pemain lain;\n- begitu ada pemenang atau papan penuh, permainan selesai dan semua langkah sisanya **diabaikan** (tidak mencetak apa pun).\n\n"
         "Di akhir tampilkan papan, lalu cetak `Pemenang: X`, `Pemenang: O`, `Seri`, atau `Belum selesai` (bila langkah habis sebelum permainan selesai).\n\n"
         "Contoh masukan:\n\n```\n7\n2 2\n1 1\n2 2\n1 2\n3 1\n3 2\n3 3\n```\n\nKeluarannya:\n\n```\nPetak terisi\nOX.\n.X.\nOX.\nPemenang: X\n```" + W_ID,
         "Baris pertama: n. Lalu n baris berisi nomor baris dan nomor kolom.", "`Petak terisi` untuk tiap langkah ke petak yang sudah terisi; lalu tiga baris papan; lalu satu baris hasil.", "1 ≤ n ≤ 12; nomor baris dan kolom antara 1 dan 3."),
     en=("A Tic-Tac-Toe Board", "Tic-tac-toe is played on a 3 × 3 board. The players `X` and `O` take turns putting their symbol on an empty square; `X` moves first. The first player to fill three squares in a line (a row, a column, or a diagonal) wins. When the board is full without a winner, the game is a draw.\n\n"
         "Write a class `Papan` (board) that keeps its squares in the `private` attribute `char petak[3][3]` (an empty square holds `.`), with the `public` methods:\n\n"
         "- `void kosongkan()` — fills every square with `.`;\n- `bool taruh(int b, int k, char simbol)` — puts the symbol at row b, column k; when that square is already taken, the board does not change and the method returns `false`;\n"
         "- `char pemenang() const` — `X` or `O` when someone has won, otherwise `.`;\n- `bool penuh() const` — is the board full?;\n- `void tampil() const` — prints the board: three lines of three characters, no spaces.\n\n"
         "The input holds n moves, each a row and a column (1 to 3). Carry them out one by one:\n\n- when the square is already taken, print `Petak terisi` (square taken); the turn does **not** pass, the next move belongs to the same player;\n- when it succeeds, the turn passes to the other player;\n- as soon as there is a winner or the board is full, the game is over and all remaining moves are **ignored** (they print nothing).\n\n"
         "At the end show the board, then print `Pemenang: X`, `Pemenang: O` (winner), `Seri` (draw), or `Belum selesai` (not finished — the moves ran out before the game ended).\n\n"
         "Sample input:\n\n```\n7\n2 2\n1 1\n2 2\n1 2\n3 1\n3 2\n3 3\n```\n\nIts output:\n\n```\nPetak terisi\nOX.\n.X.\nOX.\nPemenang: X\n```" + W_EN,
         "First line: n. Then n lines with a row number and a column number.", "`Petak terisi` for every move onto a taken square; then the three lines of the board; then one result line.", "1 ≤ n ≤ 12; row and column numbers are between 1 and 3."),
     ar=("لوحة إكس-أو", "تُلعب لعبة إكس-أو على لوحة 3 × 3. يتناوب اللاعبان `X` و `O` وضع رمزيهما في خانة فارغة؛ ويبدأ `X`. يفوز أول من يملأ ثلاث خانات على خط واحد (صف أو عمود أو قطر). وإذا امتلأت اللوحة بلا فائز فالنتيجة تعادل.\n\n"
         "اكتب الصنف `Papan` (لوحة) الذي يحفظ خاناته في الخاصية الخاصة `char petak[3][3]` (الخانة الفارغة فيها `.`)، وله التوابع العامة:\n\n"
         "- `void kosongkan()` — يملأ كل الخانات بالمحرف `.`؛\n- `bool taruh(int b, int k, char simbol)` — يضع الرمز في الصف b والعمود k؛ وإذا كانت الخانة مشغولة لم تتغير اللوحة وأرجع التابع `false`؛\n"
         "- `char pemenang() const` — `X` أو `O` إذا فاز أحد، وإلا `.`؛\n- `bool penuh() const` — هل امتلأت اللوحة؟؛\n- `void tampil() const` — يطبع اللوحة: ثلاثة أسطر في كل منها ثلاثة محارف بلا مسافات.\n\n"
         "في المدخل n حركة، كل حركة صف وعمود (من 1 إلى 3). نفّذها واحدة واحدة:\n\n- إذا كانت الخانة مشغولة فاطبع `Petak terisi` (الخانة مشغولة)؛ و**لا** ينتقل الدور، فالحركة التالية للاعب نفسه؛\n- إذا نجحت انتقل الدور إلى اللاعب الآخر؛\n- متى وُجد فائز أو امتلأت اللوحة انتهت اللعبة و**أُهملت** كل الحركات الباقية (لا تطبع شيئًا).\n\n"
         "وفي النهاية اعرض اللوحة ثم اطبع `Pemenang: X` أو `Pemenang: O` (الفائز) أو `Seri` (تعادل) أو `Belum selesai` (لم تنتهِ — نفدت الحركات قبل انتهاء اللعبة).\n\n"
         "مثال للمدخل:\n\n```\n7\n2 2\n1 1\n2 2\n1 2\n3 1\n3 2\n3 3\n```\n\nومخرجه:\n\n```\nPetak terisi\nOX.\n.X.\nOX.\nPemenang: X\n```" + W_AR,
         "السطر الأول: n. ثم n سطرًا فيها رقم الصف ورقم العمود.", "`Petak terisi` لكل حركة إلى خانة مشغولة؛ ثم أسطر اللوحة الثلاثة؛ ثم سطر النتيجة.", "1 ≤ n ≤ 12؛ رقما الصف والعمود بين 1 و 3."))

soal("kalkulator-pecahan", "sulit", "trimmed",
     "n = 4 if i < 2 else r.randint(1, 6)\nprint(r.randint(-9, 9), r.randint(1, 9))\nprint(n)\nfor j in range(n):\n    op = r.choice('+-*/')\n    c = r.randint(-9, 9)\n    if op == '/' and (r.randint(0, 3) == 0 or (i == 2 and j == 0)):\n        c = 0\n    print(op, c, r.randint(1, 9))\n",
     program(r'''
class Pecahan {
private:
    long long pembilang;
    long long penyebut;

public:
    void atur(long long a, long long b) {
        if (b < 0) {
            a = -a;
            b = -b;
        }
        long long x = a;
        if (x < 0) {
            x = -x;
        }
        long long y = b;
        while (y != 0) {
            long long sisa = x % y;
            x = y;
            y = sisa;
        }
        pembilang = a / x;
        penyebut = b / x;
    }

    bool nol() const {
        return pembilang == 0;
    }

    Pecahan tambah(const Pecahan &lain) const {
        Pecahan hasil;
        hasil.atur(pembilang * lain.penyebut + lain.pembilang * penyebut, penyebut * lain.penyebut);
        return hasil;
    }

    Pecahan kurang(const Pecahan &lain) const {
        Pecahan hasil;
        hasil.atur(pembilang * lain.penyebut - lain.pembilang * penyebut, penyebut * lain.penyebut);
        return hasil;
    }

    Pecahan kali(const Pecahan &lain) const {
        Pecahan hasil;
        hasil.atur(pembilang * lain.pembilang, penyebut * lain.penyebut);
        return hasil;
    }

    Pecahan bagi(const Pecahan &lain) const {
        Pecahan hasil;
        hasil.atur(pembilang * lain.penyebut, penyebut * lain.pembilang);
        return hasil;
    }

    void tampil() const {
        if (penyebut == 1) {
            cout << pembilang << endl;
        } else {
            cout << pembilang << "/" << penyebut << endl;
        }
    }
};''', r'''    Pecahan nilai;
    long long a, b;
    int n;
    cin >> a >> b >> n;
    nilai.atur(a, b);
    for (int i = 0; i < n; i++) {
        char op;
        cin >> op >> a >> b;
        Pecahan lain;
        lain.atur(a, b);
        if (op == '/' && lain.nol()) {
            cout << "Tidak bisa dibagi nol" << endl;
            continue;
        }
        if (op == '+') {
            nilai = nilai.tambah(lain);
        } else if (op == '-') {
            nilai = nilai.kurang(lain);
        } else if (op == '*') {
            nilai = nilai.kali(lain);
        } else {
            nilai = nilai.bagi(lain);
        }
        nilai.tampil();
    }'''), wajib=W,
     id=("Kalkulator Pecahan", "Kalkulator ini menghitung dengan pecahan, bukan bilangan desimal, sehingga hasilnya selalu tepat.\n\n"
         "Tulis kelas `Pecahan` dengan atribut `private` `pembilang` dan `penyebut` (pakai `long long`), serta metode `public`:\n\n"
         "- `void atur(long long a, long long b)` — mengisi pecahan a/b dan langsung **menyederhanakannya**: dibagi FPB-nya, dan penyebut selalu positif (tanda minus pindah ke pembilang);\n"
         "- `Pecahan tambah(const Pecahan &lain) const`, `Pecahan kurang(const Pecahan &lain) const`, `Pecahan kali(const Pecahan &lain) const`, `Pecahan bagi(const Pecahan &lain) const` — masing-masing mengembalikan objek `Pecahan` baru yang sudah sederhana;\n"
         "- `bool nol() const` — `true` bila pecahan bernilai 0;\n- `void tampil() const` — mencetak `pembilang/penyebut`, atau pembilangnya saja bila penyebutnya 1.\n\n"
         "Rumusnya: a/b + c/d = (a·d + c·b)/(b·d); a/b − c/d = (a·d − c·b)/(b·d); a/b × c/d = (a·c)/(b·d); a/b ÷ c/d = (a·d)/(b·c).\n\n"
         "Kalkulator mulai dengan pecahan pertama di masukan. Lalu ada n operasi berbentuk `op c d`: nilai kalkulator dioperasikan dengan pecahan c/d dan hasilnya menjadi nilai baru. Sesudah tiap operasi tampilkan nilainya. Pembagian dengan pecahan bernilai 0 tidak dikerjakan: cetak `Tidak bisa dibagi nol` dan nilai kalkulator tetap.\n\n"
         "Contoh masukan:\n\n```\n1 2\n4\n+ 1 3\n* 3 5\n/ 0 4\n- 3 2\n```\n\nKeluarannya:\n\n```\n5/6\n1/2\nTidak bisa dibagi nol\n-1\n```" + W_ID,
         "Baris pertama: pembilang dan penyebut pecahan awal. Baris kedua: n. Lalu n baris berisi operator (`+`, `-`, `*` atau `/`), c dan d.", "Satu baris untuk tiap operasi: nilai kalkulator dalam bentuk paling sederhana, atau `Tidak bisa dibagi nol`.", "1 ≤ n ≤ 6; semua pembilang di masukan antara −9 dan 9; semua penyebut di masukan antara 1 dan 9."),
     en=("A Fraction Calculator", "This calculator works with fractions instead of decimal numbers, so its results are always exact.\n\n"
         "Write a class `Pecahan` (fraction) with the `private` attributes `pembilang` (numerator) and `penyebut` (denominator), of type `long long`, and the `public` methods:\n\n"
         "- `void atur(long long a, long long b)` — sets the fraction a/b and **simplifies it** at once: divided by the GCD, and the denominator is always positive (a minus sign moves to the numerator);\n"
         "- `Pecahan tambah(const Pecahan &lain) const` (add), `Pecahan kurang(const Pecahan &lain) const` (subtract), `Pecahan kali(const Pecahan &lain) const` (multiply), `Pecahan bagi(const Pecahan &lain) const` (divide) — each returns a new, simplified `Pecahan` object;\n"
         "- `bool nol() const` — `true` when the fraction equals 0;\n- `void tampil() const` — prints `numerator/denominator`, or the numerator alone when the denominator is 1.\n\n"
         "The formulas: a/b + c/d = (a·d + c·b)/(b·d); a/b − c/d = (a·d − c·b)/(b·d); a/b × c/d = (a·c)/(b·d); a/b ÷ c/d = (a·d)/(b·c).\n\n"
         "The calculator starts with the first fraction of the input. Then come n operations of the form `op c d`: the calculator's value is combined with the fraction c/d and the result becomes the new value. After every operation show the value. Division by a fraction equal to 0 is not carried out: print `Tidak bisa dibagi nol` (cannot divide by zero) and the value stays as it was.\n\n"
         "Sample input:\n\n```\n1 2\n4\n+ 1 3\n* 3 5\n/ 0 4\n- 3 2\n```\n\nIts output:\n\n```\n5/6\n1/2\nTidak bisa dibagi nol\n-1\n```" + W_EN,
         "First line: the numerator and the denominator of the starting fraction. Second line: n. Then n lines with an operator (`+`, `-`, `*` or `/`), c and d.", "One line per operation: the calculator's value in lowest terms, or `Tidak bisa dibagi nol`.", "1 ≤ n ≤ 6; every numerator in the input is between −9 and 9; every denominator in the input is between 1 and 9."),
     ar=("آلة حاسبة للكسور", "تحسب هذه الآلة بالكسور لا بالأعداد العشرية، فنتائجها مضبوطة دائمًا.\n\n"
         "اكتب الصنف `Pecahan` (كسر) وله الخاصيتان الخاصتان `pembilang` (البسط) و `penyebut` (المقام) من النوع `long long`، والتوابع العامة:\n\n"
         "- `void atur(long long a, long long b)` — يضع الكسر a/b و**يبسّطه** فورًا: يُقسم على القاسم المشترك الأكبر، ويكون المقام موجبًا دائمًا (تنتقل إشارة السالب إلى البسط)؛\n"
         "- `Pecahan tambah(const Pecahan &lain) const` (جمع) و `Pecahan kurang(const Pecahan &lain) const` (طرح) و `Pecahan kali(const Pecahan &lain) const` (ضرب) و `Pecahan bagi(const Pecahan &lain) const` (قسمة) — كل منها يُرجع كائن `Pecahan` جديدًا مبسَّطًا؛\n"
         "- `bool nol() const` — `true` إذا كانت قيمة الكسر 0؛\n- `void tampil() const` — يطبع `البسط/المقام`، أو البسط وحده إذا كان المقام 1.\n\n"
         "الصيغ: a/b + c/d = (a·d + c·b)/(b·d)؛ a/b − c/d = (a·d − c·b)/(b·d)؛ a/b × c/d = (a·c)/(b·d)؛ a/b ÷ c/d = (a·d)/(b·c).\n\n"
         "تبدأ الآلة بالكسر الأول في المدخل. ثم تأتي n عملية بالصيغة `op c d`: تُجرى العملية بين قيمة الآلة والكسر c/d ويصير الناتج القيمة الجديدة. اعرض القيمة بعد كل عملية. القسمة على كسر قيمته 0 لا تُنفَّذ: اطبع `Tidak bisa dibagi nol` (لا تجوز القسمة على صفر) وتبقى القيمة كما هي.\n\n"
         "مثال للمدخل:\n\n```\n1 2\n4\n+ 1 3\n* 3 5\n/ 0 4\n- 3 2\n```\n\nومخرجه:\n\n```\n5/6\n1/2\nTidak bisa dibagi nol\n-1\n```" + W_AR,
         "السطر الأول: بسط الكسر الابتدائي ومقامه. السطر الثاني: n. ثم n سطرًا فيها عامل (`+` أو `-` أو `*` أو `/`) و c و d.", "سطر لكل عملية: قيمة الآلة في أبسط صورة، أو `Tidak bisa dibagi nol`.", "1 ≤ n ≤ 6؛ كل بسط في المدخل بين −9 و 9؛ كل مقام في المدخل بين 1 و 9."))

soal("perpustakaan-mini", "sulit", "trimmed",
     NAMA + "judul = ['Algoritma', 'Kalkulus', 'Fisika', 'Statistika', 'Jaringan', 'Grafika', 'Logika', 'Aljabar', 'Robotika', 'Kriptografi']\nnb = 3 if i < 2 else r.randint(1, 10)\nna = 2 if i < 2 else r.randint(1, 5)\nq = 6 if i < 2 else r.randint(5, 30)\n"
     "print(nb)\nfor j in r.sample(judul, nb):\n    print(j)\nprint(na)\nfor a in r.sample(nama, na):\n    print(a)\nprint(q)\nfor _ in range(q):\n    if r.randint(0, 2) > 0:\n        print('pinjam', r.randint(1, na), r.randint(1, nb))\n    else:\n        print('kembali', r.randint(1, nb))\n",
     program(r'''
class Buku {
private:
    string judul;
    int peminjam;

public:
    void atur(string j) {
        judul = j;
        peminjam = 0;
    }

    string getJudul() const {
        return judul;
    }

    int getPeminjam() const {
        return peminjam;
    }

    bool dipinjam() const {
        return peminjam != 0;
    }

    void pinjamkan(int nomorAnggota) {
        peminjam = nomorAnggota;
    }

    void kembalikan() {
        peminjam = 0;
    }
};

class Anggota {
private:
    string nama;
    int banyakPinjam;

public:
    void atur(string n) {
        nama = n;
        banyakPinjam = 0;
    }

    string getNama() const {
        return nama;
    }

    bool bolehPinjam() const {
        return banyakPinjam < 2;
    }

    void tambahPinjaman() {
        banyakPinjam++;
    }

    void kurangiPinjaman() {
        banyakPinjam--;
    }
};''', r'''    Buku buku[10];
    Anggota anggota[5];
    int nb, na, q;
    cin >> nb;
    for (int i = 0; i < nb; i++) {
        string judul;
        cin >> judul;
        buku[i].atur(judul);
    }
    cin >> na;
    for (int i = 0; i < na; i++) {
        string nama;
        cin >> nama;
        anggota[i].atur(nama);
    }
    cin >> q;
    for (int i = 0; i < q; i++) {
        string perintah;
        cin >> perintah;
        if (perintah == "pinjam") {
            int a, b;
            cin >> a >> b;
            if (buku[b - 1].dipinjam()) {
                cout << "Sedang dipinjam" << endl;
            } else if (!anggota[a - 1].bolehPinjam()) {
                cout << "Batas pinjam" << endl;
            } else {
                buku[b - 1].pinjamkan(a);
                anggota[a - 1].tambahPinjaman();
                cout << "OK" << endl;
            }
        } else {
            int b;
            cin >> b;
            if (!buku[b - 1].dipinjam()) {
                cout << "Tidak dipinjam" << endl;
            } else {
                anggota[buku[b - 1].getPeminjam() - 1].kurangiPinjaman();
                buku[b - 1].kembalikan();
                cout << "OK" << endl;
            }
        }
    }
    for (int i = 0; i < nb; i++) {
        cout << buku[i].getJudul() << ": ";
        if (buku[i].dipinjam()) {
            cout << "dipinjam " << anggota[buku[i].getPeminjam() - 1].getNama() << endl;
        } else {
            cout << "tersedia" << endl;
        }
    }''', "string"), wajib=W,
     id=("Perpustakaan Mini", "Sebuah perpustakaan kecil punya beberapa buku dan beberapa anggota. Program ini memakai **dua kelas** yang berdiri sendiri-sendiri; `main` yang menghubungkan keduanya lewat nomor.\n\n"
         "Kelas `Buku`: atribut `private` `string judul` dan `int peminjam` (nomor anggota yang sedang meminjam, atau 0 bila buku tersedia); metode `public` `void atur(string j)` (buku tersedia), `string getJudul() const`, `int getPeminjam() const`, `bool dipinjam() const`, `void pinjamkan(int nomorAnggota)` dan `void kembalikan()`.\n\n"
         "Kelas `Anggota`: atribut `private` `string nama` dan `int banyakPinjam`; metode `public` `void atur(string n)` (belum meminjam apa pun), `string getNama() const`, `bool bolehPinjam() const` (`true` bila sedang meminjam **kurang dari 2** buku), `void tambahPinjaman()` dan `void kurangiPinjaman()`.\n\n"
         "Buku dan anggota bernomor mulai dari 1 menurut urutan di masukan. Jalankan q perintah:\n\n"
         "- `pinjam a b` — anggota a meminjam buku b. Bila buku itu sedang dipinjam (oleh siapa pun), cetak `Sedang dipinjam`. Bila tidak, tetapi anggota a sudah meminjam 2 buku, cetak `Batas pinjam`. Selain itu peminjaman dicatat dan cetak `OK`;\n"
         "- `kembali b` — buku b dikembalikan. Bila buku itu tidak sedang dipinjam, cetak `Tidak dipinjam`. Bila sedang dipinjam, buku menjadi tersedia, hitungan pinjaman peminjamnya berkurang satu, dan cetak `OK`.\n\n"
         "Di akhir, untuk tiap buku cetak `<judul>: tersedia` atau `<judul>: dipinjam <nama peminjam>`.\n\n"
         "Contoh masukan:\n\n```\n2\nAlgoritma\nKalkulus\n2\nAdi\nBudi\n5\npinjam 1 1\npinjam 2 1\nkembali 2\nkembali 1\npinjam 2 1\n```\n\nKeluarannya:\n\n```\nOK\nSedang dipinjam\nTidak dipinjam\nOK\nOK\nAlgoritma: dipinjam Budi\nKalkulus: tersedia\n```" + W_ID,
         "Baris pertama: banyak buku, lalu judul tiap buku (satu kata per baris). Kemudian banyak anggota, lalu nama tiap anggota (satu kata per baris). Kemudian q, lalu q baris perintah.", "Satu baris untuk tiap perintah, lalu satu baris untuk tiap buku.", "1 ≤ banyak buku ≤ 10; 1 ≤ banyak anggota ≤ 5; 1 ≤ q ≤ 30; nomor buku dan anggota di perintah selalu ada."),
     en=("A Mini Library", "A small library has some books and some members. This program uses **two classes** that stand on their own; `main` links them through numbers.\n\n"
         "Class `Buku` (book): `private` attributes `string judul` (title) and `int peminjam` (the number of the member who has borrowed it, or 0 when the book is available); `public` methods `void atur(string j)` (the book is available), `string getJudul() const`, `int getPeminjam() const`, `bool dipinjam() const` (is it on loan?), `void pinjamkan(int nomorAnggota)` (lend it to that member) and `void kembalikan()` (take it back).\n\n"
         "Class `Anggota` (member): `private` attributes `string nama` (name) and `int banyakPinjam` (books on loan); `public` methods `void atur(string n)` (nothing borrowed yet), `string getNama() const`, `bool bolehPinjam() const` (`true` when the member currently has **fewer than 2** books), `void tambahPinjaman()` (one more loan) and `void kurangiPinjaman()` (one loan fewer).\n\n"
         "Books and members are numbered from 1 in input order. Carry out q commands:\n\n"
         "- `pinjam a b` — member a borrows book b. When that book is on loan (to anyone), print `Sedang dipinjam` (on loan). Otherwise, when member a already has 2 books, print `Batas pinjam` (loan limit). Otherwise the loan is recorded and you print `OK`;\n"
         "- `kembali b` — book b is returned. When it is not on loan, print `Tidak dipinjam` (not on loan). When it is, the book becomes available, the borrower's loan count goes down by one, and you print `OK`.\n\n"
         "At the end, for every book print `<title>: tersedia` (available) or `<title>: dipinjam <borrower's name>`.\n\n"
         "Sample input:\n\n```\n2\nAlgoritma\nKalkulus\n2\nAdi\nBudi\n5\npinjam 1 1\npinjam 2 1\nkembali 2\nkembali 1\npinjam 2 1\n```\n\nIts output:\n\n```\nOK\nSedang dipinjam\nTidak dipinjam\nOK\nOK\nAlgoritma: dipinjam Budi\nKalkulus: tersedia\n```" + W_EN,
         "First line: the number of books, then the title of each book (one word per line). Then the number of members, then the name of each member (one word per line). Then q, then q command lines.", "One line per command, then one line per book.", "1 ≤ number of books ≤ 10; 1 ≤ number of members ≤ 5; 1 ≤ q ≤ 30; the book and member numbers in the commands always exist."),
     ar=("مكتبة صغيرة", "لمكتبة صغيرة بعض الكتب وبعض الأعضاء. يستعمل هذا البرنامج **صنفين** مستقلين؛ والدالة `main` هي التي تربط بينهما بالأرقام.\n\n"
         "الصنف `Buku` (كتاب): خاصيتان خاصتان `string judul` (العنوان) و `int peminjam` (رقم العضو المستعير، أو 0 إذا كان الكتاب متاحًا)؛ وتوابع عامة `void atur(string j)` (الكتاب متاح) و `string getJudul() const` و `int getPeminjam() const` و `bool dipinjam() const` (هل هو معار؟) و `void pinjamkan(int nomorAnggota)` (إعارته لذلك العضو) و `void kembalikan()` (استرجاعه).\n\n"
         "الصنف `Anggota` (عضو): خاصيتان خاصتان `string nama` (الاسم) و `int banyakPinjam` (عدد الكتب المستعارة)؛ وتوابع عامة `void atur(string n)` (لم يستعر شيئًا بعد) و `string getNama() const` و `bool bolehPinjam() const` (`true` إذا كان عنده الآن **أقل من كتابين**) و `void tambahPinjaman()` (إعارة زائدة) و `void kurangiPinjaman()` (إعارة ناقصة).\n\n"
         "تُرقَّم الكتب والأعضاء ابتداءً من 1 بترتيب المدخل. نفّذ q أمرًا:\n\n"
         "- `pinjam a b` — العضو a يستعير الكتاب b. إذا كان الكتاب معارًا (لأيٍّ كان) فاطبع `Sedang dipinjam` (معار الآن). وإلا فإذا كان عند العضو a كتابان فاطبع `Batas pinjam` (حد الإعارة). وإلا تُدوَّن الإعارة وتطبع `OK`؛\n"
         "- `kembali b` — إرجاع الكتاب b. إذا لم يكن معارًا فاطبع `Tidak dipinjam` (غير معار). وإذا كان معارًا صار متاحًا ونقص عدد إعارات مستعيره واحدًا وتطبع `OK`.\n\n"
         "وفي النهاية اطبع لكل كتاب `<العنوان>: tersedia` (متاح) أو `<العنوان>: dipinjam <اسم المستعير>`.\n\n"
         "مثال للمدخل:\n\n```\n2\nAlgoritma\nKalkulus\n2\nAdi\nBudi\n5\npinjam 1 1\npinjam 2 1\nkembali 2\nkembali 1\npinjam 2 1\n```\n\nومخرجه:\n\n```\nOK\nSedang dipinjam\nTidak dipinjam\nOK\nOK\nAlgoritma: dipinjam Budi\nKalkulus: tersedia\n```" + W_AR,
         "السطر الأول: عدد الكتب، ثم عنوان كل كتاب (كلمة واحدة في كل سطر). ثم عدد الأعضاء، ثم اسم كل عضو (كلمة واحدة في كل سطر). ثم q، ثم q سطر أوامر.", "سطر لكل أمر، ثم سطر لكل كتاب.", "1 ≤ عدد الكتب ≤ 10؛ 1 ≤ عدد الأعضاء ≤ 5؛ 1 ≤ q ≤ 30؛ أرقام الكتب والأعضاء في الأوامر موجودة دائمًا."))

soal("polinom", "sulit", "trimmed",
     "def acak(d):\n    return [r.choice([-1, 1]) * r.randint(1, 9)] + [r.randint(-9, 9) for _ in range(d)]\nd1 = 2 if i < 2 else r.randint(0, 5)\nd2 = r.randint(1, 2) if i < 2 else r.randint(0, 5)\np, q = acak(d1), acak(d2)\n"
     "if i == 2:\n    q = [-v for v in p]\nif i == 3:\n    p, q = acak(0), acak(0)\nif i == 4:\n    q = [-p[0]] + acak(d1)[1:]\nif i == 5:\n    p, q = acak(5), acak(5)\nprint(len(p) - 1, *p)\nprint(len(q) - 1, *q)\nprint(r.randint(-5, 5))\n",
     program(r'''
class Polinom {
private:
    int koef[11];

public:
    void kosongkan() {
        for (int i = 0; i <= 10; i++) {
            koef[i] = 0;
        }
    }

    void setKoef(int pangkat, int nilai) {
        koef[pangkat] = nilai;
    }

    int derajat() const {
        for (int i = 10; i > 0; i--) {
            if (koef[i] != 0) {
                return i;
            }
        }
        return 0;
    }

    Polinom tambah(const Polinom &lain) const {
        Polinom hasil;
        for (int i = 0; i <= 10; i++) {
            hasil.koef[i] = koef[i] + lain.koef[i];
        }
        return hasil;
    }

    Polinom kali(const Polinom &lain) const {
        Polinom hasil;
        hasil.kosongkan();
        for (int i = 0; i <= derajat(); i++) {
            for (int j = 0; j <= lain.derajat(); j++) {
                hasil.koef[i + j] += koef[i] * lain.koef[j];
            }
        }
        return hasil;
    }

    int nilai(int x) const {
        int hasil = 0;
        for (int i = derajat(); i >= 0; i--) {
            hasil = hasil * x + koef[i];
        }
        return hasil;
    }

    void tampil() const {
        for (int i = derajat(); i >= 0; i--) {
            cout << koef[i];
            if (i > 0) {
                cout << " ";
            }
        }
        cout << endl;
    }
};

void baca(Polinom &p) {
    int d;
    cin >> d;
    p.kosongkan();
    for (int i = d; i >= 0; i--) {
        int k;
        cin >> k;
        p.setKoef(i, k);
    }
}''', r'''    Polinom p, q;
    int x;
    baca(p);
    baca(q);
    cin >> x;
    Polinom jumlah = p.tambah(q);
    Polinom hasilKali = p.kali(q);
    cout << "Jumlah: ";
    jumlah.tampil();
    cout << "Kali: ";
    hasilKali.tampil();
    cout << "Nilai: " << p.nilai(x) << " " << q.nilai(x) << endl;'''), wajib=W,
     id=("Kelas Polinom", "Polinom seperti x² + 2x − 3 bisa disimpan sebagai array koefisien: `koef[i]` adalah koefisien dari xⁱ. Untuk polinom tadi, `koef[2] = 1`, `koef[1] = 2`, `koef[0] = −3`, dan koefisien lainnya 0.\n\n"
         "Tulis kelas `Polinom` dengan atribut `private` `int koef[11]` dan metode `public`:\n\n"
         "- `void kosongkan()` — menjadikan semua koefisien 0;\n- `void setKoef(int pangkat, int nilai)`;\n- `int derajat() const` — pangkat tertinggi yang koefisiennya bukan 0; bila semua koefisien 0, derajatnya 0;\n"
         "- `Polinom tambah(const Polinom &lain) const` — mengembalikan polinom baru, jumlah keduanya;\n- `Polinom kali(const Polinom &lain) const` — mengembalikan polinom baru, hasil kali keduanya: koefisien xⁱ dikali koefisien xʲ menambah koefisien xⁱ⁺ʲ;\n"
         "- `int nilai(int x) const` — nilai polinom untuk x tertentu;\n- `void tampil() const` — mencetak koefisien dari pangkat `derajat()` turun sampai pangkat 0, dipisah satu spasi.\n\n"
         "Baca dua polinom P dan Q serta sebuah bilangan x. Cetak P + Q, P × Q, lalu nilai P(x) dan Q(x).\n\n"
         "Contoh: P = x² + 2x − 3, Q = −x² + 4, x = 2. Masukannya:\n\n```\n2 1 2 -3\n2 -1 0 4\n2\n```\n\nKeluarannya:\n\n```\nJumlah: 2 1\nKali: -1 -2 7 8 -12\nNilai: 5 0\n```\n\n"
         "P + Q = 2x + 1: suku x² saling menghapus, jadi derajatnya turun menjadi 1 dan hanya dua koefisien yang dicetak. Bila P + Q bernilai nol seluruhnya, yang dicetak `Jumlah: 0`." + W_ID,
         "Baris pertama: derajat P, lalu koefisien-koefisiennya dari pangkat tertinggi sampai pangkat 0. Baris kedua: sama, untuk Q. Baris ketiga: x.", "Tiga baris: `Jumlah: ` dan koefisien P + Q; `Kali: ` dan koefisien P × Q; `Nilai: ` diikuti P(x) dan Q(x).", "0 ≤ derajat P, derajat Q ≤ 5; tiap koefisien antara −9 dan 9; koefisien pangkat tertinggi di masukan tidak pernah 0; −5 ≤ x ≤ 5."),
     en=("A Polynomial Class", "A polynomial such as x² + 2x − 3 can be stored as an array of coefficients: `koef[i]` is the coefficient of xⁱ. For that polynomial `koef[2] = 1`, `koef[1] = 2`, `koef[0] = −3`, and all other coefficients are 0.\n\n"
         "Write a class `Polinom` with the `private` attribute `int koef[11]` and the `public` methods:\n\n"
         "- `void kosongkan()` — makes every coefficient 0;\n- `void setKoef(int pangkat, int nilai)` — sets the coefficient of the given power;\n- `int derajat() const` — the degree: the highest power whose coefficient is not 0; when all coefficients are 0, the degree is 0;\n"
         "- `Polinom tambah(const Polinom &lain) const` — returns a new polynomial, the sum of the two;\n- `Polinom kali(const Polinom &lain) const` — returns a new polynomial, their product: the coefficient of xⁱ times the coefficient of xʲ adds to the coefficient of xⁱ⁺ʲ;\n"
         "- `int nilai(int x) const` — the value of the polynomial for a given x;\n- `void tampil() const` — prints the coefficients from power `derajat()` down to power 0, separated by single spaces.\n\n"
         "Read two polynomials P and Q and a number x. Print P + Q (`Jumlah`), P × Q (`Kali`), then the values P(x) and Q(x) (`Nilai`).\n\n"
         "Example: P = x² + 2x − 3, Q = −x² + 4, x = 2. The input:\n\n```\n2 1 2 -3\n2 -1 0 4\n2\n```\n\nIts output:\n\n```\nJumlah: 2 1\nKali: -1 -2 7 8 -12\nNilai: 5 0\n```\n\n"
         "P + Q = 2x + 1: the x² terms cancel, so the degree drops to 1 and only two coefficients are printed. When P + Q is zero everywhere, the line is `Jumlah: 0`." + W_EN,
         "First line: the degree of P, then its coefficients from the highest power down to power 0. Second line: the same for Q. Third line: x.", "Three lines: `Jumlah: ` and the coefficients of P + Q; `Kali: ` and the coefficients of P × Q; `Nilai: ` followed by P(x) and Q(x).", "0 ≤ degree of P, degree of Q ≤ 5; every coefficient is between −9 and 9; the coefficient of the highest power in the input is never 0; −5 ≤ x ≤ 5."),
     ar=("صنف كثير الحدود", "كثير حدود مثل x² + 2x − 3 يمكن تخزينه مصفوفةَ معاملات: `koef[i]` هو معامل xⁱ. لكثير الحدود ذاك `koef[2] = 1` و `koef[1] = 2` و `koef[0] = −3`، وسائر المعاملات 0.\n\n"
         "اكتب الصنف `Polinom` وله الخاصية الخاصة `int koef[11]` والتوابع العامة:\n\n"
         "- `void kosongkan()` — يجعل كل المعاملات 0؛\n- `void setKoef(int pangkat, int nilai)` — يضع معامل الأس المعطى؛\n- `int derajat() const` — الدرجة: أعلى أس معامله ليس 0؛ وإذا كانت كل المعاملات 0 فالدرجة 0؛\n"
         "- `Polinom tambah(const Polinom &lain) const` — يُرجع كثير حدود جديدًا هو مجموعهما؛\n- `Polinom kali(const Polinom &lain) const` — يُرجع كثير حدود جديدًا هو حاصل ضربهما: معامل xⁱ في معامل xʲ يُضاف إلى معامل xⁱ⁺ʲ؛\n"
         "- `int nilai(int x) const` — قيمة كثير الحدود عند x معيّن؛\n- `void tampil() const` — يطبع المعاملات من الأس `derajat()` نزولًا إلى الأس 0، تفصل بينها مسافة واحدة.\n\n"
         "اقرأ كثيرَي حدود P و Q وعددًا x. اطبع P + Q (`Jumlah`) و P × Q (`Kali`) ثم القيمتين P(x) و Q(x) (`Nilai`).\n\n"
         "مثال: P = x² + 2x − 3 و Q = −x² + 4 و x = 2. المدخل:\n\n```\n2 1 2 -3\n2 -1 0 4\n2\n```\n\nومخرجه:\n\n```\nJumlah: 2 1\nKali: -1 -2 7 8 -12\nNilai: 5 0\n```\n\n"
         "P + Q = 2x + 1: حدّا x² يلغي أحدهما الآخر، فتنزل الدرجة إلى 1 ويُطبع معاملان فقط. وإذا كان P + Q صفرًا كله فالسطر `Jumlah: 0`." + W_AR,
         "السطر الأول: درجة P ثم معاملاته من أعلى أس إلى الأس 0. السطر الثاني: مثله للحدودية Q. السطر الثالث: x.", "ثلاثة أسطر: `Jumlah: ` ومعاملات P + Q؛ `Kali: ` ومعاملات P × Q؛ `Nilai: ` تليها P(x) و Q(x).", "0 ≤ درجة P، درجة Q ≤ 5؛ كل معامل بين −9 و 9؛ معامل أعلى أس في المدخل لا يكون 0 أبدًا؛ −5 ≤ x ≤ 5."))

tulis(__file__, "DDP101", 13, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
