#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-9.json.

DDP101 pertemuan 9 — Array Satu Dimensi dan Operasinya. Konsep yang diizinkan:
konsep pertemuan 1–7 ditambah ARRAY_1D. Ukuran array selalu konstanta
(`int a[100];`), n dibaca dari masukan dan tidak melebihi konstanta itu.
Tanpa array 2D, pointer, `new`, struct, kelas, berkas, exception, `auto`,
range-for, dan variabel referensi. 32 soal: 8 / 8 / 6 / 6 / 4. Tidak ada
konsep yang disyaratkan di kode mahasiswa.

Silabus pertemuan 9: (1) deklarasi dan inisialisasi array, (2) akses dan
manipulasi elemen, (3) array sebagai parameter fungsi, (4) pencarian berurutan
(sequential search), (5) pengurutan dasar (bubble sort, selection sort),
(6) array of characters dan C-string; contoh: statistik data, pencarian,
pengurutan.

Tidak dibuatkan soal:
- binary search dan insertion sort — tidak ada di silabus pertemuan ini;
- fungsi pustaka C-string (`strlen`, `strcpy`, `strcmp`) — C-string hanya
  muncul sebagai `char kata[101]` yang ditelusuri sendiri (dua soal);
- akses di luar batas array — perilakunya tidak terdefinisi, tidak bisa
  dinilai dari keluaran.

    python3 docs/soal/buat-ddp101-pertemuan-9.py
"""
from bangun import cpp, program, soal, tulis


def larik(nmin, nmaks, lo, hi):
    """Generator: n dan larik a. Tes contoh (i = 0, 1) pendek dan panjangnya
    pasti berbeda; i = 2 memakai n terkecil, i = 3 n terbesar."""
    return (f"n = {{0: r.randint(4, 5), 1: r.randint(6, 8), 2: {nmin}, 3: {nmaks}}}.get(i, r.randint({nmin}, {nmaks}))\n"
            f"a = [r.randint({lo}, {hi}) for _ in range(n)]\n")


TULIS = "print(n)\nprint(*a)\n"

# Potongan C++ yang sama di banyak solusi: baca n dan a, cetak a dalam satu baris.
BACA = r'''    int n;
    int a[100];
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
'''
CETAK = r'''    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;'''

# Format masukan yang berulang.
M_ID = "Baris pertama: n. Baris kedua: n bilangan bulat."
M_EN = "First line: n. Second line: n integers."
M_AR = "السطر الأول: n. السطر الثاني: n عددًا صحيحًا."

# ============================== MUDAH SEKALI (8) ==============================

soal("larik-terbalik", "mudah_sekali", "trimmed", larik(1, 100, -1000, 1000) + TULIS,
     cpp(BACA + r'''    for (int i = n - 1; i >= 0; i--) {
        cout << a[i];
        if (i > 0) {
            cout << " ";
        }
    }
    cout << endl;'''),
     id=("Cetak Terbalik", "Sebuah **array** menyimpan banyak nilai bertipe sama di bawah satu nama. `int a[100];` menyediakan 100 tempat bernomor `a[0]` sampai `a[99]`.\n\n"
         "Baca n bilangan ke dalam array, lalu cetak semuanya **dari yang terakhir ke yang pertama**, dalam satu baris, dipisah satu spasi.\n\n"
         "Untuk masukan `4` lalu `7 2 9 5`, keluarannya `5 9 2 7`.",
         M_ID, "Satu baris: n bilangan itu dalam urutan terbalik.", "1 ≤ n ≤ 100; tiap bilangan antara −1000 dan 1000."),
     en=("Print in Reverse", "An **array** stores many values of the same type under one name. `int a[100];` provides 100 slots numbered `a[0]` to `a[99]`.\n\n"
         "Read n numbers into an array, then print all of them **from the last to the first**, on one line, separated by single spaces.\n\n"
         "For the input `4` then `7 2 9 5`, the output is `5 9 2 7`.",
         M_EN, "One line: the n numbers in reverse order.", "1 ≤ n ≤ 100; every number is between −1000 and 1000."),
     ar=("الطباعة بالعكس", "**المصفوفة** تخزّن قيمًا كثيرة من النوع نفسه تحت اسم واحد. التعليمة `int a[100];` تحجز 100 خانة مرقّمة من `a[0]` إلى `a[99]`.\n\n"
         "اقرأ n عددًا في مصفوفة ثم اطبعها كلها **من الأخير إلى الأول** في سطر واحد تفصل بينها مسافة واحدة.\n\n"
         "للمدخل `4` ثم `7 2 9 5` يكون المخرج `5 9 2 7`.",
         M_AR, "سطر واحد: الأعداد n بترتيب معكوس.", "1 ≤ n ≤ 100؛ كل عدد بين −1000 و 1000."))

soal("jumlah-elemen", "mudah_sekali", "trimmed", larik(1, 100, -1000, 1000) + TULIS,
     cpp(BACA + r'''    int jumlah = 0;
    for (int i = 0; i < n; i++) {
        jumlah = jumlah + a[i];
    }
    cout << jumlah << endl;'''),
     id=("Jumlah Semua Elemen", "Baca n bilangan ke dalam array. Setelah **semua** bilangan tersimpan, telusuri array itu dari `a[0]` sampai `a[n-1]` dan jumlahkan isinya.\n\n"
         "Untuk masukan `4` lalu `7 2 9 5`, keluarannya `23`.",
         M_ID, "Satu bilangan bulat: jumlah semua elemen.", "1 ≤ n ≤ 100; tiap bilangan antara −1000 dan 1000."),
     en=("Sum of All Elements", "Read n numbers into an array. After **all** of them are stored, walk through the array from `a[0]` to `a[n-1]` and add up its contents.\n\n"
         "For the input `4` then `7 2 9 5`, the output is `23`.",
         M_EN, "One integer: the sum of all elements.", "1 ≤ n ≤ 100; every number is between −1000 and 1000."),
     ar=("مجموع كل العناصر", "اقرأ n عددًا في مصفوفة. بعد تخزين الأعداد **كلها** مُرَّ على المصفوفة من `a[0]` إلى `a[n-1]` واجمع محتواها.\n\n"
         "للمدخل `4` ثم `7 2 9 5` يكون المخرج `23`.",
         M_AR, "عدد صحيح واحد: مجموع كل العناصر.", "1 ≤ n ≤ 100؛ كل عدد بين −1000 و 1000."))

soal("elemen-ke-k", "mudah_sekali", "trimmed",
     larik(1, 100, -1000, 1000) + "k = {4: 1, 5: n}.get(i, r.randint(1, n))\n" + TULIS + "print(k)\n",
     cpp(BACA + r'''    int k;
    cin >> k;
    cout << a[k - 1] << endl;'''),
     id=("Elemen ke-k", "Nomor tempat di dalam array disebut **indeks**, dan indeks selalu dimulai dari 0. Jadi bilangan pertama ada di `a[0]`, bilangan kedua di `a[1]`, dan bilangan ke-k di `a[k-1]`.\n\n"
         "Baca n bilangan ke dalam array, lalu baca k. Cetak bilangan ke-k (bilangan pertama bernomor 1).\n\n"
         "Untuk masukan `4`, `7 2 9 5`, lalu `3`, keluarannya `9`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: k.", "Satu bilangan bulat: bilangan ke-k.", "1 ≤ k ≤ n ≤ 100; tiap bilangan antara −1000 dan 1000."),
     en=("The k-th Element", "The number of a slot in an array is called its **index**, and indexes always start at 0. So the first number is in `a[0]`, the second in `a[1]`, and the k-th in `a[k-1]`.\n\n"
         "Read n numbers into an array, then read k. Print the k-th number (the first number is number 1).\n\n"
         "For the input `4`, `7 2 9 5`, then `3`, the output is `9`.",
         "First line: n. Second line: n integers. Third line: k.", "One integer: the k-th number.", "1 ≤ k ≤ n ≤ 100; every number is between −1000 and 1000."),
     ar=("العنصر رقم k", "رقم الخانة في المصفوفة يسمى **الفهرس**، والفهارس تبدأ دائمًا من 0. فالعدد الأول في `a[0]` والثاني في `a[1]` والعدد رقم k في `a[k-1]`.\n\n"
         "اقرأ n عددًا في مصفوفة ثم اقرأ k. اطبع العدد رقم k (العدد الأول رقمه 1).\n\n"
         "للمدخل `4` ثم `7 2 9 5` ثم `3` يكون المخرج `9`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: k.", "عدد صحيح واحد: العدد رقم k.", "1 ≤ k ≤ n ≤ 100؛ كل عدد بين −1000 و 1000."))

soal("terkecil-dan-posisinya", "mudah_sekali", "trimmed",
     larik(1, 100, 1, 50) + "if i == 4:\n    a = [a[0]] * n\nif i == 5:\n    a[-1] = 0\n" + TULIS,
     cpp(BACA + r'''    int posisi = 0;
    for (int i = 1; i < n; i++) {
        if (a[i] < a[posisi]) {
            posisi = i;
        }
    }
    cout << a[posisi] << " " << posisi + 1 << endl;'''),
     id=("Terkecil dan Posisinya", "Baca n bilangan ke dalam array. Cetak bilangan **terkecil** dan **posisinya**. Posisi dihitung dari 1: bilangan pertama ada di posisi 1.\n\n"
         "Kalau bilangan terkecil muncul lebih dari sekali, cetak posisi kemunculannya yang pertama.\n\n"
         "Cara yang biasa dipakai: simpan *indeks* elemen terkecil yang sudah ditemukan, bukan nilainya.\n\n"
         "Untuk masukan `5` lalu `8 3 6 3 9`, keluarannya `3 2`.",
         M_ID, "Satu baris: bilangan terkecil, lalu posisinya.", "1 ≤ n ≤ 100; tiap bilangan antara 0 dan 50."),
     en=("Smallest and Its Position", "Read n numbers into an array. Print the **smallest** number and its **position**. Positions are counted from 1: the first number is at position 1.\n\n"
         "If the smallest number occurs more than once, print the position of its first occurrence.\n\n"
         "The usual way: keep the *index* of the smallest element found so far, not its value.\n\n"
         "For the input `5` then `8 3 6 3 9`, the output is `3 2`.",
         M_EN, "One line: the smallest number, then its position.", "1 ≤ n ≤ 100; every number is between 0 and 50."),
     ar=("الأصغر وموضعه", "اقرأ n عددًا في مصفوفة. اطبع **أصغر** عدد و**موضعه**. تُعدّ المواضع من 1: العدد الأول في الموضع 1.\n\n"
         "إذا تكرر أصغر عدد أكثر من مرة فاطبع موضع ظهوره الأول.\n\n"
         "الطريقة المعتادة: احفظ *فهرس* أصغر عنصر وجدته حتى الآن لا قيمته.\n\n"
         "للمدخل `5` ثم `8 3 6 3 9` يكون المخرج `3 2`.",
         M_AR, "سطر واحد: أصغر عدد ثم موضعه.", "1 ≤ n ≤ 100؛ كل عدد بين 0 و 50."))

soal("hitung-kemunculan", "mudah_sekali", "trimmed",
     larik(1, 100, 1, 10) + "x = r.choice(a) if i % 3 != 2 else r.randint(1, 10)\nif i == 4:\n    x = 11\nif i == 5:\n    a = [x] * n\n" + TULIS + "print(x)\n",
     cpp(BACA + r'''    int x;
    cin >> x;
    int banyak = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] == x) {
            banyak++;
        }
    }
    cout << banyak << endl;'''),
     id=("Hitung Kemunculan", "Baca n bilangan ke dalam array, lalu baca satu bilangan x. Berapa kali x muncul di dalam array?\n\n"
         "Perhatikan bahwa x baru diketahui **setelah** semua bilangan dibaca. Karena itulah bilangan-bilangan itu harus disimpan dulu.\n\n"
         "Untuk masukan `6`, `4 7 4 1 4 7`, lalu `4`, keluarannya `3`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: x.", "Satu bilangan bulat: banyak kemunculan x.", "1 ≤ n ≤ 100; tiap bilangan dan x antara 1 dan 20."),
     en=("Count Occurrences", "Read n numbers into an array, then read one number x. How many times does x occur in the array?\n\n"
         "Notice that x is known only **after** all the numbers have been read. That is why the numbers have to be stored first.\n\n"
         "For the input `6`, `4 7 4 1 4 7`, then `4`, the output is `3`.",
         "First line: n. Second line: n integers. Third line: x.", "One integer: how many times x occurs.", "1 ≤ n ≤ 100; every number and x are between 1 and 20."),
     ar=("عدّ مرات الظهور", "اقرأ n عددًا في مصفوفة ثم اقرأ عددًا واحدًا x. كم مرة يظهر x في المصفوفة؟\n\n"
         "لاحظ أن x لا يُعرف إلا **بعد** قراءة كل الأعداد، ولهذا يجب تخزين الأعداد أولًا.\n\n"
         "للمدخل `6` ثم `4 7 4 1 4 7` ثم `4` يكون المخرج `3`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: x.", "عدد صحيح واحد: عدد مرات ظهور x.", "1 ≤ n ≤ 100؛ كل عدد وكذلك x بين 1 و 20."))

soal("kali-dua-elemen", "mudah_sekali", "trimmed", larik(1, 100, -1000, 1000) + TULIS,
     cpp(BACA + r'''    for (int i = 0; i < n; i++) {
        a[i] = a[i] * 2;
    }
''' + CETAK),
     id=("Kalikan Dua Semua Elemen", "Elemen array bisa diubah seperti variabel biasa: `a[i] = a[i] * 2;` mengganti isi `a[i]` dengan dua kalinya.\n\n"
         "Baca n bilangan ke dalam array. **Ubah** setiap elemen menjadi dua kalinya, lalu cetak isi array dalam satu baris, dipisah satu spasi.\n\n"
         "Untuk masukan `4` lalu `7 -2 0 5`, keluarannya `14 -4 0 10`.",
         M_ID, "Satu baris: n bilangan, masing-masing dua kali bilangan asalnya.", "1 ≤ n ≤ 100; tiap bilangan antara −1000 dan 1000."),
     en=("Double Every Element", "An array element can be changed like an ordinary variable: `a[i] = a[i] * 2;` replaces the contents of `a[i]` with twice its value.\n\n"
         "Read n numbers into an array. **Change** every element into twice its value, then print the array on one line, separated by single spaces.\n\n"
         "For the input `4` then `7 -2 0 5`, the output is `14 -4 0 10`.",
         M_EN, "One line: n numbers, each twice the original number.", "1 ≤ n ≤ 100; every number is between −1000 and 1000."),
     ar=("ضاعف كل عنصر", "يمكن تغيير عنصر المصفوفة كأي متغير عادي: التعليمة `a[i] = a[i] * 2;` تستبدل بمحتوى `a[i]` ضعفه.\n\n"
         "اقرأ n عددًا في مصفوفة. **غيّر** كل عنصر إلى ضعفه ثم اطبع المصفوفة في سطر واحد تفصل بين أعدادها مسافة واحدة.\n\n"
         "للمدخل `4` ثم `7 -2 0 5` يكون المخرج `14 -4 0 10`.",
         M_AR, "سطر واحد: n عددًا، كل منها ضعف العدد الأصلي.", "1 ≤ n ≤ 100؛ كل عدد بين −1000 و 1000."))

soal("panjang-kata-manual", "mudah_sekali", "trimmed",
     "p = {0: r.randint(3, 6), 1: r.randint(7, 10), 2: 1, 3: 100}.get(i, r.randint(1, 100))\nprint(''.join(r.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(p)))\n",
     cpp(r'''    char kata[101];
    cin >> kata;
    int panjang = 0;
    while (kata[panjang] != '\0') {
        panjang++;
    }
    cout << panjang << endl;'''),
     id=("Panjang Kata, Dihitung Sendiri", "Sebelum ada tipe `string`, teks di C disimpan dalam **array karakter**: `char kata[101];`. Setelah `cin >> kata;`, huruf-huruf kata itu ada di `kata[0]`, `kata[1]`, … dan tepat sesudah huruf terakhir tersimpan karakter penutup `'\\0'`.\n\n"
         "Baca satu kata ke dalam array karakter. Hitung panjangnya dengan menelusuri array sampai bertemu `'\\0'`, **tanpa** `strlen` dan tanpa tipe `string`.\n\n"
         "Untuk masukan `lokakode`, keluarannya `8`.",
         "Satu kata dari huruf kecil.", "Satu bilangan bulat: banyak huruf kata itu.", "Panjang kata 1 sampai 100 huruf."),
     en=("Length of a Word, Counted by Hand", "Before the type `string` existed, text in C was stored in an **array of characters**: `char kata[101];`. After `cin >> kata;` the letters of the word are in `kata[0]`, `kata[1]`, … and right after the last letter the terminating character `'\\0'` is stored.\n\n"
         "Read one word into an array of characters. Count its length by walking through the array until you meet `'\\0'`, **without** `strlen` and without the type `string`.\n\n"
         "For the input `lokakode`, the output is `8`.",
         "One word of lowercase letters.", "One integer: the number of letters in the word.", "The word has 1 to 100 letters."),
     ar=("طول كلمة بالعدّ اليدوي", "قبل وجود النوع `string` كان النص في لغة C يُخزَّن في **مصفوفة محارف**: `char kata[101];`. بعد `cin >> kata;` تكون حروف الكلمة في `kata[0]` و `kata[1]` … وبعد الحرف الأخير مباشرة يُخزَّن محرف النهاية `'\\0'`.\n\n"
         "اقرأ كلمة واحدة في مصفوفة محارف. احسب طولها بالمرور على المصفوفة حتى تصل إلى `'\\0'`، **دون** `strlen` ودون النوع `string`.\n\n"
         "للمدخل `lokakode` يكون المخرج `8`.",
         "كلمة واحدة من حروف صغيرة.", "عدد صحيح واحد: عدد حروف الكلمة.", "طول الكلمة من 1 إلى 100 حرف."))

soal("hari-antar-bulan", "mudah_sekali", "trimmed",
     "x = r.randint(1, 6) if i % 2 == 0 else r.randint(7, 12)\ny = r.randint(x, 12)\nif i == 2:\n    x, y = 1, 12\nif i == 3:\n    y = x\nprint(x, y)\n",
     cpp(r'''    int hari[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int x, y;
    cin >> x >> y;
    int jumlah = 0;
    for (int i = x - 1; i <= y - 1; i++) {
        jumlah = jumlah + hari[i];
    }
    cout << jumlah << endl;'''),
     id=("Banyak Hari dari Bulan ke Bulan", "Array bisa langsung diisi saat dideklarasikan:\n\n`int hari[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};`\n\n"
         "Array itu berisi banyak hari tiap bulan pada tahun biasa (bukan kabisat): `hari[0]` untuk Januari, `hari[11]` untuk Desember.\n\n"
         "Baca dua nomor bulan x dan y. Cetak banyak hari dari awal bulan x sampai akhir bulan y.\n\n"
         "Contoh: `1 3` → 31 + 28 + 31 = 90; `2 2` → 28.",
         "Satu baris berisi x dan y.", "Satu bilangan bulat: banyak hari dari bulan x sampai bulan y.", "1 ≤ x ≤ y ≤ 12"),
     en=("Days from Month to Month", "An array can be filled right where it is declared:\n\n`int hari[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};`\n\n"
         "That array holds the number of days (`hari`) of every month in an ordinary (non-leap) year: `hari[0]` for January, `hari[11]` for December.\n\n"
         "Read two month numbers x and y. Print the number of days from the start of month x to the end of month y.\n\n"
         "Examples: `1 3` → 31 + 28 + 31 = 90; `2 2` → 28.",
         "One line with x and y.", "One integer: the number of days from month x to month y.", "1 ≤ x ≤ y ≤ 12"),
     ar=("عدد الأيام من شهر إلى شهر", "يمكن ملء المصفوفة عند التصريح بها مباشرة:\n\n`int hari[12] = {31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};`\n\n"
         "تحوي هذه المصفوفة عدد أيام (`hari`) كل شهر في سنة عادية (غير كبيسة): `hari[0]` ليناير و `hari[11]` لديسمبر.\n\n"
         "اقرأ رقمي شهرين x و y. اطبع عدد الأيام من أول الشهر x إلى آخر الشهر y.\n\n"
         "أمثلة: `1 3` ← 31 + 28 + 31 = 90؛ `2 2` ← 28.",
         "سطر واحد فيه x و y.", "عدد صحيح واحد: عدد الأيام من الشهر x إلى الشهر y.", "1 ≤ x ≤ y ≤ 12"))

# ================================= MUDAH (8) =================================

soal("di-atas-rata-rata", "mudah", "trimmed", larik(1, 100, 0, 100) + "if i == 4:\n    a = [a[0]] * n\n" + TULIS,
     cpp(BACA + r'''    int jumlah = 0;
    for (int i = 0; i < n; i++) {
        jumlah = jumlah + a[i];
    }
    int banyak = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] * n > jumlah) {
            banyak++;
        }
    }
    cout << banyak << endl;'''),
     id=("Di Atas Rata-Rata", "Ada n nilai ujian. Berapa orang yang nilainya **lebih tinggi daripada rata-rata** kelas?\n\n"
         "Rata-rata baru diketahui setelah semua nilai dibaca, jadi array ditelusuri dua kali: sekali untuk menjumlahkan, sekali lagi untuk membandingkan.\n\n"
         "Agar tidak berurusan dengan pecahan, pakai perbandingan bilangan bulat: nilai x lebih tinggi daripada rata-rata bila x × n > jumlah semua nilai.\n\n"
         "Untuk masukan `4` lalu `60 70 80 90`, rata-ratanya 75 dan keluarannya `2`.",
         "Baris pertama: n. Baris kedua: n nilai.", "Satu bilangan bulat: banyak nilai yang lebih tinggi daripada rata-rata.", "1 ≤ n ≤ 100; tiap nilai antara 0 dan 100."),
     en=("Above the Average", "There are n exam scores. How many people scored **higher than the average** of the class?\n\n"
         "The average is known only after all scores have been read, so the array is walked through twice: once to add up, once more to compare.\n\n"
         "To stay away from fractions, compare integers: a score x is higher than the average when x × n > the sum of all scores.\n\n"
         "For the input `4` then `60 70 80 90`, the average is 75 and the output is `2`.",
         "First line: n. Second line: n scores.", "One integer: how many scores are higher than the average.", "1 ≤ n ≤ 100; every score is between 0 and 100."),
     ar=("فوق المتوسط", "هناك n درجة امتحان. كم شخصًا درجته **أعلى من متوسط** الصف؟\n\n"
         "المتوسط لا يُعرف إلا بعد قراءة كل الدرجات، فيُمَرّ على المصفوفة مرتين: مرة للجمع ومرة للمقارنة.\n\n"
         "لتجنّب الكسور قارن أعدادًا صحيحة: الدرجة x أعلى من المتوسط إذا كان x × n > مجموع كل الدرجات.\n\n"
         "للمدخل `4` ثم `60 70 80 90` يكون المتوسط 75 والمخرج `2`.",
         "السطر الأول: n. السطر الثاني: n درجة.", "عدد صحيح واحد: عدد الدرجات الأعلى من المتوسط.", "1 ≤ n ≤ 100؛ كل درجة بين 0 و 100."))

soal("terbesar-kedua", "mudah", "trimmed",
     larik(2, 100, 1, 100) + "if i == 4:\n    a = [a[0]] * n\nif i == 5:\n    a[0] = 100\n    a[-1] = 100\n" + TULIS,
     cpp(BACA + r'''    int terbesar = a[0];
    for (int i = 1; i < n; i++) {
        if (a[i] > terbesar) {
            terbesar = a[i];
        }
    }
    int kedua = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] < terbesar && a[i] > kedua) {
            kedua = a[i];
        }
    }
    if (kedua == 0) {
        cout << "Tidak ada" << endl;
    } else {
        cout << kedua << endl;
    }'''),
     id=("Terbesar Kedua", "Baca n bilangan ke dalam array. Cetak bilangan **terbesar kedua**, yaitu bilangan terbesar di antara yang lebih kecil daripada bilangan terbesar.\n\n"
         "Bilangan yang sama dihitung satu: pada `9 5 9 7`, yang terbesar adalah 9 dan terbesar kedua adalah 7. Kalau semua bilangan sama, cetak `Tidak ada`.\n\n"
         "Contoh: `4` lalu `9 5 9 7` → `7`; `3` lalu `4 4 4` → `Tidak ada`.",
         M_ID, "Bilangan terbesar kedua, atau `Tidak ada`.", "2 ≤ n ≤ 100; tiap bilangan antara 1 dan 100."),
     en=("Second Largest", "Read n numbers into an array. Print the **second largest** number, that is, the largest among those smaller than the largest number.\n\n"
         "Equal numbers count once: in `9 5 9 7` the largest is 9 and the second largest is 7. If all numbers are equal, print `Tidak ada` (\"there is none\").\n\n"
         "Examples: `4` then `9 5 9 7` → `7`; `3` then `4 4 4` → `Tidak ada`.",
         M_EN, "The second largest number, or `Tidak ada`.", "2 ≤ n ≤ 100; every number is between 1 and 100."),
     ar=("ثاني أكبر عدد", "اقرأ n عددًا في مصفوفة. اطبع **ثاني أكبر** عدد، أي أكبر الأعداد التي هي أصغر من العدد الأكبر.\n\n"
         "الأعداد المتساوية تُحسب مرة واحدة: في `9 5 9 7` الأكبر 9 وثاني أكبر عدد 7. إذا تساوت كل الأعداد فاطبع `Tidak ada` (أي «لا يوجد»).\n\n"
         "أمثلة: `4` ثم `9 5 9 7` ← `7`؛ `3` ثم `4 4 4` ← `Tidak ada`.",
         M_AR, "ثاني أكبر عدد، أو `Tidak ada`.", "2 ≤ n ≤ 100؛ كل عدد بين 1 و 100."))

soal("cari-berurutan", "mudah", "trimmed",
     larik(1, 100, 1, 30) + "x = r.choice(a) if i % 3 != 2 else r.randint(31, 40)\nif i == 4:\n    a[-1] = 35\n    x = 35\n" + TULIS + "print(x)\n",
     cpp(BACA + r'''    int x;
    cin >> x;
    int posisi = -1;
    for (int i = 0; i < n; i++) {
        if (a[i] == x) {
            posisi = i;
            break;
        }
    }
    if (posisi == -1) {
        cout << "Tidak ditemukan" << endl;
    } else {
        cout << "Ditemukan di posisi " << posisi + 1 << endl;
    }'''),
     id=("Pencarian Berurutan", "**Pencarian berurutan** (*sequential search*) memeriksa elemen array satu per satu dari depan sampai yang dicari ketemu atau array habis.\n\n"
         "Baca n bilangan ke dalam array, lalu baca x. Kalau x ada, cetak `Ditemukan di posisi p`, dengan p posisi kemunculan **pertama** x (posisi dihitung dari 1). Kalau tidak ada, cetak `Tidak ditemukan`.\n\n"
         "Contoh: `5`, `8 3 6 3 9`, `3` → `Ditemukan di posisi 2`; `5`, `8 3 6 3 9`, `7` → `Tidak ditemukan`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: x.", "`Ditemukan di posisi p` atau `Tidak ditemukan`.", "1 ≤ n ≤ 100; tiap bilangan dan x antara 1 dan 40."),
     en=("Sequential Search", "A **sequential search** checks the elements of an array one by one from the front until the wanted value is found or the array ends.\n\n"
         "Read n numbers into an array, then read x. If x is there, print `Ditemukan di posisi p` (\"found at position p\"), where p is the position of the **first** occurrence of x (positions are counted from 1). If it is not, print `Tidak ditemukan` (\"not found\").\n\n"
         "Examples: `5`, `8 3 6 3 9`, `3` → `Ditemukan di posisi 2`; `5`, `8 3 6 3 9`, `7` → `Tidak ditemukan`.",
         "First line: n. Second line: n integers. Third line: x.", "`Ditemukan di posisi p` or `Tidak ditemukan`.", "1 ≤ n ≤ 100; every number and x are between 1 and 40."),
     ar=("البحث التتابعي", "**البحث التتابعي** يفحص عناصر المصفوفة واحدًا واحدًا من البداية حتى يجد المطلوب أو تنتهي المصفوفة.\n\n"
         "اقرأ n عددًا في مصفوفة ثم اقرأ x. إذا وُجد x فاطبع `Ditemukan di posisi p` (أي «وُجد في الموضع p») حيث p موضع الظهور **الأول** للعدد x (تُعدّ المواضع من 1). وإن لم يوجد فاطبع `Tidak ditemukan` (أي «لم يوجد»).\n\n"
         "أمثلة: `5` ثم `8 3 6 3 9` ثم `3` ← `Ditemukan di posisi 2`؛ `5` ثم `8 3 6 3 9` ثم `7` ← `Tidak ditemukan`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: x.", "`Ditemukan di posisi p` أو `Tidak ditemukan`.", "1 ≤ n ≤ 100؛ كل عدد وكذلك x بين 1 و 40."))

soal("rata-rata-larik", "mudah", "trimmed",
     larik(1, 100, 0, 100) + "while abs((sum(a) * 100 % n) / n - 0.5) < 0.11:\n    a = [r.randint(0, 100) for _ in range(n)]\n" + TULIS,
     cpp(BACA + r'''    int jumlah = 0;
    for (int i = 0; i < n; i++) {
        jumlah = jumlah + a[i];
    }
    cout << fixed << setprecision(2) << (double) jumlah / n << endl;''', "iomanip"),
     id=("Rata-Rata Nilai", "Baca n nilai ke dalam array, lalu cetak rata-ratanya dengan **tepat dua angka di belakang koma**.\n\n"
         "Hati-hati: `jumlah / n` dengan dua bilangan bulat membuang pecahannya. Ubah salah satunya menjadi `double` dulu.\n\n"
         "Contoh: `4` lalu `60 70 80 90` → `75.00`; `3` lalu `70 80 85` → `78.33`.",
         "Baris pertama: n. Baris kedua: n nilai.", "Satu bilangan: rata-rata, dua angka di belakang koma.", "1 ≤ n ≤ 100; tiap nilai bilangan bulat antara 0 dan 100."),
     en=("Average Score", "Read n scores into an array, then print their average with **exactly two digits after the decimal point**.\n\n"
         "Careful: `jumlah / n` with two integers drops the fraction. Turn one of them into a `double` first.\n\n"
         "Examples: `4` then `60 70 80 90` → `75.00`; `3` then `70 80 85` → `78.33`.",
         "First line: n. Second line: n scores.", "One number: the average, two digits after the decimal point.", "1 ≤ n ≤ 100; every score is an integer between 0 and 100."),
     ar=("متوسط الدرجات", "اقرأ n درجة في مصفوفة ثم اطبع متوسطها **برقمين بالضبط بعد الفاصلة العشرية**.\n\n"
         "انتبه: `jumlah / n` بعددين صحيحين يُسقط الكسر. حوّل أحدهما إلى `double` أولًا.\n\n"
         "أمثلة: `4` ثم `60 70 80 90` ← `75.00`؛ `3` ثم `70 80 85` ← `78.33`.",
         "السطر الأول: n. السطر الثاني: n درجة.", "عدد واحد: المتوسط برقمين بعد الفاصلة العشرية.", "1 ≤ n ≤ 100؛ كل درجة عدد صحيح بين 0 و 100."))

soal("geser-kiri", "mudah", "trimmed", larik(1, 100, -1000, 1000) + TULIS,
     cpp(BACA + r'''    int pertama = a[0];
    for (int i = 0; i < n - 1; i++) {
        a[i] = a[i + 1];
    }
    a[n - 1] = pertama;
''' + CETAK),
     id=("Geser ke Kiri", "Geser semua elemen array **satu tempat ke kiri**: elemen kedua pindah ke tempat pertama, elemen ketiga ke tempat kedua, dan seterusnya. Elemen yang tadinya paling depan pindah ke paling belakang.\n\n"
         "Lakukan pergeseran itu di dalam array (simpan dulu elemen pertama di sebuah variabel), lalu cetak isi array.\n\n"
         "Untuk masukan `5` lalu `1 2 3 4 5`, keluarannya `2 3 4 5 1`.",
         M_ID, "Satu baris: isi array setelah digeser.", "1 ≤ n ≤ 100; tiap bilangan antara −1000 dan 1000."),
     en=("Shift to the Left", "Shift all elements of an array **one place to the left**: the second element moves to the first place, the third to the second, and so on. The element that was at the front moves to the very end.\n\n"
         "Do the shift inside the array (save the first element in a variable first), then print the array.\n\n"
         "For the input `5` then `1 2 3 4 5`, the output is `2 3 4 5 1`.",
         M_EN, "One line: the array after the shift.", "1 ≤ n ≤ 100; every number is between −1000 and 1000."),
     ar=("إزاحة إلى اليسار", "أزِح كل عناصر المصفوفة **خانة واحدة إلى اليسار**: ينتقل العنصر الثاني إلى الخانة الأولى والثالث إلى الثانية وهكذا. والعنصر الذي كان في المقدمة ينتقل إلى آخر المصفوفة.\n\n"
         "نفّذ الإزاحة داخل المصفوفة نفسها (احفظ العنصر الأول في متغير أولًا) ثم اطبع المصفوفة.\n\n"
         "للمدخل `5` ثم `1 2 3 4 5` يكون المخرج `2 3 4 5 1`.",
         M_AR, "سطر واحد: المصفوفة بعد الإزاحة.", "1 ≤ n ≤ 100؛ كل عدد بين −1000 و 1000."))

soal("larik-sama", "mudah", "trimmed",
     larik(1, 100, 1, 9) + "b = a[:]\nif i % 3 != 0:\n    for p in r.sample(range(n), r.randint(1, min(n, 3))):\n        b[p] = a[p] % 9 + 1\nprint(n)\nprint(*a)\nprint(*b)\n",
     cpp(r'''    int n;
    int a[100], b[100];
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    for (int i = 0; i < n; i++) {
        cin >> b[i];
    }
    int beda = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] != b[i]) {
            beda++;
        }
    }
    if (beda == 0) {
        cout << "Sama" << endl;
    } else {
        cout << "Berbeda di " << beda << " posisi" << endl;
    }'''),
     id=("Dua Array yang Sama?", "Dua array tidak bisa dibandingkan dengan `a == b`. Keduanya harus dibandingkan **elemen demi elemen**.\n\n"
         "Baca dua array yang sama panjang, a dan b. Kalau setiap `a[i]` sama dengan `b[i]`, cetak `Sama`. Kalau tidak, cetak `Berbeda di k posisi`, dengan k banyak posisi yang isinya berbeda.\n\n"
         "Contoh: `4`, `1 2 3 4`, `1 2 3 4` → `Sama`; `4`, `1 2 3 4`, `1 5 3 9` → `Berbeda di 2 posisi`.",
         "Baris pertama: n. Baris kedua: n bilangan isi a. Baris ketiga: n bilangan isi b.", "`Sama` atau `Berbeda di k posisi`.", "1 ≤ n ≤ 100; tiap bilangan antara 1 dan 9."),
     en=("Are Two Arrays Equal?", "Two arrays cannot be compared with `a == b`. They have to be compared **element by element**.\n\n"
         "Read two arrays of the same length, a and b. If every `a[i]` equals `b[i]`, print `Sama` (\"equal\"). Otherwise print `Berbeda di k posisi` (\"different at k positions\"), where k is the number of positions whose contents differ.\n\n"
         "Examples: `4`, `1 2 3 4`, `1 2 3 4` → `Sama`; `4`, `1 2 3 4`, `1 5 3 9` → `Berbeda di 2 posisi`.",
         "First line: n. Second line: the n numbers of a. Third line: the n numbers of b.", "`Sama` or `Berbeda di k posisi`.", "1 ≤ n ≤ 100; every number is between 1 and 9."),
     ar=("هل المصفوفتان متساويتان؟", "لا يمكن مقارنة مصفوفتين بالتعبير `a == b`. يجب مقارنتهما **عنصرًا بعنصر**.\n\n"
         "اقرأ مصفوفتين متساويتي الطول a و b. إذا كان كل `a[i]` يساوي `b[i]` فاطبع `Sama` (أي «متساويتان»). وإلا فاطبع `Berbeda di k posisi` (أي «مختلفتان في k موضعًا») حيث k عدد المواضع التي يختلف محتواها.\n\n"
         "أمثلة: `4` ثم `1 2 3 4` ثم `1 2 3 4` ← `Sama`؛ `4` ثم `1 2 3 4` ثم `1 5 3 9` ← `Berbeda di 2 posisi`.",
         "السطر الأول: n. السطر الثاني: أعداد a وعددها n. السطر الثالث: أعداد b وعددها n.", "`Sama` أو `Berbeda di k posisi`.", "1 ≤ n ≤ 100؛ كل عدد بين 1 و 9."))

soal("frekuensi-dadu", "mudah", "trimmed",
     larik(1, 100, 1, 6) + "if i == 4:\n    a = [r.randint(1, 2) for _ in range(n)]\n" + TULIS,
     cpp(BACA + r'''    int hitung[7] = {0};
    for (int i = 0; i < n; i++) {
        hitung[a[i]]++;
    }
    for (int mata = 1; mata <= 6; mata++) {
        cout << mata << ": " << hitung[mata] << endl;
    }'''),
     id=("Frekuensi Mata Dadu", "Sebuah dadu dilempar n kali dan hasilnya dicatat. Berapa kali tiap mata dadu (1 sampai 6) muncul?\n\n"
         "Daripada enam variabel penghitung, pakai satu **array penghitung**: `int hitung[7] = {0};` (semua elemennya nol). Hasil lemparan dipakai langsung sebagai indeks: `hitung[x]++`.\n\n"
         "Cetak enam baris berbentuk `mata: banyak`, dari mata 1 sampai mata 6.\n\n"
         "Untuk masukan `5` lalu `3 6 3 1 3`, keluarannya:\n\n```\n1: 1\n2: 0\n3: 3\n4: 0\n5: 0\n6: 1\n```",
         "Baris pertama: n. Baris kedua: n hasil lemparan.", "Enam baris `mata: banyak`.", "1 ≤ n ≤ 100; tiap hasil lemparan antara 1 dan 6."),
     en=("Dice Frequency", "A die is thrown n times and the results are written down. How many times does each face (1 to 6) come up?\n\n"
         "Instead of six counter variables, use one **array of counters**: `int hitung[7] = {0};` (all its elements are zero). The result of a throw is used directly as the index: `hitung[x]++`.\n\n"
         "Print six lines of the form `face: count`, from face 1 to face 6.\n\n"
         "For the input `5` then `3 6 3 1 3`, the output is:\n\n```\n1: 1\n2: 0\n3: 3\n4: 0\n5: 0\n6: 1\n```",
         "First line: n. Second line: the n results.", "Six lines `face: count`.", "1 ≤ n ≤ 100; every result is between 1 and 6."),
     ar=("تكرار أوجه النرد", "رُمي نرد n مرة وسُجّلت النتائج. كم مرة ظهر كل وجه (من 1 إلى 6)؟\n\n"
         "بدل ستة متغيرات للعدّ استعمل **مصفوفة عدّادات** واحدة: `int hitung[7] = {0};` (كل عناصرها صفر). تُستعمل نتيجة الرمية مباشرة فهرسًا: `hitung[x]++`.\n\n"
         "اطبع ستة أسطر بالصيغة `الوجه: العدد` من الوجه 1 إلى الوجه 6.\n\n"
         "للمدخل `5` ثم `3 6 3 1 3` يكون المخرج:\n\n```\n1: 1\n2: 0\n3: 3\n4: 0\n5: 0\n6: 1\n```",
         "السطر الأول: n. السطر الثاني: نتائج الرميات وعددها n.", "ستة أسطر بالصيغة `الوجه: العدد`.", "1 ≤ n ≤ 100؛ كل نتيجة بين 1 و 6."))

soal("fungsi-jumlah-larik", "mudah", "trimmed",
     larik(1, 100, 0, 100) + "m = r.randint(3, 6) if i < 2 else r.randint(1, 100)\nb = [r.randint(0, 100) for _ in range(m)]\nif i % 4 == 2:\n    b = a[:]\n    r.shuffle(b)\n    m = n\n" + TULIS + "print(m)\nprint(*b)\n",
     program(r'''
int jumlah(const int a[], int n) {
    int hasil = 0;
    for (int i = 0; i < n; i++) {
        hasil = hasil + a[i];
    }
    return hasil;
}''', r'''    int n, m;
    int a[100], b[100];
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    cin >> m;
    for (int i = 0; i < m; i++) {
        cin >> b[i];
    }
    int ja = jumlah(a, n);
    int jb = jumlah(b, m);
    cout << ja << endl;
    cout << jb << endl;
    if (ja > jb) {
        cout << "A" << endl;
    } else if (jb > ja) {
        cout << "B" << endl;
    } else {
        cout << "Seri" << endl;
    }'''),
     id=("Fungsi Penjumlah Array", "Array bisa dikirim ke fungsi. Parameternya ditulis `int a[]`, dan karena fungsi tidak tahu panjang array, banyak elemennya dikirim sebagai parameter tersendiri. Kata `const` menandai bahwa fungsi tidak mengubah isi array.\n\n"
         "Tulis fungsi `int jumlah(const int a[], int n)` yang mengembalikan jumlah n elemen pertama array.\n\n"
         "Regu A dan regu B masing-masing mengumpulkan poin; banyak anggotanya boleh berbeda. Baca poin kedua regu, lalu panggil fungsi itu dua kali. Cetak jumlah poin regu A, jumlah poin regu B, lalu regu yang jumlahnya lebih besar: `A`, `B`, atau `Seri` bila sama.\n\n"
         "Untuk masukan `3`, `10 20 30`, `2`, `25 40`, keluarannya:\n\n```\n60\n65\nB\n```",
         "Baris pertama: n. Baris kedua: n poin regu A. Baris ketiga: m. Baris keempat: m poin regu B.", "Tiga baris: jumlah poin A, jumlah poin B, lalu `A`, `B`, atau `Seri`.", "1 ≤ n, m ≤ 100; tiap poin antara 0 dan 100."),
     en=("A Function that Sums an Array", "An array can be passed to a function. The parameter is written `int a[]`, and because the function does not know the length of the array, the number of elements is passed as a separate parameter. The word `const` says that the function does not change the array.\n\n"
         "Write a function `int jumlah(const int a[], int n)` that returns the sum of the first n elements of the array.\n\n"
         "Team A and team B each collect points; they may have different numbers of members. Read the points of both teams, then call the function twice. Print the total of team A, the total of team B, then the team with the larger total: `A`, `B`, or `Seri` (\"draw\") when they are equal.\n\n"
         "For the input `3`, `10 20 30`, `2`, `25 40`, the output is:\n\n```\n60\n65\nB\n```",
         "First line: n. Second line: the n points of team A. Third line: m. Fourth line: the m points of team B.", "Three lines: the total of A, the total of B, then `A`, `B`, or `Seri`.", "1 ≤ n, m ≤ 100; every point value is between 0 and 100."),
     ar=("دالة تجمع مصفوفة", "يمكن تمرير مصفوفة إلى دالة. يُكتب الوسيط `int a[]`، ولأن الدالة لا تعرف طول المصفوفة يُمرَّر عدد العناصر وسيطًا مستقلًا. والكلمة `const` تعني أن الدالة لا تغيّر محتوى المصفوفة.\n\n"
         "اكتب الدالة `int jumlah(const int a[], int n)` التي تُرجع مجموع أول n عنصرًا من المصفوفة.\n\n"
         "الفريق A والفريق B يجمع كل منهما نقاطًا، وقد يختلف عدد أعضائهما. اقرأ نقاط الفريقين ثم استدعِ الدالة مرتين. اطبع مجموع نقاط A ثم مجموع نقاط B ثم الفريق صاحب المجموع الأكبر: `A` أو `B`، أو `Seri` (أي «تعادل») عند التساوي.\n\n"
         "للمدخل `3` ثم `10 20 30` ثم `2` ثم `25 40` يكون المخرج:\n\n```\n60\n65\nB\n```",
         "السطر الأول: n. السطر الثاني: نقاط الفريق A وعددها n. السطر الثالث: m. السطر الرابع: نقاط الفريق B وعددها m.", "ثلاثة أسطر: مجموع A ثم مجموع B ثم `A` أو `B` أو `Seri`.", "1 ≤ n, m ≤ 100؛ كل نقطة بين 0 و 100."))

# ============================== MUDAH SEDANG (6) ==============================

soal("balik-sebagian", "mudah_sedang", "trimmed",
     larik(1, 100, 1, 99) + "x = r.randint(1, n)\ny = r.randint(x, n)\nif i == 3:\n    x, y = 1, n\nif i == 4:\n    y = x\nif i < 2:\n    x, y = r.randint(1, 2), r.randint(3, n)\n" + TULIS + "print(x, y)\n",
     program(r'''
void balik(int a[], int kiri, int kanan) {
    while (kiri < kanan) {
        int sementara = a[kiri];
        a[kiri] = a[kanan];
        a[kanan] = sementara;
        kiri++;
        kanan--;
    }
}''', BACA + r'''    int x, y;
    cin >> x >> y;
    balik(a, x - 1, y - 1);
''' + CETAK),
     id=("Balik Sebagian", "Array yang dikirim ke fungsi **tidak disalin**: perubahan yang dibuat fungsi pada `a[i]` terlihat oleh pemanggilnya.\n\n"
         "Tulis fungsi `void balik(int a[], int kiri, int kanan)` yang membalik urutan elemen dari indeks `kiri` sampai indeks `kanan`, di tempat: tukar elemen paling kiri dengan paling kanan, lalu maju ke tengah. Jangan memakai array kedua.\n\n"
         "Baca array, lalu dua posisi x dan y (dihitung dari 1). Balik bagian dari posisi x sampai posisi y, lalu cetak seluruh array.\n\n"
         "Untuk masukan `6`, `1 2 3 4 5 6`, `2 5`, keluarannya `1 5 4 3 2 6`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: x dan y.", "Satu baris: isi array setelah bagian itu dibalik.", "1 ≤ x ≤ y ≤ n ≤ 100; tiap bilangan antara 1 dan 99."),
     en=("Reverse a Part", "An array passed to a function is **not copied**: changes the function makes to `a[i]` are seen by the caller.\n\n"
         "Write a function `void balik(int a[], int kiri, int kanan)` that reverses the order of the elements from index `kiri` (left) to index `kanan` (right), in place: swap the leftmost with the rightmost, then move towards the middle. Do not use a second array.\n\n"
         "Read the array, then two positions x and y (counted from 1). Reverse the part from position x to position y, then print the whole array.\n\n"
         "For the input `6`, `1 2 3 4 5 6`, `2 5`, the output is `1 5 4 3 2 6`.",
         "First line: n. Second line: n integers. Third line: x and y.", "One line: the array after that part is reversed.", "1 ≤ x ≤ y ≤ n ≤ 100; every number is between 1 and 99."),
     ar=("اعكس جزءًا", "المصفوفة الممرَّرة إلى دالة **لا تُنسخ**: التغييرات التي تجريها الدالة على `a[i]` يراها المستدعي.\n\n"
         "اكتب الدالة `void balik(int a[], int kiri, int kanan)` التي تعكس ترتيب العناصر من الفهرس `kiri` (اليسار) إلى الفهرس `kanan` (اليمين) في مكانها: بدّل أقصى اليسار بأقصى اليمين ثم تقدّم نحو الوسط. لا تستعمل مصفوفة ثانية.\n\n"
         "اقرأ المصفوفة ثم موضعين x و y (يُعدّان من 1). اعكس الجزء من الموضع x إلى الموضع y ثم اطبع المصفوفة كلها.\n\n"
         "للمدخل `6` ثم `1 2 3 4 5 6` ثم `2 5` يكون المخرج `1 5 4 3 2 6`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: x و y.", "سطر واحد: المصفوفة بعد عكس ذلك الجزء.", "1 ≤ x ≤ y ≤ n ≤ 100؛ كل عدد بين 1 و 99."))

soal("semua-posisi", "mudah_sedang", "trimmed",
     larik(1, 100, 1, 8) + "x = r.choice(a) if i % 4 != 3 else 9\nif i == 4:\n    a = [x] * n\n" + TULIS + "print(x)\n",
     cpp(BACA + r'''    int x;
    cin >> x;
    int posisi[100];
    int banyak = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] == x) {
            posisi[banyak] = i + 1;
            banyak++;
        }
    }
    cout << banyak << endl;
    if (banyak > 0) {
        for (int i = 0; i < banyak; i++) {
            if (i > 0) {
                cout << " ";
            }
            cout << posisi[i];
        }
        cout << endl;
    }'''),
     id=("Semua Posisi", "Baca n bilangan ke dalam array, lalu baca x. Cari **semua** posisi tempat x berada (posisi dihitung dari 1).\n\n"
         "Baris pertama keluaran adalah banyak kemunculan x. Kalau x muncul, baris kedua berisi semua posisinya dari kiri ke kanan, dipisah satu spasi. Kalau x tidak muncul, cetak `0` saja.\n\n"
         "Untuk masukan `6`, `4 7 4 1 4 7`, `4`, keluarannya:\n\n```\n3\n1 3 5\n```\n\nUntuk x = 9 pada array yang sama, keluarannya `0`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: x.", "Baris pertama: banyak kemunculan x. Baris kedua (hanya bila x muncul): semua posisinya.", "1 ≤ n ≤ 100; tiap bilangan dan x antara 1 dan 9."),
     en=("All Positions", "Read n numbers into an array, then read x. Find **all** positions where x is (positions are counted from 1).\n\n"
         "The first output line is the number of occurrences of x. If x occurs, the second line holds all its positions from left to right, separated by single spaces. If x does not occur, print only `0`.\n\n"
         "For the input `6`, `4 7 4 1 4 7`, `4`, the output is:\n\n```\n3\n1 3 5\n```\n\nFor x = 9 on the same array, the output is `0`.",
         "First line: n. Second line: n integers. Third line: x.", "First line: the number of occurrences of x. Second line (only if x occurs): all its positions.", "1 ≤ n ≤ 100; every number and x are between 1 and 9."),
     ar=("كل المواضع", "اقرأ n عددًا في مصفوفة ثم اقرأ x. جِد **كل** المواضع التي يوجد فيها x (تُعدّ المواضع من 1).\n\n"
         "السطر الأول من المخرج هو عدد مرات ظهور x. إذا ظهر x فالسطر الثاني يحوي كل مواضعه من اليسار إلى اليمين تفصل بينها مسافة واحدة. وإذا لم يظهر فاطبع `0` فقط.\n\n"
         "للمدخل `6` ثم `4 7 4 1 4 7` ثم `4` يكون المخرج:\n\n```\n3\n1 3 5\n```\n\nوعند x = 9 للمصفوفة نفسها يكون المخرج `0`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: x.", "السطر الأول: عدد مرات ظهور x. السطر الثاني (فقط إذا ظهر x): كل مواضعه.", "1 ≤ n ≤ 100؛ كل عدد وكذلك x بين 1 و 9."))

soal("sisip-elemen", "mudah_sedang", "trimmed",
     larik(1, 99, 1, 99) + "p = {4: 1, 5: n + 1}.get(i, r.randint(1, n + 1))\n" + TULIS + "print(p, r.randint(100, 999))\n",
     cpp(BACA + r'''    int p, x;
    cin >> p >> x;
    for (int i = n; i >= p; i--) {
        a[i] = a[i - 1];
    }
    a[p - 1] = x;
    n++;
''' + CETAK),
     id=("Sisipkan Elemen", "Menyisipkan sebuah bilangan ke tengah array berarti **menggeser** semua elemen sesudahnya satu tempat ke kanan lebih dulu, mulai dari elemen paling belakang, supaya tidak ada yang tertimpa.\n\n"
         "Baca array berisi n bilangan, lalu p dan x. Sisipkan x sehingga ia menjadi bilangan ke-p (posisi dihitung dari 1); bilangan yang tadinya di posisi p dan sesudahnya bergeser ke kanan. p = n + 1 berarti x ditaruh di paling belakang. Cetak n + 1 bilangan hasilnya.\n\n"
         "Kerjakan penyisipan itu di dalam array yang sama.\n\n"
         "Untuk masukan `4`, `10 20 30 40`, `2 500`, keluarannya `10 500 20 30 40`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: p dan x.", "Satu baris: n + 1 bilangan setelah penyisipan.", "1 ≤ n ≤ 99; 1 ≤ p ≤ n + 1; tiap bilangan antara 1 dan 999."),
     en=("Insert an Element", "Inserting a number into the middle of an array means first **shifting** all the elements after it one place to the right, starting from the last element, so that nothing is overwritten.\n\n"
         "Read an array of n numbers, then p and x. Insert x so that it becomes the p-th number (positions are counted from 1); the numbers that were at position p and after it move to the right. p = n + 1 means x goes to the very end. Print the resulting n + 1 numbers.\n\n"
         "Do the insertion inside the same array.\n\n"
         "For the input `4`, `10 20 30 40`, `2 500`, the output is `10 500 20 30 40`.",
         "First line: n. Second line: n integers. Third line: p and x.", "One line: the n + 1 numbers after the insertion.", "1 ≤ n ≤ 99; 1 ≤ p ≤ n + 1; every number is between 1 and 999."),
     ar=("إدراج عنصر", "إدراج عدد في وسط مصفوفة يعني **إزاحة** كل العناصر التي بعده خانة واحدة إلى اليمين أولًا، بدءًا من العنصر الأخير، حتى لا يُكتب شيء فوق شيء.\n\n"
         "اقرأ مصفوفة من n عددًا ثم p و x. أدرج x ليصير العدد رقم p (تُعدّ المواضع من 1)؛ والأعداد التي كانت في الموضع p وما بعده تنزاح إلى اليمين. p = n + 1 تعني أن x يوضع في آخر المصفوفة. اطبع الأعداد الناتجة وعددها n + 1.\n\n"
         "نفّذ الإدراج داخل المصفوفة نفسها.\n\n"
         "للمدخل `4` ثم `10 20 30 40` ثم `2 500` يكون المخرج `10 500 20 30 40`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: p و x.", "سطر واحد: الأعداد بعد الإدراج وعددها n + 1.", "1 ≤ n ≤ 99؛ 1 ≤ p ≤ n + 1؛ كل عدد بين 1 و 999."))

soal("hapus-elemen", "mudah_sedang", "trimmed",
     larik(2, 100, 1, 99) + "p = {4: 1, 5: n}.get(i, r.randint(1, n))\n" + TULIS + "print(p)\n",
     cpp(BACA + r'''    int p;
    cin >> p;
    for (int i = p - 1; i < n - 1; i++) {
        a[i] = a[i + 1];
    }
    n--;
''' + CETAK),
     id=("Hapus Elemen", "Elemen array tidak bisa benar-benar dibuang. Menghapus berarti **menggeser** semua elemen sesudahnya satu tempat ke kiri, lalu mengurangi banyak elemen yang dianggap terisi.\n\n"
         "Baca array berisi n bilangan, lalu p. Hapus bilangan ke-p (posisi dihitung dari 1) dan cetak n − 1 bilangan yang tersisa, urutannya tetap.\n\n"
         "Kerjakan penghapusan itu di dalam array yang sama.\n\n"
         "Untuk masukan `5`, `10 20 30 40 50`, `2`, keluarannya `10 30 40 50`.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: p.", "Satu baris: n − 1 bilangan yang tersisa.", "2 ≤ n ≤ 100; 1 ≤ p ≤ n; tiap bilangan antara 1 dan 99."),
     en=("Delete an Element", "An array element cannot really be thrown away. Deleting means **shifting** all the elements after it one place to the left, then lowering the count of slots regarded as filled.\n\n"
         "Read an array of n numbers, then p. Delete the p-th number (positions are counted from 1) and print the n − 1 numbers that remain, in the same order.\n\n"
         "Do the deletion inside the same array.\n\n"
         "For the input `5`, `10 20 30 40 50`, `2`, the output is `10 30 40 50`.",
         "First line: n. Second line: n integers. Third line: p.", "One line: the n − 1 remaining numbers.", "2 ≤ n ≤ 100; 1 ≤ p ≤ n; every number is between 1 and 99."),
     ar=("حذف عنصر", "عنصر المصفوفة لا يمكن التخلص منه فعلًا. الحذف يعني **إزاحة** كل العناصر التي بعده خانة واحدة إلى اليسار ثم إنقاص عدد الخانات المعتبَرة ممتلئة.\n\n"
         "اقرأ مصفوفة من n عددًا ثم p. احذف العدد رقم p (تُعدّ المواضع من 1) واطبع الأعداد الباقية وعددها n − 1 بترتيبها نفسه.\n\n"
         "نفّذ الحذف داخل المصفوفة نفسها.\n\n"
         "للمدخل `5` ثم `10 20 30 40 50` ثم `2` يكون المخرج `10 30 40 50`.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: p.", "سطر واحد: الأعداد الباقية وعددها n − 1.", "2 ≤ n ≤ 100؛ 1 ≤ p ≤ n؛ كل عدد بين 1 و 99."))

soal("urut-gelembung", "mudah_sedang", "trimmed",
     "n = {0: 4, 1: 5, 2: 2, 3: 20}.get(i, r.randint(2, 20))\na = [r.randint(1, 99) for _ in range(n)]\nif i == 4:\n    a.sort()\nif i == 5:\n    a.sort(reverse=True)\n" + TULIS,
     program(r'''
void cetak(const int a[], int n) {
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;
}''', BACA + r'''    for (int putaran = 1; putaran <= n - 1; putaran++) {
        for (int j = 0; j < n - putaran; j++) {
            if (a[j] > a[j + 1]) {
                int sementara = a[j];
                a[j] = a[j + 1];
                a[j + 1] = sementara;
            }
        }
        cetak(a, n);
    }'''),
     id=("Bubble Sort", "**Bubble sort** mengurutkan array dengan berulang kali membandingkan dua elemen yang bersebelahan dan menukarnya bila urutannya salah.\n\n"
         "Satu *putaran* berjalan dari kiri ke kanan: bandingkan `a[j]` dengan `a[j+1]`, dan tukar bila `a[j] > a[j+1]`. Setelah putaran pertama, bilangan terbesar sudah sampai di ujung kanan, jadi putaran kedua berhenti satu tempat lebih awal, dan seterusnya. Seluruhnya ada n − 1 putaran.\n\n"
         "Urutkan array dari kecil ke besar dengan cara itu, dan **cetak isi array setiap selesai satu putaran** (n − 1 baris, selalu, walaupun array sudah terurut). Tulis fungsi `void cetak(const int a[], int n)` untuk mencetaknya.\n\n"
         "Untuk masukan `4` lalu `5 1 4 2`, keluarannya:\n\n```\n1 4 2 5\n1 2 4 5\n1 2 4 5\n```",
         M_ID, "n − 1 baris: isi array setelah tiap putaran.", "2 ≤ n ≤ 20; tiap bilangan antara 1 dan 99."),
     en=("Bubble Sort", "**Bubble sort** sorts an array by repeatedly comparing two neighbouring elements and swapping them when they are in the wrong order.\n\n"
         "One *pass* goes from left to right: compare `a[j]` with `a[j+1]`, and swap when `a[j] > a[j+1]`. After the first pass the largest number has reached the right end, so the second pass stops one place earlier, and so on. There are n − 1 passes in all.\n\n"
         "Sort the array in increasing order that way, and **print the array after every pass** (n − 1 lines, always, even if the array is already sorted). Write a function `void cetak(const int a[], int n)` to print it.\n\n"
         "For the input `4` then `5 1 4 2`, the output is:\n\n```\n1 4 2 5\n1 2 4 5\n1 2 4 5\n```",
         M_EN, "n − 1 lines: the array after each pass.", "2 ≤ n ≤ 20; every number is between 1 and 99."),
     ar=("الترتيب الفقاعي", "**الترتيب الفقاعي** (Bubble sort) يرتّب المصفوفة بتكرار مقارنة عنصرين متجاورين وتبديلهما إذا كان ترتيبهما خاطئًا.\n\n"
         "*الجولة* الواحدة تسير من اليسار إلى اليمين: قارن `a[j]` مع `a[j+1]` وبدّلهما إذا كان `a[j] > a[j+1]`. بعد الجولة الأولى يكون أكبر عدد قد وصل إلى الطرف الأيمن، فتتوقف الجولة الثانية قبل ذلك بخانة، وهكذا. عدد الجولات كلها n − 1.\n\n"
         "رتّب المصفوفة تصاعديًا بهذه الطريقة و**اطبع المصفوفة بعد كل جولة** (n − 1 سطرًا دائمًا، حتى لو كانت المصفوفة مرتبة من قبل). اكتب الدالة `void cetak(const int a[], int n)` لطباعتها.\n\n"
         "للمدخل `4` ثم `5 1 4 2` يكون المخرج:\n\n```\n1 4 2 5\n1 2 4 5\n1 2 4 5\n```",
         M_AR, "n − 1 سطرًا: المصفوفة بعد كل جولة.", "2 ≤ n ≤ 20؛ كل عدد بين 1 و 99."))

soal("runtun-terpanjang", "mudah_sedang", "trimmed",
     larik(1, 100, 1, 3) + "if i == 4:\n    a = [a[0]] * n\nif i == 5:\n    a = [k % 3 + 1 for k in range(n)]\n" + TULIS,
     cpp(BACA + r'''    int mulai = 0;
    int terbaikMulai = 0;
    int terbaikPanjang = 0;
    for (int i = 1; i <= n; i++) {
        if (i == n || a[i] != a[i - 1]) {
            int panjang = i - mulai;
            if (panjang > terbaikPanjang) {
                terbaikPanjang = panjang;
                terbaikMulai = mulai;
            }
            mulai = i;
        }
    }
    cout << a[terbaikMulai] << " " << terbaikPanjang << " " << terbaikMulai + 1 << endl;'''),
     id=("Runtun Terpanjang", "Sebuah **runtun** adalah deretan elemen bersebelahan yang nilainya sama. Pada `1 1 2 2 2 3 3` ada tiga runtun: dua buah 1, tiga buah 2, dan dua buah 3.\n\n"
         "Baca n bilangan ke dalam array dan cari runtun yang paling panjang. Cetak tiga bilangan: nilai runtun itu, panjangnya, dan posisi elemen pertamanya (dihitung dari 1). Kalau ada beberapa runtun terpanjang, pilih yang paling kiri.\n\n"
         "Contoh: `7` lalu `1 1 2 2 2 3 3` → `2 3 3`; `4` lalu `3 1 2 1` → `3 1 1`.",
         M_ID, "Satu baris: nilai, panjang, dan posisi awal runtun terpanjang.", "1 ≤ n ≤ 100; tiap bilangan antara 1 dan 3."),
     en=("Longest Run", "A **run** is a stretch of neighbouring elements with the same value. In `1 1 2 2 2 3 3` there are three runs: two 1s, three 2s, and two 3s.\n\n"
         "Read n numbers into an array and find the longest run. Print three numbers: the value of that run, its length, and the position of its first element (counted from 1). If several runs are the longest, choose the leftmost.\n\n"
         "Examples: `7` then `1 1 2 2 2 3 3` → `2 3 3`; `4` then `3 1 2 1` → `3 1 1`.",
         M_EN, "One line: the value, the length and the starting position of the longest run.", "1 ≤ n ≤ 100; every number is between 1 and 3."),
     ar=("أطول سلسلة متكررة", "**السلسلة** هنا عناصر متجاورة لها القيمة نفسها. في `1 1 2 2 2 3 3` ثلاث سلاسل: اثنان من 1، وثلاثة من 2، واثنان من 3.\n\n"
         "اقرأ n عددًا في مصفوفة وجِد أطول سلسلة. اطبع ثلاثة أعداد: قيمة تلك السلسلة وطولها وموضع عنصرها الأول (يُعدّ من 1). إذا تعددت السلاسل الأطول فاختر أقصاها يسارًا.\n\n"
         "أمثلة: `7` ثم `1 1 2 2 2 3 3` ← `2 3 3`؛ `4` ثم `3 1 2 1` ← `3 1 1`.",
         M_AR, "سطر واحد: قيمة أطول سلسلة وطولها وموضع بدايتها.", "1 ≤ n ≤ 100؛ كل عدد بين 1 و 3."))

# ================================ SEDANG (6) ================================

soal("urut-seleksi", "sedang", "trimmed",
     "n = {0: 4, 1: 5, 2: 2, 3: 20}.get(i, r.randint(2, 20))\na = [r.randint(1, 30) for _ in range(n)]\nif i == 4:\n    a.sort()\nif i == 5:\n    a.sort(reverse=True)\n" + TULIS,
     program(r'''
void cetak(const int a[], int n) {
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;
}

int indeksTerkecil(const int a[], int dari, int n) {
    int kecil = dari;
    for (int j = dari + 1; j < n; j++) {
        if (a[j] < a[kecil]) {
            kecil = j;
        }
    }
    return kecil;
}''', BACA + r'''    int pertukaran = 0;
    for (int i = 0; i < n - 1; i++) {
        int kecil = indeksTerkecil(a, i, n);
        if (kecil != i) {
            int sementara = a[i];
            a[i] = a[kecil];
            a[kecil] = sementara;
            pertukaran++;
        }
        cetak(a, n);
    }
    cout << "Pertukaran: " << pertukaran << endl;'''),
     id=("Selection Sort", "**Selection sort** mengurutkan array dengan cara memilih. Pada langkah pertama, cari bilangan terkecil di seluruh array dan tukar dengan elemen pertama. Pada langkah kedua, cari yang terkecil mulai dari elemen kedua dan tukar dengan elemen kedua. Begitu seterusnya; seluruhnya ada n − 1 langkah.\n\n"
         "Kalau bilangan terkecil muncul lebih dari sekali, ambil yang paling kiri. Kalau bilangan terkecil sudah berada di tempatnya, tidak ada pertukaran pada langkah itu.\n\n"
         "Urutkan array dari kecil ke besar dengan cara itu. **Cetak isi array setiap selesai satu langkah** (n − 1 baris), lalu satu baris `Pertukaran: k`, dengan k banyak pertukaran yang benar-benar dilakukan.\n\n"
         "Tulis fungsi `int indeksTerkecil(const int a[], int dari, int n)` yang mengembalikan indeks bilangan terkecil di antara `a[dari]` sampai `a[n-1]`, dan fungsi `void cetak(const int a[], int n)`.\n\n"
         "Untuk masukan `4` lalu `5 1 4 2`, keluarannya:\n\n```\n1 5 4 2\n1 2 4 5\n1 2 4 5\nPertukaran: 2\n```",
         M_ID, "n − 1 baris isi array setelah tiap langkah, lalu satu baris `Pertukaran: k`.", "2 ≤ n ≤ 20; tiap bilangan antara 1 dan 30."),
     en=("Selection Sort", "**Selection sort** sorts an array by selecting. In the first step, find the smallest number in the whole array and swap it with the first element. In the second step, find the smallest from the second element on and swap it with the second element. And so on; there are n − 1 steps in all.\n\n"
         "If the smallest number occurs more than once, take the leftmost. If the smallest number is already in its place, no swap is made in that step.\n\n"
         "Sort the array in increasing order that way. **Print the array after every step** (n − 1 lines), then one line `Pertukaran: k` (\"swaps: k\"), where k is the number of swaps actually made.\n\n"
         "Write a function `int indeksTerkecil(const int a[], int dari, int n)` that returns the index of the smallest number among `a[dari]` to `a[n-1]`, and a function `void cetak(const int a[], int n)`.\n\n"
         "For the input `4` then `5 1 4 2`, the output is:\n\n```\n1 5 4 2\n1 2 4 5\n1 2 4 5\nPertukaran: 2\n```",
         M_EN, "n − 1 lines with the array after each step, then one line `Pertukaran: k`.", "2 ≤ n ≤ 20; every number is between 1 and 30."),
     ar=("الترتيب بالاختيار", "**الترتيب بالاختيار** (Selection sort) يرتّب المصفوفة بالاختيار. في الخطوة الأولى جِد أصغر عدد في المصفوفة كلها وبدّله بالعنصر الأول. في الخطوة الثانية جِد الأصغر بدءًا من العنصر الثاني وبدّله بالعنصر الثاني. وهكذا؛ عدد الخطوات كلها n − 1.\n\n"
         "إذا تكرر أصغر عدد أكثر من مرة فخذ أقصاه يسارًا. وإذا كان أصغر عدد في مكانه أصلًا فلا تبديل في تلك الخطوة.\n\n"
         "رتّب المصفوفة تصاعديًا بهذه الطريقة. **اطبع المصفوفة بعد كل خطوة** (n − 1 سطرًا) ثم سطرًا واحدًا `Pertukaran: k` (أي «التبديلات: k») حيث k عدد التبديلات التي أُجريت فعلًا.\n\n"
         "اكتب الدالة `int indeksTerkecil(const int a[], int dari, int n)` التي تُرجع فهرس أصغر عدد بين `a[dari]` و `a[n-1]`، والدالة `void cetak(const int a[], int n)`.\n\n"
         "للمدخل `4` ثم `5 1 4 2` يكون المخرج:\n\n```\n1 5 4 2\n1 2 4 5\n1 2 4 5\nPertukaran: 2\n```",
         M_AR, "n − 1 سطرًا فيها المصفوفة بعد كل خطوة، ثم سطر واحد `Pertukaran: k`.", "2 ≤ n ≤ 20؛ كل عدد بين 1 و 30."))

soal("putar-kanan", "sedang", "trimmed",
     larik(1, 100, 1, 99) + "k = {4: 0, 5: n, 6: 10 ** 9}.get(i, r.randint(1, 3 * n))\nif i < 2:\n    k = r.randint(1, n - 1)\n" + TULIS + "print(k)\n",
     cpp(BACA + r'''    int k;
    cin >> k;
    int geser = k % n;
    int b[100];
    for (int i = 0; i < n; i++) {
        b[(i + geser) % n] = a[i];
    }
    for (int i = 0; i < n; i++) {
        a[i] = b[i];
    }
''' + CETAK),
     id=("Putar ke Kanan", "Memutar array satu langkah ke kanan berarti setiap elemen pindah satu tempat ke kanan, dan elemen terakhir pindah ke paling depan. `1 2 3 4 5` diputar satu langkah menjadi `5 1 2 3 4`, dan diputar dua langkah menjadi `4 5 1 2 3`.\n\n"
         "Baca array dan bilangan k, lalu cetak array setelah diputar k langkah ke kanan.\n\n"
         "k bisa sangat besar, jadi jangan memutar selangkah demi selangkah. Memutar n langkah mengembalikan array ke keadaan semula, sehingga yang penting hanya k mod n. Elemen di indeks i pindah ke indeks (i + k) mod n; salin semuanya ke array kedua di tempat barunya, lalu salin kembali.\n\n"
         "Untuk masukan `5`, `1 2 3 4 5`, `2`, keluarannya `4 5 1 2 3`. Dengan k = 7 hasilnya sama.",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: k.", "Satu baris: isi array setelah diputar.", "1 ≤ n ≤ 100; 0 ≤ k ≤ 1000000000; tiap bilangan antara 1 dan 99."),
     en=("Rotate to the Right", "Rotating an array one step to the right means every element moves one place to the right and the last element moves to the front. `1 2 3 4 5` rotated one step becomes `5 1 2 3 4`, and rotated two steps becomes `4 5 1 2 3`.\n\n"
         "Read an array and a number k, then print the array after it is rotated k steps to the right.\n\n"
         "k can be very large, so do not rotate step by step. Rotating n steps brings the array back to where it started, so only k mod n matters. The element at index i moves to index (i + k) mod n; copy everything into a second array at its new place, then copy it back.\n\n"
         "For the input `5`, `1 2 3 4 5`, `2`, the output is `4 5 1 2 3`. With k = 7 the result is the same.",
         "First line: n. Second line: n integers. Third line: k.", "One line: the array after the rotation.", "1 ≤ n ≤ 100; 0 ≤ k ≤ 1000000000; every number is between 1 and 99."),
     ar=("تدوير إلى اليمين", "تدوير المصفوفة خطوة واحدة إلى اليمين يعني أن ينتقل كل عنصر خانة إلى اليمين وأن ينتقل العنصر الأخير إلى المقدمة. `1 2 3 4 5` بعد خطوة واحدة تصير `5 1 2 3 4`، وبعد خطوتين تصير `4 5 1 2 3`.\n\n"
         "اقرأ مصفوفة وعددًا k ثم اطبع المصفوفة بعد تدويرها k خطوة إلى اليمين.\n\n"
         "قد يكون k كبيرًا جدًا، فلا تدوّر خطوة خطوة. التدوير n خطوة يعيد المصفوفة إلى حالها الأولى، فالمهم هو k mod n فقط. العنصر في الفهرس i ينتقل إلى الفهرس (i + k) mod n؛ انسخ الجميع إلى مصفوفة ثانية في مواضعها الجديدة ثم انسخها عائدةً.\n\n"
         "للمدخل `5` ثم `1 2 3 4 5` ثم `2` يكون المخرج `4 5 1 2 3`. وعند k = 7 النتيجة نفسها.",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: k.", "سطر واحد: المصفوفة بعد التدوير.", "1 ≤ n ≤ 100؛ 0 ≤ k ≤ 1000000000؛ كل عدد بين 1 و 99."))

soal("gabung-terurut", "sedang", "trimmed",
     larik(1, 100, 1, 99) + "m = r.randint(3, 5) if i < 2 else r.randint(1, 100)\nb = [r.randint(1, 99) for _ in range(m)]\nif i == 4:\n    a = [r.randint(1, 40) for _ in range(n)]\n    b = [r.randint(50, 99) for _ in range(m)]\nif i == 5:\n    b = [r.randint(1, 20) for _ in range(m)]\n    a = [r.randint(30, 99) for _ in range(n)]\nif i == 6:\n    a = [7] * n\n    b = [7] * m\na.sort()\nb.sort()\n" + TULIS + "print(m)\nprint(*b)\n",
     cpp(r'''    int n, m;
    int a[100], b[100], c[200];
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    cin >> m;
    for (int i = 0; i < m; i++) {
        cin >> b[i];
    }
    int i = 0, j = 0, k = 0;
    while (i < n && j < m) {
        if (a[i] <= b[j]) {
            c[k] = a[i];
            i++;
        } else {
            c[k] = b[j];
            j++;
        }
        k++;
    }
    while (i < n) {
        c[k] = a[i];
        i++;
        k++;
    }
    while (j < m) {
        c[k] = b[j];
        j++;
        k++;
    }
    for (int p = 0; p < k; p++) {
        if (p > 0) {
            cout << " ";
        }
        cout << c[p];
    }
    cout << endl;'''),
     id=("Gabung Dua Array Terurut", "Dua array, a dan b, masing-masing **sudah terurut** dari kecil ke besar. Gabungkan keduanya menjadi satu array c yang juga terurut, lalu cetak c.\n\n"
         "Tidak perlu mengurutkan lagi. Pegang satu penunjuk di depan a dan satu di depan b. Bandingkan dua elemen yang ditunjuk, salin yang lebih kecil ke c, dan majukan penunjuknya. Kalau salah satu array sudah habis, salin sisa array yang lain.\n\n"
         "Untuk masukan `3`, `1 4 9`, `4`, `2 3 9 10`, keluarannya `1 2 3 4 9 9 10`.",
         "Baris pertama: n. Baris kedua: n bilangan isi a, terurut naik. Baris ketiga: m. Baris keempat: m bilangan isi b, terurut naik.", "Satu baris: n + m bilangan, terurut naik.", "1 ≤ n, m ≤ 100; tiap bilangan antara 1 dan 99; bilangan yang sama boleh muncul berulang."),
     en=("Merge Two Sorted Arrays", "Two arrays, a and b, are each **already sorted** in increasing order. Merge them into one array c that is sorted too, then print c.\n\n"
         "There is no need to sort again. Keep one marker at the front of a and one at the front of b. Compare the two elements they point at, copy the smaller one into c, and advance its marker. When one array is used up, copy the rest of the other.\n\n"
         "For the input `3`, `1 4 9`, `4`, `2 3 9 10`, the output is `1 2 3 4 9 9 10`.",
         "First line: n. Second line: the n numbers of a, in increasing order. Third line: m. Fourth line: the m numbers of b, in increasing order.", "One line: n + m numbers in increasing order.", "1 ≤ n, m ≤ 100; every number is between 1 and 99; equal numbers may occur repeatedly."),
     ar=("دمج مصفوفتين مرتبتين", "مصفوفتان a و b، كل منهما **مرتبة أصلًا** تصاعديًا. ادمجهما في مصفوفة واحدة c مرتبة أيضًا ثم اطبع c.\n\n"
         "لا حاجة إلى ترتيب جديد. ضع مؤشرًا عند بداية a ومؤشرًا عند بداية b. قارن العنصرين المشار إليهما وانسخ الأصغر إلى c وقدّم مؤشره. إذا انتهت إحدى المصفوفتين فانسخ ما بقي من الأخرى.\n\n"
         "للمدخل `3` ثم `1 4 9` ثم `4` ثم `2 3 9 10` يكون المخرج `1 2 3 4 9 9 10`.",
         "السطر الأول: n. السطر الثاني: أعداد a وعددها n مرتبة تصاعديًا. السطر الثالث: m. السطر الرابع: أعداد b وعددها m مرتبة تصاعديًا.", "سطر واحد: n + m عددًا مرتبة تصاعديًا.", "1 ≤ n, m ≤ 100؛ كل عدد بين 1 و 99؛ وقد يتكرر العدد نفسه."))

soal("jumlah-rentang", "sedang", "trimmed",
     larik(1, 100, -100, 100) + "q = r.randint(2, 3) if i < 2 else r.randint(1, 20)\n" + TULIS + "print(q)\nfor t in range(q):\n    x = r.randint(1, n)\n    y = r.randint(x, n)\n    if t == 0 and i == 4:\n        x, y = 1, n\n    print(x, y)\n",
     cpp(BACA + r'''    int awalan[101];
    awalan[0] = 0;
    for (int i = 0; i < n; i++) {
        awalan[i + 1] = awalan[i] + a[i];
    }
    int q;
    cin >> q;
    for (int t = 0; t < q; t++) {
        int x, y;
        cin >> x >> y;
        cout << awalan[y] - awalan[x - 1] << endl;
    }'''),
     id=("Jumlah Rentang", "Ada n bilangan dan q pertanyaan. Setiap pertanyaan berisi dua posisi x dan y (dihitung dari 1) dan menanyakan jumlah bilangan dari posisi x sampai posisi y.\n\n"
         "Menjumlahkan ulang untuk setiap pertanyaan itu boros. Siapkan dulu array **jumlah awalan**: `awalan[i]` adalah jumlah i bilangan pertama, dengan `awalan[0] = 0`. Jumlah dari posisi x sampai y lalu cukup dihitung dengan satu pengurangan: `awalan[y] - awalan[x-1]`.\n\n"
         "Untuk masukan\n\n```\n5\n3 -1 4 1 5\n2\n2 4\n1 5\n```\n\narray awalannya `0 3 2 6 7 12` dan keluarannya:\n\n```\n4\n12\n```",
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: q. Lalu q baris, masing-masing berisi x dan y.", "q baris: jawaban tiap pertanyaan.", "1 ≤ n ≤ 100; 1 ≤ q ≤ 20; 1 ≤ x ≤ y ≤ n; tiap bilangan antara −100 dan 100."),
     en=("Range Sums", "There are n numbers and q questions. Each question has two positions x and y (counted from 1) and asks for the sum of the numbers from position x to position y.\n\n"
         "Adding them up again for every question is wasteful. First prepare an array of **prefix sums**: `awalan[i]` is the sum of the first i numbers, with `awalan[0] = 0`. The sum from position x to y then takes a single subtraction: `awalan[y] - awalan[x-1]`.\n\n"
         "For the input\n\n```\n5\n3 -1 4 1 5\n2\n2 4\n1 5\n```\n\nthe prefix array is `0 3 2 6 7 12` and the output is:\n\n```\n4\n12\n```",
         "First line: n. Second line: n integers. Third line: q. Then q lines, each with x and y.", "q lines: the answer to each question.", "1 ≤ n ≤ 100; 1 ≤ q ≤ 20; 1 ≤ x ≤ y ≤ n; every number is between −100 and 100."),
     ar=("مجاميع المجالات", "هناك n عددًا و q سؤالًا. في كل سؤال موضعان x و y (يُعدّان من 1) والمطلوب مجموع الأعداد من الموضع x إلى الموضع y.\n\n"
         "إعادة الجمع لكل سؤال إسراف. جهّز أولًا مصفوفة **المجاميع التراكمية**: `awalan[i]` هو مجموع أول i عددًا، مع `awalan[0] = 0`. عندئذ يُحسب المجموع من الموضع x إلى y بعملية طرح واحدة: `awalan[y] - awalan[x-1]`.\n\n"
         "للمدخل\n\n```\n5\n3 -1 4 1 5\n2\n2 4\n1 5\n```\n\nتكون المصفوفة التراكمية `0 3 2 6 7 12` والمخرج:\n\n```\n4\n12\n```",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: q. ثم q سطرًا في كل منها x و y.", "q سطرًا: جواب كل سؤال.", "1 ≤ n ≤ 100؛ 1 ≤ q ≤ 20؛ 1 ≤ x ≤ y ≤ n؛ كل عدد بين −100 و 100."))

soal("hapus-kembar", "sedang", "trimmed",
     larik(1, 100, 1, 10) + "if i == 4:\n    a = [a[0]] * n\nif i == 5:\n    a = r.sample(range(1, 101), n)\nif i == 6:\n    a = [r.randint(1, 100) for _ in range(n)]\n" + TULIS,
     cpp(BACA + r'''    int banyak = 0;
    for (int i = 0; i < n; i++) {
        bool sudahAda = false;
        for (int j = 0; j < banyak; j++) {
            if (a[j] == a[i]) {
                sudahAda = true;
            }
        }
        if (!sudahAda) {
            a[banyak] = a[i];
            banyak++;
        }
    }
    cout << banyak << endl;
    n = banyak;
''' + CETAK),
     id=("Buang yang Kembar", "Baca n bilangan ke dalam array, lalu buang semua bilangan kembar: dari setiap nilai, hanya kemunculan **pertamanya** yang dipertahankan. Urutan bilangan yang tersisa tidak berubah.\n\n"
         "Cetak banyak bilangan yang tersisa, lalu bilangan-bilangan itu dalam satu baris.\n\n"
         "Ini bisa dikerjakan di array yang sama: bagian depan array dipakai untuk menampung bilangan yang dipertahankan. Untuk tiap bilangan, periksa apakah ia sudah ada di bagian depan itu.\n\n"
         "Untuk masukan `7` lalu `3 5 3 2 5 5 8`, keluarannya:\n\n```\n4\n3 5 2 8\n```",
         M_ID, "Baris pertama: banyak bilangan yang tersisa. Baris kedua: bilangan-bilangan itu.", "1 ≤ n ≤ 100; tiap bilangan antara 1 dan 100."),
     en=("Remove the Duplicates", "Read n numbers into an array, then remove all duplicates: of every value only its **first** occurrence is kept. The order of the remaining numbers does not change.\n\n"
         "Print how many numbers remain, then those numbers on one line.\n\n"
         "This can be done in the same array: the front part of the array holds the numbers that are kept. For each number, check whether it is already in that front part.\n\n"
         "For the input `7` then `3 5 3 2 5 5 8`, the output is:\n\n```\n4\n3 5 2 8\n```",
         M_EN, "First line: how many numbers remain. Second line: those numbers.", "1 ≤ n ≤ 100; every number is between 1 and 100."),
     ar=("احذف المكرَّر", "اقرأ n عددًا في مصفوفة ثم احذف كل المكررات: من كل قيمة يُحتفظ بظهورها **الأول** فقط. ترتيب الأعداد الباقية لا يتغير.\n\n"
         "اطبع عدد الأعداد الباقية ثم تلك الأعداد في سطر واحد.\n\n"
         "يمكن فعل ذلك في المصفوفة نفسها: الجزء الأمامي من المصفوفة يحوي الأعداد المحتفَظ بها. لكل عدد تحقق هل هو موجود في ذلك الجزء الأمامي.\n\n"
         "للمدخل `7` ثم `3 5 3 2 5 5 8` يكون المخرج:\n\n```\n4\n3 5 2 8\n```",
         M_AR, "السطر الأول: عدد الأعداد الباقية. السطر الثاني: تلك الأعداد.", "1 ≤ n ≤ 100؛ كل عدد بين 1 و 100."))

soal("frekuensi-huruf", "sedang", "trimmed",
     "p = {0: r.randint(5, 7), 1: r.randint(8, 11), 2: 1, 3: 100}.get(i, r.randint(1, 100))\nabjad = 'abcdefghijklmnopqrstuvwxyz'\nawal = r.randint(0, 20)\npakai = abjad[awal:awal + r.randint(2, 6)] if i % 2 == 0 else abjad\nprint(''.join(r.choice(pakai) for _ in range(p)))\n",
     cpp(r'''    char kata[101];
    cin >> kata;
    int hitung[26] = {0};
    for (int i = 0; kata[i] != '\0'; i++) {
        int nomor = kata[i] - 'a';
        hitung[nomor]++;
    }
    int terbanyak = 0;
    for (int h = 0; h < 26; h++) {
        if (hitung[h] > 0) {
            char huruf = 'a' + h;
            cout << huruf << ": " << hitung[h] << endl;
        }
        if (hitung[h] > hitung[terbanyak]) {
            terbanyak = h;
        }
    }
    char huruf = 'a' + terbanyak;
    cout << "Terbanyak: " << huruf << endl;'''),
     id=("Frekuensi Huruf", "Baca satu kata dari huruf kecil ke dalam array karakter `char kata[101];`. Hitung berapa kali tiap huruf muncul.\n\n"
         "Pakai array penghitung `int hitung[26] = {0};`. Huruf `'a'` dihitung di `hitung[0]`, `'b'` di `hitung[1]`, dan seterusnya: indeks sebuah huruf adalah `huruf - 'a'`.\n\n"
         "Untuk setiap huruf **yang muncul**, menurut urutan abjad, cetak satu baris `huruf: banyak`. Sesudah itu cetak `Terbanyak: h`, dengan h huruf yang paling sering muncul; kalau ada beberapa, pilih yang paling awal menurut abjad.\n\n"
         "Untuk masukan `banana`, keluarannya:\n\n```\na: 3\nb: 1\nn: 2\nTerbanyak: a\n```",
         "Satu kata dari huruf kecil.", "Satu baris `huruf: banyak` untuk tiap huruf yang muncul, lalu satu baris `Terbanyak: h`.", "Panjang kata 1 sampai 100 huruf."),
     en=("Letter Frequency", "Read one word of lowercase letters into an array of characters `char kata[101];`. Count how many times each letter occurs.\n\n"
         "Use an array of counters `int hitung[26] = {0};`. The letter `'a'` is counted in `hitung[0]`, `'b'` in `hitung[1]`, and so on: the index of a letter is `letter - 'a'`.\n\n"
         "For every letter **that occurs**, in alphabetical order, print one line `letter: count`. After that print `Terbanyak: h` (\"most frequent: h\"), where h is the letter that occurs most often; if there are several, choose the earliest in the alphabet.\n\n"
         "For the input `banana`, the output is:\n\n```\na: 3\nb: 1\nn: 2\nTerbanyak: a\n```",
         "One word of lowercase letters.", "One line `letter: count` for every letter that occurs, then one line `Terbanyak: h`.", "The word has 1 to 100 letters."),
     ar=("تكرار الحروف", "اقرأ كلمة واحدة من حروف صغيرة في مصفوفة محارف `char kata[101];`. احسب كم مرة يظهر كل حرف.\n\n"
         "استعمل مصفوفة عدّادات `int hitung[26] = {0};`. الحرف `'a'` يُعدّ في `hitung[0]` و `'b'` في `hitung[1]` وهكذا: فهرس الحرف هو `الحرف - 'a'`.\n\n"
         "لكل حرف **يظهر**، بالترتيب الأبجدي، اطبع سطرًا بالصيغة `الحرف: العدد`. بعد ذلك اطبع `Terbanyak: h` (أي «الأكثر: h») حيث h الحرف الأكثر ظهورًا؛ وإن تعددت الحروف فاختر أسبقها أبجديًا.\n\n"
         "للمدخل `banana` يكون المخرج:\n\n```\na: 3\nb: 1\nn: 2\nTerbanyak: a\n```",
         "كلمة واحدة من حروف صغيرة.", "سطر بالصيغة `الحرف: العدد` لكل حرف يظهر، ثم سطر واحد `Terbanyak: h`.", "طول الكلمة من 1 إلى 100 حرف."))

# ================================= SULIT (4) =================================

soal("saringan-prima", "sulit", "trimmed",
     "print({0: r.randint(10, 30), 1: r.randint(31, 60), 2: 2, 3: 1000, 4: 3, 5: 4}.get(i, r.randint(2, 1000)))\n",
     cpp(r'''    int n;
    cin >> n;
    bool dicoret[1001];
    for (int i = 0; i <= n; i++) {
        dicoret[i] = false;
    }
    for (int i = 2; i * i <= n; i++) {
        if (!dicoret[i]) {
            for (int j = i * i; j <= n; j = j + i) {
                dicoret[j] = true;
            }
        }
    }
    int banyak = 0;
    for (int i = 2; i <= n; i++) {
        if (!dicoret[i]) {
            banyak++;
        }
    }
    cout << banyak << endl;
    bool pertama = true;
    for (int i = 2; i <= n; i++) {
        if (!dicoret[i]) {
            if (!pertama) {
                cout << " ";
            }
            cout << i;
            pertama = false;
        }
    }
    cout << endl;'''),
     id=("Saringan Eratosthenes", "**Saringan Eratosthenes** adalah cara kuno untuk menemukan semua bilangan prima sampai n tanpa satu pun pembagian.\n\n"
         "Tulis semua bilangan dari 2 sampai n. Mulai dari 2: bilangan itu prima, maka coret semua kelipatannya yang lebih besar (4, 6, 8, …). Pindah ke bilangan berikutnya yang belum dicoret, yaitu 3: ia prima, coret kelipatannya (6, 9, 12, …). Ulangi terus. Bilangan yang tidak pernah dicoret adalah bilangan prima.\n\n"
         "Di program, \"daftar bilangan\" itu adalah sebuah array penanda, misalnya `bool dicoret[1001];`, dan indeksnya adalah bilangan itu sendiri.\n\n"
         "Baca n. Cetak banyak bilangan prima yang tidak lebih dari n, lalu bilangan-bilangan prima itu dari kecil ke besar dalam satu baris, dipisah satu spasi.\n\n"
         "Untuk masukan `20`, keluarannya:\n\n```\n8\n2 3 5 7 11 13 17 19\n```",
         "Satu bilangan bulat n.", "Baris pertama: banyak bilangan prima ≤ n. Baris kedua: bilangan-bilangan prima itu.", "2 ≤ n ≤ 1000"),
     en=("Sieve of Eratosthenes", "The **sieve of Eratosthenes** is an ancient way to find all primes up to n without a single division.\n\n"
         "Write down all numbers from 2 to n. Start at 2: it is prime, so cross out all its larger multiples (4, 6, 8, …). Move to the next number not crossed out, which is 3: it is prime, cross out its multiples (6, 9, 12, …). Keep going. The numbers that are never crossed out are the primes.\n\n"
         "In a program that \"list of numbers\" is an array of marks, for example `bool dicoret[1001];` (\"crossed out\"), and the index is the number itself.\n\n"
         "Read n. Print how many primes are not larger than n, then those primes in increasing order on one line, separated by single spaces.\n\n"
         "For the input `20`, the output is:\n\n```\n8\n2 3 5 7 11 13 17 19\n```",
         "One integer n.", "First line: the number of primes ≤ n. Second line: those primes.", "2 ≤ n ≤ 1000"),
     ar=("غربال إراتوستينس", "**غربال إراتوستينس** طريقة قديمة لإيجاد كل الأعداد الأولية حتى n دون أي عملية قسمة.\n\n"
         "اكتب كل الأعداد من 2 إلى n. ابدأ بالعدد 2: هو أولي، فاشطب كل مضاعفاته الأكبر منه (4، 6، 8، …). انتقل إلى العدد التالي غير المشطوب وهو 3: هو أولي، فاشطب مضاعفاته (6، 9، 12، …). واصل هكذا. الأعداد التي لم تُشطب قط هي الأعداد الأولية.\n\n"
         "في البرنامج تكون «قائمة الأعداد» مصفوفة علامات، مثل `bool dicoret[1001];` (أي «مشطوب»)، والفهرس هو العدد نفسه.\n\n"
         "اقرأ n. اطبع عدد الأعداد الأولية التي لا تزيد على n ثم تلك الأعداد تصاعديًا في سطر واحد تفصل بينها مسافة واحدة.\n\n"
         "للمدخل `20` يكون المخرج:\n\n```\n8\n2 3 5 7 11 13 17 19\n```",
         "عدد صحيح واحد n.", "السطر الأول: عدد الأعداد الأولية ≤ n. السطر الثاني: تلك الأعداد.", "2 ≤ n ≤ 1000"))

soal("elemen-mayoritas", "sulit", "trimmed",
     "n = {0: 5, 1: r.randint(6, 9), 2: 1, 3: 1000}.get(i, r.randint(1, 1000))\n"
     "jenis = 0 if i == 2 else i % 3\n"
     "if jenis == 2 and n % 2 == 1:\n    n = n + 1\n"
     "atas = 9 if i < 2 else 10 ** 9\n"
     "x = r.randint(1, atas)\n"
     "c = r.randint(n // 2 + 1, n) if jenis == 0 else n // 2 if jenis == 2 else r.randint(0, n // 2)\n"
     "lain = [r.randint(1, atas) for _ in range(3)]\n"
     "a = [x] * c + [r.choice(lain) for _ in range(n - c)]\n"
     "if i == 1:\n    a = r.sample(range(1, 10), n)\n"
     "r.shuffle(a)\n" + TULIS,
     cpp(r'''    int n;
    int a[1000];
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    bool ada = false;
    int mayoritas = 0;
    for (int i = 0; i < n && !ada; i++) {
        int banyak = 0;
        for (int j = 0; j < n; j++) {
            if (a[j] == a[i]) {
                banyak++;
            }
        }
        if (banyak * 2 > n) {
            ada = true;
            mayoritas = a[i];
        }
    }
    if (ada) {
        cout << mayoritas << endl;
    } else {
        cout << "Tidak ada" << endl;
    }'''),
     id=("Elemen Mayoritas", "Dalam sebuah pemungutan suara, setiap pemilih menuliskan nomor pilihannya. Sebuah nomor disebut **mayoritas** bila ia ditulis oleh **lebih dari setengah** pemilih. Tepat setengah belum cukup.\n\n"
         "Baca n nomor ke dalam array. Cetak nomor mayoritasnya, atau `Tidak ada` bila tidak ada nomor yang mencapai mayoritas.\n\n"
         "Nomor pilihan bisa sangat besar, jadi nomor itu tidak bisa dipakai sebagai indeks array penghitung. Untuk tiap elemen, hitung berapa kali nilainya muncul di seluruh array; dengan n paling banyak 1000, cara ini cukup cepat.\n\n"
         "Contoh: `5` lalu `7 3 7 7 2` → `7` (tiga dari lima); `4` lalu `7 3 7 3` → `Tidak ada` (dua dari empat hanya setengah).",
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Nomor mayoritas, atau `Tidak ada`.", "1 ≤ n ≤ 1000; tiap bilangan antara 1 dan 1000000000."),
     en=("Majority Element", "In a vote, every voter writes down the number of their choice. A number is the **majority** when it is written by **more than half** of the voters. Exactly half is not enough.\n\n"
         "Read n numbers into an array. Print the majority number, or `Tidak ada` (\"there is none\") when no number reaches a majority.\n\n"
         "The numbers can be very large, so they cannot be used as indexes of a counter array. For each element, count how many times its value occurs in the whole array; with n at most 1000 this is fast enough.\n\n"
         "Examples: `5` then `7 3 7 7 2` → `7` (three of five); `4` then `7 3 7 3` → `Tidak ada` (two of four is only half).",
         "First line: n. Second line: n integers.", "The majority number, or `Tidak ada`.", "1 ≤ n ≤ 1000; every number is between 1 and 1000000000."),
     ar=("عنصر الأغلبية", "في تصويت يكتب كل ناخب رقم اختياره. يسمى الرقم **أغلبية** إذا كتبه **أكثر من نصف** الناخبين. النصف بالضبط لا يكفي.\n\n"
         "اقرأ n رقمًا في مصفوفة. اطبع رقم الأغلبية، أو `Tidak ada` (أي «لا يوجد») إذا لم يبلغ أي رقم الأغلبية.\n\n"
         "قد تكون الأرقام كبيرة جدًا فلا يمكن استعمالها فهارس لمصفوفة عدّادات. لكل عنصر احسب كم مرة تظهر قيمته في المصفوفة كلها؛ وما دام n لا يتجاوز 1000 فهذه الطريقة سريعة كفاية.\n\n"
         "أمثلة: `5` ثم `7 3 7 7 2` ← `7` (ثلاثة من خمسة)؛ `4` ثم `7 3 7 3` ← `Tidak ada` (اثنان من أربعة نصف فقط).",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "رقم الأغلبية، أو `Tidak ada`.", "1 ≤ n ≤ 1000؛ كل عدد بين 1 و 1000000000."))

soal("jumlah-bilangan-besar", "sulit", "trimmed",
     "def acak(p):\n    return str(r.randint(1, 9)) + ''.join(str(r.randint(0, 9)) for _ in range(p - 1))\n"
     "if i == 0:\n    x, y = acak(r.randint(3, 4)), acak(r.randint(3, 4))\n"
     "elif i == 1:\n    x, y = acak(r.randint(6, 8)), acak(r.randint(2, 4))\n"
     "elif i == 2:\n    x, y = '0', '0'\n"
     "elif i == 3:\n    x, y = '9' * 100, str(r.randint(1, 9))\n"
     "elif i == 4:\n    x, y = acak(100), acak(100)\n"
     "elif i == 5:\n    x, y = '0', acak(r.randint(1, 100))\n"
     "elif i == 6:\n    p = r.randint(20, 60)\n    x = acak(p)\n    y = ''.join(str(9 - int(h)) for h in x[:-1]) + str(10 - int(x[-1]) if x[-1] != '0' else 5)\n    y = y.lstrip('0') or '0'\n"
     "else:\n    x, y = acak(r.randint(1, 100)), acak(r.randint(1, 100))\n"
     "print(x)\nprint(y)\n",
     cpp(r'''    string x, y;
    cin >> x >> y;
    int a[101] = {0};
    int b[101] = {0};
    int c[101] = {0};
    int px = x.size();
    int py = y.size();
    for (int i = 0; i < px; i++) {
        a[i] = x[px - 1 - i] - '0';
    }
    for (int i = 0; i < py; i++) {
        b[i] = y[py - 1 - i] - '0';
    }
    int panjang = px;
    if (py > panjang) {
        panjang = py;
    }
    int simpan = 0;
    for (int i = 0; i < panjang; i++) {
        int t = a[i] + b[i] + simpan;
        c[i] = t % 10;
        simpan = t / 10;
    }
    if (simpan > 0) {
        c[panjang] = simpan;
        panjang++;
    }
    for (int i = panjang - 1; i >= 0; i--) {
        cout << c[i];
    }
    cout << endl;''', "string"),
     id=("Penjumlahan Bilangan Besar", "Tipe `int` hanya muat sampai sekitar dua miliar, dan `long long` sampai 19 digit. Bilangan yang lebih panjang harus disimpan **digit demi digit** dalam array, lalu dijumlahkan seperti di buku tulis: dari digit satuan ke kiri, dengan angka simpanan.\n\n"
         "Baca dua bilangan bulat tak negatif, masing-masing paling banyak 100 digit, dan cetak jumlahnya.\n\n"
         "Saran: baca tiap bilangan sebagai `string`, lalu pindahkan digit-digitnya ke array `int` **dalam urutan terbalik**, sehingga digit satuan ada di indeks 0, puluhan di indeks 1, dan seterusnya. Dengan begitu digit yang senilai berada di indeks yang sama. Jumlahkan per indeks: digit hasil adalah sisa bagi 10, dan simpanannya hasil bagi 10. Hasilnya bisa satu digit lebih panjang.\n\n"
         "Contoh: `999` dan `1` → `1000`; `123456789012345678901234567890` dan `987654321098765432109876543210` → `1111111110111111111011111111100`.",
         "Dua baris, masing-masing satu bilangan bulat tak negatif tanpa nol di depan (kecuali bilangan 0 itu sendiri).", "Satu baris: jumlah kedua bilangan, tanpa nol di depan.", "Tiap bilangan terdiri atas 1 sampai 100 digit."),
     en=("Adding Big Numbers", "The type `int` holds only up to about two billion, and `long long` up to 19 digits. Longer numbers have to be stored **digit by digit** in an array and added as on paper: from the units digit to the left, with a carry.\n\n"
         "Read two non-negative integers, each of at most 100 digits, and print their sum.\n\n"
         "Suggestion: read each number as a `string`, then move its digits into an `int` array **in reverse order**, so that the units digit is at index 0, the tens at index 1, and so on. That way digits of the same weight are at the same index. Add index by index: the result digit is the remainder modulo 10, and the carry is the quotient by 10. The result can be one digit longer.\n\n"
         "Examples: `999` and `1` → `1000`; `123456789012345678901234567890` and `987654321098765432109876543210` → `1111111110111111111011111111100`.",
         "Two lines, each with one non-negative integer without leading zeros (except the number 0 itself).", "One line: the sum of the two numbers, without leading zeros.", "Each number has 1 to 100 digits."),
     ar=("جمع الأعداد الكبيرة", "النوع `int` لا يسع إلا نحو ملياريْن، و `long long` حتى 19 رقمًا. الأعداد الأطول يجب تخزينها **رقمًا رقمًا** في مصفوفة ثم جمعها كما على الورق: من خانة الآحاد نحو اليسار مع رقم محمول.\n\n"
         "اقرأ عددين صحيحين غير سالبين، كل منهما 100 رقم على الأكثر، واطبع مجموعهما.\n\n"
         "اقتراح: اقرأ كل عدد على أنه `string` ثم انقل أرقامه إلى مصفوفة `int` **بترتيب معكوس**، فتكون خانة الآحاد في الفهرس 0 والعشرات في الفهرس 1 وهكذا. بذلك تقع الأرقام المتساوية المنزلة في الفهرس نفسه. اجمع فهرسًا فهرسًا: رقم الناتج هو باقي القسمة على 10 والمحمول هو خارج القسمة على 10. قد يزيد الناتج رقمًا واحدًا في الطول.\n\n"
         "أمثلة: `999` و `1` ← `1000`؛ `123456789012345678901234567890` و `987654321098765432109876543210` ← `1111111110111111111011111111100`.",
         "سطران، في كل منهما عدد صحيح غير سالب بلا أصفار في أوله (إلا العدد 0 نفسه).", "سطر واحد: مجموع العددين بلا أصفار في أوله.", "كل عدد مؤلف من 1 إلى 100 رقم."))

soal("median-dan-modus", "sulit", "trimmed",
     "n = {0: r.randint(4, 5), 1: r.randint(6, 8), 2: 1, 3: 100, 4: 2}.get(i, r.randint(1, 100))\natas = 9 if i % 2 == 0 else 100\na = [r.randint(0, atas) for _ in range(n)]\nif i == 5:\n    a = [a[0]] * n\n" + TULIS,
     program(r'''
void urutkan(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int kecil = i;
        for (int j = i + 1; j < n; j++) {
            if (a[j] < a[kecil]) {
                kecil = j;
            }
        }
        int sementara = a[i];
        a[i] = a[kecil];
        a[kecil] = sementara;
    }
}''', BACA + r'''    urutkan(a, n);
''' + CETAK + r'''
    int duaKali;
    if (n % 2 == 1) {
        duaKali = 2 * a[n / 2];
    } else {
        duaKali = a[n / 2 - 1] + a[n / 2];
    }
    cout << "Median: " << duaKali / 2 << "." << (duaKali % 2) * 5 << endl;
    int modus = a[0];
    int terbanyak = 0;
    int mulai = 0;
    for (int i = 1; i <= n; i++) {
        if (i == n || a[i] != a[i - 1]) {
            if (i - mulai > terbanyak) {
                terbanyak = i - mulai;
                modus = a[mulai];
            }
            mulai = i;
        }
    }
    cout << "Modus: " << modus << endl;
    cout << "Jangkauan: " << a[n - 1] - a[0] << endl;'''),
     id=("Median, Modus, dan Jangkauan", "Tiga ukuran statistik menjadi mudah dihitung setelah data **diurutkan**:\n\n"
         "- **Median**: nilai tengah. Kalau banyak data ganjil, median adalah data yang tepat di tengah. Kalau genap, median adalah rata-rata dua data di tengah.\n"
         "- **Modus**: nilai yang paling sering muncul. Kalau ada beberapa, ambil yang terkecil.\n"
         "- **Jangkauan**: data terbesar dikurangi data terkecil.\n\n"
         "Baca n bilangan ke dalam array dan urutkan dari kecil ke besar dengan algoritma pengurutan yang kamu tulis sendiri, di dalam fungsi `void urutkan(int a[], int n)`. Lalu cetak empat baris: data terurut (dipisah satu spasi), `Median: m`, `Modus: d`, dan `Jangkauan: j`.\n\n"
         "Median dicetak dengan **tepat satu angka di belakang koma**; angka itu selalu 0 atau 5.\n\n"
         "Untuk masukan `6` lalu `7 3 9 3 5 8`, keluarannya:\n\n```\n3 3 5 7 8 9\nMedian: 6.0\nModus: 3\nJangkauan: 6\n```\n\n"
         "Untuk masukan `4` lalu `8 1 2 5`, keluarannya:\n\n```\n1 2 5 8\nMedian: 3.5\nModus: 1\nJangkauan: 7\n```",
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Empat baris: data terurut, `Median: m`, `Modus: d`, `Jangkauan: j`.", "1 ≤ n ≤ 100; tiap bilangan antara 0 dan 100."),
     en=("Median, Mode and Range", "Three statistical measures become easy to compute once the data are **sorted**:\n\n"
         "- **Median**: the middle value. If the number of data is odd, the median is the datum exactly in the middle. If it is even, the median is the average of the two middle data.\n"
         "- **Mode** (`Modus`): the value that occurs most often. If there are several, take the smallest.\n"
         "- **Range** (`Jangkauan`): the largest datum minus the smallest.\n\n"
         "Read n numbers into an array and sort them in increasing order with a sorting algorithm you write yourself, inside a function `void urutkan(int a[], int n)`. Then print four lines: the sorted data (separated by single spaces), `Median: m`, `Modus: d`, and `Jangkauan: j`.\n\n"
         "The median is printed with **exactly one digit after the decimal point**; that digit is always 0 or 5.\n\n"
         "For the input `6` then `7 3 9 3 5 8`, the output is:\n\n```\n3 3 5 7 8 9\nMedian: 6.0\nModus: 3\nJangkauan: 6\n```\n\n"
         "For the input `4` then `8 1 2 5`, the output is:\n\n```\n1 2 5 8\nMedian: 3.5\nModus: 1\nJangkauan: 7\n```",
         "First line: n. Second line: n integers.", "Four lines: the sorted data, `Median: m`, `Modus: d`, `Jangkauan: j`.", "1 ≤ n ≤ 100; every number is between 0 and 100."),
     ar=("الوسيط والمنوال والمدى", "ثلاثة مقاييس إحصائية يسهل حسابها بعد **ترتيب** البيانات:\n\n"
         "- **الوسيط** (`Median`): القيمة الوسطى. إذا كان عدد البيانات فرديًا فالوسيط هو القيمة التي في المنتصف تمامًا. وإذا كان زوجيًا فالوسيط متوسط القيمتين الوسطيين.\n"
         "- **المنوال** (`Modus`): القيمة الأكثر تكرارًا. إذا تعددت فخذ أصغرها.\n"
         "- **المدى** (`Jangkauan`): أكبر قيمة ناقص أصغر قيمة.\n\n"
         "اقرأ n عددًا في مصفوفة ورتّبها تصاعديًا بخوارزمية ترتيب تكتبها بنفسك داخل الدالة `void urutkan(int a[], int n)`. ثم اطبع أربعة أسطر: البيانات مرتبة (تفصل بينها مسافة واحدة)، ثم `Median: m` ثم `Modus: d` ثم `Jangkauan: j`.\n\n"
         "يُطبع الوسيط **برقم واحد بالضبط بعد الفاصلة العشرية**؛ وهذا الرقم دائمًا 0 أو 5.\n\n"
         "للمدخل `6` ثم `7 3 9 3 5 8` يكون المخرج:\n\n```\n3 3 5 7 8 9\nMedian: 6.0\nModus: 3\nJangkauan: 6\n```\n\n"
         "للمدخل `4` ثم `8 1 2 5` يكون المخرج:\n\n```\n1 2 5 8\nMedian: 3.5\nModus: 1\nJangkauan: 7\n```",
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "أربعة أسطر: البيانات مرتبة، ثم `Median: m` ثم `Modus: d` ثم `Jangkauan: j`.", "1 ≤ n ≤ 100؛ كل عدد بين 0 و 100."))

tulis(__file__, "DDP101", 9, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
