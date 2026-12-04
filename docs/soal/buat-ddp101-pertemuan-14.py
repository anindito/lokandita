#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-14.json.

DDP101 pertemuan 14 — File Handling dan Exception. Konsep yang diizinkan:
konsep pertemuan 1–13 ditambah FILE_IO dan EXCEPTION. Tanpa constructor /
destructor, inheritance, virtual, operator overloading, template, kontainer
STL, variabel referensi, `nullptr` / `auto` / range-for (MODERN_CPP).
32 soal: 8 / 8 / 6 / 6 / 4.

Silabus pertemuan 14: ifstream / ofstream / fstream, membuka dan menutup,
membaca (getline, >>, get) dan menulis (<<) berkas teks, mode (ios::app,
ios::binary), seekg / tellg, berkas biner, status berkas; try / throw / catch,
beberapa catch, catch (...), exception baku (runtime_error, invalid_argument,
out_of_range), exception pada operasi berkas, stack unwinding, validasi
masukan dengan exception, mencatat galat (log), pulih dari galat.

Penilai hanya memberi masukan baku dan membandingkan keluaran baku; tidak ada
berkas data yang disiapkan. Karena itu setiap soal berkas berbentuk: baca data
dari masukan baku, tulis ke berkas di direktori kerja, tutup, buka lagi, dan
cetak jawaban dari apa yang DIBACA KEMBALI dari berkas. Semua tes satu soal
berjalan berurutan di direktori yang sama, jadi berkas peninggalan tes
sebelumnya bisa masih ada: setiap solusi membuka berkas keluarannya dengan
mode menimpa lebih dulu, dan kasus "berkas tidak ada" memakai nama yang tidak
pernah dibuat program (`tidak-ada.txt`, `hilang.txt`).

Tidak dibuatkan soal:
- kelas exception sendiri turunan std::exception — butuh INHERITANCE; gantinya
  struct biasa yang dilempar sebagai nilai (soal tumpukan-aman);
- RAII — butuh constructor / destructor;
- `what()` dari exception yang dilempar pustaka baku (stoi, at, new) — teksnya
  tergantung implementasi; semua pesan disediakan program sendiri;
- put, seekp / tellp, bad() — tidak menambah apa pun yang tampak di keluaran
  dibanding <<, seekg / tellg dan `!f` yang sudah dipakai;
- exception yang lolos dari main — menghentikan program, tidak bisa dinilai.

Setiap soal mensyaratkan FILE_IO (14 soal), EXCEPTION (14 soal) atau keduanya
(4 soal) di kode mahasiswa (keputusan pemilik): keluaran benar tanpa itu
mendapat CONCEPT_NOT_MET (setengah nilai).

    python3 docs/soal/buat-ddp101-pertemuan-14.py
"""
from bangun import program, soal, tulis

F = ("FILE_IO",)
E = ("EXCEPTION",)
FE = ("FILE_IO", "EXCEPTION")

F_ID = "\n\n**Soal ini mensyaratkan berkas** (`ofstream`, `ifstream` atau `fstream`): keluaran yang benar tanpa menulis dan membaca berkas hanya mendapat setengah nilai."
F_EN = "\n\n**This problem requires files** (`ofstream`, `ifstream` or `fstream`): correct output without writing and reading a file gets only half the marks."
F_AR = "\n\n**هذه المسألة تشترط الملفات** (`ofstream` أو `ifstream` أو `fstream`): المخرج الصحيح بلا كتابة ملف وقراءته ينال نصف الدرجة فقط."
E_ID = "\n\n**Soal ini mensyaratkan exception** (`try`, `throw`, `catch`): keluaran yang benar tanpa exception hanya mendapat setengah nilai."
E_EN = "\n\n**This problem requires exceptions** (`try`, `throw`, `catch`): correct output without exceptions gets only half the marks."
E_AR = "\n\n**هذه المسألة تشترط الاستثناءات** (`try` و `throw` و `catch`): المخرج الصحيح بلا استثناءات ينال نصف الدرجة فقط."
FE_ID = "\n\n**Soal ini mensyaratkan berkas dan exception** (`ofstream` / `ifstream` serta `try`, `throw`, `catch`): keluaran yang benar tanpa keduanya hanya mendapat setengah nilai."
FE_EN = "\n\n**This problem requires files and exceptions** (`ofstream` / `ifstream` as well as `try`, `throw`, `catch`): correct output without both gets only half the marks."
FE_AR = "\n\n**هذه المسألة تشترط الملفات والاستثناءات** (`ofstream` / `ifstream` وكذلك `try` و `throw` و `catch`): المخرج الصحيح بلا الاثنين معًا ينال نصف الدرجة فقط."

# Potongan generator yang dipakai banyak soal.
NAMA = 'nama = ["ani", "budi", "citra", "dedi", "eka", "fajar", "gita", "hadi", "indah", "joko", "kiki", "lina", "made", "nanda", "oki", "putri"]\n'
KATA = 'kata = ["buku", "meja", "pintu", "air", "kopi", "jalan", "rumah", "hujan", "pagi", "malam", "kota", "laut", "angin", "batu", "kayu", "api"]\n'

# ============================== MUDAH SEKALI (8) ==============================

soal("tulis-lalu-baca", "mudah_sekali", "trimmed", "print(r.randint(1, 1000) if i % 2 == 0 else r.randint(-1000, 0))\n",
     program("", r'''    int n;
    cin >> n;
    ofstream tulis("angka.txt");
    tulis << n << endl;
    tulis.close();
    ifstream baca("angka.txt");
    int isi;
    baca >> isi;
    baca.close();
    cout << "Isi berkas: " << isi << endl;''', "fstream"), wajib=F,
     id=("Tulis lalu Baca", "Program bisa menyimpan data ke **berkas** (file) supaya data itu tidak hilang. Di C++, `ofstream` dipakai untuk menulis ke berkas dan `ifstream` untuk membacanya; keduanya ada di `<fstream>` dan dipakai seperti `cout` dan `cin`.\n\n"
         "Baca satu bilangan bulat dari masukan. Lalu:\n\n1. buka berkas `angka.txt` untuk ditulis (`ofstream tulis(\"angka.txt\");`), tulis bilangan itu, lalu tutup dengan `close()`;\n2. buka berkas yang sama untuk dibaca (`ifstream baca(\"angka.txt\");`), baca bilangannya ke variabel **lain**;\n3. cetak `Isi berkas: ` diikuti bilangan yang dibaca dari berkas.\n\n"
         "Untuk masukan `42` keluarannya `Isi berkas: 42`." + F_ID,
         "Satu bilangan bulat.", "Satu baris: `Isi berkas: ` diikuti bilangan yang dibaca dari berkas.", "Bilangan antara −1000 dan 1000."),
     en=("Write then Read", "A program can store data in a **file** so that the data is not lost. In C++, `ofstream` writes to a file and `ifstream` reads from it; both live in `<fstream>` and are used like `cout` and `cin`.\n\n"
         "Read one integer from the input. Then:\n\n1. open the file `angka.txt` for writing (`ofstream tulis(\"angka.txt\");`), write the number, and close it with `close()`;\n2. open the same file for reading (`ifstream baca(\"angka.txt\");`) and read the number into **another** variable;\n3. print `Isi berkas: ` (\"file contents\") followed by the number read from the file.\n\n"
         "For the input `42` the output is `Isi berkas: 42`." + F_EN,
         "One integer.", "One line: `Isi berkas: ` followed by the number read from the file.", "The number is between −1000 and 1000."),
     ar=("اكتب ثم اقرأ", "يستطيع البرنامج حفظ البيانات في **ملف** حتى لا تضيع. في ++C يُستعمل `ofstream` للكتابة في ملف و `ifstream` للقراءة منه؛ وكلاهما في `<fstream>` ويُستعملان مثل `cout` و `cin`.\n\n"
         "اقرأ عددًا صحيحًا واحدًا من المدخل. ثم:\n\n1. افتح الملف `angka.txt` للكتابة (`ofstream tulis(\"angka.txt\");`) واكتب العدد فيه ثم أغلقه بـ `close()`؛\n2. افتح الملف نفسه للقراءة (`ifstream baca(\"angka.txt\");`) واقرأ العدد في متغير **آخر**؛\n3. اطبع `Isi berkas: ` (أي «محتوى الملف») يليه العدد المقروء من الملف.\n\n"
         "للمدخل `42` يكون المخرج `Isi berkas: 42`." + F_AR,
         "عدد صحيح واحد.", "سطر واحد: `Isi berkas: ` يليه العدد المقروء من الملف.", "العدد بين −1000 و 1000."))

soal("simpan-nama", "mudah_sekali", "trimmed",
     'depan = ["Ani", "Budi", "Citra", "Dedi", "Eka", "Fajar", "Gita", "Hadi"]\nbelakang = ["Putri", "Santoso", "Wijaya", "Lestari", "Pratama", "Hidayat"]\n'
     "k = 2 if i == 0 else 1 if i == 1 else r.randint(1, 3)\nprint(\" \".join([r.choice(depan)] + r.sample(belakang, k - 1)))\n",
     program("", r'''    string nama;
    getline(cin, nama);
    ofstream tulis("nama.txt");
    tulis << nama << endl;
    tulis.close();
    ifstream baca("nama.txt");
    string isi;
    getline(baca, isi);
    baca.close();
    cout << "Halo, " << isi << "!" << endl;''', "fstream", "string"), wajib=F,
     id=("Simpan Nama", "Baca satu baris berisi nama lengkap (boleh lebih dari satu kata). Tulis nama itu ke berkas `nama.txt`, tutup berkasnya, lalu buka lagi untuk dibaca.\n\n"
         "`baca >> isi` hanya mengambil satu kata. Untuk mengambil **satu baris utuh** dari berkas, pakai `getline(baca, isi)` — sama seperti `getline(cin, …)`.\n\n"
         "Cetak `Halo, ` diikuti nama yang dibaca dari berkas dan tanda seru.\n\nUntuk masukan `Citra Lestari` keluarannya `Halo, Citra Lestari!`." + F_ID,
         "Satu baris: nama, satu sampai tiga kata.", "Satu baris: `Halo, <nama>!`", "Panjang nama paling banyak 40 karakter."),
     en=("Save a Name", "Read one line holding a full name (it may have more than one word). Write the name to the file `nama.txt`, close the file, then open it again for reading.\n\n"
         "`baca >> isi` takes only one word. To take **one whole line** from a file, use `getline(baca, isi)` — just like `getline(cin, …)`.\n\n"
         "Print `Halo, ` followed by the name read from the file and an exclamation mark.\n\nFor the input `Citra Lestari` the output is `Halo, Citra Lestari!`." + F_EN,
         "One line: a name of one to three words.", "One line: `Halo, <name>!`", "The name is at most 40 characters long."),
     ar=("احفظ الاسم", "اقرأ سطرًا واحدًا فيه اسم كامل (قد يكون أكثر من كلمة). اكتب الاسم في الملف `nama.txt` وأغلق الملف ثم افتحه من جديد للقراءة.\n\n"
         "`baca >> isi` تأخذ كلمة واحدة فقط. لأخذ **سطر كامل** من الملف استعمل `getline(baca, isi)` — تمامًا مثل `getline(cin, …)`.\n\n"
         "اطبع `Halo, ` يليه الاسم المقروء من الملف ثم علامة تعجب.\n\nللمدخل `Citra Lestari` يكون المخرج `Halo, Citra Lestari!`." + F_AR,
         "سطر واحد: اسم من كلمة إلى ثلاث كلمات.", "سطر واحد: `Halo, <الاسم>!`", "طول الاسم 40 محرفًا على الأكثر."))

soal("jumlah-dari-berkas", "mudah_sekali", "trimmed",
     "n = 3 if i == 0 else 5 if i == 1 else 1 if i == 2 else r.randint(2, 20)\nprint(n)\nprint(\" \".join(str(r.randint(-100, 100)) for _ in range(n)))\n",
     program("", r'''    int n;
    cin >> n;
    ofstream tulis("data.txt");
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        tulis << x << endl;
    }
    tulis.close();
    ifstream baca("data.txt");
    int x;
    int jumlah = 0;
    while (baca >> x) {
        jumlah = jumlah + x;
    }
    baca.close();
    cout << "Jumlah: " << jumlah << endl;''', "fstream"), wajib=F,
     id=("Jumlah dari Berkas", "Baca n bilangan bulat dan tulis ke berkas `data.txt`, satu bilangan per baris. Tutup berkasnya.\n\n"
         "Buka lagi `data.txt` untuk dibaca, lalu jumlahkan **semua bilangan di dalamnya** tanpa memakai n: perulangan `while (baca >> x)` berjalan selama masih ada bilangan yang berhasil dibaca dan berhenti sendiri di akhir berkas.\n\n"
         "Cetak `Jumlah: ` diikuti hasilnya. Untuk bilangan `4 -1 7` keluarannya `Jumlah: 10`." + F_ID,
         "Baris pertama n. Baris kedua n bilangan bulat.", "Satu baris: `Jumlah: ` diikuti jumlah semua bilangan di berkas.", "1 ≤ n ≤ 20; tiap bilangan antara −100 dan 100."),
     en=("Sum from a File", "Read n integers and write them to the file `data.txt`, one number per line. Close the file.\n\n"
         "Open `data.txt` again for reading and add up **all the numbers in it** without using n: the loop `while (baca >> x)` runs as long as a number was read successfully and stops by itself at the end of the file.\n\n"
         "Print `Jumlah: ` (\"sum\") followed by the result. For the numbers `4 -1 7` the output is `Jumlah: 10`." + F_EN,
         "The first line holds n. The second line holds n integers.", "One line: `Jumlah: ` followed by the sum of all numbers in the file.", "1 ≤ n ≤ 20; every number is between −100 and 100."),
     ar=("المجموع من الملف", "اقرأ n عددًا صحيحًا واكتبها في الملف `data.txt`، عددًا في كل سطر. أغلق الملف.\n\n"
         "افتح `data.txt` من جديد للقراءة واجمع **كل الأعداد التي فيه** دون استعمال n: الحلقة `while (baca >> x)` تستمر ما دامت قراءة عدد تنجح وتتوقف من تلقاء نفسها عند نهاية الملف.\n\n"
         "اطبع `Jumlah: ` (أي «المجموع») يليه الناتج. للأعداد `4 -1 7` يكون المخرج `Jumlah: 10`." + F_AR,
         "السطر الأول n. السطر الثاني n عددًا صحيحًا.", "سطر واحد: `Jumlah: ` يليه مجموع كل أعداد الملف.", "1 ≤ n ≤ 20؛ كل عدد بين −100 و 100."))

soal("berkas-tidak-ada", "mudah_sekali", "trimmed",
     "ada = i % 2 == 0 if i < 4 else r.random() < 0.5\nprint(r.randint(1, 999))\nprint(\"catatan.txt\" if ada else \"tidak-ada.txt\")\n",
     program("", r'''    int x;
    string nama;
    cin >> x >> nama;
    ofstream tulis("catatan.txt");
    tulis << x << endl;
    tulis.close();
    ifstream baca(nama.c_str());
    if (!baca.is_open()) {
        cout << "Gagal membuka berkas" << endl;
    } else {
        int isi;
        baca >> isi;
        baca.close();
        cout << "Isi: " << isi << endl;
    }''', "fstream", "string"), wajib=F,
     id=("Berkas Tidak Ada", "Membuka berkas untuk dibaca bisa **gagal**, misalnya karena berkasnya tidak ada. Program yang baik selalu memeriksanya dengan `is_open()` sebelum membaca.\n\n"
         "Baca sebuah bilangan x dan sebuah nama berkas. Tulis x ke berkas `catatan.txt` dan tutup. Lalu coba buka berkas yang namanya dibaca tadi dengan `ifstream`:\n\n"
         "- kalau tidak bisa dibuka, cetak `Gagal membuka berkas`;\n- kalau bisa, baca bilangan di dalamnya dan cetak `Isi: ` diikuti bilangan itu.\n\n"
         "Nama berkas di masukan selalu `catatan.txt` atau `tidak-ada.txt`. Program tidak pernah membuat `tidak-ada.txt`, jadi berkas itu memang tidak ada.\n\n"
         "Contoh: masukan `25` dan `catatan.txt` → `Isi: 25`; masukan `25` dan `tidak-ada.txt` → `Gagal membuka berkas`." + F_ID,
         "Baris pertama x. Baris kedua nama berkas yang dicoba dibuka.", "Satu baris: `Isi: x` atau `Gagal membuka berkas`.", "1 ≤ x ≤ 999"),
     en=("The File Is Not There", "Opening a file for reading can **fail**, for instance because the file does not exist. A good program always checks with `is_open()` before reading.\n\n"
         "Read a number x and a file name. Write x to the file `catatan.txt` and close it. Then try to open the file whose name was read, with `ifstream`:\n\n"
         "- if it cannot be opened, print `Gagal membuka berkas` (\"failed to open the file\");\n- if it can, read the number in it and print `Isi: ` followed by that number.\n\n"
         "The file name in the input is always `catatan.txt` or `tidak-ada.txt`. The program never creates `tidak-ada.txt`, so that file really does not exist.\n\n"
         "Examples: input `25` and `catatan.txt` → `Isi: 25`; input `25` and `tidak-ada.txt` → `Gagal membuka berkas`." + F_EN,
         "The first line holds x. The second line holds the name of the file to try to open.", "One line: `Isi: x` or `Gagal membuka berkas`.", "1 ≤ x ≤ 999"),
     ar=("الملف غير موجود", "قد **يفشل** فتح ملف للقراءة، مثلًا لأن الملف غير موجود. البرنامج الجيد يتحقق دائمًا بـ `is_open()` قبل القراءة.\n\n"
         "اقرأ عددًا x واسم ملف. اكتب x في الملف `catatan.txt` وأغلقه. ثم حاول فتح الملف الذي قُرئ اسمه بـ `ifstream`:\n\n"
         "- إن تعذّر فتحه فاطبع `Gagal membuka berkas` (أي «فشل فتح الملف»)؛\n- وإن فُتح فاقرأ العدد الذي فيه واطبع `Isi: ` يليه ذلك العدد.\n\n"
         "اسم الملف في المدخل دائمًا `catatan.txt` أو `tidak-ada.txt`. البرنامج لا ينشئ `tidak-ada.txt` أبدًا، فهذا الملف غير موجود فعلًا.\n\n"
         "أمثلة: المدخل `25` و `catatan.txt` ← `Isi: 25`؛ المدخل `25` و `tidak-ada.txt` ← `Gagal membuka berkas`." + F_AR,
         "السطر الأول x. السطر الثاني اسم الملف المراد فتحه.", "سطر واحد: `Isi: x` أو `Gagal membuka berkas`.", "1 ≤ x ≤ 999"))

soal("bagi-aman", "mudah_sekali", "trimmed",
     "a = r.randint(0, 1000)\nb = 0 if i in (1, 4, 7) else r.randint(1, 50)\nprint(a, b)\n",
     program("", r'''    int a, b;
    cin >> a >> b;
    try {
        if (b == 0) {
            throw "Tidak bisa membagi dengan nol";
        }
        cout << "Hasil: " << a / b << endl;
    } catch (const char *pesan) {
        cout << "Galat: " << pesan << endl;
    }'''), wajib=E,
     id=("Bagi dengan Aman", "Membagi bilangan bulat dengan nol membuat program berhenti mendadak. **Exception** adalah cara C++ menangani keadaan seperti itu: kode yang menemukan masalah **melempar** (`throw`) sesuatu, dan blok `catch` **menangkapnya**.\n\n"
         "```\ntry {\n    if (b == 0) {\n        throw \"Tidak bisa membagi dengan nol\";\n    }\n    // pembagian dilakukan di sini\n} catch (const char *pesan) {\n    // pesan berisi teks yang dilempar\n}\n```\n\n"
         "Begitu `throw` dijalankan, sisa blok `try` dilewati dan program melompat ke `catch`.\n\n"
         "Baca a dan b. Kalau b bukan nol, cetak `Hasil: ` diikuti a / b (pembagian bulat). Kalau b nol, lempar teks di atas dan di blok `catch` cetak `Galat: ` diikuti teks itu.\n\n"
         "Contoh: `17 5` → `Hasil: 3`; `8 0` → `Galat: Tidak bisa membagi dengan nol`." + E_ID,
         "Satu baris berisi a dan b.", "Satu baris: `Hasil: ` diikuti a / b, atau `Galat: Tidak bisa membagi dengan nol`.", "0 ≤ a ≤ 1000; 0 ≤ b ≤ 50"),
     en=("Safe Division", "Dividing an integer by zero makes a program stop abruptly. An **exception** is the C++ way of handling such a situation: the code that finds the problem **throws** (`throw`) something, and a `catch` block **catches** it.\n\n"
         "```\ntry {\n    if (b == 0) {\n        throw \"Tidak bisa membagi dengan nol\";\n    }\n    // the division goes here\n} catch (const char *pesan) {\n    // pesan holds the text that was thrown\n}\n```\n\n"
         "As soon as `throw` runs, the rest of the `try` block is skipped and the program jumps to `catch`.\n\n"
         "Read a and b. If b is not zero, print `Hasil: ` (\"result\") followed by a / b (integer division). If b is zero, throw the text above (\"cannot divide by zero\") and in the `catch` block print `Galat: ` (\"error\") followed by that text.\n\n"
         "Examples: `17 5` → `Hasil: 3`; `8 0` → `Galat: Tidak bisa membagi dengan nol`." + E_EN,
         "One line with a and b.", "One line: `Hasil: ` followed by a / b, or `Galat: Tidak bisa membagi dengan nol`.", "0 ≤ a ≤ 1000; 0 ≤ b ≤ 50"),
     ar=("قسمة آمنة", "قسمة عدد صحيح على صفر توقف البرنامج فجأة. **الاستثناء** هو طريقة ++C لمعالجة حالة كهذه: الكود الذي يكتشف المشكلة **يرمي** (`throw`) شيئًا، وكتلة `catch` **تلتقطه**.\n\n"
         "```\ntry {\n    if (b == 0) {\n        throw \"Tidak bisa membagi dengan nol\";\n    }\n    // القسمة تُجرى هنا\n} catch (const char *pesan) {\n    // pesan يحمل النص المرمي\n}\n```\n\n"
         "ما إن تُنفَّذ `throw` حتى يُتخطّى باقي كتلة `try` ويقفز البرنامج إلى `catch`.\n\n"
         "اقرأ a و b. إن لم يكن b صفرًا فاطبع `Hasil: ` (أي «الناتج») يليه a / b (قسمة صحيحة). وإن كان b صفرًا فارمِ النص أعلاه (أي «لا يمكن القسمة على صفر») واطبع في كتلة `catch` العبارة `Galat: ` (أي «خطأ») يليها ذلك النص.\n\n"
         "أمثلة: `17 5` ← `Hasil: 3`؛ `8 0` ← `Galat: Tidak bisa membagi dengan nol`." + E_AR,
         "سطر واحد فيه a و b.", "سطر واحد: `Hasil: ` يليه a / b، أو `Galat: Tidak bisa membagi dengan nol`.", "0 ≤ a ≤ 1000؛ 0 ≤ b ≤ 50"))

soal("umur-valid", "mudah_sekali", "trimmed",
     "print({0: r.randint(1, 99), 1: r.randint(-50, -2), 2: 0, 3: 150, 4: 151, 5: -1}.get(i, r.choice([r.randint(0, 150), r.randint(0, 150), r.randint(-50, -1), r.randint(151, 300)])))\n",
     program("", r'''    int umur;
    cin >> umur;
    try {
        if (umur < 0 || umur > 150) {
            throw string("Umur tidak valid");
        }
        cout << "Umur: " << umur << " tahun" << endl;
    } catch (string pesan) {
        cout << "Galat: " << pesan << endl;
    }''', "string"), wajib=E,
     id=("Umur yang Valid", "Yang dilempar dengan `throw` boleh berupa `string`. Blok `catch`-nya harus menyebut tipe yang sama: `catch (string pesan)`.\n\n"
         "Baca sebuah umur. Umur yang masuk akal ada di antara 0 dan 150 (termasuk keduanya). Di dalam blok `try`:\n\n- kalau umur di luar rentang itu, jalankan `throw string(\"Umur tidak valid\");`\n- kalau tidak, cetak `Umur: ` diikuti umurnya dan kata ` tahun`.\n\n"
         "Di blok `catch`, cetak `Galat: ` diikuti pesan yang ditangkap.\n\nContoh: `19` → `Umur: 19 tahun`; `-3` → `Galat: Umur tidak valid`." + E_ID,
         "Satu bilangan bulat: umur.", "Satu baris: `Umur: <umur> tahun` atau `Galat: Umur tidak valid`.", "Umur antara −50 dan 300."),
     en=("A Valid Age", "What `throw` throws may be a `string`. Its `catch` block must name the same type: `catch (string pesan)`.\n\n"
         "Read an age (`umur`). A sensible age lies between 0 and 150 (both included). Inside the `try` block:\n\n- if the age is outside that range, run `throw string(\"Umur tidak valid\");` (\"invalid age\")\n- otherwise print `Umur: ` followed by the age and the word ` tahun` (\"years\").\n\n"
         "In the `catch` block print `Galat: ` (\"error\") followed by the message that was caught.\n\nExamples: `19` → `Umur: 19 tahun`; `-3` → `Galat: Umur tidak valid`." + E_EN,
         "One integer: the age.", "One line: `Umur: <age> tahun` or `Galat: Umur tidak valid`.", "The age is between −50 and 300."),
     ar=("عمر صالح", "ما ترميه `throw` يجوز أن يكون `string`. وكتلة `catch` يجب أن تذكر النوع نفسه: `catch (string pesan)`.\n\n"
         "اقرأ عمرًا (`umur`). العمر المعقول بين 0 و 150 (بما فيهما). داخل كتلة `try`:\n\n- إن كان العمر خارج هذا المجال فنفّذ `throw string(\"Umur tidak valid\");` (أي «عمر غير صالح»)\n- وإلا فاطبع `Umur: ` يليه العمر ثم الكلمة ` tahun` (أي «سنة»).\n\n"
         "في كتلة `catch` اطبع `Galat: ` (أي «خطأ») تليها الرسالة الملتقطة.\n\nأمثلة: `19` ← `Umur: 19 tahun`؛ `-3` ← `Galat: Umur tidak valid`." + E_AR,
         "عدد صحيح واحد: العمر.", "سطر واحد: `Umur: <العمر> tahun` أو `Galat: Umur tidak valid`.", "العمر بين −50 و 300."))

soal("kode-galat", "mudah_sekali", "trimmed",
     "print({0: r.randint(1, 99), 1: r.randint(102, 200), 2: r.randint(-100, -2), 3: 0, 4: 100, 5: 101, 6: -1}.get(i,r.choice([r.randint(0, 100), r.randint(0, 100), r.randint(-100, -1), r.randint(101, 200)])))\n",
     program("", r'''    int nilai;
    cin >> nilai;
    try {
        if (nilai < 0) {
            throw 1;
        }
        if (nilai > 100) {
            throw 2;
        }
        cout << "Nilai diterima: " << nilai << endl;
    } catch (int kode) {
        cout << "Galat kode " << kode << endl;
    }'''), wajib=E,
     id=("Kode Galat", "Yang dilempar boleh juga sebuah bilangan, misalnya **kode galat**: `throw 1;` ditangkap oleh `catch (int kode)`.\n\n"
         "Baca sebuah nilai ujian. Di dalam blok `try`:\n\n- kalau nilai kurang dari 0, lempar `1`;\n- kalau nilai lebih dari 100, lempar `2`;\n- kalau tidak, cetak `Nilai diterima: ` diikuti nilainya.\n\n"
         "Di blok `catch`, cetak `Galat kode ` diikuti kode yang ditangkap.\n\nContoh: `85` → `Nilai diterima: 85`; `120` → `Galat kode 2`; `-7` → `Galat kode 1`." + E_ID,
         "Satu bilangan bulat: nilai.", "Satu baris: `Nilai diterima: <nilai>` atau `Galat kode <kode>`.", "Nilai antara −100 dan 200."),
     en=("Error Codes", "What is thrown may also be a number, for instance an **error code**: `throw 1;` is caught by `catch (int kode)`.\n\n"
         "Read an exam mark (`nilai`). Inside the `try` block:\n\n- if the mark is below 0, throw `1`;\n- if the mark is above 100, throw `2`;\n- otherwise print `Nilai diterima: ` (\"mark accepted\") followed by the mark.\n\n"
         "In the `catch` block print `Galat kode ` (\"error code\") followed by the code that was caught.\n\nExamples: `85` → `Nilai diterima: 85`; `120` → `Galat kode 2`; `-7` → `Galat kode 1`." + E_EN,
         "One integer: the mark.", "One line: `Nilai diterima: <mark>` or `Galat kode <code>`.", "The mark is between −100 and 200."),
     ar=("رموز الأخطاء", "يجوز أيضًا أن يكون المرمي عددًا، مثل **رمز خطأ**: `throw 1;` تلتقطها `catch (int kode)`.\n\n"
         "اقرأ درجة امتحان (`nilai`). داخل كتلة `try`:\n\n- إن كانت الدرجة أقل من 0 فارمِ `1`؛\n- إن كانت أكبر من 100 فارمِ `2`؛\n- وإلا فاطبع `Nilai diterima: ` (أي «قُبلت الدرجة») تليها الدرجة.\n\n"
         "في كتلة `catch` اطبع `Galat kode ` (أي «رمز الخطأ») يليه الرمز الملتقط.\n\nأمثلة: `85` ← `Nilai diterima: 85`؛ `120` ← `Galat kode 2`؛ `-7` ← `Galat kode 1`." + E_AR,
         "عدد صحيح واحد: الدرجة.", "سطر واحد: `Nilai diterima: <الدرجة>` أو `Galat kode <الرمز>`.", "الدرجة بين −100 و 200."))

soal("stok-tidak-cukup", "mudah_sekali", "trimmed",
     "s = r.randint(1, 100)\nm = r.randint(1, s) if i % 2 == 0 else r.randint(s + 1, s + 50)\nif i == 2:\n    m = s\nprint(s, m)\n",
     program(r'''
int ambil(int stok, int minta) {
    if (minta > stok) {
        throw runtime_error("Stok tidak cukup");
    }
    return stok - minta;
}''', r'''    int stok, minta;
    cin >> stok >> minta;
    try {
        int sisa = ambil(stok, minta);
        cout << "Sisa stok: " << sisa << endl;
    } catch (const exception &e) {
        cout << "Galat: " << e.what() << endl;
    }''', "stdexcept"), wajib=E,
     id=("Stok Tidak Cukup", "C++ menyediakan tipe exception siap pakai di `<stdexcept>`, misalnya `runtime_error`. Pesannya diberikan saat melempar dan dibaca kembali dengan `what()`:\n\n"
         "```\nthrow runtime_error(\"Stok tidak cukup\");\n…\ncatch (const exception &e) {\n    cout << e.what();\n}\n```\n\n"
         "Exception biasanya dilempar **di dalam fungsi** dan ditangkap oleh pemanggilnya. Tulis fungsi `int ambil(int stok, int minta)` yang mengembalikan sisa stok (stok − minta), atau melempar `runtime_error(\"Stok tidak cukup\")` kalau minta lebih besar dari stok.\n\n"
         "Di `main`, baca stok dan minta, panggil `ambil` di dalam `try`, lalu cetak `Sisa stok: ` diikuti hasilnya. Kalau ada exception, cetak `Galat: ` diikuti `e.what()`.\n\n"
         "Contoh: `10 4` → `Sisa stok: 6`; `10 15` → `Galat: Stok tidak cukup`." + E_ID,
         "Satu baris berisi stok dan minta.", "Satu baris: `Sisa stok: <sisa>` atau `Galat: Stok tidak cukup`.", "1 ≤ stok ≤ 100; 1 ≤ minta ≤ 150"),
     en=("Not Enough Stock", "C++ offers ready-made exception types in `<stdexcept>`, for example `runtime_error`. Its message is given when throwing and read back with `what()`:\n\n"
         "```\nthrow runtime_error(\"Stok tidak cukup\");\n…\ncatch (const exception &e) {\n    cout << e.what();\n}\n```\n\n"
         "An exception is usually thrown **inside a function** and caught by its caller. Write a function `int ambil(int stok, int minta)` (take `minta` items from a stock of `stok`) that returns the remaining stock (stok − minta), or throws `runtime_error(\"Stok tidak cukup\")` (\"not enough stock\") when minta is larger than stok.\n\n"
         "In `main`, read stok and minta, call `ambil` inside a `try`, and print `Sisa stok: ` (\"remaining stock\") followed by the result. If an exception arrives, print `Galat: ` followed by `e.what()`.\n\n"
         "Examples: `10 4` → `Sisa stok: 6`; `10 15` → `Galat: Stok tidak cukup`." + E_EN,
         "One line with stok and minta.", "One line: `Sisa stok: <remaining>` or `Galat: Stok tidak cukup`.", "1 ≤ stok ≤ 100; 1 ≤ minta ≤ 150"),
     ar=("المخزون لا يكفي", "توفّر ++C أنواع استثناءات جاهزة في `<stdexcept>`، مثل `runtime_error`. تُعطى رسالته عند الرمي وتُقرأ بـ `what()`:\n\n"
         "```\nthrow runtime_error(\"Stok tidak cukup\");\n…\ncatch (const exception &e) {\n    cout << e.what();\n}\n```\n\n"
         "يُرمى الاستثناء عادةً **داخل دالة** ويلتقطه من استدعاها. اكتب الدالة `int ambil(int stok, int minta)` (سحب `minta` قطعة من مخزون قدره `stok`) التي تُرجع المخزون المتبقي (stok − minta)، أو ترمي `runtime_error(\"Stok tidak cukup\")` (أي «المخزون لا يكفي») إذا كان minta أكبر من stok.\n\n"
         "في `main` اقرأ stok و minta واستدعِ `ambil` داخل `try` ثم اطبع `Sisa stok: ` (أي «المخزون المتبقي») يليه الناتج. وإذا وصل استثناء فاطبع `Galat: ` يليه `e.what()`.\n\n"
         "أمثلة: `10 4` ← `Sisa stok: 6`؛ `10 15` ← `Galat: Stok tidak cukup`." + E_AR,
         "سطر واحد فيه stok و minta.", "سطر واحد: `Sisa stok: <المتبقي>` أو `Galat: Stok tidak cukup`.", "1 ≤ stok ≤ 100؛ 1 ≤ minta ≤ 150"))

# ================================= MUDAH (8) =================================

soal("nomori-baris", "mudah", "trimmed",
     KATA + "n = 2 if i == 0 else 3 if i == 1 else 1 if i == 2 else r.randint(2, 12)\nprint(n)\nfor _ in range(n):\n    print(\" \".join(r.choice(kata) for _ in range(r.randint(1, 5))))\n",
     program("", r'''    int n;
    cin >> n;
    cin.ignore();
    ofstream tulis("catatan.txt");
    for (int k = 0; k < n; k++) {
        string baris;
        getline(cin, baris);
        tulis << baris << endl;
    }
    tulis.close();
    ifstream baca("catatan.txt");
    string baris;
    int nomor = 0;
    while (getline(baca, baris)) {
        nomor++;
        cout << nomor << ": " << baris << endl;
    }
    baca.close();
    cout << "Banyak baris: " << nomor << endl;''', "fstream", "string"), wajib=F,
     id=("Nomori Baris", "Baca n baris teks dan tulis semuanya ke berkas `catatan.txt`. Tutup berkasnya, lalu buka lagi untuk dibaca.\n\n"
         "Baca berkas itu baris demi baris dengan `while (getline(baca, baris))` — perulangan ini berhenti sendiri di akhir berkas. Cetak setiap baris dengan nomor urutnya di depan, lalu di akhir cetak banyak baris yang ditemukan di berkas.\n\n"
         "Ingat: sesudah `cin >> n` masih ada sisa ganti baris di masukan; buang dulu dengan `cin.ignore()` sebelum `getline` yang pertama.\n\n"
         "Contoh masukan:\n\n```\n2\nkopi pagi\nhujan\n```\n\nKeluarannya:\n\n```\n1: kopi pagi\n2: hujan\nBanyak baris: 2\n```" + F_ID,
         "Baris pertama n. Lalu n baris teks; tiap baris berisi satu sampai lima kata huruf kecil dipisah satu spasi.", "Tiap baris berkas sebagai `<nomor>: <isi baris>`, lalu `Banyak baris: <n>`.", "1 ≤ n ≤ 12"),
     en=("Number the Lines", "Read n lines of text and write them all to the file `catatan.txt`. Close the file, then open it again for reading.\n\n"
         "Read the file line by line with `while (getline(baca, baris))` — this loop stops by itself at the end of the file. Print every line with its number in front, and at the end print how many lines were found in the file (`Banyak baris` = \"number of lines\").\n\n"
         "Remember: after `cin >> n` a newline is still left in the input; discard it with `cin.ignore()` before the first `getline`.\n\n"
         "Example input:\n\n```\n2\nkopi pagi\nhujan\n```\n\nIts output:\n\n```\n1: kopi pagi\n2: hujan\nBanyak baris: 2\n```" + F_EN,
         "The first line holds n. Then n lines of text; each line has one to five lowercase words separated by single spaces.", "Every line of the file as `<number>: <the line>`, then `Banyak baris: <n>`.", "1 ≤ n ≤ 12"),
     ar=("رقّم السطور", "اقرأ n سطرًا من النص واكتبها كلها في الملف `catatan.txt`. أغلق الملف ثم افتحه من جديد للقراءة.\n\n"
         "اقرأ الملف سطرًا سطرًا بـ `while (getline(baca, baris))` — هذه الحلقة تتوقف من تلقاء نفسها عند نهاية الملف. اطبع كل سطر ورقمه أمامه، ثم اطبع في النهاية عدد السطور التي وُجدت في الملف (`Banyak baris` أي «عدد السطور»).\n\n"
         "تذكّر: بعد `cin >> n` يبقى في المدخل محرف سطر جديد؛ تخلّص منه بـ `cin.ignore()` قبل أول `getline`.\n\n"
         "مثال للمدخل:\n\n```\n2\nkopi pagi\nhujan\n```\n\nومخرجه:\n\n```\n1: kopi pagi\n2: hujan\nBanyak baris: 2\n```" + F_AR,
         "السطر الأول n. ثم n سطرًا من النص؛ في كل سطر كلمة إلى خمس كلمات بحروف صغيرة تفصل بينها مسافة واحدة.", "كل سطر من الملف بالشكل `<الرقم>: <السطر>` ثم `Banyak baris: <n>`.", "1 ≤ n ≤ 12"))

soal("tambah-ke-berkas", "mudah", "trimmed",
     "n = 2 if i == 0 else 3 if i == 1 else r.randint(1, 8)\nm = 2 if i == 0 else 1 if i == 1 else 0 if i == 2 else r.randint(1, 8)\n"
     "print(n)\nprint(\" \".join(str(r.randint(1, 99)) for _ in range(n)))\nprint(m)\nprint(\" \".join(str(r.randint(1, 99)) for _ in range(m)))\n",
     program("", r'''    int n, m;
    cin >> n;
    ofstream awal("log.txt");
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        awal << x << endl;
    }
    awal.close();
    cin >> m;
    ofstream tambah("log.txt", ios::app);
    for (int k = 0; k < m; k++) {
        int x;
        cin >> x;
        tambah << x << endl;
    }
    tambah.close();
    ifstream baca("log.txt");
    int x;
    int banyak = 0;
    while (baca >> x) {
        if (banyak > 0) {
            cout << " ";
        }
        cout << x;
        banyak++;
    }
    baca.close();
    cout << endl;
    cout << "Banyak: " << banyak << endl;''', "fstream"), wajib=F,
     id=("Tambah ke Berkas", "`ofstream f(\"log.txt\");` **menghapus** isi lama berkas. Supaya tulisan baru ditaruh **di belakang** isi yang sudah ada, buka berkas dengan mode tambah: `ofstream f(\"log.txt\", ios::app);`.\n\n"
         "Masukan berisi dua kelompok bilangan.\n\n1. Tulis kelompok pertama ke `log.txt` dengan mode biasa (isi lama terhapus), satu bilangan per baris, lalu tutup.\n2. Buka `log.txt` lagi dengan `ios::app`, tulis kelompok kedua, lalu tutup.\n3. Buka `log.txt` untuk dibaca. Cetak semua bilangan di dalamnya dalam satu baris dipisah spasi, lalu di baris berikutnya `Banyak: ` diikuti banyak bilangan yang terbaca.\n\n"
         "Langkah 1 **harus** memakai mode biasa: program dijalankan berkali-kali, dan `log.txt` dari percobaan sebelumnya bisa masih ada.\n\n"
         "Contoh: kelompok pertama `5 8`, kelompok kedua `3 9` → baris pertama `5 8 3 9`, baris kedua `Banyak: 4`." + F_ID,
         "Baris pertama n, baris kedua n bilangan (kelompok pertama). Baris ketiga m, baris keempat m bilangan (kelompok kedua; baris ini kosong kalau m = 0).", "Baris pertama: semua bilangan di berkas, dipisah satu spasi. Baris kedua: `Banyak: <banyak bilangan>`.", "1 ≤ n ≤ 8; 0 ≤ m ≤ 8; tiap bilangan antara 1 dan 99."),
     en=("Append to a File", "`ofstream f(\"log.txt\");` **erases** the old contents of the file. To put new text **after** what is already there, open the file in append mode: `ofstream f(\"log.txt\", ios::app);`.\n\n"
         "The input holds two groups of numbers.\n\n1. Write the first group to `log.txt` in the ordinary mode (old contents erased), one number per line, and close it.\n2. Open `log.txt` again with `ios::app`, write the second group, and close it.\n3. Open `log.txt` for reading. Print all the numbers in it on one line separated by spaces, then on the next line `Banyak: ` (\"how many\") followed by how many numbers were read.\n\n"
         "Step 1 **must** use the ordinary mode: the program is run many times, and `log.txt` from an earlier run may still be there.\n\n"
         "Example: first group `5 8`, second group `3 9` → first line `5 8 3 9`, second line `Banyak: 4`." + F_EN,
         "Line one holds n, line two the n numbers (first group). Line three holds m, line four the m numbers (second group; this line is empty when m = 0).", "First line: all numbers in the file, separated by single spaces. Second line: `Banyak: <how many numbers>`.", "1 ≤ n ≤ 8; 0 ≤ m ≤ 8; every number is between 1 and 99."),
     ar=("أضف إلى الملف", "`ofstream f(\"log.txt\");` **تمحو** المحتوى القديم للملف. لوضع الكتابة الجديدة **بعد** الموجود، افتح الملف بوضع الإلحاق: `ofstream f(\"log.txt\", ios::app);`.\n\n"
         "في المدخل مجموعتان من الأعداد.\n\n1. اكتب المجموعة الأولى في `log.txt` بالوضع العادي (يُمحى القديم)، عددًا في كل سطر، ثم أغلقه.\n2. افتح `log.txt` من جديد بـ `ios::app` واكتب المجموعة الثانية ثم أغلقه.\n3. افتح `log.txt` للقراءة. اطبع كل الأعداد التي فيه في سطر واحد تفصل بينها مسافات، ثم في السطر التالي `Banyak: ` (أي «العدد») يليه عدد الأعداد المقروءة.\n\n"
         "الخطوة 1 **يجب** أن تستعمل الوضع العادي: البرنامج يُشغَّل مرات كثيرة، وقد يبقى `log.txt` من تشغيل سابق.\n\n"
         "مثال: المجموعة الأولى `5 8` والثانية `3 9` ← السطر الأول `5 8 3 9` والسطر الثاني `Banyak: 4`." + F_AR,
         "السطر الأول n والسطر الثاني n عددًا (المجموعة الأولى). السطر الثالث m والسطر الرابع m عددًا (المجموعة الثانية؛ يكون هذا السطر فارغًا إذا كان m = 0).", "السطر الأول: كل أعداد الملف تفصل بينها مسافة واحدة. السطر الثاني: `Banyak: <عدد الأعداد>`.", "1 ≤ n ≤ 8؛ 0 ≤ m ≤ 8؛ كل عدد بين 1 و 99."))

soal("salin-genap", "mudah", "trimmed",
     "n = 5 if i == 0 else 4 if i == 1 else r.randint(1, 15)\na = [r.randint(1, 200) for _ in range(n)]\nif i == 2:\n    a = [x * 2 + 1 for x in a]\nif i == 3:\n    a = [x * 2 for x in a]\nprint(n)\nprint(\" \".join(map(str, a)))\n",
     program("", r'''    int n;
    cin >> n;
    ofstream asal("asal.txt");
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        asal << x << endl;
    }
    asal.close();
    ifstream baca("asal.txt");
    ofstream genap("genap.txt");
    int x;
    while (baca >> x) {
        if (x % 2 == 0) {
            genap << x << endl;
        }
    }
    baca.close();
    genap.close();
    ifstream hasil("genap.txt");
    int banyak = 0;
    while (hasil >> x) {
        cout << x << endl;
        banyak++;
    }
    hasil.close();
    cout << "Banyak: " << banyak << endl;''', "fstream"), wajib=F,
     id=("Salin yang Genap", "Sebuah program boleh membuka dua berkas sekaligus: satu dibaca, satu ditulis. Begitulah cara **menyaring** isi berkas.\n\n"
         "1. Baca n bilangan dan tulis ke `asal.txt`, satu per baris. Tutup.\n2. Buka `asal.txt` untuk dibaca dan `genap.txt` untuk ditulis. Salin **hanya bilangan genap** dari `asal.txt` ke `genap.txt`, dengan urutan yang sama. Tutup keduanya.\n3. Buka `genap.txt` untuk dibaca, cetak isinya satu bilangan per baris, lalu cetak `Banyak: ` diikuti banyak bilangan di dalamnya.\n\n"
         "Kalau tidak ada bilangan genap, keluarannya hanya `Banyak: 0`.\n\nContoh: bilangan `7 4 10 3 6` → baris-baris `4`, `10`, `6`, lalu `Banyak: 3`." + F_ID,
         "Baris pertama n. Baris kedua n bilangan bulat.", "Isi `genap.txt`, satu bilangan per baris, lalu `Banyak: <banyak bilangan genap>`.", "1 ≤ n ≤ 15; tiap bilangan antara 1 dan 401."),
     en=("Copy the Even Ones", "A program may have two files open at once: one being read, one being written. That is how the contents of a file are **filtered**.\n\n"
         "1. Read n numbers and write them to `asal.txt` (\"source\"), one per line. Close it.\n2. Open `asal.txt` for reading and `genap.txt` (\"even\") for writing. Copy **only the even numbers** from `asal.txt` to `genap.txt`, in the same order. Close both.\n3. Open `genap.txt` for reading, print its contents one number per line, then print `Banyak: ` (\"how many\") followed by how many numbers it holds.\n\n"
         "If there is no even number, the output is just `Banyak: 0`.\n\nExample: the numbers `7 4 10 3 6` → the lines `4`, `10`, `6`, then `Banyak: 3`." + F_EN,
         "The first line holds n. The second line holds n integers.", "The contents of `genap.txt`, one number per line, then `Banyak: <how many even numbers>`.", "1 ≤ n ≤ 15; every number is between 1 and 401."),
     ar=("انسخ الأعداد الزوجية", "يجوز أن يفتح البرنامج ملفين معًا: واحدًا للقراءة وآخر للكتابة. هكذا **يُصفّى** محتوى ملف.\n\n"
         "1. اقرأ n عددًا واكتبها في `asal.txt` (أي «الأصل»)، عددًا في كل سطر. أغلقه.\n2. افتح `asal.txt` للقراءة و `genap.txt` (أي «زوجي») للكتابة. انسخ **الأعداد الزوجية فقط** من `asal.txt` إلى `genap.txt` بالترتيب نفسه. أغلق الاثنين.\n3. افتح `genap.txt` للقراءة واطبع محتواه عددًا في كل سطر، ثم اطبع `Banyak: ` (أي «العدد») يليه عدد ما فيه من أعداد.\n\n"
         "إن لم يوجد عدد زوجي فالمخرج هو `Banyak: 0` فقط.\n\nمثال: الأعداد `7 4 10 3 6` ← السطور `4` و `10` و `6` ثم `Banyak: 3`." + F_AR,
         "السطر الأول n. السطر الثاني n عددًا صحيحًا.", "محتوى `genap.txt`، عددًا في كل سطر، ثم `Banyak: <عدد الأعداد الزوجية>`.", "1 ≤ n ≤ 15؛ كل عدد بين 1 و 401."))

soal("nilai-tertinggi", "mudah", "trimmed",
     NAMA + "n = 3 if i == 0 else 4 if i == 1 else 1 if i == 3 else r.randint(2, 10)\norang = r.sample(nama, n)\nnilai = [r.randint(0, 100) for _ in range(n)]\n"
     "if i == 2:\n    nilai[-1] = nilai[0] = 100\nprint(n)\nfor a, b in zip(orang, nilai):\n    print(a, b)\n",
     program("", r'''    int n;
    cin >> n;
    ofstream tulis("nilai.txt");
    for (int k = 0; k < n; k++) {
        string nama;
        int nilai;
        cin >> nama >> nilai;
        tulis << nama << " " << nilai << endl;
    }
    tulis.close();
    ifstream baca("nilai.txt");
    string nama, terbaik;
    int nilai;
    int tertinggi = -1;
    int jumlah = 0;
    while (baca >> nama >> nilai) {
        jumlah = jumlah + nilai;
        if (nilai > tertinggi) {
            tertinggi = nilai;
            terbaik = nama;
        }
    }
    baca.close();
    cout << "Tertinggi: " << terbaik << " " << tertinggi << endl;
    cout << "Jumlah: " << jumlah << endl;''', "fstream", "string"), wajib=F,
     id=("Nilai Tertinggi", "Berkas teks sering menyimpan **catatan**: satu baris per orang, dengan beberapa kolom dipisah spasi.\n\n"
         "Baca n catatan berisi nama dan nilai, lalu tulis ke `nilai.txt` dengan bentuk `nama nilai`, satu catatan per baris. Tutup berkasnya.\n\n"
         "Buka lagi `nilai.txt` dan baca catatan demi catatan dengan `while (baca >> nama >> nilai)`. Cetak:\n\n- `Tertinggi: ` diikuti nama dan nilai pemilik nilai tertinggi (kalau ada yang sama, ambil yang lebih dulu ada di berkas);\n- `Jumlah: ` diikuti jumlah semua nilai.\n\n"
         "Contoh: catatan `ani 70`, `budi 85`, `citra 60` → `Tertinggi: budi 85` lalu `Jumlah: 215`." + F_ID,
         "Baris pertama n. Lalu n baris, masing-masing berisi nama (satu kata) dan nilai.", "Dua baris: `Tertinggi: <nama> <nilai>` dan `Jumlah: <jumlah>`.", "1 ≤ n ≤ 10; 0 ≤ nilai ≤ 100; semua nama berbeda."),
     en=("The Highest Mark", "Text files often hold **records**: one line per person, with a few columns separated by spaces.\n\n"
         "Read n records of a name (`nama`) and a mark (`nilai`), and write them to `nilai.txt` in the form `nama nilai`, one record per line. Close the file.\n\n"
         "Open `nilai.txt` again and read record after record with `while (baca >> nama >> nilai)`. Print:\n\n- `Tertinggi: ` (\"highest\") followed by the name and the mark of the highest mark's owner (on a tie, the one that comes first in the file);\n- `Jumlah: ` (\"sum\") followed by the sum of all marks.\n\n"
         "Example: the records `ani 70`, `budi 85`, `citra 60` → `Tertinggi: budi 85` then `Jumlah: 215`." + F_EN,
         "The first line holds n. Then n lines, each with a name (one word) and a mark.", "Two lines: `Tertinggi: <name> <mark>` and `Jumlah: <sum>`.", "1 ≤ n ≤ 10; 0 ≤ mark ≤ 100; all names differ."),
     ar=("أعلى درجة", "كثيرًا ما تحفظ الملفات النصية **سجلات**: سطر لكل شخص فيه عدة أعمدة تفصل بينها مسافات.\n\n"
         "اقرأ n سجلًّا فيه اسم (`nama`) ودرجة (`nilai`)، واكتبها في `nilai.txt` بالشكل `nama nilai`، سجلًّا في كل سطر. أغلق الملف.\n\n"
         "افتح `nilai.txt` من جديد واقرأ سجلًّا بعد سجل بـ `while (baca >> nama >> nilai)`. اطبع:\n\n- `Tertinggi: ` (أي «الأعلى») يليه اسم صاحب أعلى درجة ودرجته (عند التساوي خذ الأسبق في الملف)؛\n- `Jumlah: ` (أي «المجموع») يليه مجموع كل الدرجات.\n\n"
         "مثال: السجلات `ani 70` و `budi 85` و `citra 60` ← `Tertinggi: budi 85` ثم `Jumlah: 215`." + F_AR,
         "السطر الأول n. ثم n سطرًا في كل منها اسم (كلمة واحدة) ودرجة.", "سطران: `Tertinggi: <الاسم> <الدرجة>` و `Jumlah: <المجموع>`.", "1 ≤ n ≤ 10؛ 0 ≤ الدرجة ≤ 100؛ كل الأسماء مختلفة."))

soal("tiga-catch", "mudah", "trimmed",
     "print({0: r.randint(1, 500), 1: r.randint(-99, -1), 2: 0, 3: r.randint(1001, 5000), 4: 1000, 5: 1001, 6: 1}.get(i, r.choice([r.randint(1, 1000), r.randint(-999, -1), 0, r.randint(1001, 9999)])))\n",
     program(r'''
int periksa(int n) {
    if (n < 0) {
        throw n;
    }
    if (n == 0) {
        throw string("nol");
    }
    if (n > 1000) {
        throw runtime_error("terlalu besar");
    }
    return n * 2;
}''', r'''    int n;
    cin >> n;
    try {
        int hasil = periksa(n);
        cout << "Hasil: " << hasil << endl;
    } catch (int kode) {
        cout << "Galat int: " << kode << endl;
    } catch (string pesan) {
        cout << "Galat teks: " << pesan << endl;
    } catch (const exception &e) {
        cout << "Galat baku: " << e.what() << endl;
    }''', "stdexcept", "string"), wajib=E,
     id=("Tiga Macam Catch", "Satu blok `try` boleh diikuti **beberapa** blok `catch`. Yang dijalankan adalah blok yang tipenya cocok dengan apa yang dilempar.\n\n"
         "Tulis fungsi `int periksa(int n)`:\n\n- kalau n negatif, lempar n itu sendiri (sebuah `int`);\n- kalau n nol, lempar `string(\"nol\")`;\n- kalau n lebih dari 1000, lempar `runtime_error(\"terlalu besar\")`;\n- selain itu kembalikan n × 2.\n\n"
         "Di `main`, baca n dan panggil `periksa(n)` di dalam `try` dengan tiga blok `catch`:\n\n- berhasil → `Hasil: ` diikuti nilai kembaliannya;\n- `catch (int kode)` → `Galat int: ` diikuti kodenya;\n- `catch (string pesan)` → `Galat teks: ` diikuti pesannya;\n- `catch (const exception &e)` → `Galat baku: ` diikuti `e.what()`.\n\n"
         "Simpan dulu nilai kembalian `periksa(n)` di sebuah variabel, baru cetak: kalau pemanggilan ditaruh langsung di dalam `cout << \"Hasil: \" << …`, kata `Hasil: ` bisa sudah tercetak sebelum exception dilempar.\n\nContoh: `21` → `Hasil: 42`; `-5` → `Galat int: -5`; `0` → `Galat teks: nol`; `2000` → `Galat baku: terlalu besar`." + E_ID,
         "Satu bilangan bulat n.", "Satu baris, salah satu dari empat bentuk di atas.", "−999 ≤ n ≤ 9999"),
     en=("Three Kinds of Catch", "One `try` block may be followed by **several** `catch` blocks. The one that runs is the block whose type matches what was thrown.\n\n"
         "Write a function `int periksa(int n)` (\"check\"):\n\n- if n is negative, throw n itself (an `int`);\n- if n is zero, throw `string(\"nol\")` (\"zero\");\n- if n is above 1000, throw `runtime_error(\"terlalu besar\")` (\"too large\");\n- otherwise return n × 2.\n\n"
         "In `main`, read n and call `periksa(n)` inside a `try` with three `catch` blocks:\n\n- success → `Hasil: ` followed by the returned value;\n- `catch (int kode)` → `Galat int: ` followed by the code;\n- `catch (string pesan)` → `Galat teks: ` followed by the message;\n- `catch (const exception &e)` → `Galat baku: ` followed by `e.what()`.\n\n"
         "Store the value returned by `periksa(n)` in a variable first and print afterwards: with the call placed directly inside `cout << \"Hasil: \" << …`, the word `Hasil: ` may already be printed before the exception is thrown.\n\nExamples: `21` → `Hasil: 42`; `-5` → `Galat int: -5`; `0` → `Galat teks: nol`; `2000` → `Galat baku: terlalu besar`." + E_EN,
         "One integer n.", "One line, in one of the four forms above.", "−999 ≤ n ≤ 9999"),
     ar=("ثلاثة أنواع من catch", "يجوز أن تتبع كتلةَ `try` واحدة **عدةُ** كتل `catch`. والتي تُنفَّذ هي الكتلة التي يطابق نوعها ما رُمي.\n\n"
         "اكتب الدالة `int periksa(int n)` (أي «افحص»):\n\n- إن كان n سالبًا فارمِ n نفسه (وهو `int`)؛\n- إن كان n صفرًا فارمِ `string(\"nol\")` (أي «صفر»)؛\n- إن كان n أكبر من 1000 فارمِ `runtime_error(\"terlalu besar\")` (أي «كبير جدًّا»)؛\n- وإلا فأرجع n × 2.\n\n"
         "في `main` اقرأ n واستدعِ `periksa(n)` داخل `try` لها ثلاث كتل `catch`:\n\n- عند النجاح ← `Hasil: ` تليها القيمة المُرجعة؛\n- `catch (int kode)` ← `Galat int: ` يليها الرمز؛\n- `catch (string pesan)` ← `Galat teks: ` تليها الرسالة؛\n- `catch (const exception &e)` ← `Galat baku: ` يليها `e.what()`.\n\n"
         "خزّن أولًا القيمة التي تُرجعها `periksa(n)` في متغير ثم اطبع: إذا وُضع الاستدعاء مباشرة داخل `cout << \"Hasil: \" << …` فقد تُطبع الكلمة `Hasil: ` قبل رمي الاستثناء.\n\nأمثلة: `21` ← `Hasil: 42`؛ `-5` ← `Galat int: -5`؛ `0` ← `Galat teks: nol`؛ `2000` ← `Galat baku: terlalu besar`." + E_AR,
         "عدد صحيح واحد n.", "سطر واحد بأحد الأشكال الأربعة أعلاه.", "−999 ≤ n ≤ 9999"))

soal("indeks-aman", "mudah", "trimmed",
     "n = 4 if i == 0 else 3 if i == 1 else r.randint(1, 10)\nq = 3 if i < 2 else r.randint(1, 8)\nprint(n)\nprint(\" \".join(str(r.randint(-99, 99)) for _ in range(n)))\nprint(q)\n"
     "t = [r.randint(-3, n + 2) for _ in range(q)]\nif i == 0:\n    t = [r.randint(0, n - 1), n, r.randint(0, n - 1)]\nif i == 1:\n    t = [-1, r.randint(0, n - 1), n + 1]\nif i == 2:\n    t = [r.randint(0, n - 1) for _ in range(q)]\nprint(\" \".join(map(str, t)))\n",
     program(r'''
int ambil(int a[], int n, int k) {
    if (k < 0 || k >= n) {
        throw out_of_range("Indeks di luar batas");
    }
    return a[k];
}''', r'''    int a[10];
    int n, q;
    cin >> n;
    for (int k = 0; k < n; k++) {
        cin >> a[k];
    }
    cin >> q;
    int gagal = 0;
    for (int t = 0; t < q; t++) {
        int k;
        cin >> k;
        try {
            int nilai = ambil(a, n, k);
            cout << "a[" << k << "] = " << nilai << endl;
        } catch (const exception &e) {
            cout << "Galat: " << e.what() << endl;
            gagal++;
        }
    }
    cout << "Gagal: " << gagal << endl;''', "stdexcept"), wajib=E,
     id=("Indeks yang Aman", "C++ tidak memeriksa indeks array: `a[k]` dengan k di luar batas diam-diam membaca memori lain. Pemeriksaannya harus ditulis sendiri.\n\n"
         "Tulis fungsi `int ambil(int a[], int n, int k)` yang mengembalikan `a[k]` kalau 0 ≤ k < n, dan selain itu melempar `out_of_range(\"Indeks di luar batas\")` (dari `<stdexcept>`).\n\n"
         "Baca sebuah array berisi n bilangan, lalu q indeks. Untuk tiap indeks k, panggil `ambil` di dalam `try`:\n\n- berhasil → cetak `a[k] = nilai`, misalnya `a[2] = 15`;\n- gagal → cetak `Galat: ` diikuti `e.what()`.\n\n"
         "`try` dan `catch` ada **di dalam perulangan**, jadi sesudah sebuah galat program terus mengerjakan indeks berikutnya. Di akhir, cetak `Gagal: ` diikuti banyak indeks yang gagal.\n\n"
         "Contoh: array `10 20 15`, indeks `2 3 0` →\n\n```\na[2] = 15\nGalat: Indeks di luar batas\na[0] = 10\nGagal: 1\n```" + E_ID,
         "Baris pertama n, baris kedua n bilangan. Baris ketiga q, baris keempat q indeks.", "Satu baris untuk tiap indeks, lalu `Gagal: <banyak galat>`.", "1 ≤ n ≤ 10; 1 ≤ q ≤ 8; isi array antara −99 dan 99; tiap indeks antara −3 dan n + 2."),
     en=("A Safe Index", "C++ does not check array indices: `a[k]` with k out of bounds silently reads some other memory. The check has to be written by hand.\n\n"
         "Write a function `int ambil(int a[], int n, int k)` (\"fetch\") that returns `a[k]` when 0 ≤ k < n, and otherwise throws `out_of_range(\"Indeks di luar batas\")` (\"index out of bounds\"; from `<stdexcept>`).\n\n"
         "Read an array of n numbers, then q indices. For every index k, call `ambil` inside a `try`:\n\n- success → print `a[k] = value`, for example `a[2] = 15`;\n- failure → print `Galat: ` followed by `e.what()`.\n\n"
         "The `try` and `catch` are **inside the loop**, so after an error the program goes on with the next index. At the end print `Gagal: ` (\"failed\") followed by the number of indices that failed.\n\n"
         "Example: the array `10 20 15`, the indices `2 3 0` →\n\n```\na[2] = 15\nGalat: Indeks di luar batas\na[0] = 10\nGagal: 1\n```" + E_EN,
         "Line one holds n, line two the n numbers. Line three holds q, line four the q indices.", "One line per index, then `Gagal: <number of errors>`.", "1 ≤ n ≤ 10; 1 ≤ q ≤ 8; array values between −99 and 99; every index between −3 and n + 2."),
     ar=("فهرس آمن", "لا تتحقق ++C من فهارس المصفوفات: `a[k]` مع k خارج الحدود تقرأ بصمت ذاكرة أخرى. يجب كتابة التحقق يدويًّا.\n\n"
         "اكتب الدالة `int ambil(int a[], int n, int k)` (أي «خذ») التي تُرجع `a[k]` إذا كان 0 ≤ k < n، وإلا ترمي `out_of_range(\"Indeks di luar batas\")` (أي «الفهرس خارج الحدود»؛ من `<stdexcept>`).\n\n"
         "اقرأ مصفوفة من n عددًا ثم q فهرسًا. لكل فهرس k استدعِ `ambil` داخل `try`:\n\n- عند النجاح ← اطبع `a[k] = القيمة`، مثل `a[2] = 15`؛\n- عند الفشل ← اطبع `Galat: ` يليها `e.what()`.\n\n"
         "`try` و `catch` **داخل الحلقة**، فبعد الخطأ يواصل البرنامج مع الفهرس التالي. في النهاية اطبع `Gagal: ` (أي «فشل») يليه عدد الفهارس التي فشلت.\n\n"
         "مثال: المصفوفة `10 20 15` والفهارس `2 3 0` ←\n\n```\na[2] = 15\nGalat: Indeks di luar batas\na[0] = 10\nGagal: 1\n```" + E_AR,
         "السطر الأول n والسطر الثاني n عددًا. السطر الثالث q والسطر الرابع q فهرسًا.", "سطر لكل فهرس ثم `Gagal: <عدد الأخطاء>`.", "1 ≤ n ≤ 10؛ 1 ≤ q ≤ 8؛ قيم المصفوفة بين −99 و 99؛ كل فهرس بين −3 و n + 2."))

soal("angka-atau-bukan", "mudah", "trimmed",
     "buruk = [\"abc\", \"12a\", \"x9\", \"-5\", \"3.5\", \"1,000\", \"dua\", \"7!\", \"+4\", \"0x1f\"]\nn = 4 if i == 0 else 3 if i == 1 else r.randint(1, 10)\n"
     "t = [r.choice(buruk) if r.random() < 0.4 else str(r.randint(0, 9999)) for _ in range(n)]\nif i == 0:\n    t = [str(r.randint(1, 99)), r.choice(buruk), str(r.randint(1, 99)), r.choice(buruk[:4])]\n"
     "if i == 1:\n    t = [str(r.randint(1, 999)) for _ in range(3)]\nif i == 2:\n    t = r.sample(buruk, n)\nif i == 3:\n    t[0] = \"007\"\nprint(n)\nprint(\" \".join(t))\n",
     program(r'''
int keAngka(string s) {
    int nilai = 0;
    for (int k = 0; k < (int) s.size(); k++) {
        if (s[k] < '0' || s[k] > '9') {
            throw invalid_argument("Bukan angka");
        }
        nilai = nilai * 10 + (s[k] - '0');
    }
    return nilai;
}''', r'''    int n;
    cin >> n;
    int jumlah = 0;
    int buruk = 0;
    for (int k = 0; k < n; k++) {
        string kata;
        cin >> kata;
        try {
            jumlah = jumlah + keAngka(kata);
        } catch (const exception &e) {
            cout << kata << ": " << e.what() << endl;
            buruk++;
        }
    }
    cout << "Jumlah: " << jumlah << endl;
    cout << "Tidak valid: " << buruk << endl;''', "stdexcept", "string"), wajib=E,
     id=("Angka atau Bukan", "Masukan dari pengguna tidak selalu benar. Program yang tangguh membaca masukan sebagai **teks** dulu, lalu memeriksanya.\n\n"
         "Tulis fungsi `int keAngka(string s)` yang mengubah teks menjadi bilangan. Teks yang sah hanya berisi digit `0` sampai `9`. Begitu menemukan karakter lain, fungsi melempar `invalid_argument(\"Bukan angka\")`.\n\n"
         "Baca n kata. Untuk tiap kata, panggil `keAngka` di dalam `try`. Kalau berhasil, tambahkan hasilnya ke jumlah. Kalau gagal, cetak kata itu, `: `, lalu `e.what()`, dan lanjutkan ke kata berikutnya.\n\n"
         "Di akhir cetak `Jumlah: ` diikuti jumlah semua bilangan yang sah, lalu `Tidak valid: ` diikuti banyak kata yang gagal.\n\n"
         "Contoh: kata `12 abc 30 -5` →\n\n```\nabc: Bukan angka\n-5: Bukan angka\nJumlah: 42\nTidak valid: 2\n```\n\nTanda minus bukan digit, jadi `-5` tidak sah." + E_ID,
         "Baris pertama n. Baris kedua n kata dipisah spasi.", "Satu baris untuk tiap kata yang tidak sah, lalu `Jumlah: …` dan `Tidak valid: …`.", "1 ≤ n ≤ 10; tiap kata 1 sampai 5 karakter tanpa spasi; bilangan yang sah paling besar 9999."),
     en=("A Number or Not", "User input is not always right. A robust program reads the input as **text** first and then checks it.\n\n"
         "Write a function `int keAngka(string s)` (\"to number\") that turns text into a number. Valid text holds only the digits `0` to `9`. As soon as it meets any other character, the function throws `invalid_argument(\"Bukan angka\")` (\"not a number\").\n\n"
         "Read n words. For every word, call `keAngka` inside a `try`. On success add the result to a sum. On failure print the word, `: `, then `e.what()`, and go on with the next word.\n\n"
         "At the end print `Jumlah: ` (\"sum\") followed by the sum of all valid numbers, then `Tidak valid: ` (\"invalid\") followed by the number of words that failed.\n\n"
         "Example: the words `12 abc 30 -5` →\n\n```\nabc: Bukan angka\n-5: Bukan angka\nJumlah: 42\nTidak valid: 2\n```\n\nA minus sign is not a digit, so `-5` is invalid." + E_EN,
         "The first line holds n. The second line holds n words separated by spaces.", "One line per invalid word, then `Jumlah: …` and `Tidak valid: …`.", "1 ≤ n ≤ 10; each word has 1 to 5 characters and no spaces; a valid number is at most 9999."),
     ar=("عدد أم لا", "مدخلات المستخدم ليست صحيحة دائمًا. البرنامج المتين يقرأ المدخل **نصًّا** أولًا ثم يفحصه.\n\n"
         "اكتب الدالة `int keAngka(string s)` (أي «إلى عدد») التي تحوّل النص إلى عدد. النص الصالح لا يحوي إلا الأرقام من `0` إلى `9`. وما إن تجد الدالة محرفًا آخر حتى ترمي `invalid_argument(\"Bukan angka\")` (أي «ليس عددًا»).\n\n"
         "اقرأ n كلمة. لكل كلمة استدعِ `keAngka` داخل `try`. عند النجاح أضف الناتج إلى المجموع. وعند الفشل اطبع الكلمة ثم `: ` ثم `e.what()` وواصل مع الكلمة التالية.\n\n"
         "في النهاية اطبع `Jumlah: ` (أي «المجموع») يليه مجموع كل الأعداد الصالحة، ثم `Tidak valid: ` (أي «غير صالح») يليه عدد الكلمات التي فشلت.\n\n"
         "مثال: الكلمات `12 abc 30 -5` ←\n\n```\nabc: Bukan angka\n-5: Bukan angka\nJumlah: 42\nTidak valid: 2\n```\n\nإشارة السالب ليست رقمًا، فالكلمة `-5` غير صالحة." + E_AR,
         "السطر الأول n. السطر الثاني n كلمة تفصل بينها مسافات.", "سطر لكل كلمة غير صالحة ثم `Jumlah: …` و `Tidak valid: …`.", "1 ≤ n ≤ 10؛ كل كلمة من 1 إلى 5 محارف بلا مسافات؛ العدد الصالح 9999 على الأكثر."))

soal("tangkap-semua", "mudah", "trimmed",
     "q = 4 if i == 0 else 3 if i == 1 else r.randint(1, 10)\nt = [r.choice([r.randint(1, 100), r.randint(1, 100), r.randint(-50, -1), 0, r.randint(101, 300)]) for _ in range(q)]\n"
     "if i == 0:\n    t = [r.randint(1, 100), r.randint(-50, -1), 0, r.randint(101, 300)]\nif i == 1:\n    t = [r.randint(101, 300), r.randint(1, 100), r.randint(1, 100)]\nif i == 2:\n    t = [r.randint(1, 100) for _ in range(q)]\nif i == 3:\n    t = [100, 101, -1, 1][:q] + t[4:]\n    q = len(t)\nprint(q)\nprint(\" \".join(map(str, t)))\n",
     program(r'''
void uji(int x) {
    if (x < 0) {
        throw x;
    }
    if (x == 0) {
        throw string("nol");
    }
    if (x > 100) {
        throw 'B';
    }
}''', r'''    int q;
    cin >> q;
    int galat = 0;
    for (int t = 0; t < q; t++) {
        int x;
        cin >> x;
        try {
            uji(x);
            cout << x << " baik" << endl;
        } catch (int kode) {
            cout << kode << " negatif" << endl;
            galat++;
        } catch (...) {
            cout << x << " galat lain" << endl;
            galat++;
        }
    }
    cout << "Galat: " << galat << " dari " << q << endl;''', "string"), wajib=E,
     id=("Tangkap Semua", "`catch (...)` — dengan tiga titik — menangkap **apa pun** yang dilempar, apa pun tipenya. Blok ini ditaruh paling akhir, sebagai jaring pengaman untuk galat yang tidak terduga. Di dalamnya, benda yang dilempar tidak bisa dibaca.\n\n"
         "Tulis fungsi `void uji(int x)`:\n\n- kalau x negatif, lempar x (sebuah `int`);\n- kalau x nol, lempar `string(\"nol\")`;\n- kalau x lebih dari 100, lempar karakter `'B'`;\n- selain itu fungsi tidak melakukan apa-apa.\n\n"
         "Baca q bilangan. Untuk tiap bilangan x, panggil `uji(x)` di dalam `try` yang hanya punya **dua** blok `catch`:\n\n- tidak ada galat → cetak x diikuti ` baik`;\n- `catch (int kode)` → cetak kode diikuti ` negatif`;\n- `catch (...)` → cetak x diikuti ` galat lain`.\n\n"
         "Di akhir cetak `Galat: g dari q`, dengan g banyak bilangan yang menimbulkan galat.\n\n"
         "Contoh: bilangan `40 -3 0 250` →\n\n```\n40 baik\n-3 negatif\n0 galat lain\n250 galat lain\nGalat: 3 dari 4\n```" + E_ID,
         "Baris pertama q. Baris kedua q bilangan bulat.", "Satu baris untuk tiap bilangan, lalu `Galat: <g> dari <q>`.", "1 ≤ q ≤ 10; tiap bilangan antara −50 dan 300."),
     en=("Catch Everything", "`catch (...)` — with three dots — catches **anything** that is thrown, whatever its type. It is placed last, as a safety net for unexpected errors. Inside it the thrown object cannot be read.\n\n"
         "Write a function `void uji(int x)` (\"test\"):\n\n- if x is negative, throw x (an `int`);\n- if x is zero, throw `string(\"nol\")`;\n- if x is above 100, throw the character `'B'`;\n- otherwise the function does nothing.\n\n"
         "Read q numbers. For every number x, call `uji(x)` inside a `try` that has only **two** `catch` blocks:\n\n- no error → print x followed by ` baik` (\"fine\");\n- `catch (int kode)` → print the code followed by ` negatif`;\n- `catch (...)` → print x followed by ` galat lain` (\"other error\").\n\n"
         "At the end print `Galat: g dari q` (\"errors: g of q\"), where g is the number of numbers that caused an error.\n\n"
         "Example: the numbers `40 -3 0 250` →\n\n```\n40 baik\n-3 negatif\n0 galat lain\n250 galat lain\nGalat: 3 dari 4\n```" + E_EN,
         "The first line holds q. The second line holds q integers.", "One line per number, then `Galat: <g> dari <q>`.", "1 ≤ q ≤ 10; every number is between −50 and 300."),
     ar=("التقط كل شيء", "`catch (...)` — بثلاث نقاط — تلتقط **أي شيء** يُرمى مهما كان نوعه. توضع في الآخر شبكةَ أمان للأخطاء غير المتوقعة. ولا يمكن داخلها قراءة الشيء المرمي.\n\n"
         "اكتب الدالة `void uji(int x)` (أي «اختبر»):\n\n- إن كان x سالبًا فارمِ x (وهو `int`)؛\n- إن كان x صفرًا فارمِ `string(\"nol\")`؛\n- إن كان x أكبر من 100 فارمِ المحرف `'B'`؛\n- وإلا فلا تفعل الدالة شيئًا.\n\n"
         "اقرأ q عددًا. لكل عدد x استدعِ `uji(x)` داخل `try` لها كتلتا `catch` **فقط**:\n\n- بلا خطأ ← اطبع x تليه ` baik` (أي «جيد»)؛\n- `catch (int kode)` ← اطبع الرمز تليه ` negatif`؛\n- `catch (...)` ← اطبع x تليه ` galat lain` (أي «خطأ آخر»).\n\n"
         "في النهاية اطبع `Galat: g dari q` (أي «الأخطاء: g من q») حيث g عدد الأعداد التي سبّبت خطأ.\n\n"
         "مثال: الأعداد `40 -3 0 250` ←\n\n```\n40 baik\n-3 negatif\n0 galat lain\n250 galat lain\nGalat: 3 dari 4\n```" + E_AR,
         "السطر الأول q. السطر الثاني q عددًا صحيحًا.", "سطر لكل عدد ثم `Galat: <g> dari <q>`.", "1 ≤ q ≤ 10؛ كل عدد بين −50 و 300."))

# ============================== MUDAH SEDANG (6) ==============================

soal("cari-di-berkas", "mudah_sedang", "trimmed",
     NAMA + "n = 3 if i == 0 else 4 if i == 1 else r.randint(1, 12)\nq = 2 if i < 2 else r.randint(1, 6)\nnim = r.sample(range(101, 200), n + q)\norang = r.sample(nama, n)\n"
     "print(n)\nfor k in range(n):\n    print(nim[k], orang[k], r.randint(0, 100))\nprint(q)\n"
     "t = [r.choice(nim[:n]) if r.random() < 0.65 else nim[n + k] for k in range(q)]\nif i == 0:\n    t = [nim[1], nim[n]]\nif i == 1:\n    t = [nim[n], nim[n - 1]]\nif i == 2:\n    t = [nim[n + k] for k in range(q)]\nprint(\" \".join(map(str, t)))\n",
     program(r'''
bool cari(int dicari, string &nama, int &nilai) {
    ifstream baca("mhs.txt");
    int nim;
    bool ketemu = false;
    while (!ketemu && baca >> nim >> nama >> nilai) {
        if (nim == dicari) {
            ketemu = true;
        }
    }
    baca.close();
    return ketemu;
}''', r'''    int n, q;
    cin >> n;
    ofstream tulis("mhs.txt");
    for (int k = 0; k < n; k++) {
        int nim, nilai;
        string nama;
        cin >> nim >> nama >> nilai;
        tulis << nim << " " << nama << " " << nilai << endl;
    }
    tulis.close();
    cin >> q;
    for (int t = 0; t < q; t++) {
        int dicari, nilai;
        string nama;
        cin >> dicari;
        if (cari(dicari, nama, nilai)) {
            cout << nama << " " << nilai << endl;
        } else {
            cout << "Tidak ditemukan" << endl;
        }
    }''', "fstream", "string"), wajib=F,
     id=("Cari di Berkas", "Data mahasiswa disimpan di berkas `mhs.txt`, satu mahasiswa per baris: `nim nama nilai`.\n\n"
         "Baca n mahasiswa dari masukan dan tulis ke `mhs.txt`. Tutup berkasnya.\n\n"
         "Lalu baca q NIM yang dicari. Untuk **setiap** pencarian, buka `mhs.txt` dari awal, baca catatan demi catatan sampai NIM-nya cocok atau berkas habis, lalu tutup lagi. Tulis ini sebagai fungsi, misalnya `bool cari(int dicari, string &nama, int &nilai)`.\n\n"
         "- Kalau ketemu, cetak nama dan nilainya dipisah spasi.\n- Kalau tidak, cetak `Tidak ditemukan`.\n\n"
         "Contoh: berkas berisi `101 ani 80` dan `105 budi 65`; pencarian `105` → `budi 65`; pencarian `103` → `Tidak ditemukan`." + F_ID,
         "Baris pertama n. Lalu n baris `nim nama nilai`. Lalu satu baris berisi q, dan satu baris berisi q NIM yang dicari.", "Satu baris untuk tiap pencarian: `<nama> <nilai>` atau `Tidak ditemukan`.", "1 ≤ n ≤ 12; 1 ≤ q ≤ 6; NIM antara 101 dan 199 dan semuanya berbeda; nama satu kata; 0 ≤ nilai ≤ 100."),
     en=("Search in a File", "Student data is kept in the file `mhs.txt`, one student per line: `nim nama nilai` (student number, name, mark).\n\n"
         "Read n students from the input and write them to `mhs.txt`. Close the file.\n\n"
         "Then read q student numbers to look for. For **every** search, open `mhs.txt` from the start, read record after record until the number matches or the file ends, and close it again. Write this as a function, for example `bool cari(int dicari, string &nama, int &nilai)` (\"search\").\n\n"
         "- If found, print the name and the mark separated by a space.\n- If not, print `Tidak ditemukan` (\"not found\").\n\n"
         "Example: the file holds `101 ani 80` and `105 budi 65`; searching `105` → `budi 65`; searching `103` → `Tidak ditemukan`." + F_EN,
         "The first line holds n. Then n lines `nim nama nilai`. Then one line with q, and one line with the q student numbers to look for.", "One line per search: `<name> <mark>` or `Tidak ditemukan`.", "1 ≤ n ≤ 12; 1 ≤ q ≤ 6; student numbers are between 101 and 199 and all different; a name is one word; 0 ≤ mark ≤ 100."),
     ar=("ابحث في الملف", "تُحفظ بيانات الطلاب في الملف `mhs.txt`، طالب في كل سطر: `nim nama nilai` (رقم الطالب، الاسم، الدرجة).\n\n"
         "اقرأ n طالبًا من المدخل واكتبهم في `mhs.txt`. أغلق الملف.\n\n"
         "ثم اقرأ q رقمًا يُبحث عنها. في **كل** بحث افتح `mhs.txt` من أوله واقرأ سجلًّا بعد سجل حتى يطابق الرقم أو ينتهي الملف، ثم أغلقه. اكتب ذلك دالةً، مثل `bool cari(int dicari, string &nama, int &nilai)` (أي «ابحث»).\n\n"
         "- إن وُجد فاطبع الاسم والدرجة تفصل بينهما مسافة.\n- وإلا فاطبع `Tidak ditemukan` (أي «غير موجود»).\n\n"
         "مثال: في الملف `101 ani 80` و `105 budi 65`؛ البحث عن `105` ← `budi 65`؛ البحث عن `103` ← `Tidak ditemukan`." + F_AR,
         "السطر الأول n. ثم n سطرًا `nim nama nilai`. ثم سطر فيه q وسطر فيه q رقمًا يُبحث عنها.", "سطر لكل بحث: `<الاسم> <الدرجة>` أو `Tidak ditemukan`.", "1 ≤ n ≤ 12؛ 1 ≤ q ≤ 6؛ أرقام الطلاب بين 101 و 199 وكلها مختلفة؛ الاسم كلمة واحدة؛ 0 ≤ الدرجة ≤ 100."))

soal("statistik-teks", "mudah_sedang", "trimmed",
     KATA + "n = 2 if i == 0 else 3 if i == 1 else 1 if i == 2 else r.randint(2, 10)\nprint(n)\nfor _ in range(n):\n    b = []\n    for _ in range(r.randint(1, 6)):\n        w = r.choice(kata)\n"
     "        p = r.random()\n        if p < 0.15:\n            w = str(r.randint(1, 2024))\n        elif p < 0.3:\n            w = w.capitalize()\n        elif p < 0.45:\n            w = w + r.choice(\",.!?\")\n        b.append(w)\n    print(\" \".join(b))\n",
     program("", r'''    int n;
    cin >> n;
    cin.ignore();
    ofstream tulis("teks.txt");
    for (int k = 0; k < n; k++) {
        string baris;
        getline(cin, baris);
        tulis << baris << endl;
    }
    tulis.close();

    ifstream perBaris("teks.txt");
    string baris;
    int banyakBaris = 0;
    while (getline(perBaris, baris)) {
        banyakBaris++;
    }
    perBaris.close();

    ifstream perKata("teks.txt");
    string kata;
    int banyakKata = 0;
    while (perKata >> kata) {
        banyakKata++;
    }
    perKata.close();

    ifstream perHuruf("teks.txt");
    char c;
    int banyakHuruf = 0;
    while (perHuruf.get(c)) {
        if ((c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z')) {
            banyakHuruf++;
        }
    }
    perHuruf.close();

    cout << "Baris: " << banyakBaris << endl;
    cout << "Kata: " << banyakKata << endl;
    cout << "Huruf: " << banyakHuruf << endl;''', "fstream", "string"), wajib=F,
     id=("Statistik Teks", "Ada tiga cara membaca berkas teks:\n\n- `getline(f, baris)` mengambil satu baris;\n- `f >> kata` mengambil satu kata (yang dipisah spasi atau ganti baris);\n- `f.get(c)` mengambil **satu karakter**, termasuk spasi dan ganti baris.\n\n"
         "Baca n baris teks dan tulis ke `teks.txt`. Lalu baca berkas itu **tiga kali** — setiap kali dibuka dari awal dan ditutup lagi — untuk menghitung:\n\n1. banyak baris, dengan `getline`;\n2. banyak kata, dengan `>>`;\n3. banyak huruf (`a`–`z` dan `A`–`Z` saja; digit, tanda baca dan spasi tidak dihitung), dengan `get`.\n\n"
         "Contoh: berkas berisi dua baris `Kopi pagi, 2 gelas` dan `hujan!` →\n\n```\nBaris: 2\nKata: 5\nHuruf: 18\n```" + F_ID,
         "Baris pertama n. Lalu n baris teks; tiap baris berisi satu sampai enam kata dipisah satu spasi. Kata bisa memuat huruf, digit, dan tanda baca.", "Tiga baris: `Baris: …`, `Kata: …`, `Huruf: …`.", "1 ≤ n ≤ 10"),
     en=("Text Statistics", "There are three ways to read a text file:\n\n- `getline(f, baris)` takes one line;\n- `f >> kata` takes one word (separated by spaces or newlines);\n- `f.get(c)` takes **one character**, spaces and newlines included.\n\n"
         "Read n lines of text and write them to `teks.txt`. Then read that file **three times** — each time opened from the start and closed again — to count:\n\n1. the lines (`Baris`), with `getline`;\n2. the words (`Kata`), with `>>`;\n3. the letters (`Huruf`; only `a`–`z` and `A`–`Z`; digits, punctuation and spaces do not count), with `get`.\n\n"
         "Example: the file holds the two lines `Kopi pagi, 2 gelas` and `hujan!` →\n\n```\nBaris: 2\nKata: 5\nHuruf: 18\n```" + F_EN,
         "The first line holds n. Then n lines of text; each line has one to six words separated by single spaces. A word may contain letters, digits and punctuation.", "Three lines: `Baris: …`, `Kata: …`, `Huruf: …`.", "1 ≤ n ≤ 10"),
     ar=("إحصاءات نص", "هناك ثلاث طرائق لقراءة ملف نصي:\n\n- `getline(f, baris)` تأخذ سطرًا واحدًا؛\n- `f >> kata` تأخذ كلمة واحدة (تفصلها مسافات أو سطور جديدة)؛\n- `f.get(c)` تأخذ **محرفًا واحدًا**، ومنه المسافة والسطر الجديد.\n\n"
         "اقرأ n سطرًا من النص واكتبها في `teks.txt`. ثم اقرأ ذلك الملف **ثلاث مرات** — يُفتح في كل مرة من أوله ثم يُغلق — لعدّ:\n\n1. السطور (`Baris`) بـ `getline`؛\n2. الكلمات (`Kata`) بـ `>>`؛\n3. الحروف (`Huruf`؛ فقط `a`–`z` و `A`–`Z`؛ الأرقام وعلامات الترقيم والمسافات لا تُعدّ) بـ `get`.\n\n"
         "مثال: في الملف السطران `Kopi pagi, 2 gelas` و `hujan!` ←\n\n```\nBaris: 2\nKata: 5\nHuruf: 18\n```" + F_AR,
         "السطر الأول n. ثم n سطرًا من النص؛ في كل سطر كلمة إلى ست كلمات تفصل بينها مسافة واحدة. قد تحوي الكلمة حروفًا وأرقامًا وعلامات ترقيم.", "ثلاثة سطور: `Baris: …` و `Kata: …` و `Huruf: …`.", "1 ≤ n ≤ 10"))

soal("lulus-dan-gagal", "mudah_sedang", "trimmed",
     NAMA + "n = 3 if i == 0 else 4 if i == 1 else r.randint(1, 12)\norang = r.sample(nama, n)\nnilai = [r.randint(20, 100) for _ in range(n)]\n"
     "if i == 2:\n    nilai = [r.randint(60, 100) for _ in range(n)]\nif i == 3:\n    nilai = [r.randint(0, 59) for _ in range(n)]\nif i == 4:\n    nilai[0] = 60\n    nilai[-1] = 59\n"
     "print(n)\nfor a, b in zip(orang, nilai):\n    print(a, b)\n",
     program(r'''
void cetakBerkas(string namaBerkas) {
    ifstream baca(namaBerkas.c_str());
    string nama;
    int nilai;
    while (baca >> nama >> nilai) {
        cout << nama << " " << nilai << endl;
    }
    baca.close();
}''', r'''    int n;
    cin >> n;
    ofstream tulis("semua.txt");
    for (int k = 0; k < n; k++) {
        string nama;
        int nilai;
        cin >> nama >> nilai;
        tulis << nama << " " << nilai << endl;
    }
    tulis.close();

    ifstream semua("semua.txt");
    ofstream lulus("lulus.txt");
    ofstream gagal("gagal.txt");
    string nama;
    int nilai;
    int banyakLulus = 0;
    int banyakGagal = 0;
    while (semua >> nama >> nilai) {
        if (nilai >= 60) {
            lulus << nama << " " << nilai << endl;
            banyakLulus++;
        } else {
            gagal << nama << " " << nilai << endl;
            banyakGagal++;
        }
    }
    semua.close();
    lulus.close();
    gagal.close();

    cout << "Lulus: " << banyakLulus << endl;
    cetakBerkas("lulus.txt");
    cout << "Tidak lulus: " << banyakGagal << endl;
    cetakBerkas("gagal.txt");''', "fstream", "string"), wajib=F,
     id=("Lulus dan Tidak Lulus", "Baca n catatan `nama nilai` dan tulis ke `semua.txt`.\n\n"
         "Lalu baca `semua.txt` dan **pisahkan** isinya ke dua berkas: catatan dengan nilai 60 atau lebih disalin ke `lulus.txt`, sisanya ke `gagal.txt`. Urutan catatan tidak berubah. Kedua berkas itu dibuka dengan mode biasa, jadi isi lamanya (kalau ada) terhapus — juga kalau tidak ada catatan yang masuk ke sana.\n\n"
         "Terakhir, cetak `Lulus: ` diikuti banyak catatan di `lulus.txt`, lalu isi `lulus.txt`; kemudian `Tidak lulus: ` diikuti banyak catatan di `gagal.txt`, lalu isi `gagal.txt`. Isi berkas dicetak dengan membacanya kembali; fungsi seperti `void cetakBerkas(string namaBerkas)` bisa dipakai untuk keduanya (`ifstream baca(namaBerkas.c_str());`).\n\n"
         "Contoh: catatan `ani 80`, `budi 45`, `citra 60` →\n\n```\nLulus: 2\nani 80\ncitra 60\nTidak lulus: 1\nbudi 45\n```" + F_ID,
         "Baris pertama n. Lalu n baris `nama nilai`.", "`Lulus: <banyak>`, isi `lulus.txt`, `Tidak lulus: <banyak>`, isi `gagal.txt`.", "1 ≤ n ≤ 12; 0 ≤ nilai ≤ 100; nama satu kata."),
     en=("Passed and Failed", "Read n records `nama nilai` (name, mark) and write them to `semua.txt` (\"all\").\n\n"
         "Then read `semua.txt` and **split** its contents into two files: records with a mark of 60 or more are copied to `lulus.txt` (\"passed\"), the rest to `gagal.txt` (\"failed\"). The order of the records does not change. Both files are opened in the ordinary mode, so their old contents (if any) are erased — also when no record goes there.\n\n"
         "Finally print `Lulus: ` followed by the number of records in `lulus.txt`, then the contents of `lulus.txt`; then `Tidak lulus: ` (\"not passed\") followed by the number of records in `gagal.txt`, then the contents of `gagal.txt`. The contents are printed by reading the files back; a function such as `void cetakBerkas(string namaBerkas)` (\"print file\") can serve both (`ifstream baca(namaBerkas.c_str());`).\n\n"
         "Example: the records `ani 80`, `budi 45`, `citra 60` →\n\n```\nLulus: 2\nani 80\ncitra 60\nTidak lulus: 1\nbudi 45\n```" + F_EN,
         "The first line holds n. Then n lines `nama nilai`.", "`Lulus: <count>`, the contents of `lulus.txt`, `Tidak lulus: <count>`, the contents of `gagal.txt`.", "1 ≤ n ≤ 12; 0 ≤ mark ≤ 100; a name is one word."),
     ar=("ناجحون وراسبون", "اقرأ n سجلًّا `nama nilai` (الاسم، الدرجة) واكتبها في `semua.txt` (أي «الكل»).\n\n"
         "ثم اقرأ `semua.txt` و**وزّع** محتواه على ملفين: السجلات التي درجتها 60 أو أكثر تُنسخ إلى `lulus.txt` (أي «ناجح») والباقي إلى `gagal.txt` (أي «راسب»). ترتيب السجلات لا يتغير. يُفتح الملفان بالوضع العادي فيُمحى محتواهما القديم (إن وُجد) — حتى إن لم يدخل إليهما أي سجل.\n\n"
         "أخيرًا اطبع `Lulus: ` يليه عدد سجلات `lulus.txt` ثم محتوى `lulus.txt`؛ ثم `Tidak lulus: ` (أي «لم ينجح») يليه عدد سجلات `gagal.txt` ثم محتوى `gagal.txt`. يُطبع المحتوى بقراءة الملفين من جديد؛ ودالة مثل `void cetakBerkas(string namaBerkas)` (أي «اطبع الملف») تصلح لكليهما (`ifstream baca(namaBerkas.c_str());`).\n\n"
         "مثال: السجلات `ani 80` و `budi 45` و `citra 60` ←\n\n```\nLulus: 2\nani 80\ncitra 60\nTidak lulus: 1\nbudi 45\n```" + F_AR,
         "السطر الأول n. ثم n سطرًا `nama nilai`.", "`Lulus: <العدد>` ثم محتوى `lulus.txt` ثم `Tidak lulus: <العدد>` ثم محتوى `gagal.txt`.", "1 ≤ n ≤ 12؛ 0 ≤ الدرجة ≤ 100؛ الاسم كلمة واحدة."))

soal("kalkulator-aman", "mudah_sedang", "trimmed",
     "q = 3 if i == 0 else 4 if i == 1 else r.randint(1, 10)\nb = []\nfor _ in range(q):\n    op = r.choice(\"+-*/%+-*/%^&:x\")\n    y = 0 if r.random() < 0.25 else r.randint(1, 100)\n    b.append((r.randint(0, 100), op, y))\n"
     "if i == 0:\n    b = [(r.randint(1, 50), \"+\", r.randint(1, 50)), (r.randint(1, 50), \"/\", 0), (r.randint(1, 50), \"*\", r.randint(2, 9))]\n"
     "if i == 1:\n    b = [(r.randint(1, 50), \"^\", 2), (r.randint(50, 99), \"%\", r.randint(2, 9)), (r.randint(1, 50), \"-\", r.randint(51, 99)), (r.randint(1, 9), \"%\", 0)]\n"
     "if i == 2:\n    b[0] = (r.randint(1, 50), \"x\", 0)\nprint(q)\nfor a, op, y in b:\n    print(a, op, y)\n",
     program(r'''
int hitung(int a, char op, int b) {
    if (op == '+') {
        return a + b;
    }
    if (op == '-') {
        return a - b;
    }
    if (op == '*') {
        return a * b;
    }
    if (op == '/' || op == '%') {
        if (b == 0) {
            throw runtime_error("Pembagian dengan nol");
        }
        if (op == '/') {
            return a / b;
        }
        return a % b;
    }
    throw invalid_argument("Operator tidak dikenal");
}''', r'''    int q;
    cin >> q;
    int berhasil = 0;
    int gagal = 0;
    for (int t = 0; t < q; t++) {
        int a, b;
        char op;
        cin >> a >> op >> b;
        try {
            cout << hitung(a, op, b) << endl;
            berhasil++;
        } catch (const exception &e) {
            cout << "Galat: " << e.what() << endl;
            gagal++;
        }
    }
    cout << "Berhasil: " << berhasil << ", gagal: " << gagal << endl;''', "stdexcept"), wajib=E,
     id=("Kalkulator yang Aman", "Tulis fungsi `int hitung(int a, char op, int b)` untuk operator `+`, `-`, `*`, `/` (pembagian bulat) dan `%` (sisa bagi). Fungsi ini melempar:\n\n"
         "- `runtime_error(\"Pembagian dengan nol\")` kalau operatornya `/` atau `%` dan b = 0;\n- `invalid_argument(\"Operator tidak dikenal\")` kalau operatornya bukan salah satu dari lima itu (operator diperiksa lebih dulu daripada b).\n\n"
         "Baca q hitungan berbentuk `a op b`. Untuk tiap hitungan cetak hasilnya, atau `Galat: ` diikuti pesan exception-nya; lalu lanjutkan ke hitungan berikutnya. Kedua jenis exception cukup ditangkap oleh satu `catch (const exception &e)`.\n\n"
         "Di akhir cetak `Berhasil: x, gagal: y`.\n\nContoh: hitungan `7 + 5`, `9 / 0`, `4 ^ 2` →\n\n```\n12\nGalat: Pembagian dengan nol\nGalat: Operator tidak dikenal\nBerhasil: 1, gagal: 2\n```" + E_ID,
         "Baris pertama q. Lalu q baris berisi a, operator (satu karakter), dan b, dipisah spasi.", "Satu baris untuk tiap hitungan, lalu `Berhasil: <x>, gagal: <y>`.", "1 ≤ q ≤ 10; 0 ≤ a, b ≤ 100"),
     en=("A Safe Calculator", "Write a function `int hitung(int a, char op, int b)` (\"compute\") for the operators `+`, `-`, `*`, `/` (integer division) and `%` (remainder). The function throws:\n\n"
         "- `runtime_error(\"Pembagian dengan nol\")` (\"division by zero\") when the operator is `/` or `%` and b = 0;\n- `invalid_argument(\"Operator tidak dikenal\")` (\"unknown operator\") when the operator is none of those five (the operator is checked before b).\n\n"
         "Read q calculations of the form `a op b`. For each one print its result, or `Galat: ` followed by the exception's message; then go on with the next one. One `catch (const exception &e)` is enough for both kinds of exception.\n\n"
         "At the end print `Berhasil: x, gagal: y` (\"succeeded: x, failed: y\").\n\nExample: the calculations `7 + 5`, `9 / 0`, `4 ^ 2` →\n\n```\n12\nGalat: Pembagian dengan nol\nGalat: Operator tidak dikenal\nBerhasil: 1, gagal: 2\n```" + E_EN,
         "The first line holds q. Then q lines with a, the operator (one character) and b, separated by spaces.", "One line per calculation, then `Berhasil: <x>, gagal: <y>`.", "1 ≤ q ≤ 10; 0 ≤ a, b ≤ 100"),
     ar=("آلة حاسبة آمنة", "اكتب الدالة `int hitung(int a, char op, int b)` (أي «احسب») للعوامل `+` و `-` و `*` و `/` (قسمة صحيحة) و `%` (باقي القسمة). ترمي الدالة:\n\n"
         "- `runtime_error(\"Pembagian dengan nol\")` (أي «قسمة على صفر») إذا كان العامل `/` أو `%` وكان b = 0؛\n- `invalid_argument(\"Operator tidak dikenal\")` (أي «عامل غير معروف») إذا لم يكن العامل واحدًا من الخمسة (يُفحص العامل قبل b).\n\n"
         "اقرأ q عملية بالشكل `a op b`. لكل عملية اطبع ناتجها، أو `Galat: ` تليها رسالة الاستثناء؛ ثم واصل مع التالية. تكفي `catch (const exception &e)` واحدة للنوعين.\n\n"
         "في النهاية اطبع `Berhasil: x, gagal: y` (أي «نجح: x، فشل: y»).\n\nمثال: العمليات `7 + 5` و `9 / 0` و `4 ^ 2` ←\n\n```\n12\nGalat: Pembagian dengan nol\nGalat: Operator tidak dikenal\nBerhasil: 1, gagal: 2\n```" + E_AR,
         "السطر الأول q. ثم q سطرًا فيها a والعامل (محرف واحد) و b تفصل بينها مسافات.", "سطر لكل عملية ثم `Berhasil: <x>, gagal: <y>`.", "1 ≤ q ≤ 10؛ 0 ≤ a, b ≤ 100"))

soal("tarik-tunai", "mudah_sedang", "trimmed",
     "s = r.randint(0, 500)\nq = 3 if i == 0 else 4 if i == 1 else r.randint(1, 10)\nb = []\nfor _ in range(q):\n    p = r.random()\n    x = r.randint(-50, 0) if p < 0.2 else r.randint(1, 400)\n    b.append((r.choice([\"setor\", \"tarik\", \"tarik\"]), x))\n"
     "if i == 0:\n    s = 100\n    b = [(\"tarik\", r.randint(10, 90)), (\"tarik\", r.randint(101, 300)), (\"setor\", r.randint(10, 90))]\n"
     "if i == 1:\n    s = 50\n    b = [(\"setor\", 0), (\"setor\", r.randint(10, 90)), (\"tarik\", -r.randint(1, 9)), (\"tarik\", 50)]\n"
     "print(s)\nprint(q)\nfor a, x in b:\n    print(a, x)\n",
     program(r'''
void setor(int &saldo, int jumlah) {
    if (jumlah <= 0) {
        throw invalid_argument("Jumlah harus positif");
    }
    saldo = saldo + jumlah;
}

void tarik(int &saldo, int jumlah) {
    if (jumlah <= 0) {
        throw invalid_argument("Jumlah harus positif");
    }
    if (jumlah > saldo) {
        throw runtime_error("Saldo tidak cukup");
    }
    saldo = saldo - jumlah;
}''', r'''    int saldo, q;
    cin >> saldo >> q;
    for (int t = 0; t < q; t++) {
        string perintah;
        int jumlah;
        cin >> perintah >> jumlah;
        try {
            if (perintah == "setor") {
                setor(saldo, jumlah);
            } else {
                tarik(saldo, jumlah);
            }
            cout << "Saldo: " << saldo << endl;
        } catch (const invalid_argument &e) {
            cout << "Ditolak: " << e.what() << endl;
        } catch (const runtime_error &e) {
            cout << "Gagal: " << e.what() << endl;
        }
    }
    cout << "Saldo akhir: " << saldo << endl;''', "stdexcept", "string"), wajib=E,
     id=("Tarik Tunai", "Sebuah rekening punya saldo awal. Tulis dua fungsi yang mengubah saldo lewat parameter referensi:\n\n"
         "- `void setor(int &saldo, int jumlah)` menambah saldo;\n- `void tarik(int &saldo, int jumlah)` mengurangi saldo.\n\n"
         "Keduanya melempar `invalid_argument(\"Jumlah harus positif\")` kalau jumlah ≤ 0. Selain itu `tarik` melempar `runtime_error(\"Saldo tidak cukup\")` kalau jumlah lebih besar dari saldo. Saldo tidak berubah kalau ada exception.\n\n"
         "Kedua jenis galat ditangani **berbeda**, jadi tangkap dengan dua blok `catch`:\n\n- berhasil → `Saldo: ` diikuti saldo sekarang;\n- `catch (const invalid_argument &e)` → `Ditolak: ` diikuti `e.what()`;\n- `catch (const runtime_error &e)` → `Gagal: ` diikuti `e.what()`.\n\n"
         "Sesudah semua perintah, cetak `Saldo akhir: ` diikuti saldonya.\n\nContoh: saldo awal 100; perintah `tarik 30`, `tarik 500`, `setor -5` →\n\n```\nSaldo: 70\nGagal: Saldo tidak cukup\nDitolak: Jumlah harus positif\nSaldo akhir: 70\n```" + E_ID,
         "Baris pertama saldo awal. Baris kedua q. Lalu q baris berisi `setor` atau `tarik` diikuti jumlah.", "Satu baris untuk tiap perintah, lalu `Saldo akhir: <saldo>`.", "0 ≤ saldo awal ≤ 500; 1 ≤ q ≤ 10; −50 ≤ jumlah ≤ 400"),
     en=("Cash Withdrawal", "An account has an opening balance (`saldo`). Write two functions that change the balance through a reference parameter:\n\n"
         "- `void setor(int &saldo, int jumlah)` (deposit) increases the balance;\n- `void tarik(int &saldo, int jumlah)` (withdraw) decreases it.\n\n"
         "Both throw `invalid_argument(\"Jumlah harus positif\")` (\"the amount must be positive\") when jumlah ≤ 0. In addition `tarik` throws `runtime_error(\"Saldo tidak cukup\")` (\"insufficient balance\") when jumlah is larger than the balance. The balance does not change when an exception is thrown.\n\n"
         "The two kinds of error are handled **differently**, so catch them with two `catch` blocks:\n\n- success → `Saldo: ` followed by the current balance;\n- `catch (const invalid_argument &e)` → `Ditolak: ` (\"rejected\") followed by `e.what()`;\n- `catch (const runtime_error &e)` → `Gagal: ` (\"failed\") followed by `e.what()`.\n\n"
         "After all commands print `Saldo akhir: ` (\"final balance\") followed by the balance.\n\nExample: opening balance 100; commands `tarik 30`, `tarik 500`, `setor -5` →\n\n```\nSaldo: 70\nGagal: Saldo tidak cukup\nDitolak: Jumlah harus positif\nSaldo akhir: 70\n```" + E_EN,
         "Line one holds the opening balance. Line two holds q. Then q lines with `setor` or `tarik` followed by an amount.", "One line per command, then `Saldo akhir: <balance>`.", "0 ≤ opening balance ≤ 500; 1 ≤ q ≤ 10; −50 ≤ amount ≤ 400"),
     ar=("سحب نقدي", "لحساب مصرفي رصيد ابتدائي (`saldo`). اكتب دالتين تغيّران الرصيد عبر وسيط مرجعي:\n\n"
         "- `void setor(int &saldo, int jumlah)` (إيداع) تزيد الرصيد؛\n- `void tarik(int &saldo, int jumlah)` (سحب) تنقصه.\n\n"
         "كلتاهما ترمي `invalid_argument(\"Jumlah harus positif\")` (أي «يجب أن يكون المبلغ موجبًا») إذا كان jumlah ≤ 0. وترمي `tarik` أيضًا `runtime_error(\"Saldo tidak cukup\")` (أي «الرصيد لا يكفي») إذا كان jumlah أكبر من الرصيد. لا يتغير الرصيد عند رمي استثناء.\n\n"
         "يُعالَج نوعا الخطأ **بطريقتين مختلفتين**، فالتقطهما بكتلتي `catch`:\n\n- عند النجاح ← `Saldo: ` يليه الرصيد الحالي؛\n- `catch (const invalid_argument &e)` ← `Ditolak: ` (أي «مرفوض») يليها `e.what()`؛\n- `catch (const runtime_error &e)` ← `Gagal: ` (أي «فشل») يليها `e.what()`.\n\n"
         "بعد كل الأوامر اطبع `Saldo akhir: ` (أي «الرصيد النهائي») يليه الرصيد.\n\nمثال: الرصيد الابتدائي 100؛ الأوامر `tarik 30` و `tarik 500` و `setor -5` ←\n\n```\nSaldo: 70\nGagal: Saldo tidak cukup\nDitolak: Jumlah harus positif\nSaldo akhir: 70\n```" + E_AR,
         "السطر الأول الرصيد الابتدائي. السطر الثاني q. ثم q سطرًا فيها `setor` أو `tarik` يليها مبلغ.", "سطر لكل أمر ثم `Saldo akhir: <الرصيد>`.", "0 ≤ الرصيد الابتدائي ≤ 500؛ 1 ≤ q ≤ 10؛ −50 ≤ المبلغ ≤ 400"))

soal("turun-tingkat", "mudah_sedang", "trimmed",
     "batas = r.randint(2, 4) if i < 2 else r.randint(1, 8)\nbom = r.randint(2, batas) if i == 0 else 0 if i == 1 else r.choice([0, batas + r.randint(1, 2), r.randint(1, batas), r.randint(1, batas)])\n"
     "if i == 2:\n    bom = 1\nif i == 3:\n    bom = batas\nprint(batas, bom)\n",
     program(r'''
void turun(int tingkat, int batas, int bom) {
    cout << "Masuk " << tingkat << endl;
    if (tingkat == bom) {
        throw tingkat;
    }
    if (tingkat < batas) {
        turun(tingkat + 1, batas, bom);
    }
    cout << "Keluar " << tingkat << endl;
}''', r'''    int batas, bom;
    cin >> batas >> bom;
    try {
        turun(1, batas, bom);
        cout << "Selesai tanpa galat" << endl;
    } catch (int tingkat) {
        cout << "Tertangkap: galat di tingkat " << tingkat << endl;
    }'''), wajib=E,
     id=("Turun Tingkat", "Exception yang dilempar di dalam sebuah fungsi tidak harus ditangkap di fungsi itu. Kalau tidak ada `catch` di sana, fungsi itu **langsung berakhir**, begitu juga pemanggilnya, dan pemanggil dari pemanggilnya — sampai ditemukan `catch` yang cocok. Sisa perintah di semua fungsi yang dilewati tidak dijalankan.\n\n"
         "Tulis fungsi rekursif `void turun(int tingkat, int batas, int bom)`:\n\n1. cetak `Masuk ` diikuti tingkat;\n2. kalau tingkat sama dengan bom, `throw tingkat;`\n3. kalau tingkat masih kurang dari batas, panggil `turun(tingkat + 1, batas, bom)`;\n4. cetak `Keluar ` diikuti tingkat.\n\n"
         "Di `main`, baca batas dan bom, lalu panggil `turun(1, batas, bom)` di dalam `try`. Kalau pemanggilan selesai, cetak `Selesai tanpa galat`. Kalau ada `int` yang tertangkap, cetak `Tertangkap: galat di tingkat ` diikuti bilangan itu. Di dalam `turun` tidak ada `try`.\n\n"
         "Contoh `3 2`:\n\n```\nMasuk 1\nMasuk 2\nTertangkap: galat di tingkat 2\n```\n\nTidak ada `Keluar` yang tercetak. Contoh `2 0` (tidak ada bom):\n\n```\nMasuk 1\nMasuk 2\nKeluar 2\nKeluar 1\nSelesai tanpa galat\n```" + E_ID,
         "Satu baris berisi batas dan bom.", "Baris-baris `Masuk …` dan `Keluar …`, lalu satu baris penutup.", "1 ≤ batas ≤ 8; 0 ≤ bom ≤ 10. Kalau bom 0 atau lebih besar dari batas, tidak ada yang dilempar."),
     en=("Going Down the Levels", "An exception thrown inside a function need not be caught in that function. If there is no `catch` there, the function **ends at once**, and so does its caller, and the caller's caller — until a matching `catch` is found. The remaining statements of every function passed on the way are not run.\n\n"
         "Write a recursive function `void turun(int tingkat, int batas, int bom)` (go down; level, limit, bomb):\n\n1. print `Masuk ` (\"enter\") followed by tingkat;\n2. if tingkat equals bom, `throw tingkat;`\n3. if tingkat is still below batas, call `turun(tingkat + 1, batas, bom)`;\n4. print `Keluar ` (\"leave\") followed by tingkat.\n\n"
         "In `main`, read batas and bom, then call `turun(1, batas, bom)` inside a `try`. If the call finishes, print `Selesai tanpa galat` (\"finished without error\"). If an `int` is caught, print `Tertangkap: galat di tingkat ` (\"caught: error at level\") followed by that number. There is no `try` inside `turun`.\n\n"
         "Example `3 2`:\n\n```\nMasuk 1\nMasuk 2\nTertangkap: galat di tingkat 2\n```\n\nNo `Keluar` is printed. Example `2 0` (no bomb):\n\n```\nMasuk 1\nMasuk 2\nKeluar 2\nKeluar 1\nSelesai tanpa galat\n```" + E_EN,
         "One line with batas and bom.", "The lines `Masuk …` and `Keluar …`, then one closing line.", "1 ≤ batas ≤ 8; 0 ≤ bom ≤ 10. When bom is 0 or larger than batas, nothing is thrown."),
     ar=("نزول المستويات", "الاستثناء المرمي داخل دالة لا يلزم أن يُلتقط في تلك الدالة. إن لم تكن فيها `catch` **انتهت الدالة فورًا**، وكذلك من استدعاها، ومن استدعى مستدعيها — حتى توجد `catch` مطابقة. وباقي تعليمات كل دالة يمرّ بها الاستثناء لا يُنفَّذ.\n\n"
         "اكتب الدالة العودية `void turun(int tingkat, int batas, int bom)` (انزل؛ المستوى، الحد، القنبلة):\n\n1. اطبع `Masuk ` (أي «دخول») يليها tingkat؛\n2. إن كان tingkat يساوي bom فنفّذ `throw tingkat;`\n3. إن كان tingkat ما زال أقل من batas فاستدعِ `turun(tingkat + 1, batas, bom)`؛\n4. اطبع `Keluar ` (أي «خروج») يليها tingkat.\n\n"
         "في `main` اقرأ batas و bom ثم استدعِ `turun(1, batas, bom)` داخل `try`. إذا انتهى الاستدعاء فاطبع `Selesai tanpa galat` (أي «انتهى بلا خطأ»). وإذا التُقط `int` فاطبع `Tertangkap: galat di tingkat ` (أي «التُقط: خطأ في المستوى») يليه ذلك العدد. لا توجد `try` داخل `turun`.\n\n"
         "المثال `3 2`:\n\n```\nMasuk 1\nMasuk 2\nTertangkap: galat di tingkat 2\n```\n\nلا تُطبع أي `Keluar`. المثال `2 0` (بلا قنبلة):\n\n```\nMasuk 1\nMasuk 2\nKeluar 2\nKeluar 1\nSelesai tanpa galat\n```" + E_AR,
         "سطر واحد فيه batas و bom.", "السطور `Masuk …` و `Keluar …` ثم سطر ختامي واحد.", "1 ≤ batas ≤ 8؛ 0 ≤ bom ≤ 10. إذا كان bom صفرًا أو أكبر من batas فلا يُرمى شيء."))

# ================================= SEDANG (6) =================================

soal("rekaman-biner", "sedang", "trimmed",
     "n = 4 if i == 0 else 3 if i == 1 else r.randint(1, 15)\nq = 3 if i < 2 else r.randint(1, 8)\nprint(n)\nprint(\" \".join(str(r.randint(-9999, 9999)) for _ in range(n)))\nprint(q)\n"
     "t = [r.randint(0, n + 2) if r.random() < 0.3 else r.randint(1, n) for _ in range(q)]\nif i == 0:\n    t = [n, 1, n + 1]\nif i == 1:\n    t = [2, 0, 3]\nprint(\" \".join(map(str, t)))\n",
     program("", r'''    int n, q;
    cin >> n;
    ofstream tulis("data.bin", ios::binary);
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        tulis.write((char *) &x, sizeof(x));
    }
    tulis.close();

    ifstream baca("data.bin", ios::binary);
    baca.seekg(0, ios::end);
    int ukuran = (int) baca.tellg();
    int banyak = ukuran / (int) sizeof(int);
    cout << "Banyak rekaman: " << banyak << endl;
    cin >> q;
    for (int t = 0; t < q; t++) {
        int k;
        cin >> k;
        if (k < 1 || k > banyak) {
            cout << "Rekaman " << k << " tidak ada" << endl;
        } else {
            int x;
            baca.seekg((k - 1) * (int) sizeof(int), ios::beg);
            baca.read((char *) &x, sizeof(x));
            cout << "Rekaman " << k << ": " << x << endl;
        }
    }
    baca.close();''', "fstream"), wajib=F,
     id=("Rekaman Biner", "Berkas teks menyimpan bilangan sebagai deretan karakter, jadi panjang tiap bilangan berbeda-beda. **Berkas biner** menyimpan bilangan persis seperti di memori: setiap `int` memakan `sizeof(int)` byte. Karena semua rekaman sama panjang, program bisa **melompat langsung** ke rekaman ke-k tanpa membaca yang sebelumnya.\n\n"
         "- Buka dengan mode biner: `ofstream tulis(\"data.bin\", ios::binary);`\n- Tulis sebuah `int x`: `tulis.write((char *) &x, sizeof(x));`\n- Baca sebuah `int x`: `baca.read((char *) &x, sizeof(x));`\n- Pindah ke byte ke-p dari awal: `baca.seekg(p, ios::beg);` — pindah ke akhir berkas: `baca.seekg(0, ios::end);`\n- Posisi sekarang (dalam byte): `baca.tellg()`\n\n"
         "Baca n bilangan dan tulis ke `data.bin` secara biner. Tutup, lalu buka lagi untuk dibaca (juga dengan `ios::binary`).\n\n"
         "1. Pindah ke akhir berkas, ambil posisinya, dan dari situ hitung banyak rekaman. Cetak `Banyak rekaman: ` diikuti hasilnya.\n2. Baca q nomor rekaman (rekaman pertama bernomor 1). Untuk tiap nomor k, lompat ke rekaman itu dengan `seekg`, baca, dan cetak `Rekaman k: nilainya`. Kalau k kurang dari 1 atau lebih dari banyak rekaman, cetak `Rekaman k tidak ada`.\n\n"
         "Contoh: bilangan `50 -7 1200`, nomor `3 1 4` →\n\n```\nBanyak rekaman: 3\nRekaman 3: 1200\nRekaman 1: 50\nRekaman 4 tidak ada\n```" + F_ID,
         "Baris pertama n, baris kedua n bilangan bulat. Baris ketiga q, baris keempat q nomor rekaman.", "`Banyak rekaman: <n>`, lalu satu baris untuk tiap nomor.", "1 ≤ n ≤ 15; 1 ≤ q ≤ 8; tiap bilangan antara −9999 dan 9999; tiap nomor antara 0 dan n + 2."),
     en=("Binary Records", "A text file stores a number as a run of characters, so numbers differ in length. A **binary file** stores a number exactly as it is in memory: every `int` takes `sizeof(int)` bytes. Because all records are equally long, a program can **jump straight** to record k without reading the ones before it.\n\n"
         "- Open in binary mode: `ofstream tulis(\"data.bin\", ios::binary);`\n- Write an `int x`: `tulis.write((char *) &x, sizeof(x));`\n- Read an `int x`: `baca.read((char *) &x, sizeof(x));`\n- Move to byte p from the start: `baca.seekg(p, ios::beg);` — move to the end of the file: `baca.seekg(0, ios::end);`\n- The current position (in bytes): `baca.tellg()`\n\n"
         "Read n numbers and write them to `data.bin` in binary. Close it, then open it again for reading (also with `ios::binary`).\n\n"
         "1. Move to the end of the file, take the position, and compute the number of records from it. Print `Banyak rekaman: ` (\"number of records\") followed by the result.\n2. Read q record numbers (the first record has number 1). For every number k, jump to that record with `seekg`, read it, and print `Rekaman k: its value`. If k is below 1 or above the number of records, print `Rekaman k tidak ada` (\"record k does not exist\").\n\n"
         "Example: the numbers `50 -7 1200`, the record numbers `3 1 4` →\n\n```\nBanyak rekaman: 3\nRekaman 3: 1200\nRekaman 1: 50\nRekaman 4 tidak ada\n```" + F_EN,
         "Line one holds n, line two the n integers. Line three holds q, line four the q record numbers.", "`Banyak rekaman: <n>`, then one line per record number.", "1 ≤ n ≤ 15; 1 ≤ q ≤ 8; every number is between −9999 and 9999; every record number is between 0 and n + 2."),
     ar=("سجلات ثنائية", "الملف النصي يحفظ العدد سلسلةَ محارف، فتختلف أطوال الأعداد. أما **الملف الثنائي** فيحفظ العدد كما هو في الذاكرة تمامًا: كل `int` يأخذ `sizeof(int)` بايتًا. ولأن كل السجلات متساوية الطول يستطيع البرنامج **القفز مباشرة** إلى السجل رقم k دون قراءة ما قبله.\n\n"
         "- الفتح بالوضع الثنائي: `ofstream tulis(\"data.bin\", ios::binary);`\n- كتابة `int x`: `tulis.write((char *) &x, sizeof(x));`\n- قراءة `int x`: `baca.read((char *) &x, sizeof(x));`\n- الانتقال إلى البايت رقم p من البداية: `baca.seekg(p, ios::beg);` — والانتقال إلى نهاية الملف: `baca.seekg(0, ios::end);`\n- الموضع الحالي (بالبايت): `baca.tellg()`\n\n"
         "اقرأ n عددًا واكتبها في `data.bin` كتابة ثنائية. أغلقه ثم افتحه من جديد للقراءة (بـ `ios::binary` أيضًا).\n\n"
         "1. انتقل إلى نهاية الملف وخذ الموضع واحسب منه عدد السجلات. اطبع `Banyak rekaman: ` (أي «عدد السجلات») يليه الناتج.\n2. اقرأ q رقم سجل (رقم السجل الأول 1). لكل رقم k اقفز إلى ذلك السجل بـ `seekg` واقرأه واطبع `Rekaman k: قيمته`. وإذا كان k أقل من 1 أو أكبر من عدد السجلات فاطبع `Rekaman k tidak ada` (أي «السجل k غير موجود»).\n\n"
         "مثال: الأعداد `50 -7 1200` وأرقام السجلات `3 1 4` ←\n\n```\nBanyak rekaman: 3\nRekaman 3: 1200\nRekaman 1: 50\nRekaman 4 tidak ada\n```" + F_AR,
         "السطر الأول n والسطر الثاني n عددًا صحيحًا. السطر الثالث q والسطر الرابع q رقم سجل.", "`Banyak rekaman: <n>` ثم سطر لكل رقم سجل.", "1 ≤ n ≤ 15؛ 1 ≤ q ≤ 8؛ كل عدد بين −9999 و 9999؛ كل رقم سجل بين 0 و n + 2."))

soal("perbarui-stok", "sedang", "trimmed",
     "barang = [\"beras\", \"gula\", \"kopi\", \"teh\", \"susu\", \"garam\", \"minyak\", \"telur\", \"roti\", \"mi\"]\nn = 3 if i < 2 else r.randint(1, 8)\nq = 3 if i == 0 else 4 if i == 1 else r.randint(1, 10)\nada = r.sample(barang, n)\nlain = [b for b in barang if b not in ada]\n"
     "print(n)\nfor b in ada:\n    print(b, r.randint(0, 50))\nprint(q)\nfor k in range(q):\n    b = r.choice(lain) if r.random() < 0.2 else r.choice(ada)\n    d = r.randint(-40, 40)\n"
     "    if i == 0:\n        b, d = [(ada[1], r.randint(1, 20)), (lain[0], r.randint(1, 20)), (ada[0], -r.randint(60, 90))][k]\n    if i == 1 and k == 0:\n        b, d = ada[2], -r.randint(51, 99)\n    print(b, d)\n",
     program(r'''
int muat(string kode[], int stok[]) {
    ifstream baca("stok.txt");
    int n = 0;
    while (baca >> kode[n] >> stok[n]) {
        n++;
    }
    baca.close();
    return n;
}

void simpan(string kode[], int stok[], int n) {
    ofstream tulis("stok.txt");
    for (int k = 0; k < n; k++) {
        tulis << kode[k] << " " << stok[k] << endl;
    }
    tulis.close();
}''', r'''    string kode[11];
    int stok[11];
    int n, q;
    cin >> n;
    for (int k = 0; k < n; k++) {
        cin >> kode[k] >> stok[k];
    }
    simpan(kode, stok, n);

    cin >> q;
    for (int t = 0; t < q; t++) {
        string dicari;
        int ubah;
        cin >> dicari >> ubah;
        n = muat(kode, stok);
        int letak = -1;
        for (int k = 0; k < n; k++) {
            if (kode[k] == dicari) {
                letak = k;
            }
        }
        if (letak == -1) {
            cout << "Barang " << dicari << " tidak ada" << endl;
        } else if (stok[letak] + ubah < 0) {
            cout << "Stok " << dicari << " tidak cukup" << endl;
        } else {
            stok[letak] = stok[letak] + ubah;
            simpan(kode, stok, n);
            cout << dicari << ": " << stok[letak] << endl;
        }
    }

    cout << "Isi stok.txt:" << endl;
    ifstream baca("stok.txt");
    string nama;
    int banyak;
    while (baca >> nama >> banyak) {
        cout << nama << " " << banyak << endl;
    }
    baca.close();''', "fstream", "string"), wajib=F,
     id=("Perbarui Stok", "Isi berkas teks tidak bisa diubah di tengah-tengah dengan mudah. Cara yang biasa dipakai: **muat** seluruh berkas ke array, ubah array-nya, lalu **tulis ulang** seluruh berkas.\n\n"
         "Berkas `stok.txt` menyimpan stok gudang, satu barang per baris: `nama stok`. Tulis dua fungsi:\n\n- `int muat(string kode[], int stok[])` membaca `stok.txt` ke dua array dan mengembalikan banyak barang;\n- `void simpan(string kode[], int stok[], int n)` menulis ulang `stok.txt` dari kedua array.\n\n"
         "Baca n barang dari masukan dan simpan ke `stok.txt`. Lalu baca q perubahan berbentuk `nama ubah` (ubah boleh negatif). Untuk tiap perubahan: muat berkas, cari barangnya, lalu\n\n"
         "- kalau barang itu tidak ada di berkas, cetak `Barang <nama> tidak ada`;\n- kalau stok + ubah menjadi negatif, cetak `Stok <nama> tidak cukup` (stok tidak berubah);\n- kalau tidak, ubah stoknya, simpan berkas, dan cetak `<nama>: <stok baru>`.\n\n"
         "Di akhir cetak `Isi stok.txt:` lalu isi berkas itu, dibaca dari berkasnya.\n\n"
         "Contoh: barang `gula 10` dan `kopi 4`; perubahan `kopi 6`, `teh 5`, `gula -25` →\n\n```\nkopi: 10\nBarang teh tidak ada\nStok gula tidak cukup\nIsi stok.txt:\ngula 10\nkopi 10\n```" + F_ID,
         "Baris pertama n, lalu n baris `nama stok`. Lalu satu baris q, dan q baris `nama ubah`.", "Satu baris untuk tiap perubahan, lalu `Isi stok.txt:` dan isi berkas.", "1 ≤ n ≤ 8; 1 ≤ q ≤ 10; nama barang satu kata dan semuanya berbeda; 0 ≤ stok awal ≤ 50; −99 ≤ ubah ≤ 40."),
     en=("Update the Stock", "The middle of a text file cannot easily be changed in place. The usual way: **load** the whole file into arrays, change the arrays, then **rewrite** the whole file.\n\n"
         "The file `stok.txt` holds a warehouse stock, one item per line: `name stock`. Write two functions:\n\n- `int muat(string kode[], int stok[])` (load) reads `stok.txt` into two arrays and returns the number of items;\n- `void simpan(string kode[], int stok[], int n)` (save) rewrites `stok.txt` from the two arrays.\n\n"
         "Read n items from the input and save them to `stok.txt`. Then read q changes of the form `name change` (the change may be negative). For every change: load the file, look for the item, then\n\n"
         "- if the item is not in the file, print `Barang <name> tidak ada` (\"item … does not exist\");\n- if stock + change would be negative, print `Stok <name> tidak cukup` (\"not enough stock of …\"; the stock is unchanged);\n- otherwise change its stock, save the file, and print `<name>: <new stock>`.\n\n"
         "At the end print `Isi stok.txt:` (\"contents of stok.txt\") and then the contents of that file, read from the file.\n\n"
         "Example: the items `gula 10` and `kopi 4`; the changes `kopi 6`, `teh 5`, `gula -25` →\n\n```\nkopi: 10\nBarang teh tidak ada\nStok gula tidak cukup\nIsi stok.txt:\ngula 10\nkopi 10\n```" + F_EN,
         "The first line holds n, then n lines `name stock`. Then one line with q, and q lines `name change`.", "One line per change, then `Isi stok.txt:` and the contents of the file.", "1 ≤ n ≤ 8; 1 ≤ q ≤ 10; an item name is one word and all names differ; 0 ≤ initial stock ≤ 50; −99 ≤ change ≤ 40."),
     ar=("حدّث المخزون", "لا يسهل تعديل وسط ملف نصي في مكانه. الطريقة المعتادة: **حمّل** الملف كله إلى مصفوفات، وعدّل المصفوفات، ثم **أعد كتابة** الملف كله.\n\n"
         "يحفظ الملف `stok.txt` مخزون مستودع، صنف في كل سطر: `الاسم المخزون`. اكتب دالتين:\n\n- `int muat(string kode[], int stok[])` (تحميل) تقرأ `stok.txt` إلى مصفوفتين وتُرجع عدد الأصناف؛\n- `void simpan(string kode[], int stok[], int n)` (حفظ) تعيد كتابة `stok.txt` من المصفوفتين.\n\n"
         "اقرأ n صنفًا من المدخل واحفظها في `stok.txt`. ثم اقرأ q تغييرًا بالشكل `الاسم التغيير` (قد يكون التغيير سالبًا). لكل تغيير: حمّل الملف وابحث عن الصنف، ثم\n\n"
         "- إن لم يكن الصنف في الملف فاطبع `Barang <الاسم> tidak ada` (أي «الصنف … غير موجود»)؛\n- إن كان المخزون + التغيير سالبًا فاطبع `Stok <الاسم> tidak cukup` (أي «مخزون … لا يكفي»؛ ولا يتغير المخزون)؛\n- وإلا فعدّل مخزونه واحفظ الملف واطبع `<الاسم>: <المخزون الجديد>`.\n\n"
         "في النهاية اطبع `Isi stok.txt:` (أي «محتوى stok.txt») ثم محتوى ذلك الملف مقروءًا من الملف.\n\n"
         "مثال: الصنفان `gula 10` و `kopi 4`؛ التغييرات `kopi 6` و `teh 5` و `gula -25` ←\n\n```\nkopi: 10\nBarang teh tidak ada\nStok gula tidak cukup\nIsi stok.txt:\ngula 10\nkopi 10\n```" + F_AR,
         "السطر الأول n ثم n سطرًا `الاسم المخزون`. ثم سطر فيه q و q سطرًا `الاسم التغيير`.", "سطر لكل تغيير ثم `Isi stok.txt:` ومحتوى الملف.", "1 ≤ n ≤ 8؛ 1 ≤ q ≤ 10؛ اسم الصنف كلمة واحدة وكل الأسماء مختلفة؛ 0 ≤ المخزون الابتدائي ≤ 50؛ −99 ≤ التغيير ≤ 40."))

soal("lempar-ulang", "sedang", "trimmed",
     "q = 3 if i == 0 else 4 if i == 1 else r.randint(1, 8)\nb = []\nfor _ in range(q):\n    p = r.random()\n    b.append((r.randint(-200, -1) if p < 0.2 else r.randint(0, 500), 0 if 0.2 <= p < 0.45 or p < 0.05 else r.randint(1, 12)))\n"
     "if i == 0:\n    b = [(r.randint(50, 200), r.randint(2, 9)), (r.randint(50, 200), 0), (-r.randint(1, 50), r.randint(2, 9))]\n"
     "if i == 1:\n    b = [(-r.randint(1, 50), 0), (0, r.randint(2, 9)), (r.randint(1, 5), r.randint(6, 9)), (0, 0)]\nif i == 2:\n    b = [(r.randint(0, 500), r.randint(1, 12)) for _ in range(q)]\n"
     "print(q)\nfor a, x in b:\n    print(a, x)\n",
     program(r'''
int bagi(int a, int b) {
    if (b == 0) {
        throw runtime_error("Pembagi nol");
    }
    return a / b;
}

int rata(int total, int anggota) {
    if (total < 0) {
        throw invalid_argument("Total negatif");
    }
    int hasil = 0;
    try {
        hasil = bagi(total, anggota);
    } catch (const runtime_error &e) {
        cout << "rata: " << e.what() << ", dilempar lagi" << endl;
        throw;
    }
    return hasil;
}''', r'''    int q;
    cin >> q;
    int gagal = 0;
    for (int t = 0; t < q; t++) {
        int total, anggota;
        cin >> total >> anggota;
        try {
            int hasil = rata(total, anggota);
            cout << "Rata-rata: " << hasil << endl;
        } catch (const exception &e) {
            cout << "main: " << e.what() << endl;
            gagal++;
        }
    }
    cout << "Gagal: " << gagal << endl;''', "stdexcept"), wajib=E,
     id=("Lempar Ulang", "Kadang sebuah fungsi ingin **mencatat** galat yang lewat, tetapi tidak bisa menyelesaikannya sendiri. Fungsi itu menangkap exception, melakukan sesuatu, lalu **melemparnya lagi** kepada pemanggilnya dengan `throw;` (tanpa apa-apa di belakangnya).\n\n"
         "Tulis tiga lapis:\n\n- `int bagi(int a, int b)` mengembalikan a / b, atau melempar `runtime_error(\"Pembagi nol\")` kalau b = 0.\n"
         "- `int rata(int total, int anggota)`: kalau total negatif, langsung lempar `invalid_argument(\"Total negatif\")`. Kalau tidak, panggil `bagi(total, anggota)` di dalam `try`. Kalau tertangkap `runtime_error`, cetak `rata: ` diikuti pesannya dan `, dilempar lagi`, lalu `throw;`.\n"
         "- `main`: baca q pasang total dan anggota. Panggil `rata` di dalam `try`. Berhasil → `Rata-rata: ` diikuti hasilnya. Ada exception → `main: ` diikuti pesannya.\n\n"
         "Di akhir cetak `Gagal: ` diikuti banyak pasangan yang gagal.\n\nContoh: pasangan `90 4`, `90 0`, `-5 3` →\n\n```\nRata-rata: 22\nrata: Pembagi nol, dilempar lagi\nmain: Pembagi nol\nmain: Total negatif\nGagal: 2\n```\n\nPasangan ketiga hanya menghasilkan satu baris: exception-nya dilempar di luar blok `try` milik `rata`, jadi langsung sampai ke `main`." + E_ID,
         "Baris pertama q. Lalu q baris berisi total dan anggota.", "Satu atau dua baris untuk tiap pasangan, lalu `Gagal: <banyak>`.", "1 ≤ q ≤ 8; −200 ≤ total ≤ 500; 0 ≤ anggota ≤ 12"),
     en=("Throwing Again", "Sometimes a function wants to **note** an error passing through but cannot deal with it itself. It catches the exception, does something, and **throws it again** to its caller with `throw;` (with nothing after it).\n\n"
         "Write three layers:\n\n- `int bagi(int a, int b)` (divide) returns a / b, or throws `runtime_error(\"Pembagi nol\")` (\"zero divisor\") when b = 0.\n"
         "- `int rata(int total, int anggota)` (average; total, members): if total is negative, throw `invalid_argument(\"Total negatif\")` at once. Otherwise call `bagi(total, anggota)` inside a `try`. If a `runtime_error` is caught, print `rata: ` followed by its message and `, dilempar lagi` (\"thrown again\"), then `throw;`.\n"
         "- `main`: read q pairs of total and anggota. Call `rata` inside a `try`. Success → `Rata-rata: ` followed by the result. An exception → `main: ` followed by its message.\n\n"
         "At the end print `Gagal: ` (\"failed\") followed by the number of pairs that failed.\n\nExample: the pairs `90 4`, `90 0`, `-5 3` →\n\n```\nRata-rata: 22\nrata: Pembagi nol, dilempar lagi\nmain: Pembagi nol\nmain: Total negatif\nGagal: 2\n```\n\nThe third pair gives only one line: its exception is thrown outside the `try` block of `rata`, so it goes straight to `main`." + E_EN,
         "The first line holds q. Then q lines with total and anggota.", "One or two lines per pair, then `Gagal: <count>`.", "1 ≤ q ≤ 8; −200 ≤ total ≤ 500; 0 ≤ anggota ≤ 12"),
     ar=("الرمي من جديد", "أحيانًا تريد دالة أن **تسجّل** خطأ يمرّ بها لكنها لا تستطيع معالجته بنفسها. فتلتقط الاستثناء وتفعل شيئًا ثم **ترميه من جديد** إلى من استدعاها بـ `throw;` (دون شيء بعدها).\n\n"
         "اكتب ثلاث طبقات:\n\n- `int bagi(int a, int b)` (اقسم) تُرجع a / b، أو ترمي `runtime_error(\"Pembagi nol\")` (أي «المقسوم عليه صفر») إذا كان b = 0.\n"
         "- `int rata(int total, int anggota)` (المتوسط؛ المجموع، الأعضاء): إن كان total سالبًا فارمِ فورًا `invalid_argument(\"Total negatif\")`. وإلا فاستدعِ `bagi(total, anggota)` داخل `try`. وإذا التُقط `runtime_error` فاطبع `rata: ` تليها رسالته ثم `, dilempar lagi` (أي «رُمي من جديد») ثم `throw;`.\n"
         "- `main`: اقرأ q زوجًا من total و anggota. استدعِ `rata` داخل `try`. عند النجاح ← `Rata-rata: ` يليها الناتج. عند استثناء ← `main: ` تليها رسالته.\n\n"
         "في النهاية اطبع `Gagal: ` (أي «فشل») يليه عدد الأزواج التي فشلت.\n\nمثال: الأزواج `90 4` و `90 0` و `-5 3` ←\n\n```\nRata-rata: 22\nrata: Pembagi nol, dilempar lagi\nmain: Pembagi nol\nmain: Total negatif\nGagal: 2\n```\n\nالزوج الثالث يعطي سطرًا واحدًا فقط: استثناؤه رُمي خارج كتلة `try` التابعة لـ `rata` فوصل مباشرة إلى `main`." + E_AR,
         "السطر الأول q. ثم q سطرًا فيها total و anggota.", "سطر أو سطران لكل زوج ثم `Gagal: <العدد>`.", "1 ≤ q ≤ 8؛ −200 ≤ total ≤ 500؛ 0 ≤ anggota ≤ 12"))

soal("tumpukan-aman", "sedang", "trimmed",
     "kap = 2 if i < 2 else r.randint(1, 6)\nq = 5 if i == 0 else 4 if i == 1 else r.randint(1, 14)\nb = []\nfor _ in range(q):\n    p = r.random()\n    b.append(\"taruh \" + str(r.randint(1, 99)) if p < 0.5 else \"ambil\" if p < 0.8 else \"lihat\")\n"
     "if i == 0:\n    b = [\"taruh \" + str(r.randint(1, 99)), \"taruh \" + str(r.randint(1, 99)), \"taruh \" + str(r.randint(1, 99)), \"lihat\", \"ambil\"]\n"
     "if i == 1:\n    b = [\"ambil\", \"taruh \" + str(r.randint(1, 99)), \"ambil\", \"lihat\"]\nprint(kap, q)\nprint(\"\\n\".join(b))\n",
     program(r'''
struct Galat {
    int kode;
    string pesan;
};

void taruh(int data[], int &banyak, int kapasitas, int x) {
    if (banyak == kapasitas) {
        Galat g = {1, "Tumpukan penuh"};
        throw g;
    }
    data[banyak] = x;
    banyak++;
}

int lihat(int data[], int banyak) {
    if (banyak == 0) {
        Galat g = {2, "Tumpukan kosong"};
        throw g;
    }
    return data[banyak - 1];
}

int ambil(int data[], int &banyak) {
    int x = lihat(data, banyak);
    banyak--;
    return x;
}''', r'''    int data[6];
    int banyak = 0;
    int kapasitas, q;
    cin >> kapasitas >> q;
    for (int t = 0; t < q; t++) {
        string perintah;
        cin >> perintah;
        try {
            if (perintah == "taruh") {
                int x;
                cin >> x;
                taruh(data, banyak, kapasitas, x);
                cout << "Taruh " << x << endl;
            } else if (perintah == "ambil") {
                int x = ambil(data, banyak);
                cout << "Ambil " << x << endl;
            } else {
                int x = lihat(data, banyak);
                cout << "Puncak " << x << endl;
            }
        } catch (Galat g) {
            cout << "Galat " << g.kode << ": " << g.pesan << endl;
        }
    }
    cout << "Isi:";
    if (banyak == 0) {
        cout << " kosong";
    }
    for (int k = 0; k < banyak; k++) {
        cout << " " << data[k];
    }
    cout << endl;''', "string"), wajib=E,
     id=("Tumpukan yang Aman", "Yang dilempar boleh berupa **struct buatan sendiri**, sehingga satu exception bisa membawa beberapa keterangan sekaligus:\n\n```\nstruct Galat {\n    int kode;\n    string pesan;\n};\n```\n\n"
         "Dilempar dengan `Galat g = {1, \"Tumpukan penuh\"}; throw g;` dan ditangkap dengan `catch (Galat g)`.\n\n"
         "Sebuah tumpukan (stack) bilangan disimpan di array dengan kapasitas tertentu. Tulis tiga fungsi:\n\n- `void taruh(int data[], int &banyak, int kapasitas, int x)` menaruh x di puncak; kalau tumpukan sudah penuh, lempar `Galat` dengan kode 1 dan pesan `Tumpukan penuh`;\n"
         "- `int lihat(int data[], int banyak)` mengembalikan bilangan di puncak tanpa mengambilnya; kalau tumpukan kosong, lempar `Galat` dengan kode 2 dan pesan `Tumpukan kosong`;\n"
         "- `int ambil(int data[], int &banyak)` mengambil bilangan di puncak dan mengembalikannya; kalau kosong, galatnya sama dengan `lihat`.\n\n"
         "Baca kapasitas dan q, lalu q perintah: `taruh x`, `ambil`, atau `lihat`. Cetak `Taruh x`, `Ambil x`, atau `Puncak x` kalau berhasil, dan `Galat <kode>: <pesan>` kalau tidak. Di akhir cetak `Isi:` diikuti isi tumpukan dari dasar ke puncak, atau `Isi: kosong`. Simpan dulu nilai kembalian `ambil` / `lihat` di sebuah variabel, baru cetak, supaya `Ambil ` atau `Puncak ` tidak telanjur tercetak sebelum exception dilempar.\n\n"
         "Contoh: kapasitas 2; perintah `taruh 5`, `taruh 8`, `taruh 3`, `lihat`, `ambil` →\n\n```\nTaruh 5\nTaruh 8\nGalat 1: Tumpukan penuh\nPuncak 8\nAmbil 8\nIsi: 5\n```" + E_ID,
         "Baris pertama kapasitas dan q. Lalu q baris perintah.", "Satu baris untuk tiap perintah, lalu baris `Isi: …`.", "1 ≤ kapasitas ≤ 6; 1 ≤ q ≤ 14; 1 ≤ x ≤ 99"),
     en=("A Safe Stack", "What is thrown may be a **struct of your own**, so that one exception carries several pieces of information:\n\n```\nstruct Galat {\n    int kode;\n    string pesan;\n};\n```\n\n"
         "It is thrown with `Galat g = {1, \"Tumpukan penuh\"}; throw g;` and caught with `catch (Galat g)` (`Galat` = error, `kode` = code, `pesan` = message).\n\n"
         "A stack (`tumpukan`) of numbers is kept in an array with a given capacity. Write three functions:\n\n- `void taruh(int data[], int &banyak, int kapasitas, int x)` (push) puts x on top; if the stack is full, throw a `Galat` with code 1 and message `Tumpukan penuh` (\"stack full\");\n"
         "- `int lihat(int data[], int banyak)` (peek) returns the number on top without removing it; if the stack is empty, throw a `Galat` with code 2 and message `Tumpukan kosong` (\"stack empty\");\n"
         "- `int ambil(int data[], int &banyak)` (pop) removes the number on top and returns it; if empty, the error is the same as for `lihat`.\n\n"
         "Read the capacity and q, then q commands: `taruh x`, `ambil` or `lihat`. Print `Taruh x`, `Ambil x` or `Puncak x` (\"top x\") on success, and `Galat <code>: <message>` otherwise. At the end print `Isi:` (\"contents\") followed by the stack from bottom to top, or `Isi: kosong` (\"empty\"). Store the value returned by `ambil` / `lihat` in a variable first and print afterwards, so that `Ambil ` or `Puncak ` is not printed before the exception is thrown.\n\n"
         "Example: capacity 2; commands `taruh 5`, `taruh 8`, `taruh 3`, `lihat`, `ambil` →\n\n```\nTaruh 5\nTaruh 8\nGalat 1: Tumpukan penuh\nPuncak 8\nAmbil 8\nIsi: 5\n```" + E_EN,
         "The first line holds the capacity and q. Then q command lines.", "One line per command, then the line `Isi: …`.", "1 ≤ capacity ≤ 6; 1 ≤ q ≤ 14; 1 ≤ x ≤ 99"),
     ar=("مكدّس آمن", "يجوز أن يكون المرمي **بنية (struct) من صنعك**، فيحمل الاستثناء الواحد عدة معلومات معًا:\n\n```\nstruct Galat {\n    int kode;\n    string pesan;\n};\n```\n\n"
         "تُرمى بـ `Galat g = {1, \"Tumpukan penuh\"}; throw g;` وتُلتقط بـ `catch (Galat g)` (`Galat` = خطأ، `kode` = رمز، `pesan` = رسالة).\n\n"
         "مكدّس (`tumpukan`) من الأعداد محفوظ في مصفوفة لها سعة محددة. اكتب ثلاث دوال:\n\n- `void taruh(int data[], int &banyak, int kapasitas, int x)` (ادفع) تضع x في القمة؛ وإذا كان المكدّس ممتلئًا فارمِ `Galat` رمزها 1 ورسالتها `Tumpukan penuh` (أي «المكدّس ممتلئ»)؛\n"
         "- `int lihat(int data[], int banyak)` (انظر) تُرجع العدد الذي في القمة دون سحبه؛ وإذا كان المكدّس فارغًا فارمِ `Galat` رمزها 2 ورسالتها `Tumpukan kosong` (أي «المكدّس فارغ»)؛\n"
         "- `int ambil(int data[], int &banyak)` (اسحب) تسحب العدد الذي في القمة وتُرجعه؛ وإذا كان فارغًا فالخطأ نفسه كما في `lihat`.\n\n"
         "اقرأ السعة و q ثم q أمرًا: `taruh x` أو `ambil` أو `lihat`. اطبع `Taruh x` أو `Ambil x` أو `Puncak x` (أي «القمة x») عند النجاح، و `Galat <الرمز>: <الرسالة>` عند الفشل. في النهاية اطبع `Isi:` (أي «المحتوى») يليها المكدّس من القاع إلى القمة، أو `Isi: kosong` (أي «فارغ»). خزّن أولًا القيمة التي تُرجعها `ambil` / `lihat` في متغير ثم اطبع، حتى لا تُطبع `Ambil ` أو `Puncak ` قبل رمي الاستثناء.\n\n"
         "مثال: السعة 2؛ الأوامر `taruh 5` و `taruh 8` و `taruh 3` و `lihat` و `ambil` ←\n\n```\nTaruh 5\nTaruh 8\nGalat 1: Tumpukan penuh\nPuncak 8\nAmbil 8\nIsi: 5\n```" + E_AR,
         "السطر الأول السعة و q. ثم q سطر أوامر.", "سطر لكل أمر ثم السطر `Isi: …`.", "1 ≤ السعة ≤ 6؛ 1 ≤ q ≤ 14؛ 1 ≤ x ≤ 99"))

soal("data-rusak", "sedang", "trimmed",
     NAMA + "rusak = [\"8o\", \"abc\", \"-5\", \"7.5\", \"9O\", \"x\"]\nn = 4 if i < 2 else r.randint(1, 12)\nb = []\nfor _ in range(n):\n    p = r.random()\n    o = r.choice(nama)\n"
     "    b.append(o if p < 0.15 else o + \" \" + r.choice(rusak) if p < 0.3 else o + \" \" + str(r.randint(101, 999)) if p < 0.42 else o + \" \" + str(r.randint(0, 100)))\n"
     "if i == 0:\n    b = [\"ani \" + str(r.randint(60, 99)), \"budi\", \"citra \" + str(r.randint(10, 59)), \"dedi \" + r.choice(rusak)]\n"
     "if i == 1:\n    b = [\"eka \" + str(r.randint(101, 500)), \"fajar \" + str(r.randint(0, 100)), \"gita 100\", \"hadi 0\"]\n"
     "if i == 2:\n    b = [r.choice(nama) for _ in range(n)]\nif i == 3:\n    b = [r.choice(nama) + \" \" + str(r.randint(0, 100)) for _ in range(n)]\nprint(n)\nprint(\"\\n\".join(b))\n",
     program(r'''
int nilaiDari(string baris) {
    size_t spasi = baris.find(' ');
    if (spasi == string::npos) {
        throw invalid_argument("Kolom kurang");
    }
    string teks = baris.substr(spasi + 1);
    int nilai = 0;
    for (int k = 0; k < (int) teks.size(); k++) {
        if (teks[k] < '0' || teks[k] > '9') {
            throw invalid_argument("Nilai bukan angka");
        }
        nilai = nilai * 10 + (teks[k] - '0');
    }
    if (nilai > 100) {
        throw out_of_range("Nilai di luar rentang");
    }
    return nilai;
}''', r'''    int n;
    cin >> n;
    cin.ignore();
    ofstream tulis("data.txt");
    for (int k = 0; k < n; k++) {
        string baris;
        getline(cin, baris);
        tulis << baris << endl;
    }
    tulis.close();

    ifstream baca("data.txt");
    string baris;
    int nomor = 0;
    int valid = 0;
    int rusak = 0;
    int jumlah = 0;
    while (getline(baca, baris)) {
        nomor++;
        try {
            jumlah = jumlah + nilaiDari(baris);
            valid++;
        } catch (const exception &e) {
            cout << "Baris " << nomor << ": " << e.what() << endl;
            rusak++;
        }
    }
    baca.close();
    cout << "Valid: " << valid << endl;
    cout << "Rusak: " << rusak << endl;
    cout << "Jumlah nilai: " << jumlah << endl;''', "fstream", "stdexcept", "string"), wajib=FE,
     id=("Data yang Rusak", "Berkas data yang diketik tangan sering berisi baris yang salah. Program yang baik **melaporkan** baris itu dan terus bekerja, bukan berhenti.\n\n"
         "Baca n baris dan tulis apa adanya ke `data.txt`. Baris yang benar berbentuk `nama nilai`: satu kata, satu spasi, lalu bilangan bulat 0 sampai 100.\n\n"
         "Tulis fungsi `int nilaiDari(string baris)` yang mengembalikan nilai dari sebuah baris, atau melempar (diperiksa dalam urutan ini):\n\n"
         "- `invalid_argument(\"Kolom kurang\")` kalau baris tidak mengandung spasi;\n- `invalid_argument(\"Nilai bukan angka\")` kalau bagian sesudah spasi memuat karakter selain digit `0`–`9`;\n- `out_of_range(\"Nilai di luar rentang\")` kalau nilainya lebih dari 100.\n\n"
         "Buka `data.txt`, baca baris demi baris dengan `getline`, dan panggil `nilaiDari` di dalam `try`. Untuk baris yang gagal, cetak `Baris <nomor>: ` diikuti pesan exception-nya (baris pertama bernomor 1). Di akhir cetak banyak baris yang valid, banyak baris yang rusak, dan jumlah nilai dari baris yang valid.\n\n"
         "Petunjuk: `baris.find(' ')` memberi letak spasi, atau `string::npos` kalau tidak ada; `baris.substr(p + 1)` memberi bagian sesudah letak p.\n\n"
         "Contoh: baris `ani 80`, `budi`, `citra 8o`, `dedi 250` →\n\n```\nBaris 2: Kolom kurang\nBaris 3: Nilai bukan angka\nBaris 4: Nilai di luar rentang\nValid: 1\nRusak: 3\nJumlah nilai: 80\n```" + FE_ID,
         "Baris pertama n. Lalu n baris; tiap baris berisi satu kata, atau satu kata, satu spasi, dan satu kata lagi.", "Satu baris untuk tiap baris yang rusak, lalu `Valid: …`, `Rusak: …`, `Jumlah nilai: …`.", "1 ≤ n ≤ 12; bagian nilai paling panjang 3 karakter."),
     en=("Damaged Data", "A data file typed by hand often has wrong lines. A good program **reports** such a line and keeps working instead of stopping.\n\n"
         "Read n lines and write them unchanged to `data.txt`. A correct line has the form `nama nilai`: one word, one space, then an integer from 0 to 100.\n\n"
         "Write a function `int nilaiDari(string baris)` (\"mark from line\") that returns the mark of a line, or throws (checked in this order):\n\n"
         "- `invalid_argument(\"Kolom kurang\")` (\"column missing\") when the line contains no space;\n- `invalid_argument(\"Nilai bukan angka\")` (\"the mark is not a number\") when the part after the space contains anything but the digits `0`–`9`;\n- `out_of_range(\"Nilai di luar rentang\")` (\"mark out of range\") when the mark is above 100.\n\n"
         "Open `data.txt`, read it line by line with `getline`, and call `nilaiDari` inside a `try`. For a line that fails, print `Baris <number>: ` followed by the exception's message (the first line has number 1). At the end print the number of valid lines (`Valid`), the number of damaged lines (`Rusak`), and the sum of the marks of the valid lines (`Jumlah nilai`).\n\n"
         "Hint: `baris.find(' ')` gives the position of the space, or `string::npos` when there is none; `baris.substr(p + 1)` gives the part after position p.\n\n"
         "Example: the lines `ani 80`, `budi`, `citra 8o`, `dedi 250` →\n\n```\nBaris 2: Kolom kurang\nBaris 3: Nilai bukan angka\nBaris 4: Nilai di luar rentang\nValid: 1\nRusak: 3\nJumlah nilai: 80\n```" + FE_EN,
         "The first line holds n. Then n lines; each line holds one word, or one word, one space and one more word.", "One line per damaged line, then `Valid: …`, `Rusak: …`, `Jumlah nilai: …`.", "1 ≤ n ≤ 12; the mark part is at most 3 characters long."),
     ar=("بيانات تالفة", "ملف البيانات المكتوب باليد كثيرًا ما يحوي سطورًا خاطئة. البرنامج الجيد **يبلّغ** عن السطر ويواصل العمل ولا يتوقف.\n\n"
         "اقرأ n سطرًا واكتبها كما هي في `data.txt`. السطر الصحيح شكله `nama nilai`: كلمة واحدة ثم مسافة واحدة ثم عدد صحيح من 0 إلى 100.\n\n"
         "اكتب الدالة `int nilaiDari(string baris)` (أي «الدرجة من السطر») التي تُرجع درجة السطر، أو ترمي (بهذا الترتيب في الفحص):\n\n"
         "- `invalid_argument(\"Kolom kurang\")` (أي «عمود ناقص») إذا لم يكن في السطر مسافة؛\n- `invalid_argument(\"Nilai bukan angka\")` (أي «الدرجة ليست عددًا») إذا حوى ما بعد المسافة غير الأرقام `0`–`9`؛\n- `out_of_range(\"Nilai di luar rentang\")` (أي «الدرجة خارج المجال») إذا كانت الدرجة أكبر من 100.\n\n"
         "افتح `data.txt` واقرأه سطرًا سطرًا بـ `getline` واستدعِ `nilaiDari` داخل `try`. للسطر الذي يفشل اطبع `Baris <الرقم>: ` تليها رسالة الاستثناء (رقم السطر الأول 1). في النهاية اطبع عدد السطور الصالحة (`Valid`) وعدد السطور التالفة (`Rusak`) ومجموع درجات السطور الصالحة (`Jumlah nilai`).\n\n"
         "تلميح: `baris.find(' ')` تعطي موضع المسافة، أو `string::npos` إن لم توجد؛ و `baris.substr(p + 1)` تعطي ما بعد الموضع p.\n\n"
         "مثال: السطور `ani 80` و `budi` و `citra 8o` و `dedi 250` ←\n\n```\nBaris 2: Kolom kurang\nBaris 3: Nilai bukan angka\nBaris 4: Nilai di luar rentang\nValid: 1\nRusak: 3\nJumlah nilai: 80\n```" + FE_AR,
         "السطر الأول n. ثم n سطرًا؛ في كل سطر كلمة واحدة، أو كلمة ثم مسافة ثم كلمة أخرى.", "سطر لكل سطر تالف ثم `Valid: …` و `Rusak: …` و `Jumlah nilai: …`.", "1 ≤ n ≤ 12؛ طول جزء الدرجة 3 محارف على الأكثر."))

soal("jumlah-berkas", "sedang", "trimmed",
     "n = 3 if i == 0 else 2 if i == 1 else r.randint(1, 8)\nm = 2 if i == 0 else 0 if i in (1, 3) else r.randint(0, 8)\nq = 3 if i < 2 else r.randint(1, 6)\n"
     "print(n)\nprint(\" \".join(str(r.randint(-50, 50)) for _ in range(n)))\nprint(m)\nprint(\" \".join(str(r.randint(-50, 50)) for _ in range(m)))\nprint(q)\n"
     "t = [r.choice([\"a.txt\", \"b.txt\", \"a.txt\", \"b.txt\", \"c.txt\", \"hilang.txt\"]) for _ in range(q)]\nif i == 0:\n    t = [\"a.txt\", \"hilang.txt\", \"b.txt\"]\nif i == 1:\n    t = [\"b.txt\", \"c.txt\", \"a.txt\"]\nprint(\"\\n\".join(t))\n",
     program(r'''
int jumlahBerkas(string nama) {
    ifstream baca(nama.c_str());
    if (!baca.is_open()) {
        throw runtime_error("Gagal membuka " + nama);
    }
    int x;
    int banyak = 0;
    int jumlah = 0;
    while (baca >> x) {
        jumlah = jumlah + x;
        banyak++;
    }
    baca.close();
    if (banyak == 0) {
        throw runtime_error("Berkas kosong: " + nama);
    }
    return jumlah;
}

void tulisBerkas(string nama) {
    int n;
    cin >> n;
    ofstream tulis(nama.c_str());
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        tulis << x << endl;
    }
    tulis.close();
}''', r'''    tulisBerkas("a.txt");
    tulisBerkas("b.txt");
    int q;
    cin >> q;
    int berhasil = 0;
    for (int t = 0; t < q; t++) {
        string nama;
        cin >> nama;
        try {
            int jumlah = jumlahBerkas(nama);
            cout << nama << ": " << jumlah << endl;
            berhasil++;
        } catch (const exception &e) {
            cout << "Galat: " << e.what() << endl;
        }
    }
    cout << "Berhasil: " << berhasil << " dari " << q << endl;''', "fstream", "stdexcept", "string"), wajib=FE,
     id=("Jumlah Isi Berkas", "Fungsi yang membuka berkas tidak selalu tahu apa yang harus dilakukan kalau berkasnya tidak ada. Lebih baik fungsi itu **melempar exception** dan membiarkan pemanggilnya memutuskan.\n\n"
         "Tulis fungsi `int jumlahBerkas(string nama)` yang membuka berkas bernama itu dan mengembalikan jumlah semua bilangan di dalamnya. Fungsi ini melempar:\n\n"
         "- `runtime_error(\"Gagal membuka \" + nama)` kalau berkas tidak bisa dibuka;\n- `runtime_error(\"Berkas kosong: \" + nama)` kalau berkas bisa dibuka tetapi tidak berisi satu bilangan pun.\n\n"
         "Program utama:\n\n1. baca n bilangan dan tulis ke `a.txt`; baca m bilangan dan tulis ke `b.txt` (m boleh 0: berkasnya tetap dibuat, tetapi kosong);\n2. baca q nama berkas; untuk tiap nama panggil `jumlahBerkas` di dalam `try`, lalu cetak `<nama>: <jumlah>` atau `Galat: ` diikuti pesan exception-nya;\n3. cetak `Berhasil: x dari q`.\n\n"
         "Nama yang ditanyakan selalu salah satu dari `a.txt`, `b.txt`, `c.txt`, `hilang.txt`. Program hanya boleh membuat `a.txt` dan `b.txt`.\n\n"
         "Contoh: `a.txt` berisi `4 5 6`, `b.txt` kosong; pertanyaan `a.txt`, `hilang.txt`, `b.txt` →\n\n```\na.txt: 15\nGalat: Gagal membuka hilang.txt\nGalat: Berkas kosong: b.txt\nBerhasil: 1 dari 3\n```" + FE_ID,
         "Baris pertama n, baris kedua n bilangan (isi `a.txt`). Baris ketiga m, baris keempat m bilangan (isi `b.txt`; baris kosong kalau m = 0). Baris kelima q, lalu q baris berisi nama berkas.", "Satu baris untuk tiap nama berkas, lalu `Berhasil: <x> dari <q>`.", "1 ≤ n ≤ 8; 0 ≤ m ≤ 8; 1 ≤ q ≤ 6; tiap bilangan antara −50 dan 50."),
     en=("Sum of a File's Contents", "A function that opens a file does not always know what to do when the file is missing. It is better for the function to **throw an exception** and let its caller decide.\n\n"
         "Write a function `int jumlahBerkas(string nama)` (\"sum of file\") that opens the file of that name and returns the sum of all numbers in it. The function throws:\n\n"
         "- `runtime_error(\"Gagal membuka \" + nama)` (\"failed to open …\") when the file cannot be opened;\n- `runtime_error(\"Berkas kosong: \" + nama)` (\"empty file: …\") when the file can be opened but holds no number at all.\n\n"
         "The main program:\n\n1. reads n numbers and writes them to `a.txt`; reads m numbers and writes them to `b.txt` (m may be 0: the file is still created, but empty);\n2. reads q file names; for each name it calls `jumlahBerkas` inside a `try`, then prints `<name>: <sum>` or `Galat: ` followed by the exception's message;\n3. prints `Berhasil: x dari q` (\"succeeded: x of q\").\n\n"
         "The names asked for are always among `a.txt`, `b.txt`, `c.txt`, `hilang.txt`. The program may create only `a.txt` and `b.txt`.\n\n"
         "Example: `a.txt` holds `4 5 6`, `b.txt` is empty; the questions `a.txt`, `hilang.txt`, `b.txt` →\n\n```\na.txt: 15\nGalat: Gagal membuka hilang.txt\nGalat: Berkas kosong: b.txt\nBerhasil: 1 dari 3\n```" + FE_EN,
         "Line one holds n, line two the n numbers (the contents of `a.txt`). Line three holds m, line four the m numbers (the contents of `b.txt`; an empty line when m = 0). Line five holds q, then q lines each with a file name.", "One line per file name, then `Berhasil: <x> dari <q>`.", "1 ≤ n ≤ 8; 0 ≤ m ≤ 8; 1 ≤ q ≤ 6; every number is between −50 and 50."),
     ar=("مجموع محتوى ملف", "الدالة التي تفتح ملفًا لا تعرف دائمًا ما تفعل إذا كان الملف مفقودًا. الأفضل أن **ترمي استثناء** وتترك القرار لمن استدعاها.\n\n"
         "اكتب الدالة `int jumlahBerkas(string nama)` (أي «مجموع الملف») التي تفتح الملف بذلك الاسم وتُرجع مجموع كل الأعداد التي فيه. ترمي الدالة:\n\n"
         "- `runtime_error(\"Gagal membuka \" + nama)` (أي «فشل فتح …») إذا تعذّر فتح الملف؛\n- `runtime_error(\"Berkas kosong: \" + nama)` (أي «ملف فارغ: …») إذا فُتح الملف لكنه لا يحوي أي عدد.\n\n"
         "البرنامج الرئيس:\n\n1. يقرأ n عددًا ويكتبها في `a.txt`؛ ويقرأ m عددًا ويكتبها في `b.txt` (قد يكون m صفرًا: يُنشأ الملف مع ذلك لكنه فارغ)؛\n2. يقرأ q اسم ملف؛ ولكل اسم يستدعي `jumlahBerkas` داخل `try` ثم يطبع `<الاسم>: <المجموع>` أو `Galat: ` تليها رسالة الاستثناء؛\n3. يطبع `Berhasil: x dari q` (أي «نجح: x من q»).\n\n"
         "الأسماء المسؤول عنها دائمًا من بين `a.txt` و `b.txt` و `c.txt` و `hilang.txt`. لا يجوز للبرنامج أن ينشئ غير `a.txt` و `b.txt`.\n\n"
         "مثال: في `a.txt` الأعداد `4 5 6` و `b.txt` فارغ؛ الأسئلة `a.txt` و `hilang.txt` و `b.txt` ←\n\n```\na.txt: 15\nGalat: Gagal membuka hilang.txt\nGalat: Berkas kosong: b.txt\nBerhasil: 1 dari 3\n```" + FE_AR,
         "السطر الأول n والسطر الثاني n عددًا (محتوى `a.txt`). السطر الثالث m والسطر الرابع m عددًا (محتوى `b.txt`؛ سطر فارغ إذا كان m = 0). السطر الخامس q ثم q سطرًا في كل منها اسم ملف.", "سطر لكل اسم ملف ثم `Berhasil: <x> dari <q>`.", "1 ≤ n ≤ 8؛ 0 ≤ m ≤ 8؛ 1 ≤ q ≤ 6؛ كل عدد بين −50 و 50."))

# ================================== SULIT (4) ==================================

soal("gabung-berkas-terurut", "sulit", "trimmed",
     "n = 3 if i == 0 else 2 if i == 1 else r.randint(1, 12)\nm = 2 if i == 0 else 4 if i == 1 else 0 if i == 2 else r.randint(1, 12)\nbatas = 12 if i == 3 else 99\n"
     "a = sorted(r.randint(1, batas) for _ in range(n))\nb = sorted(r.randint(1, batas) for _ in range(m))\nif i == 4:\n    b = [x + 100 for x in b]\nif i == 5:\n    a = [x + 100 for x in a]\n"
     "print(n)\nprint(\" \".join(map(str, a)))\nprint(m)\nprint(\" \".join(map(str, b)))\n",
     program(r'''
void tulisBerkas(string nama) {
    int n;
    cin >> n;
    ofstream tulis(nama.c_str());
    for (int k = 0; k < n; k++) {
        int x;
        cin >> x;
        tulis << x << endl;
    }
    tulis.close();
}

bool ambil(ifstream &berkas, int &x) {
    if (berkas >> x) {
        return true;
    }
    return false;
}''', r'''    tulisBerkas("a.txt");
    tulisBerkas("b.txt");

    ifstream a("a.txt");
    ifstream b("b.txt");
    ofstream gabung("gabung.txt");
    int x, y;
    bool adaX = ambil(a, x);
    bool adaY = ambil(b, y);
    while (adaX && adaY) {
        if (x <= y) {
            gabung << x << endl;
            adaX = ambil(a, x);
        } else {
            gabung << y << endl;
            adaY = ambil(b, y);
        }
    }
    while (adaX) {
        gabung << x << endl;
        adaX = ambil(a, x);
    }
    while (adaY) {
        gabung << y << endl;
        adaY = ambil(b, y);
    }
    a.close();
    b.close();
    gabung.close();

    ifstream hasil("gabung.txt");
    int z;
    int banyak = 0;
    while (hasil >> z) {
        if (banyak > 0) {
            cout << " ";
        }
        cout << z;
        banyak++;
    }
    hasil.close();
    cout << endl;
    cout << "Banyak: " << banyak << endl;''', "fstream", "string"), wajib=F,
     id=("Gabung Dua Berkas Terurut", "Dua berkas masing-masing berisi bilangan yang **sudah terurut naik**. Gabungkan keduanya menjadi satu berkas yang juga terurut — tanpa memuat isinya ke array. Begitulah berkas yang terlalu besar untuk memori digabungkan.\n\n"
         "Caranya: pegang satu bilangan dari tiap berkas. Tulis yang lebih kecil ke berkas hasil, lalu ambil bilangan berikutnya **dari berkas yang sama**. Kalau kedua bilangan sama, dahulukan yang dari berkas pertama. Kalau salah satu berkas habis, salin sisa berkas yang lain.\n\n"
         "1. Baca n bilangan terurut dan tulis ke `a.txt`; baca m bilangan terurut dan tulis ke `b.txt`.\n2. Buka keduanya untuk dibaca dan `gabung.txt` untuk ditulis; gabungkan dengan cara di atas.\n3. Baca `gabung.txt`, cetak semua bilangannya dalam satu baris dipisah spasi, lalu `Banyak: ` diikuti banyak bilangan di dalamnya.\n\n"
         "Fungsi kecil seperti `bool ambil(ifstream &berkas, int &x)` — mengembalikan `false` kalau berkas sudah habis — membuat perulangannya rapi. Stream harus diteruskan ke fungsi lewat referensi.\n\n"
         "Contoh: `a.txt` berisi `2 5 9`, `b.txt` berisi `1 5` → baris pertama `1 2 5 5 9`, baris kedua `Banyak: 5`." + F_ID,
         "Baris pertama n, baris kedua n bilangan terurut naik. Baris ketiga m, baris keempat m bilangan terurut naik (baris kosong kalau m = 0).", "Baris pertama: isi `gabung.txt` dipisah satu spasi. Baris kedua: `Banyak: <n + m>`.", "1 ≤ n ≤ 12; 0 ≤ m ≤ 12; tiap bilangan antara 1 dan 199."),
     en=("Merge Two Sorted Files", "Two files each hold numbers that are **already sorted ascending**. Merge them into one file that is sorted too — without loading their contents into an array. This is how files too large for memory are merged.\n\n"
         "The method: hold one number from each file. Write the smaller one to the result file, then take the next number **from that same file**. If the two numbers are equal, the one from the first file goes first. When one file runs out, copy the rest of the other.\n\n"
         "1. Read n sorted numbers and write them to `a.txt`; read m sorted numbers and write them to `b.txt`.\n2. Open both for reading and `gabung.txt` (\"merged\") for writing; merge them as described.\n3. Read `gabung.txt`, print all its numbers on one line separated by spaces, then `Banyak: ` (\"how many\") followed by how many numbers it holds.\n\n"
         "A small function such as `bool ambil(ifstream &berkas, int &x)` (\"take\") — returning `false` when the file has run out — keeps the loops tidy. A stream must be passed to a function by reference.\n\n"
         "Example: `a.txt` holds `2 5 9`, `b.txt` holds `1 5` → first line `1 2 5 5 9`, second line `Banyak: 5`." + F_EN,
         "Line one holds n, line two the n numbers in ascending order. Line three holds m, line four the m numbers in ascending order (an empty line when m = 0).", "First line: the contents of `gabung.txt` separated by single spaces. Second line: `Banyak: <n + m>`.", "1 ≤ n ≤ 12; 0 ≤ m ≤ 12; every number is between 1 and 199."),
     ar=("ادمج ملفين مرتّبين", "ملفان في كل منهما أعداد **مرتّبة تصاعديًّا من قبل**. ادمجهما في ملف واحد مرتّب أيضًا — دون تحميل محتواهما إلى مصفوفة. هكذا تُدمج الملفات التي لا تسعها الذاكرة.\n\n"
         "الطريقة: أمسك عددًا واحدًا من كل ملف. اكتب الأصغر في ملف الناتج ثم خذ العدد التالي **من الملف نفسه**. إذا تساوى العددان فقدِّم الذي من الملف الأول. وإذا انتهى أحد الملفين فانسخ باقي الآخر.\n\n"
         "1. اقرأ n عددًا مرتّبًا واكتبها في `a.txt`؛ واقرأ m عددًا مرتّبًا واكتبها في `b.txt`.\n2. افتح الاثنين للقراءة و `gabung.txt` (أي «مدموج») للكتابة؛ وادمجهما بالطريقة أعلاه.\n3. اقرأ `gabung.txt` واطبع كل أعداده في سطر واحد تفصل بينها مسافات، ثم `Banyak: ` (أي «العدد») يليه عدد ما فيه.\n\n"
         "دالة صغيرة مثل `bool ambil(ifstream &berkas, int &x)` (أي «خذ») — تُرجع `false` إذا انتهى الملف — تجعل الحلقات مرتّبة. يجب تمرير الـ stream إلى الدالة بالمرجع.\n\n"
         "مثال: في `a.txt` الأعداد `2 5 9` وفي `b.txt` العددان `1 5` ← السطر الأول `1 2 5 5 9` والسطر الثاني `Banyak: 5`." + F_AR,
         "السطر الأول n والسطر الثاني n عددًا مرتّبة تصاعديًّا. السطر الثالث m والسطر الرابع m عددًا مرتّبة تصاعديًّا (سطر فارغ إذا كان m = 0).", "السطر الأول: محتوى `gabung.txt` تفصل بين أعداده مسافة واحدة. السطر الثاني: `Banyak: <n + m>`.", "1 ≤ n ≤ 12؛ 0 ≤ m ≤ 12؛ كل عدد بين 1 و 199."))

GEN_RPN = r'''
def rpn(k):
    # k bilangan dan k - 1 operator dalam susunan postfix yang sah
    t, tinggi, angka, op = [], 0, k, k - 1
    while angka or op:
        if angka and (tinggi < 2 or not op or r.random() < 0.5):
            t.append(str(r.randint(0, 20)))
            tinggi += 1
            angka -= 1
        else:
            t.append(r.choice("+-*/+-*"))
            tinggi -= 1
            op -= 1
    return t


def acak():
    t = rpn(r.randint(1, 6))
    p = r.random()
    letak_angka = [k for k in range(len(t)) if t[k].isdigit()]
    if p < 0.5:
        pass
    elif p < 0.63:
        del t[r.choice(letak_angka)]
        if not t:
            t = ["+"]
    elif p < 0.76:
        t.insert(r.randint(0, len(t)), str(r.randint(0, 20)))
    elif p < 0.9:
        t[r.randrange(len(t))] = r.choice(["x", "^", "2a", "-3", "sqrt", "%", "1.5"])
    else:
        t += ["0", "/"]
    return " ".join(t)


def a():
    return str(r.randint(1, 20))


b = [acak() for _ in range(r.randint(1, 8))]
if i == 0:
    b = [a() + " " + a() + " +", a() + " " + a() + " " + a() + " * -", a() + " 0 /"]
if i == 1:
    b = [a() + " +", a() + " " + a(), a() + " x " + a(), a() + " " + a() + " " + a() + " + *"]
if i == 2:
    b = [" ".join(rpn(r.randint(1, 6))) for _ in range(6)]
print(len(b))
print("\n".join(b))
'''

soal("kalkulator-postfix", "sulit", "trimmed", GEN_RPN,
     program(r'''
int hitung(string baris) {
    int tumpukan[20];
    int banyak = 0;
    stringstream ss(baris);
    string token;
    while (ss >> token) {
        if (token == "+" || token == "-" || token == "*" || token == "/") {
            if (banyak < 2) {
                throw runtime_error("Operand kurang");
            }
            int b = tumpukan[banyak - 1];
            int a = tumpukan[banyak - 2];
            banyak = banyak - 2;
            int hasil;
            if (token == "+") {
                hasil = a + b;
            } else if (token == "-") {
                hasil = a - b;
            } else if (token == "*") {
                hasil = a * b;
            } else {
                if (b == 0) {
                    throw runtime_error("Pembagian dengan nol");
                }
                hasil = a / b;
            }
            tumpukan[banyak] = hasil;
            banyak++;
        } else {
            int nilai = 0;
            for (int k = 0; k < (int) token.size(); k++) {
                if (token[k] < '0' || token[k] > '9') {
                    throw invalid_argument("Token tidak dikenal: " + token);
                }
                nilai = nilai * 10 + (token[k] - '0');
            }
            tumpukan[banyak] = nilai;
            banyak++;
        }
    }
    if (banyak != 1) {
        throw runtime_error("Operand berlebih");
    }
    return tumpukan[0];
}''', r'''    int q;
    cin >> q;
    cin.ignore();
    int berhasil = 0;
    for (int t = 0; t < q; t++) {
        string baris;
        getline(cin, baris);
        try {
            int hasil = hitung(baris);
            cout << hasil << endl;
            berhasil++;
        } catch (const exception &e) {
            cout << "Galat: " << e.what() << endl;
        }
    }
    cout << "Berhasil: " << berhasil << " dari " << q << endl;''', "sstream", "stdexcept", "string"), wajib=E,
     id=("Kalkulator Postfix", "Dalam notasi **postfix**, operator ditulis *sesudah* kedua bilangannya: `3 4 +` berarti 3 + 4, dan `2 3 4 * -` berarti 2 − (3 × 4). Notasi ini tidak butuh tanda kurung dan dihitung dengan sebuah tumpukan (stack):\n\n"
         "- baca token dari kiri ke kanan;\n- token bilangan ditaruh di tumpukan;\n- token operator (`+`, `-`, `*`, `/`) mengambil dua bilangan teratas — yang diambil **pertama** adalah operand **kanan** — lalu menaruh hasilnya;\n- di akhir, tumpukan harus berisi tepat satu bilangan: itulah hasilnya.\n\n"
         "Tulis fungsi `int hitung(string baris)` yang menghitung satu baris postfix. Fungsi ini melempar, begitu masalahnya ditemukan saat membaca dari kiri ke kanan:\n\n"
         "- `runtime_error(\"Operand kurang\")` kalau sebuah operator menemukan kurang dari dua bilangan di tumpukan;\n- `runtime_error(\"Pembagian dengan nol\")` kalau `/` membagi dengan nol;\n- `invalid_argument(\"Token tidak dikenal: \" + token)` kalau sebuah token bukan salah satu dari empat operator dan memuat karakter selain digit;\n- `runtime_error(\"Operand berlebih\")` kalau di akhir baris tumpukan tidak berisi tepat satu bilangan.\n\n"
         "Pembagian adalah pembagian bulat C++ (`/` pada `int`). Baca q baris; untuk tiap baris cetak hasilnya atau `Galat: ` diikuti pesannya, lalu lanjut ke baris berikutnya. Di akhir cetak `Berhasil: x dari q`.\n\n"
         "Petunjuk: `stringstream ss(baris);` (dari `<sstream>`) membuat sebuah baris bisa dibaca kata demi kata dengan `while (ss >> token)`.\n\n"
         "Contoh, enam baris `3 4 +`, `2 3 4 * -`, `8 0 /`, `5 +`, `1 2`, `4 x 2` →\n\n```\n7\n-10\nGalat: Pembagian dengan nol\nGalat: Operand kurang\nGalat: Operand berlebih\nGalat: Token tidak dikenal: x\nBerhasil: 2 dari 6\n```\n\nPada baris terakhir galatnya dilempar begitu `x` dibaca; sisa baris tidak diperiksa." + E_ID,
         "Baris pertama q. Lalu q baris; tiap baris berisi 1 sampai 13 token dipisah satu spasi.", "Satu baris untuk tiap baris masukan, lalu `Berhasil: <x> dari <q>`.", "1 ≤ q ≤ 8; token bilangan antara 0 dan 20, paling banyak 7 per baris; semua hasil antara muat dalam `int`. Token seperti `-3` bukan bilangan yang sah (memuat `-`)."),
     en=("Postfix Calculator", "In **postfix** notation an operator is written *after* its two numbers: `3 4 +` means 3 + 4, and `2 3 4 * -` means 2 − (3 × 4). The notation needs no brackets and is evaluated with a stack:\n\n"
         "- read the tokens from left to right;\n- a number token is put on the stack;\n- an operator token (`+`, `-`, `*`, `/`) takes the two top numbers — the one taken **first** is the **right** operand — and puts the result back;\n- at the end the stack must hold exactly one number: that is the result.\n\n"
         "Write a function `int hitung(string baris)` (\"compute\") that evaluates one postfix line. It throws, as soon as the problem is met while reading from left to right:\n\n"
         "- `runtime_error(\"Operand kurang\")` (\"operand missing\") when an operator finds fewer than two numbers on the stack;\n- `runtime_error(\"Pembagian dengan nol\")` (\"division by zero\") when `/` divides by zero;\n- `invalid_argument(\"Token tidak dikenal: \" + token)` (\"unknown token\") when a token is none of the four operators and contains anything but digits;\n- `runtime_error(\"Operand berlebih\")` (\"too many operands\") when at the end of the line the stack does not hold exactly one number.\n\n"
         "Division is C++ integer division (`/` on `int`). Read q lines; for every line print its result or `Galat: ` followed by the message, then go on with the next line. At the end print `Berhasil: x dari q` (\"succeeded: x of q\").\n\n"
         "Hint: `stringstream ss(baris);` (from `<sstream>`) lets a line be read word by word with `while (ss >> token)`.\n\n"
         "Example, the six lines `3 4 +`, `2 3 4 * -`, `8 0 /`, `5 +`, `1 2`, `4 x 2` →\n\n```\n7\n-10\nGalat: Pembagian dengan nol\nGalat: Operand kurang\nGalat: Operand berlebih\nGalat: Token tidak dikenal: x\nBerhasil: 2 dari 6\n```\n\nOn the last line the error is thrown as soon as `x` is read; the rest of the line is not examined." + E_EN,
         "The first line holds q. Then q lines; each line holds 1 to 13 tokens separated by single spaces.", "One line per input line, then `Berhasil: <x> dari <q>`.", "1 ≤ q ≤ 8; number tokens are between 0 and 20, at most 7 per line; all intermediate results fit in `int`. A token such as `-3` is not a valid number (it contains `-`)."),
     ar=("آلة حاسبة بالترميز اللاحق", "في الترميز **اللاحق** (postfix) يُكتب العامل *بعد* عدديه: `3 4 +` تعني 3 + 4، و `2 3 4 * -` تعني 2 − (3 × 4). لا يحتاج هذا الترميز إلى أقواس ويُحسب بمكدّس (stack):\n\n"
         "- اقرأ الرموز من اليسار إلى اليمين؛\n- الرمز العددي يوضع في المكدّس؛\n- رمز العامل (`+` أو `-` أو `*` أو `/`) يأخذ العددين العلويين — والمأخوذ **أولًا** هو المعامل **الأيمن** — ثم يضع الناتج؛\n- في النهاية يجب أن يحوي المكدّس عددًا واحدًا بالضبط: هو الناتج.\n\n"
         "اكتب الدالة `int hitung(string baris)` (أي «احسب») التي تحسب سطرًا واحدًا بالترميز اللاحق. ترمي الدالة فور اكتشاف المشكلة أثناء القراءة من اليسار إلى اليمين:\n\n"
         "- `runtime_error(\"Operand kurang\")` (أي «معامل ناقص») إذا وجد عامل أقل من عددين في المكدّس؛\n- `runtime_error(\"Pembagian dengan nol\")` (أي «قسمة على صفر») إذا قسم `/` على صفر؛\n- `invalid_argument(\"Token tidak dikenal: \" + token)` (أي «رمز غير معروف») إذا لم يكن الرمز أحد العوامل الأربعة وحوى غير الأرقام؛\n- `runtime_error(\"Operand berlebih\")` (أي «معاملات زائدة») إذا لم يحوِ المكدّس في آخر السطر عددًا واحدًا بالضبط.\n\n"
         "القسمة هي القسمة الصحيحة في ++C (`/` على `int`). اقرأ q سطرًا؛ ولكل سطر اطبع ناتجه أو `Galat: ` تليها الرسالة، ثم واصل مع السطر التالي. في النهاية اطبع `Berhasil: x dari q` (أي «نجح: x من q»).\n\n"
         "تلميح: `stringstream ss(baris);` (من `<sstream>`) تتيح قراءة السطر كلمة كلمة بـ `while (ss >> token)`.\n\n"
         "مثال، السطور الستة `3 4 +` و `2 3 4 * -` و `8 0 /` و `5 +` و `1 2` و `4 x 2` ←\n\n```\n7\n-10\nGalat: Pembagian dengan nol\nGalat: Operand kurang\nGalat: Operand berlebih\nGalat: Token tidak dikenal: x\nBerhasil: 2 dari 6\n```\n\nفي السطر الأخير يُرمى الخطأ فور قراءة `x`؛ ولا يُفحص باقي السطر." + E_AR,
         "السطر الأول q. ثم q سطرًا؛ في كل سطر من 1 إلى 13 رمزًا تفصل بينها مسافة واحدة.", "سطر لكل سطر من المدخل ثم `Berhasil: <x> dari <q>`.", "1 ≤ q ≤ 8؛ الرموز العددية بين 0 و 20 وعددها 7 على الأكثر في السطر؛ كل النواتج الوسيطة يسعها `int`. رمز مثل `-3` ليس عددًا صالحًا (فيه `-`)."))

GEN_KAS = r'''
orang = ["ani", "budi", "citra", "dedi", "eka"]


def j():
    return str(r.randint(1, 90))


def acak():
    p = r.random()
    if p < 0.38:
        return "tambah " + r.choice(orang) + " " + (str(r.randint(-20, 0)) if r.random() < 0.15 else j())
    if p < 0.55:
        return "hapus " + r.choice(orang)
    if p < 0.67:
        return "simpan"
    if p < 0.79:
        return "muat"
    if p < 0.88:
        return "daftar"
    if p < 0.95:
        return "total"
    return r.choice(["ubah ani 5", "keluar", "cetak", "bersih semua", "Tambah budi 3"])


b = [acak() for _ in range(r.randint(3, 15))]
if i == 0:
    b = ["tambah ani " + j(), "tambah budi " + j(), "simpan", "hapus ani", "daftar", "muat", "daftar"]
if i == 1:
    b = ["tambah citra " + j(), "tambah citra " + j(), "tambah dedi -" + j(), "hapus eka", "cetak", "total", "muat", "total"]
if i == 2:
    b = ["muat", "daftar", "simpan", "tambah eka " + j(), "muat", "daftar", "total"]
print(len(b))
print("\n".join(b))
'''

soal("buku-kas", "sulit", "trimmed", GEN_KAS,
     program(r'''
struct Catatan {
    string nama;
    int jumlah;
};

int cari(Catatan kas[], int n, string nama) {
    for (int k = 0; k < n; k++) {
        if (kas[k].nama == nama) {
            return k;
        }
    }
    return -1;
}

void tambah(Catatan kas[], int &n, string nama, int jumlah) {
    if (jumlah <= 0) {
        throw invalid_argument("Jumlah harus positif");
    }
    if (cari(kas, n, nama) != -1) {
        throw runtime_error("Nama sudah ada");
    }
    kas[n].nama = nama;
    kas[n].jumlah = jumlah;
    n++;
}

void hapus(Catatan kas[], int &n, string nama) {
    int letak = cari(kas, n, nama);
    if (letak == -1) {
        throw runtime_error("Nama tidak ditemukan");
    }
    for (int k = letak; k < n - 1; k++) {
        kas[k] = kas[k + 1];
    }
    n--;
}

void simpan(Catatan kas[], int n) {
    ofstream tulis("kas.txt");
    for (int k = 0; k < n; k++) {
        tulis << kas[k].nama << " " << kas[k].jumlah << endl;
    }
    tulis.close();
}

int muat(Catatan kas[]) {
    ifstream baca("kas.txt");
    int n = 0;
    while (baca >> kas[n].nama >> kas[n].jumlah) {
        n++;
    }
    baca.close();
    return n;
}''', r'''    Catatan kas[20];
    int n = 0;
    int galat = 0;
    simpan(kas, 0);
    int q;
    cin >> q;
    for (int t = 0; t < q; t++) {
        string perintah;
        cin >> perintah;
        try {
            if (perintah == "tambah") {
                string nama;
                int jumlah;
                cin >> nama >> jumlah;
                tambah(kas, n, nama, jumlah);
                cout << "Ditambah: " << nama << endl;
            } else if (perintah == "hapus") {
                string nama;
                cin >> nama;
                hapus(kas, n, nama);
                cout << "Dihapus: " << nama << endl;
            } else if (perintah == "simpan") {
                simpan(kas, n);
                cout << "Tersimpan: " << n << endl;
            } else if (perintah == "muat") {
                n = muat(kas);
                cout << "Dimuat: " << n << endl;
            } else if (perintah == "daftar") {
                if (n == 0) {
                    cout << "(kosong)" << endl;
                }
                for (int k = 0; k < n; k++) {
                    cout << kas[k].nama << " " << kas[k].jumlah << endl;
                }
            } else if (perintah == "total") {
                int total = 0;
                for (int k = 0; k < n; k++) {
                    total = total + kas[k].jumlah;
                }
                cout << "Total: " << total << endl;
            } else {
                string sisa;
                getline(cin, sisa);
                throw invalid_argument("Perintah tidak dikenal");
            }
        } catch (const exception &e) {
            cout << "Galat: " << e.what() << endl;
            galat++;
        }
    }
    cout << "Banyak galat: " << galat << endl;''', "fstream", "stdexcept", "string"), wajib=FE,
     id=("Buku Kas", "Buat program buku kas kecil. Catatan (nama dan jumlah uang) disimpan di memori dalam array `struct Catatan { string nama; int jumlah; };`, dan bisa disimpan ke berkas `kas.txt` lalu dimuat lagi.\n\n"
         "**Di awal program**, kosongkan `kas.txt` dengan membukanya untuk ditulis lalu menutupnya: program dijalankan berkali-kali, dan berkas dari percobaan sebelumnya bisa masih ada.\n\n"
         "Lalu baca q perintah, satu per baris:\n\n"
         "- `tambah nama jumlah` — tambah catatan di belakang; cetak `Ditambah: <nama>`. Galat: jumlah ≤ 0 → `invalid_argument(\"Jumlah harus positif\")`; kalau jumlahnya sah tetapi nama itu sudah ada → `runtime_error(\"Nama sudah ada\")`.\n"
         "- `hapus nama` — hapus catatan itu, urutan yang lain tetap; cetak `Dihapus: <nama>`. Galat: `runtime_error(\"Nama tidak ditemukan\")`.\n"
         "- `simpan` — tulis semua catatan di memori ke `kas.txt` (isi lamanya diganti), satu baris `nama jumlah` per catatan; cetak `Tersimpan: <banyak catatan>`.\n"
         "- `muat` — **ganti** catatan di memori dengan isi `kas.txt`; cetak `Dimuat: <banyak catatan>`. Perubahan yang belum disimpan hilang.\n"
         "- `daftar` — cetak semua catatan di memori, satu baris `nama jumlah` per catatan, atau `(kosong)`.\n"
         "- `total` — cetak `Total: ` diikuti jumlah semua catatan di memori.\n"
         "- kata lain apa pun — `invalid_argument(\"Perintah tidak dikenal\")`; sisa baris itu dibuang (misalnya dengan `getline`).\n\n"
         "Setiap galat dilempar sebagai exception oleh fungsi yang menemukannya dan ditangkap di perulangan perintah, yang mencetak `Galat: ` diikuti pesannya lalu melanjutkan ke perintah berikutnya. Di akhir cetak `Banyak galat: ` diikuti banyak perintah yang gagal.\n\n"
         "Contoh, tujuh perintah `tambah ani 50`, `tambah budi 20`, `simpan`, `hapus ani`, `tambah ani 0`, `muat`, `daftar` →\n\n```\nDitambah: ani\nDitambah: budi\nTersimpan: 2\nDihapus: ani\nGalat: Jumlah harus positif\nDimuat: 2\nani 50\nbudi 20\nBanyak galat: 1\n```" + FE_ID,
         "Baris pertama q. Lalu q baris perintah.", "Keluaran tiap perintah, lalu `Banyak galat: <banyak>`.", "1 ≤ q ≤ 15; nama satu kata huruf kecil; −99 ≤ jumlah ≤ 90; catatan di memori tidak pernah lebih dari 15."),
     en=("Cash Book", "Build a small cash-book program. Records (a name and an amount of money) are kept in memory in an array of `struct Catatan { string nama; int jumlah; };`, and can be saved to the file `kas.txt` and loaded again.\n\n"
         "**At the start of the program**, empty `kas.txt` by opening it for writing and closing it: the program is run many times, and the file from an earlier run may still be there.\n\n"
         "Then read q commands, one per line:\n\n"
         "- `tambah nama jumlah` (add) — add a record at the end; print `Ditambah: <name>`. Errors: amount ≤ 0 → `invalid_argument(\"Jumlah harus positif\")` (\"the amount must be positive\"); if the amount is valid but the name already exists → `runtime_error(\"Nama sudah ada\")` (\"name already exists\").\n"
         "- `hapus nama` (delete) — remove that record, the order of the others stays; print `Dihapus: <name>`. Error: `runtime_error(\"Nama tidak ditemukan\")` (\"name not found\").\n"
         "- `simpan` (save) — write all records in memory to `kas.txt` (replacing its old contents), one line `nama jumlah` per record; print `Tersimpan: <number of records>`.\n"
         "- `muat` (load) — **replace** the records in memory by the contents of `kas.txt`; print `Dimuat: <number of records>`. Changes not yet saved are lost.\n"
         "- `daftar` (list) — print all records in memory, one line `nama jumlah` per record, or `(kosong)` (\"empty\").\n"
         "- `total` — print `Total: ` followed by the sum of all amounts in memory.\n"
         "- any other word — `invalid_argument(\"Perintah tidak dikenal\")` (\"unknown command\"); the rest of that line is discarded (for instance with `getline`).\n\n"
         "Every error is thrown as an exception by the function that finds it and caught in the command loop, which prints `Galat: ` followed by the message and goes on with the next command. At the end print `Banyak galat: ` (\"number of errors\") followed by the number of commands that failed.\n\n"
         "Example, the seven commands `tambah ani 50`, `tambah budi 20`, `simpan`, `hapus ani`, `tambah ani 0`, `muat`, `daftar` →\n\n```\nDitambah: ani\nDitambah: budi\nTersimpan: 2\nDihapus: ani\nGalat: Jumlah harus positif\nDimuat: 2\nani 50\nbudi 20\nBanyak galat: 1\n```" + FE_EN,
         "The first line holds q. Then q command lines.", "The output of every command, then `Banyak galat: <count>`.", "1 ≤ q ≤ 15; a name is one lowercase word; −99 ≤ amount ≤ 90; there are never more than 15 records in memory."),
     ar=("دفتر الصندوق", "اصنع برنامج دفتر صندوق صغيرًا. تُحفظ السجلات (اسم ومبلغ) في الذاكرة في مصفوفة من `struct Catatan { string nama; int jumlah; };`، ويمكن حفظها في الملف `kas.txt` ثم تحميلها من جديد.\n\n"
         "**في بداية البرنامج** أفرغ `kas.txt` بفتحه للكتابة ثم إغلاقه: البرنامج يُشغَّل مرات كثيرة، وقد يبقى الملف من تشغيل سابق.\n\n"
         "ثم اقرأ q أمرًا، أمرًا في كل سطر:\n\n"
         "- `tambah nama jumlah` (أضف) — أضف سجلًّا في الآخر؛ اطبع `Ditambah: <الاسم>`. الأخطاء: المبلغ ≤ 0 ← `invalid_argument(\"Jumlah harus positif\")` (أي «يجب أن يكون المبلغ موجبًا»)؛ وإذا كان المبلغ صالحًا لكن الاسم موجود ← `runtime_error(\"Nama sudah ada\")` (أي «الاسم موجود»).\n"
         "- `hapus nama` (احذف) — احذف ذلك السجل مع بقاء ترتيب غيره؛ اطبع `Dihapus: <الاسم>`. الخطأ: `runtime_error(\"Nama tidak ditemukan\")` (أي «الاسم غير موجود»).\n"
         "- `simpan` (احفظ) — اكتب كل سجلات الذاكرة في `kas.txt` (بدل محتواه القديم)، سطر `nama jumlah` لكل سجل؛ اطبع `Tersimpan: <عدد السجلات>`.\n"
         "- `muat` (حمّل) — **استبدل** بسجلات الذاكرة محتوى `kas.txt`؛ اطبع `Dimuat: <عدد السجلات>`. تضيع التغييرات التي لم تُحفظ.\n"
         "- `daftar` (القائمة) — اطبع كل سجلات الذاكرة، سطر `nama jumlah` لكل سجل، أو `(kosong)` (أي «فارغ»).\n"
         "- `total` — اطبع `Total: ` يليه مجموع كل المبالغ في الذاكرة.\n"
         "- أي كلمة أخرى — `invalid_argument(\"Perintah tidak dikenal\")` (أي «أمر غير معروف»)؛ ويُهمل باقي ذلك السطر (مثلًا بـ `getline`).\n\n"
         "كل خطأ ترميه استثناءً الدالةُ التي تكتشفه ويُلتقط في حلقة الأوامر التي تطبع `Galat: ` تليها الرسالة ثم تواصل مع الأمر التالي. في النهاية اطبع `Banyak galat: ` (أي «عدد الأخطاء») يليه عدد الأوامر التي فشلت.\n\n"
         "مثال، الأوامر السبعة `tambah ani 50` و `tambah budi 20` و `simpan` و `hapus ani` و `tambah ani 0` و `muat` و `daftar` ←\n\n```\nDitambah: ani\nDitambah: budi\nTersimpan: 2\nDihapus: ani\nGalat: Jumlah harus positif\nDimuat: 2\nani 50\nbudi 20\nBanyak galat: 1\n```" + FE_AR,
         "السطر الأول q. ثم q سطر أوامر.", "مخرج كل أمر ثم `Banyak galat: <العدد>`.", "1 ≤ q ≤ 15؛ الاسم كلمة واحدة بحروف صغيرة؛ −99 ≤ المبلغ ≤ 90؛ لا يزيد عدد سجلات الذاكرة على 15 أبدًا."))

GEN_TRANSFER = r'''
n = 2 if i < 2 else r.randint(2, 6)
q = 3 if i == 0 else 4 if i == 1 else r.randint(1, 10)
semua = r.sample(range(11, 100), n + 2)
nomor, asing = semua[:n], semua[n:]
saldo = [r.randint(0, 300) for _ in range(n)]


def satu():
    p = r.random()
    dari = r.choice(asing) if p < 0.12 else r.choice(nomor)
    ke = r.choice(asing) if 0.12 <= p < 0.24 else dari if 0.24 <= p < 0.32 else r.choice(nomor)
    jumlah = r.randint(-30, 0) if r.random() < 0.12 else r.randint(1, 200)
    return (dari, ke, jumlah)


b = [satu() for _ in range(q)]
if i == 0:
    saldo = [r.randint(100, 200), r.randint(10, 90)]
    b = [(nomor[0], nomor[1], r.randint(10, 90)), (nomor[1], asing[0], r.randint(1, 9)), (nomor[1], nomor[0], r.randint(500, 900))]
if i == 1:
    saldo = [r.randint(50, 90), 0]
    b = [(nomor[1], nomor[0], r.randint(1, 9)), (nomor[0], nomor[0], r.randint(1, 9)), (nomor[0], nomor[1], 0), (nomor[0], nomor[1], saldo[0])]
if i == 2:
    b = [(r.choice(nomor), r.choice(nomor), r.randint(1, 60)) for _ in range(q)]
print(n)
for a, s in zip(nomor, saldo):
    print(a, s)
print(q)
for x in b:
    print(*x)
'''

soal("transfer-rekening", "sulit", "trimmed", GEN_TRANSFER,
     program(r'''
int muat(int nomor[], int saldo[]) {
    ifstream baca("rekening.txt");
    int n = 0;
    while (baca >> nomor[n] >> saldo[n]) {
        n++;
    }
    baca.close();
    return n;
}

void simpan(int nomor[], int saldo[], int n) {
    ofstream tulis("rekening.txt");
    for (int k = 0; k < n; k++) {
        tulis << nomor[k] << " " << saldo[k] << endl;
    }
    tulis.close();
}

int cari(int nomor[], int n, int dicari) {
    for (int k = 0; k < n; k++) {
        if (nomor[k] == dicari) {
            return k;
        }
    }
    return -1;
}

void transfer(int dari, int ke, int jumlah) {
    int nomor[8];
    int saldo[8];
    int n = muat(nomor, saldo);
    if (jumlah <= 0) {
        throw invalid_argument("Jumlah harus positif");
    }
    if (dari == ke) {
        throw invalid_argument("Rekening sama");
    }
    int asal = cari(nomor, n, dari);
    if (asal == -1) {
        throw runtime_error("Rekening asal tidak ada");
    }
    int tujuan = cari(nomor, n, ke);
    if (tujuan == -1) {
        throw runtime_error("Rekening tujuan tidak ada");
    }
    if (saldo[asal] < jumlah) {
        throw runtime_error("Saldo tidak cukup");
    }
    saldo[asal] = saldo[asal] - jumlah;
    saldo[tujuan] = saldo[tujuan] + jumlah;
    simpan(nomor, saldo, n);
}''', r'''    int nomor[8];
    int saldo[8];
    int n, q;
    cin >> n;
    for (int k = 0; k < n; k++) {
        cin >> nomor[k] >> saldo[k];
    }
    simpan(nomor, saldo, n);
    ofstream kosongkan("galat.txt");
    kosongkan.close();

    cin >> q;
    for (int t = 1; t <= q; t++) {
        int dari, ke, jumlah;
        cin >> dari >> ke >> jumlah;
        try {
            transfer(dari, ke, jumlah);
            cout << "Transfer " << t << " berhasil" << endl;
        } catch (const exception &e) {
            ofstream log("galat.txt", ios::app);
            log << "Transfer " << t << ": " << e.what() << endl;
            log.close();
            cout << "Transfer " << t << " gagal" << endl;
        }
    }

    cout << "Rekening:" << endl;
    ifstream baca("rekening.txt");
    int a, s;
    while (baca >> a >> s) {
        cout << a << " " << s << endl;
    }
    baca.close();

    cout << "Log galat:" << endl;
    ifstream bacaLog("galat.txt");
    string baris;
    while (getline(bacaLog, baris)) {
        cout << baris << endl;
    }
    bacaLog.close();''', "fstream", "stdexcept", "string"), wajib=FE,
     id=("Transfer Antar-Rekening", "Sebuah bank kecil menyimpan rekeningnya di berkas `rekening.txt`, satu rekening per baris: `nomor saldo`. Setiap transfer yang gagal dicatat di berkas log `galat.txt`, supaya bisa diperiksa belakangan.\n\n"
         "**Persiapan.** Baca n rekening dan tulis ke `rekening.txt`. Kosongkan `galat.txt` (buka untuk ditulis, lalu tutup) — berkas dari percobaan sebelumnya bisa masih ada.\n\n"
         "**Transfer.** Baca q transfer berbentuk `dari ke jumlah`, bernomor 1, 2, …, q. Tulis fungsi `void transfer(int dari, int ke, int jumlah)` yang memuat `rekening.txt` ke array, memeriksa, mengubah kedua saldo, dan menulis ulang berkasnya. Pemeriksaan, **dalam urutan ini**:\n\n"
         "1. jumlah ≤ 0 → `invalid_argument(\"Jumlah harus positif\")`\n2. dari sama dengan ke → `invalid_argument(\"Rekening sama\")`\n3. rekening `dari` tidak ada → `runtime_error(\"Rekening asal tidak ada\")`\n4. rekening `ke` tidak ada → `runtime_error(\"Rekening tujuan tidak ada\")`\n5. saldo `dari` kurang dari jumlah → `runtime_error(\"Saldo tidak cukup\")`\n\n"
         "Kalau ada exception, berkas rekening tidak berubah. Di `main`, panggil `transfer` di dalam `try`:\n\n- berhasil → cetak `Transfer <t> berhasil`;\n- gagal → **tambahkan** baris `Transfer <t>: <pesan>` ke `galat.txt` (mode `ios::app`), dan cetak `Transfer <t> gagal`.\n\n"
         "**Laporan.** Cetak `Rekening:` lalu isi `rekening.txt`; kemudian `Log galat:` lalu isi `galat.txt`. Keduanya dibaca dari berkasnya.\n\n"
         "Contoh: rekening `11 100` dan `22 50`; transfer `11 22 30`, `22 33 10`, `22 11 500` →\n\n```\nTransfer 1 berhasil\nTransfer 2 gagal\nTransfer 3 gagal\nRekening:\n11 70\n22 80\nLog galat:\nTransfer 2: Rekening tujuan tidak ada\nTransfer 3: Saldo tidak cukup\n```" + FE_ID,
         "Baris pertama n, lalu n baris `nomor saldo`. Lalu satu baris q, dan q baris `dari ke jumlah`.", "Satu baris untuk tiap transfer, lalu `Rekening:` dan isi `rekening.txt`, lalu `Log galat:` dan isi `galat.txt` (tidak ada baris sesudahnya kalau log kosong).", "2 ≤ n ≤ 6; 1 ≤ q ≤ 10; nomor rekening antara 11 dan 99 dan semuanya berbeda; 0 ≤ saldo awal ≤ 300; −30 ≤ jumlah ≤ 900."),
     en=("Transfers between Accounts", "A small bank keeps its accounts in the file `rekening.txt`, one account per line: `number balance`. Every failed transfer is recorded in the log file `galat.txt`, so that it can be examined later.\n\n"
         "**Preparation.** Read n accounts and write them to `rekening.txt`. Empty `galat.txt` (open it for writing, then close it) — the file from an earlier run may still be there.\n\n"
         "**Transfers.** Read q transfers of the form `dari ke jumlah` (from, to, amount), numbered 1, 2, …, q. Write a function `void transfer(int dari, int ke, int jumlah)` that loads `rekening.txt` into arrays, checks, changes the two balances and rewrites the file. The checks, **in this order**:\n\n"
         "1. amount ≤ 0 → `invalid_argument(\"Jumlah harus positif\")` (\"the amount must be positive\")\n2. `dari` equals `ke` → `invalid_argument(\"Rekening sama\")` (\"same account\")\n3. account `dari` does not exist → `runtime_error(\"Rekening asal tidak ada\")` (\"source account does not exist\")\n4. account `ke` does not exist → `runtime_error(\"Rekening tujuan tidak ada\")` (\"destination account does not exist\")\n5. the balance of `dari` is less than the amount → `runtime_error(\"Saldo tidak cukup\")` (\"insufficient balance\")\n\n"
         "When an exception is thrown, the accounts file does not change. In `main`, call `transfer` inside a `try`:\n\n- success → print `Transfer <t> berhasil` (\"succeeded\");\n- failure → **append** the line `Transfer <t>: <message>` to `galat.txt` (mode `ios::app`), and print `Transfer <t> gagal` (\"failed\").\n\n"
         "**Report.** Print `Rekening:` and then the contents of `rekening.txt`; then `Log galat:` (\"error log\") and the contents of `galat.txt`. Both are read from their files.\n\n"
         "Example: the accounts `11 100` and `22 50`; the transfers `11 22 30`, `22 33 10`, `22 11 500` →\n\n```\nTransfer 1 berhasil\nTransfer 2 gagal\nTransfer 3 gagal\nRekening:\n11 70\n22 80\nLog galat:\nTransfer 2: Rekening tujuan tidak ada\nTransfer 3: Saldo tidak cukup\n```" + FE_EN,
         "The first line holds n, then n lines `number balance`. Then one line with q, and q lines `dari ke jumlah`.", "One line per transfer, then `Rekening:` and the contents of `rekening.txt`, then `Log galat:` and the contents of `galat.txt` (no line follows when the log is empty).", "2 ≤ n ≤ 6; 1 ≤ q ≤ 10; account numbers are between 11 and 99 and all different; 0 ≤ initial balance ≤ 300; −30 ≤ amount ≤ 900."),
     ar=("تحويلات بين الحسابات", "مصرف صغير يحفظ حساباته في الملف `rekening.txt`، حساب في كل سطر: `الرقم الرصيد`. وكل تحويل يفشل يُسجَّل في ملف السجل `galat.txt` ليُفحص لاحقًا.\n\n"
         "**التحضير.** اقرأ n حسابًا واكتبها في `rekening.txt`. أفرغ `galat.txt` (افتحه للكتابة ثم أغلقه) — فقد يبقى الملف من تشغيل سابق.\n\n"
         "**التحويلات.** اقرأ q تحويلًا بالشكل `dari ke jumlah` (من، إلى، المبلغ) مرقّمة 1، 2، …، q. اكتب الدالة `void transfer(int dari, int ke, int jumlah)` التي تحمّل `rekening.txt` إلى مصفوفات وتفحص وتغيّر الرصيدين وتعيد كتابة الملف. الفحوص **بهذا الترتيب**:\n\n"
         "1. المبلغ ≤ 0 ← `invalid_argument(\"Jumlah harus positif\")` (أي «يجب أن يكون المبلغ موجبًا»)\n2. `dari` يساوي `ke` ← `invalid_argument(\"Rekening sama\")` (أي «الحساب نفسه»)\n3. الحساب `dari` غير موجود ← `runtime_error(\"Rekening asal tidak ada\")` (أي «حساب المصدر غير موجود»)\n4. الحساب `ke` غير موجود ← `runtime_error(\"Rekening tujuan tidak ada\")` (أي «حساب الوجهة غير موجود»)\n5. رصيد `dari` أقل من المبلغ ← `runtime_error(\"Saldo tidak cukup\")` (أي «الرصيد لا يكفي»)\n\n"
         "عند رمي استثناء لا يتغير ملف الحسابات. في `main` استدعِ `transfer` داخل `try`:\n\n- عند النجاح ← اطبع `Transfer <t> berhasil` (أي «نجح»)؛\n- عند الفشل ← **ألحِق** السطر `Transfer <t>: <الرسالة>` بالملف `galat.txt` (الوضع `ios::app`) واطبع `Transfer <t> gagal` (أي «فشل»).\n\n"
         "**التقرير.** اطبع `Rekening:` ثم محتوى `rekening.txt`؛ ثم `Log galat:` (أي «سجل الأخطاء») ثم محتوى `galat.txt`. كلاهما يُقرأ من ملفه.\n\n"
         "مثال: الحسابان `11 100` و `22 50`؛ التحويلات `11 22 30` و `22 33 10` و `22 11 500` ←\n\n```\nTransfer 1 berhasil\nTransfer 2 gagal\nTransfer 3 gagal\nRekening:\n11 70\n22 80\nLog galat:\nTransfer 2: Rekening tujuan tidak ada\nTransfer 3: Saldo tidak cukup\n```" + FE_AR,
         "السطر الأول n ثم n سطرًا `الرقم الرصيد`. ثم سطر فيه q و q سطرًا `dari ke jumlah`.", "سطر لكل تحويل، ثم `Rekening:` ومحتوى `rekening.txt`، ثم `Log galat:` ومحتوى `galat.txt` (لا سطر بعدها إذا كان السجل فارغًا).", "2 ≤ n ≤ 6؛ 1 ≤ q ≤ 10؛ أرقام الحسابات بين 11 و 99 وكلها مختلفة؛ 0 ≤ الرصيد الابتدائي ≤ 300؛ −30 ≤ المبلغ ≤ 900."))

tulis(__file__, "DDP101", 14, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
