#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-11.json.

DDP101 pertemuan 11 — Pointer dan Memori Dinamis. Konsep yang diizinkan:
konsep pertemuan 1–10 ditambah POINTER dan MEMORI_DINAMIS. Tanpa struct (jadi
belum ada linked list: simpul butuh struct), tanpa class, berkas, exception,
variabel referensi, `nullptr` / `auto` (MODERN_CPP), kontainer STL, smart
pointer. 32 soal: 8 / 8 / 6 / 6 / 4.

Silabus pertemuan 11: konsep pointer dan alamat, deklarasi dan inisialisasi,
aritmetika pointer, pointer dan array, new / delete, memory leak dan debugging
pointer; contoh: manipulasi data lewat pointer, dynamic array, linked list.

Tidak dibuatkan soal:
- linked list sederhana — simpulnya butuh STRUCT (pertemuan 12);
- memory leak, dangling pointer, debugging pointer — tidak tampak di keluaran
  (penilai hanya membandingkan keluaran); pernyataan soal tetap meminta setiap
  `new` dipasangkan dengan `delete`-nya;
- mencetak alamat — nilainya berbeda tiap kali program dijalankan;
- `const` yang hanya tampak sebagai "tidak bisa dikompilasi" — `const char *`
  dipakai dan dijelaskan di soal teks, tetapi tidak bisa dinilai.

Setiap soal mensyaratkan POINTER (W_P), MEMORI_DINAMIS (W_M), atau keduanya
(W_PM) di kode mahasiswa (keputusan pemilik): keluaran benar tanpa itu
mendapat CONCEPT_NOT_MET. Catatan: `*p` / `&x` yang hanya dipakai untuk
parameter pointer fungsi sendiri dihitung PARAMETER_REF, bukan POINTER; karena
itu setiap solusi referensi soal POINTER punya variabel pointer lokal, dan
pernyataan soal memintanya.

    python3 docs/soal/buat-ddp101-pertemuan-11.py
"""
from bangun import cpp, program, soal, tulis

P = ("POINTER",)
M = ("MEMORI_DINAMIS",)
PM = ("POINTER", "MEMORI_DINAMIS")

P_ID = "\n\n**Kode harus memakai pointer** (variabel pointer seperti `int *p`): keluaran yang benar tanpa pointer hanya mendapat setengah nilai."
P_EN = "\n\n**The code must use pointers** (a pointer variable such as `int *p`): correct output without pointers gets only half the marks."
P_AR = "\n\n**يجب أن يستعمل الكود المؤشرات** (متغير مؤشر مثل `int *p`): المخرج الصحيح بلا مؤشرات ينال نصف الدرجة فقط."
M_ID = "\n\n**Kode harus memakai `new` dan `delete`**: keluaran yang benar tanpa alokasi dinamis hanya mendapat setengah nilai."
M_EN = "\n\n**The code must use `new` and `delete`**: correct output without dynamic allocation gets only half the marks."
M_AR = "\n\n**يجب أن يستعمل الكود `new` و `delete`**: المخرج الصحيح بلا حجز ديناميكي ينال نصف الدرجة فقط."
PM_ID = "\n\n**Kode harus memakai pointer serta `new` dan `delete`**: keluaran yang benar tanpa keduanya hanya mendapat setengah nilai."
PM_EN = "\n\n**The code must use pointers as well as `new` and `delete`**: correct output without both gets only half the marks."
PM_AR = "\n\n**يجب أن يستعمل الكود المؤشرات و `new` و `delete`**: المخرج الصحيح بدونها ينال نصف الدرجة فقط."

KATA = ("KATA = ['belajar', 'program', 'kampus', 'buku', 'meja', 'layar', 'kode', 'data', 'angka', 'huruf', 'kelas', 'tugas', "
        "'matematika', 'katak', 'malam', 'pointer', 'memori', 'alamat']\n")
# Dua tes contoh (INDEX 0 dan 1) mengambil kata bernomor genap dan ganjil, jadi pasti berbeda.
PILIH_KATA = "KATA[r.randrange(len(KATA) // 2) * 2 + i % 2]"
HURUF = "''.join(r.choice('abcdefghijklmnopqrstuvwxyz') for _ in range({}))"


def dua(a, m, b):
    """Dua tes contoh (INDEX 0 dan 1) diambil dari dua belahan rentang yang berbeda."""
    return f"(r.randint({a}, {m}) if i % 2 == 0 else r.randint({m + 1}, {b}))"


def deret(n, a, b):
    """Potongan generator: cetak n, lalu n bilangan acak di antara a dan b."""
    return f"n = {n}\nprint(n)\nprint(*[r.randint({a}, {b}) for _ in range(n)])\n"


# ============================== MUDAH SEKALI (8) ==============================

soal("ubah-lewat-pointer", "mudah_sekali", "trimmed", "print(r.randint(-100, 100), r.randint(1, 50))\n",
     cpp(r'''    int a, k;
    cin >> a >> k;
    int *p = &a;
    *p = *p + k;
    *p = *p * 2;
    cout << a << endl;'''), wajib=P,
     id=("Mengubah lewat Pointer", "Pointer adalah variabel yang menyimpan **alamat** variabel lain. `int *p = &a;` membuat `p` menunjuk ke `a`, dan `*p` berarti \"variabel yang ditunjuk `p`\", yaitu `a` itu sendiri.\n\n"
         "Baca a dan k. Buat pointer `p` yang menunjuk ke `a`. Lalu, **hanya lewat `*p`** (tanpa menulis `a`), tambahkan k ke a dan kalikan hasilnya dengan 2. Terakhir cetak `a`.\n\nUntuk `5 3` keluarannya 16." + P_ID,
         "Satu baris berisi a dan k.", "Satu bilangan bulat: nilai a sesudah diubah.", "−100 ≤ a ≤ 100; 1 ≤ k ≤ 50"),
     en=("Changing through a Pointer", "A pointer is a variable that stores the **address** of another variable. `int *p = &a;` makes `p` point to `a`, and `*p` means \"the variable `p` points to\", which is `a` itself.\n\n"
         "Read a and k. Make a pointer `p` that points to `a`. Then, **only through `*p`** (without writing `a`), add k to a and multiply the result by 2. Finally print `a`.\n\nFor `5 3` the output is 16." + P_EN,
         "One line with a and k.", "One integer: the value of a after the changes.", "−100 ≤ a ≤ 100; 1 ≤ k ≤ 50"),
     ar=("التغيير عبر مؤشر", "المؤشر متغير يخزّن **عنوان** متغير آخر. التعليمة `int *p = &a;` تجعل `p` يشير إلى `a`، و `*p` تعني «المتغير الذي يشير إليه `p`» أي `a` نفسه.\n\n"
         "اقرأ a و k. أنشئ مؤشرًا `p` يشير إلى `a`. ثم، **عبر `*p` فقط** (دون كتابة `a`)، أضف k إلى a واضرب الناتج في 2. وأخيرًا اطبع `a`.\n\nعند `5 3` يكون المخرج 16." + P_AR,
         "سطر واحد فيه a و k.", "عدد صحيح واحد: قيمة a بعد التغيير.", "−100 ≤ a ≤ 100؛ 1 ≤ k ≤ 50"))

soal("dua-pointer-satu-variabel", "mudah_sekali", "trimmed", "print(r.randint(-50, 50), r.randint(1, 20), r.randint(2, 5))\n",
     cpp(r'''    int x, a, b;
    cin >> x >> a >> b;
    int *p = &x;
    int *q = &x;
    *p = *p + a;
    *q = *q * b;
    cout << x << " " << *p << " " << *q << endl;'''), wajib=P,
     id=("Dua Pointer, Satu Variabel", "Dua pointer boleh menunjuk ke variabel yang **sama**. Perubahan lewat salah satunya terlihat lewat yang lain, sebab variabelnya hanya satu.\n\n"
         "Baca x, a, dan b. Buat dua pointer `p` dan `q` yang keduanya menunjuk ke `x`. Tambahkan a lewat `*p`, lalu kalikan dengan b lewat `*q`. Cetak `x`, `*p`, dan `*q` dalam satu baris.\n\nUntuk `4 3 2` keluarannya `14 14 14`." + P_ID,
         "Satu baris berisi x, a, dan b.", "Satu baris: x, *p, dan *q, dipisah satu spasi.", "−50 ≤ x ≤ 50; 1 ≤ a ≤ 20; 2 ≤ b ≤ 5"),
     en=("Two Pointers, One Variable", "Two pointers may point to the **same** variable. A change made through one of them is seen through the other, because there is only one variable.\n\n"
         "Read x, a and b. Make two pointers `p` and `q` that both point to `x`. Add a through `*p`, then multiply by b through `*q`. Print `x`, `*p` and `*q` on one line.\n\nFor `4 3 2` the output is `14 14 14`." + P_EN,
         "One line with x, a and b.", "One line: x, *p and *q, separated by single spaces.", "−50 ≤ x ≤ 50; 1 ≤ a ≤ 20; 2 ≤ b ≤ 5"),
     ar=("مؤشران ومتغير واحد", "يجوز أن يشير مؤشران إلى المتغير **نفسه**. التغيير عبر أحدهما يظهر عبر الآخر، لأن المتغير واحد.\n\n"
         "اقرأ x و a و b. أنشئ مؤشرين `p` و `q` يشيران كلاهما إلى `x`. أضف a عبر `*p` ثم اضرب في b عبر `*q`. اطبع `x` و `*p` و `*q` في سطر واحد.\n\nعند `4 3 2` يكون المخرج `14 14 14`." + P_AR,
         "سطر واحد فيه x و a و b.", "سطر واحد: x و *p و *q تفصل بينها مسافة واحدة.", "−50 ≤ x ≤ 50؛ 1 ≤ a ≤ 20؛ 2 ≤ b ≤ 5"))

soal("pointer-pindah-sasaran", "mudah_sekali", "trimmed", "print(r.randint(-100, 100), r.randint(-100, 100), r.randint(1, 50))\n",
     cpp(r'''    int a, b, k;
    cin >> a >> b >> k;
    int *p = &a;
    *p = *p + k;
    p = &b;
    *p = *p - k;
    cout << a << " " << b << endl;'''), wajib=P,
     id=("Pointer Pindah Sasaran", "Sebuah pointer bisa **dipindahkan** agar menunjuk ke variabel lain: `p = &b;`. Perhatikan bedanya: `p = …` mengubah ke mana pointer menunjuk, sedangkan `*p = …` mengubah variabel yang ditunjuk.\n\n"
         "Baca a, b, dan k. Pakai **satu** pointer `p`: arahkan ke `a` dan tambahkan k lewat `*p`; lalu arahkan ke `b` dan kurangi k lewat `*p`. Cetak a dan b.\n\nUntuk `10 20 3` keluarannya `13 17`." + P_ID,
         "Satu baris berisi a, b, dan k.", "Satu baris: a dan b sesudah diubah.", "−100 ≤ a, b ≤ 100; 1 ≤ k ≤ 50"),
     en=("A Pointer Changes Its Target", "A pointer can be **moved** to point to another variable: `p = &b;`. Mind the difference: `p = …` changes where the pointer points, while `*p = …` changes the variable it points to.\n\n"
         "Read a, b and k. Use **one** pointer `p`: point it to `a` and add k through `*p`; then point it to `b` and subtract k through `*p`. Print a and b.\n\nFor `10 20 3` the output is `13 17`." + P_EN,
         "One line with a, b and k.", "One line: a and b after the changes.", "−100 ≤ a, b ≤ 100; 1 ≤ k ≤ 50"),
     ar=("مؤشر يغيّر هدفه", "يمكن **نقل** المؤشر ليشير إلى متغير آخر: `p = &b;`. انتبه إلى الفرق: `p = …` تغيّر الموضع الذي يشير إليه المؤشر، أما `*p = …` فتغيّر المتغير المشار إليه.\n\n"
         "اقرأ a و b و k. استعمل مؤشرًا **واحدًا** `p`: وجّهه إلى `a` وأضف k عبر `*p`؛ ثم وجّهه إلى `b` واطرح k عبر `*p`. اطبع a و b.\n\nعند `10 20 3` يكون المخرج `13 17`." + P_AR,
         "سطر واحد فيه a و b و k.", "سطر واحد: a و b بعد التغيير.", "−100 ≤ a, b ≤ 100؛ 1 ≤ k ≤ 50"))

soal("tukar-lewat-pointer", "mudah_sekali", "trimmed", "a, b = r.randint(-1000, 1000), r.randint(-1000, 1000)\nif i == 2:\n    b = a\nprint(a, b)\n",
     program(r'''
void tukar(int *x, int *y) {
    int sementara = *x;
    *x = *y;
    *y = sementara;
}''', r'''    int a, b;
    cin >> a >> b;
    int *pa = &a;
    int *pb = &b;
    tukar(pa, pb);
    cout << a << " " << b << endl;'''), wajib=P,
     id=("Tukar lewat Pointer", "Fungsi biasa hanya menerima **salinan** nilai, jadi tidak bisa menukar dua variabel milik pemanggilnya. Bila yang dikirim adalah alamatnya, fungsi bisa mengubah variabel aslinya.\n\n"
         "Tulis fungsi `void tukar(int *x, int *y)` yang menukar isi dua variabel yang ditunjuk. Di `main`, baca a dan b, buat dua pointer `int *pa = &a;` dan `int *pb = &b;`, panggil `tukar(pa, pb)`, lalu cetak a dan b.\n\nUntuk `3 8` keluarannya `8 3`." + P_ID,
         "Satu baris berisi a dan b.", "Satu baris: a dan b sesudah ditukar.", "−1000 ≤ a, b ≤ 1000"),
     en=("Swapping through Pointers", "An ordinary function receives only **copies** of values, so it cannot swap two variables of its caller. When their addresses are passed instead, the function can change the original variables.\n\n"
         "Write a function `void tukar(int *x, int *y)` (tukar = swap) that swaps the contents of the two variables pointed to. In `main`, read a and b, make two pointers `int *pa = &a;` and `int *pb = &b;`, call `tukar(pa, pb)`, then print a and b.\n\nFor `3 8` the output is `8 3`." + P_EN,
         "One line with a and b.", "One line: a and b after the swap.", "−1000 ≤ a, b ≤ 1000"),
     ar=("التبديل عبر المؤشرات", "الدالة العادية تستقبل **نسخًا** من القيم فقط، فلا تستطيع تبديل متغيرين عند من استدعاها. أما إذا أُرسل عنواناهما فتستطيع الدالة تغيير المتغيرين الأصليين.\n\n"
         "اكتب الدالة `void tukar(int *x, int *y)` (tukar = بدّل) التي تبدّل محتوى المتغيرين المشار إليهما. في `main` اقرأ a و b، وأنشئ مؤشرين `int *pa = &a;` و `int *pb = &b;`، واستدعِ `tukar(pa, pb)` ثم اطبع a و b.\n\nعند `3 8` يكون المخرج `8 3`." + P_AR,
         "سطر واحد فيه a و b.", "سطر واحد: a و b بعد التبديل.", "−1000 ≤ a, b ≤ 1000"))

soal("dua-nilai-dinamis", "mudah_sekali", "trimmed", "print(r.randint(-100, 100), r.randint(-100, 100))\n",
     cpp(r'''    int *a = new int;
    int *b = new int;
    cin >> *a >> *b;
    cout << *a + *b << " " << *a * *b << endl;
    delete a;
    delete b;'''), wajib=M,
     id=("Dua Nilai di Memori Dinamis", "`new int` meminta tempat untuk satu `int` saat program berjalan dan mengembalikan alamatnya. Tempat itu tidak punya nama; satu-satunya jalan ke sana adalah pointer yang menyimpan alamatnya. Setelah tidak dipakai, tempat itu dikembalikan dengan `delete`.\n\n"
         "Buat dua `int` dengan `new` (tanpa variabel `int` biasa), baca dua bilangan ke dalamnya, lalu cetak jumlah dan hasil kalinya. Jangan lupa `delete` keduanya.\n\nUntuk `6 7` keluarannya `13 42`." + M_ID,
         "Satu baris berisi dua bilangan bulat.", "Satu baris: jumlah dan hasil kali kedua bilangan.", "Tiap bilangan antara −100 dan 100."),
     en=("Two Values in Dynamic Memory", "`new int` asks for room for one `int` while the program runs and returns its address. That room has no name; the only way to it is the pointer that keeps its address. When it is no longer needed, the room is given back with `delete`.\n\n"
         "Create two `int`s with `new` (no ordinary `int` variables), read two numbers into them, then print their sum and their product. Do not forget to `delete` both.\n\nFor `6 7` the output is `13 42`." + M_EN,
         "One line with two integers.", "One line: the sum and the product of the two numbers.", "Each number is between −100 and 100."),
     ar=("قيمتان في الذاكرة الديناميكية", "التعبير `new int` يطلب مكانًا لعدد `int` واحد أثناء تشغيل البرنامج ويُرجع عنوانه. هذا المكان بلا اسم؛ والطريق الوحيد إليه هو المؤشر الذي يحفظ عنوانه. وبعد الانتهاء منه يُعاد المكان بالتعليمة `delete`.\n\n"
         "أنشئ عددين `int` باستعمال `new` (دون متغيرات `int` عادية)، واقرأ فيهما عددين، ثم اطبع مجموعهما وحاصل ضربهما. لا تنسَ `delete` لكليهما.\n\nعند `6 7` يكون المخرج `13 42`." + M_AR,
         "سطر واحد فيه عددان صحيحان.", "سطر واحد: مجموع العددين وحاصل ضربهما.", "كل عدد بين −100 و 100."))

soal("balik-urutan-dinamis", "mudah_sekali", "trimmed", deret("{2: 1, 3: 20}.get(i, " + dua(2, 5, 9) + ")", -99, 99),
     cpp(r'''    int n;
    cin >> n;
    int *a = new int[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    for (int i = n - 1; i >= 0; i--) {
        cout << a[i];
        if (i > 0) {
            cout << " ";
        }
    }
    cout << endl;
    delete[] a;'''), wajib=M,
     id=("Array Seukuran Masukan", "Ukuran array biasa harus sudah diketahui saat program ditulis. Dengan `new int[n]`, array dibuat **saat program berjalan**, tepat sebesar n yang baru saja dibaca. Hasilnya adalah pointer ke elemen pertama, dan elemennya tetap dipakai sebagai `a[i]`. Array seperti ini dikembalikan dengan `delete[]`.\n\n"
         "Baca n, buat array dinamis berisi n bilangan, baca isinya, lalu cetak dalam urutan terbalik.\n\nUntuk n = 4 dan isi `3 1 4 2` keluarannya `2 4 1 3`." + M_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Satu baris: n bilangan itu dari yang terakhir ke yang pertama.", "1 ≤ n ≤ 20; tiap bilangan antara −99 dan 99"),
     en=("An Array as Large as the Input", "The size of an ordinary array must be known when the program is written. With `new int[n]` the array is created **while the program runs**, exactly as large as the n just read. The result is a pointer to the first element, and the elements are still used as `a[i]`. Such an array is given back with `delete[]`.\n\n"
         "Read n, create a dynamic array of n numbers, read its contents, then print them in reverse order.\n\nFor n = 4 and the contents `3 1 4 2` the output is `2 4 1 3`." + M_EN,
         "First line: n. Second line: n integers.", "One line: the n numbers from the last to the first.", "1 ≤ n ≤ 20; each number is between −99 and 99"),
     ar=("مصفوفة بحجم المدخل", "حجم المصفوفة العادية يجب أن يكون معروفًا عند كتابة البرنامج. أما `new int[n]` فتنشئ المصفوفة **أثناء تشغيل البرنامج** بحجم n المقروء تمامًا. الناتج مؤشر إلى العنصر الأول، وتُستعمل العناصر كالعادة `a[i]`. وتُعاد مصفوفة كهذه بالتعليمة `delete[]`.\n\n"
         "اقرأ n، وأنشئ مصفوفة ديناميكية من n عددًا، واقرأ محتواها، ثم اطبعها بترتيب معكوس.\n\nعند n = 4 والمحتوى `3 1 4 2` يكون المخرج `2 4 1 3`." + M_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "سطر واحد: الأعداد من الأخير إلى الأول.", "1 ≤ n ≤ 20؛ كل عدد بين −99 و 99"))

soal("jumlah-lewat-pointer", "mudah_sekali", "trimmed", deret("{2: 1, 3: 50}.get(i, " + dua(2, 5, 9) + ")", -100, 100),
     cpp(r'''    int a[50];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    int *p = a;
    int jumlah = 0;
    for (int i = 0; i < n; i++) {
        jumlah = jumlah + *(p + i);
    }
    cout << jumlah << endl;'''), wajib=P,
     id=("Menjumlah dengan *(p + i)", "Nama sebuah array bisa dipakai sebagai pointer ke elemen pertamanya: `int *p = a;`. Maka `p + i` adalah alamat elemen ke-i, dan `*(p + i)` sama persis dengan `a[i]`.\n\n"
         "Baca n bilangan ke dalam array. Buat pointer `p` ke elemen pertama, lalu hitung jumlah semua elemen dengan `*(p + i)`, tanpa kurung siku.\n\nUntuk n = 4 dan isi `3 1 4 2` keluarannya 10." + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Satu bilangan bulat: jumlah semua elemen.", "1 ≤ n ≤ 50; tiap bilangan antara −100 dan 100"),
     en=("Summing with *(p + i)", "The name of an array can be used as a pointer to its first element: `int *p = a;`. Then `p + i` is the address of element i, and `*(p + i)` is exactly the same as `a[i]`.\n\n"
         "Read n numbers into an array. Make a pointer `p` to the first element, then compute the sum of all elements with `*(p + i)`, without square brackets.\n\nFor n = 4 and the contents `3 1 4 2` the output is 10." + P_EN,
         "First line: n. Second line: n integers.", "One integer: the sum of all elements.", "1 ≤ n ≤ 50; each number is between −100 and 100"),
     ar=("الجمع باستعمال *(p + i)", "يمكن استعمال اسم المصفوفة مؤشرًا إلى عنصرها الأول: `int *p = a;`. عندئذ `p + i` هو عنوان العنصر رقم i، و `*(p + i)` يساوي `a[i]` تمامًا.\n\n"
         "اقرأ n عددًا في مصفوفة. أنشئ مؤشرًا `p` إلى العنصر الأول، ثم احسب مجموع كل العناصر باستعمال `*(p + i)` دون أقواس مربعة.\n\nعند n = 4 والمحتوى `3 1 4 2` يكون المخرج 10." + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "عدد صحيح واحد: مجموع كل العناصر.", "1 ≤ n ≤ 50؛ كل عدد بين −100 و 100"))

soal("nolkan-yang-besar", "mudah_sekali", "trimmed", "a, b = r.randint(1, 1000), r.randint(1, 1000)\nif i == 2:\n    b = a\nif i == 3:\n    a, b = max(a, b) + 1, min(a, b)\nprint(a, b)\n",
     cpp(r'''    int a, b;
    cin >> a >> b;
    int *p = &a;
    if (b > a) {
        p = &b;
    }
    *p = 0;
    cout << a << " " << b << endl;'''), wajib=P,
     id=("Nolkan yang Lebih Besar", "Pointer berguna ketika program baru tahu **saat berjalan** variabel mana yang harus diubah.\n\n"
         "Baca a dan b. Arahkan pointer `p` ke variabel yang nilainya lebih besar (ke `a` bila keduanya sama). Lalu jadikan variabel itu nol dengan `*p = 0;` dan cetak a dan b.\n\nUntuk `7 12` keluarannya `7 0`. Untuk `5 5` keluarannya `0 5`." + P_ID,
         "Satu baris berisi a dan b.", "Satu baris: a dan b sesudah salah satunya dinolkan.", "1 ≤ a, b ≤ 1000"),
     en=("Zero the Larger One", "A pointer is useful when the program learns only **while running** which variable has to be changed.\n\n"
         "Read a and b. Point the pointer `p` to the variable with the larger value (to `a` when they are equal). Then make that variable zero with `*p = 0;` and print a and b.\n\nFor `7 12` the output is `7 0`. For `5 5` the output is `0 5`." + P_EN,
         "One line with a and b.", "One line: a and b after one of them was set to zero.", "1 ≤ a, b ≤ 1000"),
     ar=("تصفير الأكبر", "يفيد المؤشر حين لا يعرف البرنامج إلا **أثناء التشغيل** أيَّ متغير يجب تغييره.\n\n"
         "اقرأ a و b. وجّه المؤشر `p` إلى المتغير ذي القيمة الأكبر (إلى `a` عند التساوي). ثم اجعل ذلك المتغير صفرًا بالتعليمة `*p = 0;` واطبع a و b.\n\nعند `7 12` يكون المخرج `7 0`. وعند `5 5` يكون المخرج `0 5`." + P_AR,
         "سطر واحد فيه a و b.", "سطر واحد: a و b بعد تصفير أحدهما.", "1 ≤ a, b ≤ 1000"))

# ================================= MUDAH (8) =================================

soal("jumlah-berjalan", "mudah", "trimmed", deret("{2: 1, 3: 30}.get(i, " + dua(2, 5, 9) + ")", -50, 50),
     cpp(r'''    int a[30];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    for (int *p = a + 1; p < a + n; p++) {
        *p = *p + *(p - 1);
    }
    for (int *p = a; p < a + n; p++) {
        if (p > a) {
            cout << " ";
        }
        cout << *p;
    }
    cout << endl;'''), wajib=P,
     id=("Jumlah Berjalan dengan p++", "Pointer ke elemen array bisa digeser: `p++` membuatnya menunjuk ke elemen berikutnya, dan `*(p - 1)` adalah elemen tepat sebelum yang ditunjuk. Sebuah array bisa dijelajahi tanpa indeks sama sekali:\n\n`for (int *p = a; p < a + n; p++)`\n\n"
         "Baca n bilangan. Ubah array itu **di tempat** sehingga setiap elemen berisi jumlah dirinya dan semua elemen sebelumnya, lalu cetak. Jelajahi array dengan pointer yang digeser, bukan dengan indeks.\n\nUntuk `3 1 4 2` keluarannya `3 4 8 10`." + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Satu baris: n jumlah berjalan.", "1 ≤ n ≤ 30; tiap bilangan antara −50 dan 50"),
     en=("Running Total with p++", "A pointer to an array element can be moved: `p++` makes it point to the next element, and `*(p - 1)` is the element just before the one pointed to. An array can be walked without any index:\n\n`for (int *p = a; p < a + n; p++)`\n\n"
         "Read n numbers. Change the array **in place** so that every element holds the sum of itself and all elements before it, then print it. Walk the array with a moving pointer, not with an index.\n\nFor `3 1 4 2` the output is `3 4 8 10`." + P_EN,
         "First line: n. Second line: n integers.", "One line: the n running totals.", "1 ≤ n ≤ 30; each number is between −50 and 50"),
     ar=("المجموع التراكمي باستعمال p++", "يمكن تحريك المؤشر إلى عنصر في مصفوفة: `p++` تجعله يشير إلى العنصر التالي، و `*(p - 1)` هو العنصر الذي قبل المشار إليه مباشرة. ويمكن المرور على المصفوفة بلا أي فهرس:\n\n`for (int *p = a; p < a + n; p++)`\n\n"
         "اقرأ n عددًا. غيّر المصفوفة **في مكانها** حتى يحوي كل عنصر مجموعه مع كل العناصر التي قبله، ثم اطبعها. مُرَّ على المصفوفة بمؤشر متحرك لا بفهرس.\n\nعند `3 1 4 2` يكون المخرج `3 4 8 10`." + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "سطر واحد: المجاميع التراكمية.", "1 ≤ n ≤ 30؛ كل عدد بين −50 و 50"))

soal("jarak-min-maks", "mudah", "trimmed", deret("{2: 1, 3: 30}.get(i, " + dua(3, 6, 10) + ")", 1, 20),
     cpp(r'''    int a[30];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    int *pmin = a;
    int *pmaks = a;
    for (int *p = a; p < a + n; p++) {
        if (*p < *pmin) {
            pmin = p;
        }
        if (*p > *pmaks) {
            pmaks = p;
        }
    }
    cout << *pmin << " " << *pmaks << " " << pmaks - pmin << endl;'''), wajib=P,
     id=("Jarak Terkecil ke Terbesar", "Dua pointer yang menunjuk ke dalam array yang **sama** boleh dikurangkan. Hasilnya bukan selisih alamat dalam byte, melainkan **banyak elemen** di antara keduanya: bila `p` menunjuk `a[1]` dan `q` menunjuk `a[4]`, maka `q - p` adalah 3 dan `p - q` adalah −3.\n\n"
         "Baca n bilangan. Arahkan `pmin` ke elemen terkecil dan `pmaks` ke elemen terbesar (bila ada yang kembar, ke yang paling kiri). Cetak nilai terkecil, nilai terbesar, dan `pmaks - pmin`.\n\nUntuk `4 9 2 7 9` keluarannya `2 9 -1`: yang terbesar berada satu langkah di kiri yang terkecil." + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Satu baris: nilai terkecil, nilai terbesar, dan pmaks − pmin.", "1 ≤ n ≤ 30; tiap bilangan antara 1 dan 20"),
     en=("Distance from Smallest to Largest", "Two pointers into the **same** array may be subtracted. The result is not the difference of the addresses in bytes but the **number of elements** between them: if `p` points to `a[1]` and `q` to `a[4]`, then `q - p` is 3 and `p - q` is −3.\n\n"
         "Read n numbers. Point `pmin` to the smallest element and `pmaks` to the largest one (the leftmost one when there are equal values). Print the smallest value, the largest value and `pmaks - pmin`.\n\nFor `4 9 2 7 9` the output is `2 9 -1`: the largest is one step to the left of the smallest." + P_EN,
         "First line: n. Second line: n integers.", "One line: the smallest value, the largest value and pmaks − pmin.", "1 ≤ n ≤ 30; each number is between 1 and 20"),
     ar=("المسافة من الأصغر إلى الأكبر", "يجوز طرح مؤشرين يشيران داخل المصفوفة **نفسها**. الناتج ليس فرق العنوانين بالبايت بل **عدد العناصر** بينهما: إذا كان `p` يشير إلى `a[1]` و `q` إلى `a[4]` فإن `q - p` يساوي 3 و `p - q` يساوي −3.\n\n"
         "اقرأ n عددًا. وجّه `pmin` إلى أصغر عنصر و `pmaks` إلى أكبر عنصر (إلى أقصى اليسار عند تساوي القيم). اطبع القيمة الصغرى والقيمة الكبرى و `pmaks - pmin`.\n\nعند `4 9 2 7 9` يكون المخرج `2 9 -1`: الأكبر يقع خطوة واحدة إلى يسار الأصغر." + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "سطر واحد: القيمة الصغرى والقيمة الكبرى و pmaks − pmin.", "1 ≤ n ≤ 30؛ كل عدد بين 1 و 20"))

soal("panjang-teks", "mudah", "trimmed", KATA + "print(" + PILIH_KATA + " if i < 2 else " + HURUF.format("{2: 1, 3: 50}.get(i, r.randint(1, 50))") + ")\n",
     program(r'''
int panjang(const char *s) {
    const char *p = s;
    while (*p != '\0') {
        p++;
    }
    return p - s;
}''', r'''    char kata[51];
    cin >> kata;
    cout << panjang(kata) << endl;'''), wajib=P,
     id=("Panjang Teks", "Teks gaya C disimpan dalam array `char` dan diakhiri karakter khusus `'\\0'`. Itulah cara sebuah fungsi tahu di mana teks berakhir, padahal yang diterimanya hanya pointer ke huruf pertama.\n\n"
         "Tulis sendiri fungsi `int panjang(const char *s)` yang mengembalikan banyak huruf sebelum `'\\0'`: geser sebuah pointer dari `s` sampai bertemu `'\\0'`, lalu kurangkan kedua pointer. Jangan memakai `strlen`. Kata `const` berarti fungsi ini berjanji tidak mengubah teksnya.\n\n"
         "Baca satu kata ke `char kata[51]` dan cetak panjangnya.\n\nUntuk `kampus` keluarannya 6." + P_ID,
         "Satu kata dari huruf kecil.", "Satu bilangan bulat: panjang kata itu.", "Panjang kata 1 sampai 50 huruf."),
     en=("Length of a Text", "A C-style text is stored in a `char` array and ends with the special character `'\\0'`. That is how a function knows where the text ends although all it receives is a pointer to the first letter.\n\n"
         "Write your own function `int panjang(const char *s)` (panjang = length) that returns the number of letters before `'\\0'`: move a pointer from `s` until it meets `'\\0'`, then subtract the two pointers. Do not use `strlen`. The word `const` means the function promises not to change the text.\n\n"
         "Read one word into `char kata[51]` and print its length.\n\nFor `kampus` the output is 6." + P_EN,
         "One word of lowercase letters.", "One integer: the length of the word.", "The word has 1 to 50 letters."),
     ar=("طول النص", "يُخزَّن النص على طريقة C في مصفوفة `char` وينتهي بالمحرف الخاص `'\\0'`. بهذا تعرف الدالة أين ينتهي النص مع أنها لا تستقبل إلا مؤشرًا إلى الحرف الأول.\n\n"
         "اكتب بنفسك الدالة `int panjang(const char *s)` (panjang = الطول) التي تُرجع عدد الحروف قبل `'\\0'`: حرّك مؤشرًا من `s` حتى يبلغ `'\\0'` ثم اطرح المؤشرين. لا تستعمل `strlen`. الكلمة `const` تعني أن الدالة تتعهد بألّا تغيّر النص.\n\n"
         "اقرأ كلمة واحدة في `char kata[51]` واطبع طولها.\n\nللكلمة `kampus` يكون المخرج 6." + P_AR,
         "كلمة واحدة من حروف صغيرة.", "عدد صحيح واحد: طول الكلمة.", "طول الكلمة من 1 إلى 50 حرفًا."))

soal("pointer-ke-pointer", "mudah", "trimmed", "print(r.randint(-50, 50), r.randint(-50, 50), r.randint(2, 9))\n",
     cpp(r'''    int a, b, k;
    cin >> a >> b >> k;
    int *p = &a;
    int **pp = &p;
    **pp = **pp + k;
    *pp = &b;
    *p = *p * k;
    cout << a << " " << b << endl;'''), wajib=P,
     id=("Pointer ke Pointer", "Pointer juga variabel, jadi ia pun punya alamat. Alamat itu bisa disimpan di **pointer ke pointer**: `int **pp = &p;`. Maka `*pp` adalah `p` itu sendiri, dan `**pp` adalah variabel yang ditunjuk `p`.\n\n"
         "Baca a, b, dan k, lalu kerjakan tepat ini:\n\n1. `int *p = &a;` dan `int **pp = &p;`\n2. tambahkan k ke a lewat `**pp`;\n3. lewat `*pp`, buat `p` menunjuk ke `b` (`*pp = &b;`);\n4. kalikan b dengan k lewat `*p`.\n\nCetak a dan b.\n\nUntuk `5 7 3` keluarannya `8 21`." + P_ID,
         "Satu baris berisi a, b, dan k.", "Satu baris: a dan b sesudah diubah.", "−50 ≤ a, b ≤ 50; 2 ≤ k ≤ 9"),
     en=("Pointer to Pointer", "A pointer is a variable too, so it has an address as well. That address can be kept in a **pointer to a pointer**: `int **pp = &p;`. Then `*pp` is `p` itself, and `**pp` is the variable `p` points to.\n\n"
         "Read a, b and k, then do exactly this:\n\n1. `int *p = &a;` and `int **pp = &p;`\n2. add k to a through `**pp`;\n3. through `*pp`, make `p` point to `b` (`*pp = &b;`);\n4. multiply b by k through `*p`.\n\nPrint a and b.\n\nFor `5 7 3` the output is `8 21`." + P_EN,
         "One line with a, b and k.", "One line: a and b after the changes.", "−50 ≤ a, b ≤ 50; 2 ≤ k ≤ 9"),
     ar=("مؤشر إلى مؤشر", "المؤشر متغير أيضًا، فله عنوان كذلك. يمكن حفظ هذا العنوان في **مؤشر إلى مؤشر**: `int **pp = &p;`. عندئذ `*pp` هو `p` نفسه، و `**pp` هو المتغير الذي يشير إليه `p`.\n\n"
         "اقرأ a و b و k ثم نفّذ هذا بالضبط:\n\n1. `int *p = &a;` و `int **pp = &p;`\n2. أضف k إلى a عبر `**pp`؛\n3. عبر `*pp` اجعل `p` يشير إلى `b` (`*pp = &b;`)؛\n4. اضرب b في k عبر `*p`.\n\nاطبع a و b.\n\nعند `5 7 3` يكون المخرج `8 21`." + P_AR,
         "سطر واحد فيه a و b و k.", "سطر واحد: a و b بعد التغيير.", "−50 ≤ a, b ≤ 50؛ 2 ≤ k ≤ 9"))

soal("sambung-dua-array", "mudah", "trimmed",
     "n = {2: 1}.get(i, " + dua(2, 4, 8) + ")\nm = {2: 1, 3: 8}.get(i, r.randint(1, 8))\nprint(n)\nprint(*[r.randint(-99, 99) for _ in range(n)])\nprint(m)\nprint(*[r.randint(-99, 99) for _ in range(m)])\n",
     cpp(r'''    int n, m;
    cin >> n;
    int *a = new int[n];
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    cin >> m;
    int *b = new int[m];
    for (int i = 0; i < m; i++) {
        cin >> b[i];
    }
    int *c = new int[n + m];
    for (int i = 0; i < n; i++) {
        c[i] = a[i];
    }
    for (int i = 0; i < m; i++) {
        c[n + i] = b[i];
    }
    delete[] a;
    delete[] b;
    for (int i = 0; i < n + m; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << c[i];
    }
    cout << endl;
    delete[] c;'''), wajib=M,
     id=("Menyambung Dua Array", "Baca array pertama (n bilangan) dan array kedua (m bilangan), masing-masing ke array dinamis yang ukurannya pas. Buat array dinamis **ketiga** berukuran n + m, salin isi array pertama lalu isi array kedua ke dalamnya, hapus dua array yang lama, lalu cetak array ketiga.\n\n"
         "Setiap `new[]` harus punya `delete[]`-nya.\n\nUntuk array `1 2 3` dan `9 8` keluarannya `1 2 3 9 8`." + M_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: m. Baris keempat: m bilangan bulat.", "Satu baris: n + m bilangan.", "1 ≤ n, m ≤ 8; tiap bilangan antara −99 dan 99"),
     en=("Joining Two Arrays", "Read the first array (n numbers) and the second array (m numbers), each into a dynamic array of exactly the right size. Create a **third** dynamic array of size n + m, copy the first array and then the second array into it, delete the two old arrays, then print the third one.\n\n"
         "Every `new[]` must have its `delete[]`.\n\nFor the arrays `1 2 3` and `9 8` the output is `1 2 3 9 8`." + M_EN,
         "First line: n. Second line: n integers. Third line: m. Fourth line: m integers.", "One line: the n + m numbers.", "1 ≤ n, m ≤ 8; each number is between −99 and 99"),
     ar=("وصل مصفوفتين", "اقرأ المصفوفة الأولى (n عددًا) والمصفوفة الثانية (m عددًا)، كلًّا منهما في مصفوفة ديناميكية بالحجم المطلوب تمامًا. أنشئ مصفوفة ديناميكية **ثالثة** حجمها n + m، وانسخ إليها المصفوفة الأولى ثم الثانية، واحذف المصفوفتين القديمتين، ثم اطبع الثالثة.\n\n"
         "لكل `new[]` يجب أن يوجد `delete[]`.\n\nللمصفوفتين `1 2 3` و `9 8` يكون المخرج `1 2 3 9 8`." + M_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: m. السطر الرابع: m عددًا صحيحًا.", "سطر واحد: الأعداد n + m.", "1 ≤ n, m ≤ 8؛ كل عدد بين −99 و 99"))

soal("saring-genap", "mudah", "trimmed",
     "n = {4: 1}.get(i, " + dua(3, 6, 12) + ")\na = [r.randint(-50, 50) for _ in range(n)]\nif i == 2:\n    a = [x * 2 + 1 for x in a]\nif i == 3:\n    a = [x * 2 for x in a]\nprint(n)\nprint(*a)\n",
     cpp(r'''    int n;
    cin >> n;
    int *a = new int[n];
    int banyak = 0;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        if (a[i] % 2 == 0) {
            banyak++;
        }
    }
    int *genap = new int[banyak];
    int j = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] % 2 == 0) {
            genap[j] = a[i];
            j++;
        }
    }
    delete[] a;
    cout << banyak << endl;
    if (banyak == 0) {
        cout << "kosong" << endl;
    } else {
        for (int i = 0; i < banyak; i++) {
            if (i > 0) {
                cout << " ";
            }
            cout << genap[i];
        }
        cout << endl;
    }
    delete[] genap;'''), wajib=M,
     id=("Menyaring Bilangan Genap", "Baca n bilangan ke array dinamis. Hitung dulu berapa yang genap, lalu buat array dinamis **baru yang ukurannya tepat sebanyak itu** dan salin bilangan-bilangan genap ke sana dengan urutan yang sama. Hapus array yang lama.\n\n"
         "Cetak banyaknya bilangan genap, lalu di baris berikutnya isi array baru. Bila tidak ada bilangan genap, baris kedua berisi kata `kosong`.\n\nUntuk `3 8 -2 7 10` keluarannya:\n\n```\n3\n8 -2 10\n```" + M_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Baris pertama: banyaknya bilangan genap. Baris kedua: bilangan-bilangan genap itu, atau `kosong`.", "1 ≤ n ≤ 12; tiap bilangan antara −101 dan 101"),
     en=("Filtering the Even Numbers", "Read n numbers into a dynamic array. First count how many are even, then create a **new dynamic array of exactly that size** and copy the even numbers into it in the same order. Delete the old array.\n\n"
         "Print the number of even numbers, then on the next line the contents of the new array. If there is no even number, the second line holds the word `kosong` (empty).\n\nFor `3 8 -2 7 10` the output is:\n\n```\n3\n8 -2 10\n```" + M_EN,
         "First line: n. Second line: n integers.", "First line: the number of even numbers. Second line: those even numbers, or `kosong`.", "1 ≤ n ≤ 12; each number is between −101 and 101"),
     ar=("ترشيح الأعداد الزوجية", "اقرأ n عددًا في مصفوفة ديناميكية. عُدَّ أولًا كم عددًا زوجيًّا فيها، ثم أنشئ **مصفوفة ديناميكية جديدة بهذا الحجم تمامًا** وانسخ إليها الأعداد الزوجية بالترتيب نفسه. احذف المصفوفة القديمة.\n\n"
         "اطبع عدد الأعداد الزوجية، ثم في السطر التالي محتوى المصفوفة الجديدة. إن لم يوجد عدد زوجي ففي السطر الثاني الكلمة `kosong` (فارغ).\n\nعند `3 8 -2 7 10` يكون المخرج:\n\n```\n3\n8 -2 10\n```" + M_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "السطر الأول: عدد الأعداد الزوجية. السطر الثاني: تلك الأعداد، أو `kosong`.", "1 ≤ n ≤ 12؛ كل عدد بين −101 و 101"))

soal("hitung-huruf", "mudah", "trimmed",
     KATA + "k = " + PILIH_KATA + " if i < 4 else " + HURUF.format("r.randint(1, 50)").replace("abcdefghijklmnopqrstuvwxyz", "abcde") + "\n"
     "h = r.choice(k) if i % 4 != 2 else 'z'\nprint(k, h)\n",
     program(r'''
int hitung(const char *s, char c) {
    int banyak = 0;
    for (const char *p = s; *p != '\0'; p++) {
        if (*p == c) {
            banyak++;
        }
    }
    return banyak;
}''', r'''    char kata[51];
    char huruf;
    cin >> kata >> huruf;
    cout << hitung(kata, huruf) << endl;'''), wajib=P,
     id=("Menghitung Huruf", "Tulis fungsi `int hitung(const char *s, char c)` yang mengembalikan berapa kali huruf `c` muncul di teks `s`. Jelajahi teks dengan pointer yang digeser sampai bertemu `'\\0'`:\n\n`for (const char *p = s; *p != '\\0'; p++)`\n\n"
         "Tulisan `const char *p` berarti huruf yang ditunjuk tidak boleh diubah lewat `p`; pointernya sendiri tetap boleh digeser.\n\nBaca satu kata dan satu huruf, lalu cetak hasilnya.\n\nUntuk `matematika a` keluarannya 3." + P_ID,
         "Satu baris: sebuah kata dari huruf kecil, lalu satu huruf kecil.", "Satu bilangan bulat: banyaknya huruf itu di dalam kata.", "Panjang kata 1 sampai 50 huruf."),
     en=("Counting a Letter", "Write a function `int hitung(const char *s, char c)` (hitung = count) that returns how many times the letter `c` occurs in the text `s`. Walk the text with a moving pointer until it meets `'\\0'`:\n\n`for (const char *p = s; *p != '\\0'; p++)`\n\n"
         "Writing `const char *p` means the letter pointed to may not be changed through `p`; the pointer itself may still be moved.\n\nRead one word and one letter, then print the result.\n\nFor `matematika a` the output is 3." + P_EN,
         "One line: a word of lowercase letters, then one lowercase letter.", "One integer: how many times the letter occurs in the word.", "The word has 1 to 50 letters."),
     ar=("عدّ حرف", "اكتب الدالة `int hitung(const char *s, char c)` (hitung = عُدَّ) التي تُرجع عدد مرات ظهور الحرف `c` في النص `s`. مُرَّ على النص بمؤشر متحرك حتى يبلغ `'\\0'`:\n\n`for (const char *p = s; *p != '\\0'; p++)`\n\n"
         "كتابة `const char *p` تعني أن الحرف المشار إليه لا يجوز تغييره عبر `p`؛ أما المؤشر نفسه فيجوز تحريكه.\n\nاقرأ كلمة واحدة وحرفًا واحدًا ثم اطبع الناتج.\n\nعند `matematika a` يكون المخرج 3." + P_AR,
         "سطر واحد: كلمة من حروف صغيرة ثم حرف صغير واحد.", "عدد صحيح واحد: عدد مرات ظهور الحرف في الكلمة.", "طول الكلمة من 1 إلى 50 حرفًا."))

soal("balik-ruas", "mudah", "trimmed",
     "n = {4: 1}.get(i, " + dua(4, 7, 12) + ")\nkiri = r.randint(1, n)\nkanan = r.randint(kiri, n)\nif i == 2:\n    kanan = kiri\nif i == 3:\n    kiri, kanan = 1, n\nprint(n)\nprint(*[r.randint(1, 99) for _ in range(n)])\nprint(kiri, kanan)\n",
     cpp(r'''    int a[30];
    int n, l, r;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    cin >> l >> r;
    int *kiri = a + (l - 1);
    int *kanan = a + (r - 1);
    while (kiri < kanan) {
        int sementara = *kiri;
        *kiri = *kanan;
        *kanan = sementara;
        kiri++;
        kanan--;
    }
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;'''), wajib=P,
     id=("Membalik Sebagian Array", "Dua pointer ke array yang sama juga boleh **dibandingkan**: `kiri < kanan` benar bila `kiri` menunjuk elemen yang lebih awal.\n\n"
         "Baca n bilangan, lalu dua posisi L dan R (elemen pertama bernomor 1). Balik urutan elemen dari posisi L sampai R saja: arahkan pointer `kiri` ke elemen ke-L dan `kanan` ke elemen ke-R; selama `kiri < kanan`, tukar kedua elemen yang ditunjuk, lalu `kiri++` dan `kanan--`. Cetak seluruh array.\n\n"
         "Untuk array `1 2 3 4 5 6` dengan L = 2 dan R = 5 keluarannya `1 5 4 3 2 6`." + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: L dan R.", "Satu baris: seluruh array sesudah ruas itu dibalik.", "1 ≤ n ≤ 30; 1 ≤ L ≤ R ≤ n; tiap bilangan antara 1 dan 99"),
     en=("Reversing Part of an Array", "Two pointers into the same array may also be **compared**: `kiri < kanan` is true when `kiri` points to the earlier element.\n\n"
         "Read n numbers, then two positions L and R (the first element has number 1). Reverse the order of the elements from position L to R only: point `kiri` (left) to element L and `kanan` (right) to element R; while `kiri < kanan`, swap the two elements pointed to, then `kiri++` and `kanan--`. Print the whole array.\n\n"
         "For the array `1 2 3 4 5 6` with L = 2 and R = 5 the output is `1 5 4 3 2 6`." + P_EN,
         "First line: n. Second line: n integers. Third line: L and R.", "One line: the whole array after that part was reversed.", "1 ≤ n ≤ 30; 1 ≤ L ≤ R ≤ n; each number is between 1 and 99"),
     ar=("عكس جزء من مصفوفة", "يجوز كذلك **مقارنة** مؤشرين إلى المصفوفة نفسها: `kiri < kanan` صحيحة إذا كان `kiri` يشير إلى العنصر الأسبق.\n\n"
         "اقرأ n عددًا ثم موضعين L و R (رقم العنصر الأول 1). اعكس ترتيب العناصر من الموضع L إلى R فقط: وجّه المؤشر `kiri` (اليسار) إلى العنصر L و `kanan` (اليمين) إلى العنصر R؛ وما دام `kiri < kanan` بدّل العنصرين المشار إليهما ثم `kiri++` و `kanan--`. اطبع المصفوفة كلها.\n\n"
         "للمصفوفة `1 2 3 4 5 6` مع L = 2 و R = 5 يكون المخرج `1 5 4 3 2 6`." + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: L و R.", "سطر واحد: المصفوفة كلها بعد عكس ذلك الجزء.", "1 ≤ n ≤ 30؛ 1 ≤ L ≤ R ≤ n؛ كل عدد بين 1 و 99"))

# ============================== MUDAH SEDANG (6) ==============================

soal("balik-teks", "mudah_sedang", "trimmed", KATA + "print(" + PILIH_KATA + " if i < 2 else " + HURUF.format("{2: 1, 3: 50, 4: 2}.get(i, r.randint(1, 50))") + ")\n",
     program(r'''
void balik(char *s) {
    char *kiri = s;
    char *kanan = s;
    while (*kanan != '\0') {
        kanan++;
    }
    kanan--;
    while (kiri < kanan) {
        char sementara = *kiri;
        *kiri = *kanan;
        *kanan = sementara;
        kiri++;
        kanan--;
    }
}''', r'''    char kata[51];
    cin >> kata;
    balik(kata);
    cout << kata << endl;'''), wajib=P,
     id=("Membalik Teks", "Tulis fungsi `void balik(char *s)` yang membalik teks `s` **di tempat**, tanpa array kedua. Kali ini parameternya `char *`, bukan `const char *`, karena fungsi memang mengubah teksnya.\n\n"
         "Caranya: pointer `kiri` mulai di huruf pertama; pointer `kanan` digeser sampai `'\\0'` lalu mundur satu langkah sehingga menunjuk huruf terakhir. Selama `kiri < kanan`, tukar dua huruf yang ditunjuk dan dekatkan kedua pointer. Karakter `'\\0'` tetap di tempatnya.\n\n"
         "Baca satu kata ke `char kata[51]`, panggil `balik(kata)`, lalu cetak `kata`.\n\nUntuk `kampus` keluarannya `supmak`." + P_ID,
         "Satu kata dari huruf kecil.", "Satu baris: kata itu dibalik.", "Panjang kata 1 sampai 50 huruf."),
     en=("Reversing a Text", "Write a function `void balik(char *s)` (balik = reverse) that reverses the text `s` **in place**, without a second array. This time the parameter is `char *`, not `const char *`, because the function does change the text.\n\n"
         "How: the pointer `kiri` (left) starts at the first letter; the pointer `kanan` (right) is moved up to `'\\0'` and then one step back so that it points to the last letter. While `kiri < kanan`, swap the two letters pointed to and move the pointers towards each other. The character `'\\0'` stays where it is.\n\n"
         "Read one word into `char kata[51]`, call `balik(kata)`, then print `kata`.\n\nFor `kampus` the output is `supmak`." + P_EN,
         "One word of lowercase letters.", "One line: the word reversed.", "The word has 1 to 50 letters."),
     ar=("عكس النص", "اكتب الدالة `void balik(char *s)` (balik = اعكس) التي تعكس النص `s` **في مكانه** دون مصفوفة ثانية. الوسيط هذه المرة `char *` لا `const char *` لأن الدالة تغيّر النص فعلًا.\n\n"
         "الطريقة: يبدأ المؤشر `kiri` (اليسار) عند الحرف الأول؛ ويُحرَّك المؤشر `kanan` (اليمين) حتى `'\\0'` ثم يرجع خطوة واحدة ليشير إلى الحرف الأخير. ما دام `kiri < kanan` بدّل الحرفين المشار إليهما وقرّب المؤشرين. المحرف `'\\0'` يبقى في مكانه.\n\n"
         "اقرأ كلمة واحدة في `char kata[51]` واستدعِ `balik(kata)` ثم اطبع `kata`.\n\nللكلمة `kampus` يكون المخرج `supmak`." + P_AR,
         "كلمة واحدة من حروف صغيرة.", "سطر واحد: الكلمة معكوسة.", "طول الكلمة من 1 إلى 50 حرفًا."))

soal("ulang-teks", "mudah_sedang", "trimmed",
     KATA + "k = " + PILIH_KATA + " if i < 4 else " + HURUF.format("{4: 1, 5: 10}.get(i, r.randint(1, 10))") + "\nprint(k, {2: 1, 3: 5, 5: 5}.get(i, r.randint(2, 5)))\n",
     program(r'''
int panjang(const char *s) {
    const char *p = s;
    while (*p != '\0') {
        p++;
    }
    return p - s;
}

void salin(char *tujuan, const char *sumber) {
    while (*sumber != '\0') {
        *tujuan = *sumber;
        tujuan++;
        sumber++;
    }
    *tujuan = '\0';
}''', r'''    char kata[11];
    char hasil[51];
    int k;
    cin >> kata >> k;
    int n = panjang(kata);
    char *akhir = hasil;
    for (int i = 0; i < k; i++) {
        salin(akhir, kata);
        akhir = akhir + n;
    }
    cout << hasil << endl;'''), wajib=P,
     id=("Menyalin Teks Berulang", "Tulis dua fungsi sendiri, tanpa `strlen` dan `strcpy`:\n\n- `int panjang(const char *s)` — banyak huruf sebelum `'\\0'`;\n- `void salin(char *tujuan, const char *sumber)` — menyalin teks `sumber`, **termasuk `'\\0'`-nya**, ke tempat yang ditunjuk `tujuan`.\n\n"
         "Baca sebuah kata dan bilangan k. Susun teks baru di `char hasil[51]` yang berisi kata itu diulang k kali: salinan pertama ditaruh di `hasil`, salinan kedua di `hasil + n` (n = panjang kata), dan seterusnya. Tujuan penyalinan adalah pointer ke **tengah** array. Terakhir cetak `hasil` satu kali dengan `cout << hasil`.\n\n"
         "Untuk `aku 3` keluarannya `akuakuaku`." + P_ID,
         "Satu baris: sebuah kata dari huruf kecil dan bilangan k.", "Satu baris: kata itu diulang k kali tanpa pemisah.", "Panjang kata 1 sampai 10 huruf; 1 ≤ k ≤ 5"),
     en=("Copying a Text Repeatedly", "Write two functions yourself, without `strlen` and `strcpy`:\n\n- `int panjang(const char *s)` (length) — the number of letters before `'\\0'`;\n- `void salin(char *tujuan, const char *sumber)` (copy; tujuan = destination, sumber = source) — copies the text `sumber`, **including its `'\\0'`**, to the place `tujuan` points to.\n\n"
         "Read a word and a number k. Build a new text in `char hasil[51]` that holds the word repeated k times: the first copy goes to `hasil`, the second to `hasil + n` (n = the length of the word), and so on. The destination of a copy is a pointer into the **middle** of the array. Finally print `hasil` once with `cout << hasil`.\n\n"
         "For `aku 3` the output is `akuakuaku`." + P_EN,
         "One line: a word of lowercase letters and the number k.", "One line: the word repeated k times without separators.", "The word has 1 to 10 letters; 1 ≤ k ≤ 5"),
     ar=("نسخ نص عدة مرات", "اكتب بنفسك دالتين، دون `strlen` و `strcpy`:\n\n- `int panjang(const char *s)` (الطول) — عدد الحروف قبل `'\\0'`؛\n- `void salin(char *tujuan, const char *sumber)` (انسخ؛ tujuan = الوجهة، sumber = المصدر) — تنسخ النص `sumber`، **مع `'\\0'`**، إلى الموضع الذي يشير إليه `tujuan`.\n\n"
         "اقرأ كلمة وعددًا k. كوّن نصًّا جديدًا في `char hasil[51]` يحوي الكلمة مكررة k مرة: النسخة الأولى توضع في `hasil`، والثانية في `hasil + n` (n = طول الكلمة)، وهكذا. وجهة النسخ مؤشر إلى **وسط** المصفوفة. وأخيرًا اطبع `hasil` مرة واحدة بالتعليمة `cout << hasil`.\n\n"
         "عند `aku 3` يكون المخرج `akuakuaku`." + P_AR,
         "سطر واحد: كلمة من حروف صغيرة والعدد k.", "سطر واحد: الكلمة مكررة k مرة بلا فواصل.", "طول الكلمة من 1 إلى 10 أحرف؛ 1 ≤ k ≤ 5"))

soal("cari-pertama", "mudah_sedang", "trimmed",
     "n = " + dua(3, 5, 10) + "\na = [r.randint(1, 6) for _ in range(n)]\nq = r.randint(3, 8)\nprint(n)\nprint(*a)\nprint(q)\nprint(*[r.choice(a) if r.random() < 0.8 else r.randint(7, 9) for _ in range(q)])\n",
     program(r'''
int *cari(int *a, int n, int x) {
    for (int *p = a; p < a + n; p++) {
        if (*p == x) {
            return p;
        }
    }
    return NULL;
}''', r'''    int a[20];
    int n, q;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    cin >> q;
    for (int i = 0; i < q; i++) {
        int x;
        cin >> x;
        int *p = cari(a, n, x);
        if (p == NULL) {
            cout << x << " tidak ada" << endl;
        } else {
            cout << x << " di indeks " << p - a << endl;
            *p = 0;
        }
    }
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;''', "cstddef"), wajib=P,
     id=("Mencari dan Mencoret", "Sebuah fungsi boleh **mengembalikan pointer**. Tulis `int *cari(int *a, int n, int x)` yang mengembalikan pointer ke elemen pertama yang nilainya x, atau `NULL` bila tidak ada. `NULL` adalah pointer yang tidak menunjuk ke mana pun; pemanggil **wajib memeriksanya** sebelum memakai `*`.\n\n"
         "Baca n bilangan positif, lalu q bilangan yang dicari. Untuk setiap x yang dicari, berurutan:\n\n- bila ditemukan, cetak `x di indeks i` (i dihitung dari 0, yaitu pointer hasil dikurangi `a`), lalu **coret** elemen itu dengan mengisinya 0 lewat pointer tersebut;\n- bila tidak, cetak `x tidak ada`.\n\n"
         "Terakhir cetak isi array.\n\nUntuk array `3 7 3 9 7` dan pencarian `3 3 3 8` keluarannya:\n\n```\n3 di indeks 0\n3 di indeks 2\n3 tidak ada\n8 tidak ada\n0 7 0 9 7\n```" + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: q. Baris keempat: q bilangan yang dicari.", "q baris hasil pencarian, lalu satu baris isi array.", "1 ≤ n ≤ 20; 1 ≤ q ≤ 10; semua bilangan antara 1 dan 9"),
     en=("Find and Cross Out", "A function may **return a pointer**. Write `int *cari(int *a, int n, int x)` (cari = find) that returns a pointer to the first element whose value is x, or `NULL` when there is none. `NULL` is a pointer that points nowhere; the caller **must check for it** before using `*`.\n\n"
         "Read n positive numbers, then q numbers to look for. For every wanted x, in order:\n\n- if it is found, print `x di indeks i` (\"x at index i\"; i counts from 0 and is the returned pointer minus `a`), then **cross out** that element by setting it to 0 through that pointer;\n- if not, print `x tidak ada` (\"x is absent\").\n\n"
         "Finally print the array.\n\nFor the array `3 7 3 9 7` and the searches `3 3 3 8` the output is:\n\n```\n3 di indeks 0\n3 di indeks 2\n3 tidak ada\n8 tidak ada\n0 7 0 9 7\n```" + P_EN,
         "First line: n. Second line: n integers. Third line: q. Fourth line: the q numbers to look for.", "q lines with the search results, then one line with the array.", "1 ≤ n ≤ 20; 1 ≤ q ≤ 10; all numbers are between 1 and 9"),
     ar=("ابحث واشطب", "يجوز للدالة أن **تُرجع مؤشرًا**. اكتب `int *cari(int *a, int n, int x)` (cari = ابحث) التي تُرجع مؤشرًا إلى أول عنصر قيمته x، أو `NULL` إن لم يوجد. `NULL` مؤشر لا يشير إلى شيء؛ و**يجب على المستدعي فحصه** قبل استعمال `*`.\n\n"
         "اقرأ n عددًا موجبًا ثم q عددًا يُبحث عنها. لكل x مطلوب، بالترتيب:\n\n- إن وُجد فاطبع `x di indeks i` («x عند الفهرس i»؛ يبدأ i من 0 وهو المؤشر المُرجَع ناقص `a`)، ثم **اشطب** ذلك العنصر بجعله 0 عبر ذلك المؤشر؛\n- وإلا فاطبع `x tidak ada` («x غير موجود»).\n\n"
         "وأخيرًا اطبع المصفوفة.\n\nللمصفوفة `3 7 3 9 7` وعمليات البحث `3 3 3 8` يكون المخرج:\n\n```\n3 di indeks 0\n3 di indeks 2\n3 tidak ada\n8 tidak ada\n0 7 0 9 7\n```" + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: q. السطر الرابع: الأعداد q المطلوبة.", "q سطرًا بنتائج البحث ثم سطر واحد فيه المصفوفة.", "1 ≤ n ≤ 20؛ 1 ≤ q ≤ 10؛ كل الأعداد بين 1 و 9"))

soal("pangkas-terbesar", "mudah_sedang", "trimmed",
     "n = {2: 1}.get(i, " + dua(3, 5, 10) + ")\na = [r.randint(1, 100) for _ in range(n)]\nif i == 3:\n    a = [r.choice([64, 32]) for _ in range(n)]\nprint(n)\nprint(*a)\nprint(r.randint(1, 10))\n",
     program(r'''
int *terbesar(int *a, int n) {
    int *hasil = a;
    for (int *p = a + 1; p < a + n; p++) {
        if (*p > *hasil) {
            hasil = p;
        }
    }
    return hasil;
}''', r'''    int a[20];
    int n, k;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
    }
    cin >> k;
    for (int i = 0; i < k; i++) {
        int *p = terbesar(a, n);
        if (i > 0) {
            cout << " ";
        }
        cout << *p;
        *p = *p / 2;
    }
    cout << endl;
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;'''), wajib=P,
     id=("Memangkas yang Terbesar", "Tulis fungsi `int *terbesar(int *a, int n)` yang mengembalikan **pointer ke elemen terbesar** array (yang paling kiri bila ada yang kembar). Karena yang dikembalikan pointer, bukan nilai, pemanggil bisa langsung mengubah elemen itu.\n\n"
         "Baca n bilangan dan bilangan k. Lakukan k kali: panggil `terbesar`, cetak nilai elemen yang ditunjuk, lalu bagi dua elemen itu (pembagian bulat) lewat pointer yang sama. Cetak k nilai itu dalam satu baris, lalu isi array di baris berikutnya.\n\n"
         "Untuk array `5 12 8 12` dan k = 3 keluarannya:\n\n```\n12 12 8\n5 6 4 6\n```" + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat. Baris ketiga: k.", "Baris pertama: k nilai terbesar yang dipangkas, berurutan. Baris kedua: isi array pada akhirnya.", "1 ≤ n ≤ 20; 1 ≤ k ≤ 10; tiap bilangan antara 1 dan 100"),
     en=("Trimming the Largest", "Write a function `int *terbesar(int *a, int n)` (terbesar = largest) that returns a **pointer to the largest element** of the array (the leftmost one when there are equal values). Because a pointer is returned, not a value, the caller can change that element directly.\n\n"
         "Read n numbers and a number k. Do this k times: call `terbesar`, print the value of the element pointed to, then halve that element (integer division) through the same pointer. Print the k values on one line, then the array on the next line.\n\n"
         "For the array `5 12 8 12` and k = 3 the output is:\n\n```\n12 12 8\n5 6 4 6\n```" + P_EN,
         "First line: n. Second line: n integers. Third line: k.", "First line: the k largest values that were trimmed, in order. Second line: the array at the end.", "1 ≤ n ≤ 20; 1 ≤ k ≤ 10; each number is between 1 and 100"),
     ar=("تقليص الأكبر", "اكتب الدالة `int *terbesar(int *a, int n)` (terbesar = الأكبر) التي تُرجع **مؤشرًا إلى أكبر عنصر** في المصفوفة (أقصى اليسار عند تساوي القيم). ولأن المُرجَع مؤشر لا قيمة، يستطيع المستدعي تغيير ذلك العنصر مباشرة.\n\n"
         "اقرأ n عددًا وعددًا k. كرّر k مرة: استدعِ `terbesar`، واطبع قيمة العنصر المشار إليه، ثم نصِّف ذلك العنصر (قسمة صحيحة) عبر المؤشر نفسه. اطبع القيم k في سطر واحد ثم المصفوفة في السطر التالي.\n\n"
         "للمصفوفة `5 12 8 12` و k = 3 يكون المخرج:\n\n```\n12 12 8\n5 6 4 6\n```" + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا. السطر الثالث: k.", "السطر الأول: القيم k الكبرى التي قُلِّصت بالترتيب. السطر الثاني: المصفوفة في النهاية.", "1 ≤ n ≤ 20؛ 1 ≤ k ≤ 10؛ كل عدد بين 1 و 100"))

soal("array-tumbuh", "mudah_sedang", "trimmed",
     "n = {2: 1, 3: 2, 4: 3, 5: 40, 6: 16, 7: 17}.get(i, " + dua(4, 7, 12) + ")\nprint(*[r.choice([-1, 1]) * r.randint(1, 99) for _ in range(n)], 0)\n",
     cpp(r'''    int kapasitas = 2;
    int banyak = 0;
    int *a = new int[kapasitas];
    int x;
    cin >> x;
    while (x != 0) {
        if (banyak == kapasitas) {
            int *baru = new int[kapasitas * 2];
            for (int i = 0; i < banyak; i++) {
                baru[i] = a[i];
            }
            delete[] a;
            a = baru;
            kapasitas = kapasitas * 2;
            cout << "kapasitas " << kapasitas << endl;
        }
        a[banyak] = x;
        banyak++;
        cin >> x;
    }
    cout << "banyak " << banyak << endl;
    for (int i = 0; i < banyak; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;
    delete[] a;'''), wajib=M,
     id=("Array yang Tumbuh", "Banyaknya data kali ini **tidak diketahui di awal**: bilangan dibaca terus sampai muncul 0 (angka 0 itu sendiri bukan data). Array dinamis tidak bisa diperbesar, tetapi bisa **diganti** dengan yang lebih besar.\n\n"
         "Aturannya tepat begini:\n\n- mula-mula buat array dinamis berkapasitas 2;\n- setiap kali sebuah bilangan akan disimpan padahal array sudah penuh (banyak isi = kapasitas): buat array baru berkapasitas **dua kali** yang lama, salin semua isi, `delete[]` array lama, lalu cetak `kapasitas K` dengan K kapasitas yang baru;\n- baru kemudian simpan bilangan itu.\n\n"
         "Setelah 0 terbaca, cetak `banyak N`, lalu semua bilangan dalam satu baris sesuai urutan masuknya.\n\nUntuk masukan `5 3 8 1 9 0` keluarannya:\n\n```\nkapasitas 4\nkapasitas 8\nbanyak 5\n5 3 8 1 9\n```" + M_ID,
         "Satu baris: bilangan-bilangan bukan nol, diakhiri 0.", "Satu baris `kapasitas K` untuk tiap pembesaran, lalu `banyak N`, lalu N bilangan itu.", "Ada 1 sampai 40 bilangan sebelum 0; tiap bilangan antara −99 dan 99"),
     en=("A Growing Array", "This time the amount of data is **not known in advance**: numbers are read until a 0 appears (the 0 itself is not data). A dynamic array cannot be enlarged, but it can be **replaced** by a bigger one.\n\n"
         "The rule is exactly this:\n\n- start with a dynamic array of capacity 2;\n- whenever a number is about to be stored while the array is full (number of items = capacity): create a new array with **twice** the old capacity, copy all items, `delete[]` the old array, then print `kapasitas K` (capacity) where K is the new capacity;\n- only then store the number.\n\n"
         "After the 0 has been read, print `banyak N` (count), then all numbers on one line in the order they came in.\n\nFor the input `5 3 8 1 9 0` the output is:\n\n```\nkapasitas 4\nkapasitas 8\nbanyak 5\n5 3 8 1 9\n```" + M_EN,
         "One line: non-zero numbers, ended by 0.", "One line `kapasitas K` for each growth, then `banyak N`, then the N numbers.", "There are 1 to 40 numbers before the 0; each number is between −99 and 99"),
     ar=("مصفوفة تكبر", "عدد البيانات هذه المرة **غير معروف مسبقًا**: تُقرأ الأعداد حتى يظهر 0 (والصفر نفسه ليس من البيانات). المصفوفة الديناميكية لا يمكن تكبيرها، لكن يمكن **استبدالها** بأكبر منها.\n\n"
         "القاعدة بالضبط:\n\n- ابدأ بمصفوفة ديناميكية سعتها 2؛\n- كلما أُريد تخزين عدد والمصفوفة ممتلئة (عدد العناصر = السعة): أنشئ مصفوفة جديدة سعتها **ضعف** القديمة، وانسخ كل العناصر، ونفّذ `delete[]` للقديمة، ثم اطبع `kapasitas K` (السعة) حيث K السعة الجديدة؛\n- وبعد ذلك فقط خزّن العدد.\n\n"
         "بعد قراءة 0 اطبع `banyak N` (العدد) ثم كل الأعداد في سطر واحد بترتيب دخولها.\n\nللمدخل `5 3 8 1 9 0` يكون المخرج:\n\n```\nkapasitas 4\nkapasitas 8\nbanyak 5\n5 3 8 1 9\n```" + M_AR,
         "سطر واحد: أعداد غير صفرية تنتهي بـ 0.", "سطر `kapasitas K` لكل تكبير، ثم `banyak N`، ثم الأعداد N.", "يوجد من 1 إلى 40 عددًا قبل 0؛ كل عدد بين −99 و 99"))

soal("transpos-dinamis", "mudah_sedang", "trimmed",
     "b = {2: 1, 3: 6}.get(i, " + dua(2, 3, 5) + ")\nk = {2: 5, 4: 1}.get(i, r.randint(1, 6))\nprint(b, k)\nfor _ in range(b):\n    print(*[r.randint(0, 99) for _ in range(k)])\n",
     cpp(r'''    int b, k;
    cin >> b >> k;
    int **m = new int *[b];
    for (int i = 0; i < b; i++) {
        m[i] = new int[k];
        for (int j = 0; j < k; j++) {
            cin >> m[i][j];
        }
    }
    for (int j = 0; j < k; j++) {
        for (int i = 0; i < b; i++) {
            if (i > 0) {
                cout << " ";
            }
            cout << m[i][j];
        }
        cout << endl;
    }
    for (int i = 0; i < b; i++) {
        delete[] m[i];
    }
    delete[] m;'''), wajib=M,
     id=("Matriks Dinamis", "Matriks yang ukurannya baru diketahui saat program berjalan bisa dibuat sebagai **array berisi pointer**: `int **m = new int *[b];` membuat b pointer, lalu tiap `m[i] = new int[k];` membuat satu baris berisi k bilangan. Setelah itu elemennya dipakai seperti biasa, `m[i][j]`.\n\n"
         "Menghapusnya berurutan terbalik: `delete[] m[i]` untuk setiap baris, baru kemudian `delete[] m`.\n\n"
         "Baca banyak baris b dan banyak kolom k, lalu isi matriksnya. Cetak **transposnya**: baris ke-j keluaran berisi kolom ke-j matriks, dari atas ke bawah.\n\nUntuk matriks 2 × 3\n\n```\n1 2 3\n4 5 6\n```\n\nkeluarannya:\n\n```\n1 4\n2 5\n3 6\n```" + M_ID,
         "Baris pertama: b dan k. Lalu b baris, masing-masing k bilangan bulat.", "k baris, masing-masing b bilangan.", "1 ≤ b, k ≤ 6; tiap bilangan antara 0 dan 99"),
     en=("A Dynamic Matrix", "A matrix whose size is known only while the program runs can be built as an **array of pointers**: `int **m = new int *[b];` creates b pointers, then each `m[i] = new int[k];` creates one row of k numbers. After that the elements are used as usual, `m[i][j]`.\n\n"
         "Deleting goes in the opposite order: `delete[] m[i]` for every row, and only then `delete[] m`.\n\n"
         "Read the number of rows b and the number of columns k, then the matrix. Print its **transpose**: output line j holds column j of the matrix, from top to bottom.\n\nFor the 2 × 3 matrix\n\n```\n1 2 3\n4 5 6\n```\n\nthe output is:\n\n```\n1 4\n2 5\n3 6\n```" + M_EN,
         "First line: b and k. Then b lines of k integers each.", "k lines of b numbers each.", "1 ≤ b, k ≤ 6; each number is between 0 and 99"),
     ar=("مصفوفة ثنائية ديناميكية", "المصفوفة الثنائية التي لا يُعرف حجمها إلا أثناء التشغيل يمكن بناؤها **مصفوفةً من المؤشرات**: `int **m = new int *[b];` تنشئ b مؤشرًا، ثم كل `m[i] = new int[k];` تنشئ صفًّا من k عددًا. بعد ذلك تُستعمل العناصر كالعادة `m[i][j]`.\n\n"
         "والحذف بالترتيب المعاكس: `delete[] m[i]` لكل صف، ثم بعد ذلك `delete[] m`.\n\n"
         "اقرأ عدد الصفوف b وعدد الأعمدة k ثم المصفوفة. اطبع **منقولها**: السطر j من المخرج يحوي العمود j من المصفوفة من الأعلى إلى الأسفل.\n\nللمصفوفة 2 × 3\n\n```\n1 2 3\n4 5 6\n```\n\nيكون المخرج:\n\n```\n1 4\n2 5\n3 6\n```" + M_AR,
         "السطر الأول: b و k. ثم b سطرًا في كل منها k عددًا صحيحًا.", "k سطرًا في كل منها b عددًا.", "1 ≤ b, k ≤ 6؛ كل عدد بين 0 و 99"))

# ================================= SEDANG (6) =================================

soal("baris-bergerigi", "sedang", "trimmed",
     "b = {2: 1, 3: 8}.get(i, " + dua(2, 3, 6) + ")\nprint(b)\nfor _ in range(b):\n    k = r.randint(1, 6)\n    print(k, *[r.randint(-20, 20) for _ in range(k)])\n",
     cpp(r'''    int b;
    cin >> b;
    int **baris = new int *[b];
    int *panjang = new int[b];
    for (int i = 0; i < b; i++) {
        cin >> panjang[i];
        baris[i] = new int[panjang[i]];
        for (int j = 0; j < panjang[i]; j++) {
            cin >> baris[i][j];
        }
    }
    for (int i = b - 1; i >= 0; i--) {
        int jumlah = 0;
        for (int j = 0; j < panjang[i]; j++) {
            cout << baris[i][j] << " ";
            jumlah = jumlah + baris[i][j];
        }
        cout << "= " << jumlah << endl;
    }
    for (int i = 0; i < b; i++) {
        delete[] baris[i];
    }
    delete[] baris;
    delete[] panjang;'''), wajib=M,
     id=("Baris Bergerigi", "Pada matriks yang dibuat sebagai array pointer, tiap baris dialokasikan sendiri-sendiri, jadi **panjang tiap baris boleh berbeda**. Susunan seperti ini disebut array bergerigi. Panjang tiap baris perlu dicatat di array dinamis lain.\n\n"
         "Baca banyak baris b. Tiap baris masukan berisi panjang baris itu, k, diikuti k bilangan. Simpan semuanya, masing-masing baris dalam array dinamis yang panjangnya pas.\n\n"
         "Lalu cetak baris-baris itu **dari yang terakhir ke yang pertama**. Tiap baris keluaran berisi bilangan-bilangannya, lalu `=`, lalu jumlahnya, semua dipisah satu spasi.\n\nUntuk masukan\n\n```\n3\n2 5 1\n4 2 2 2 2\n1 -7\n```\n\nkeluarannya:\n\n```\n-7 = -7\n2 2 2 2 = 8\n5 1 = 6\n```" + M_ID,
         "Baris pertama: b. Lalu b baris: k diikuti k bilangan bulat.", "b baris: isi tiap baris masukan mulai dari yang terakhir, diikuti `=` dan jumlahnya.", "1 ≤ b ≤ 8; 1 ≤ k ≤ 6; tiap bilangan antara −20 dan 20"),
     en=("Jagged Rows", "In a matrix built as an array of pointers every row is allocated separately, so **each row may have a different length**. Such a structure is called a jagged array. The length of each row has to be kept in another dynamic array.\n\n"
         "Read the number of rows b. Each input row holds the length of that row, k, followed by k numbers. Store everything, each row in a dynamic array of exactly its length.\n\n"
         "Then print the rows **from the last to the first**. Each output line holds the numbers of the row, then `=`, then their sum, all separated by single spaces.\n\nFor the input\n\n```\n3\n2 5 1\n4 2 2 2 2\n1 -7\n```\n\nthe output is:\n\n```\n-7 = -7\n2 2 2 2 = 8\n5 1 = 6\n```" + M_EN,
         "First line: b. Then b lines: k followed by k integers.", "b lines: the contents of each input row starting from the last, followed by `=` and the sum.", "1 ≤ b ≤ 8; 1 ≤ k ≤ 6; each number is between −20 and 20"),
     ar=("صفوف متفاوتة الطول", "في المصفوفة الثنائية المبنية مصفوفةً من المؤشرات يُحجز كل صف على حدة، ولذلك **يجوز أن يختلف طول كل صف**. تسمى هذه البنية مصفوفة متعرجة. ويجب حفظ طول كل صف في مصفوفة ديناميكية أخرى.\n\n"
         "اقرأ عدد الصفوف b. في كل سطر من المدخل طول ذلك الصف k ثم k عددًا. خزّن الكل، كل صف في مصفوفة ديناميكية بطوله تمامًا.\n\n"
         "ثم اطبع الصفوف **من الأخير إلى الأول**. في كل سطر من المخرج أعداد الصف ثم `=` ثم مجموعها، تفصل بينها مسافة واحدة.\n\nللمدخل\n\n```\n3\n2 5 1\n4 2 2 2 2\n1 -7\n```\n\nيكون المخرج:\n\n```\n-7 = -7\n2 2 2 2 = 8\n5 1 = 6\n```" + M_AR,
         "السطر الأول: b. ثم b سطرًا: k يليه k عددًا صحيحًا.", "b سطرًا: محتوى كل صف من المدخل بدءًا من الأخير، يليه `=` والمجموع.", "1 ≤ b ≤ 8؛ 1 ≤ k ≤ 6؛ كل عدد بين −20 و 20"))

soal("segitiga-pascal-dinamis", "sedang", "trimmed", "print({2: 1, 3: 25, 4: 2}.get(i, " + dua(3, 5, 8) + " if i < 2 else r.randint(3, 25)))\n",
     cpp(r'''    int n;
    cin >> n;
    int **s = new int *[n];
    for (int i = 0; i < n; i++) {
        s[i] = new int[i + 1];
        s[i][0] = 1;
        s[i][i] = 1;
        for (int j = 1; j < i; j++) {
            s[i][j] = s[i - 1][j - 1] + s[i - 1][j];
        }
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j <= i; j++) {
            if (j > 0) {
                cout << " ";
            }
            cout << s[i][j];
        }
        cout << endl;
    }
    for (int i = 0; i < n; i++) {
        delete[] s[i];
    }
    delete[] s;'''), wajib=M,
     id=("Segitiga Pascal Hemat Memori", "Segitiga Pascal: baris pertama berisi satu bilangan 1. Setiap baris berikutnya satu bilangan lebih panjang; ujung-ujungnya 1, dan bilangan lainnya adalah jumlah dua bilangan di atasnya (kiri-atas dan tepat di atas).\n\n"
         "Matriks n × n akan membuang hampir separuh tempatnya. Buatlah segitiga itu sebagai array pointer yang baris ke-i-nya (dihitung dari 0) dialokasikan **tepat i + 1 bilangan**: `s[i] = new int[i + 1];`. Isi seluruhnya, cetak n baris, lalu hapus semua baris dan array pointernya.\n\n"
         "Untuk n = 5 keluarannya:\n\n```\n1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n```" + M_ID,
         "Satu bilangan bulat n.", "n baris segitiga Pascal; bilangan dalam satu baris dipisah satu spasi.", "1 ≤ n ≤ 25"),
     en=("Pascal's Triangle without Waste", "Pascal's triangle: the first row holds a single 1. Every next row is one number longer; its ends are 1, and every other number is the sum of the two numbers above it (upper left and straight above).\n\n"
         "An n × n matrix would waste almost half of its room. Build the triangle as an array of pointers whose row i (counting from 0) is allocated with **exactly i + 1 numbers**: `s[i] = new int[i + 1];`. Fill it all, print the n rows, then delete every row and the array of pointers.\n\n"
         "For n = 5 the output is:\n\n```\n1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n```" + M_EN,
         "One integer n.", "The n rows of Pascal's triangle; numbers in a row are separated by single spaces.", "1 ≤ n ≤ 25"),
     ar=("مثلث باسكال بلا هدر", "مثلث باسكال: في الصف الأول عدد واحد هو 1. كل صف تالٍ أطول بعدد واحد؛ طرفاه 1، وكل عدد آخر هو مجموع العددين اللذين فوقه (أعلى اليسار وفوقه مباشرة).\n\n"
         "مصفوفة n × n تهدر نحو نصف مساحتها. ابنِ المثلث مصفوفةً من المؤشرات يُحجز لصفها رقم i (العدّ من 0) **i + 1 عددًا بالضبط**: `s[i] = new int[i + 1];`. املأه كله، واطبع الصفوف n، ثم احذف كل صف ومصفوفة المؤشرات.\n\n"
         "عند n = 5 يكون المخرج:\n\n```\n1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n```" + M_AR,
         "عدد صحيح واحد n.", "صفوف مثلث باسكال n؛ تفصل بين أعداد الصف مسافة واحدة.", "1 ≤ n ≤ 25"))

soal("sisip-terurut", "sedang", "trimmed",
     "n = {2: 1, 3: 10}.get(i, " + dua(3, 4, 7) + ")\na = [r.randint(-30, 30) for _ in range(n)]\nif i == 4:\n    a = sorted(a, reverse=True)\nif i == 5:\n    a = [r.randint(1, 3) for _ in range(n)]\nprint(n)\nprint(*a)\n",
     cpp(r'''    int n;
    cin >> n;
    int *a = new int[0];
    int banyak = 0;
    for (int t = 0; t < n; t++) {
        int x;
        cin >> x;
        int *baru = new int[banyak + 1];
        int j = 0;
        while (j < banyak && a[j] <= x) {
            baru[j] = a[j];
            j++;
        }
        baru[j] = x;
        while (j < banyak) {
            baru[j + 1] = a[j];
            j++;
        }
        delete[] a;
        a = baru;
        banyak++;
        for (int i = 0; i < banyak; i++) {
            if (i > 0) {
                cout << " ";
            }
            cout << a[i];
        }
        cout << endl;
    }
    delete[] a;'''), wajib=M,
     id=("Menyisip ke Array Terurut", "Sebuah array dinamis dijaga agar **selalu terurut naik** dan **selalu pas**: ukurannya tepat sama dengan banyak isinya.\n\n"
         "Baca n bilangan satu per satu. Untuk tiap bilangan x: buat array baru yang satu elemen lebih besar; salin elemen-elemen lama yang tidak lebih dari x, taruh x, lalu salin sisanya; hapus array lama; jadikan array baru sebagai array yang dipakai. Setelah **setiap** penyisipan, cetak isi array dalam satu baris.\n\n"
         "Untuk masukan `5 2 8 2` keluarannya:\n\n```\n5\n2 5\n2 5 8\n2 2 5 8\n```" + M_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "n baris: isi array sesudah tiap penyisipan.", "1 ≤ n ≤ 10; tiap bilangan antara −30 dan 30"),
     en=("Inserting into a Sorted Array", "A dynamic array is kept **always sorted ascending** and **always exact**: its size equals the number of items it holds.\n\n"
         "Read n numbers one by one. For each number x: create a new array one element larger; copy the old elements that are not greater than x, put x, then copy the rest; delete the old array; make the new array the one in use. After **every** insertion print the array on one line.\n\n"
         "For the input `5 2 8 2` the output is:\n\n```\n5\n2 5\n2 5 8\n2 2 5 8\n```" + M_EN,
         "First line: n. Second line: n integers.", "n lines: the array after each insertion.", "1 ≤ n ≤ 10; each number is between −30 and 30"),
     ar=("الإدراج في مصفوفة مرتبة", "مصفوفة ديناميكية تبقى **مرتبة تصاعديًّا دائمًا** و**مضبوطة الحجم دائمًا**: حجمها يساوي عدد عناصرها.\n\n"
         "اقرأ n عددًا واحدًا بعد آخر. لكل عدد x: أنشئ مصفوفة جديدة أكبر بعنصر واحد؛ انسخ العناصر القديمة التي لا تزيد على x، ثم ضع x، ثم انسخ الباقي؛ احذف المصفوفة القديمة؛ واجعل الجديدة هي المستعملة. بعد **كل** إدراج اطبع المصفوفة في سطر واحد.\n\n"
         "للمدخل `5 2 8 2` يكون المخرج:\n\n```\n5\n2 5\n2 5 8\n2 2 5 8\n```" + M_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "n سطرًا: المصفوفة بعد كل إدراج.", "1 ≤ n ≤ 10؛ كل عدد بين −30 و 30"))

soal("cari-teks", "sedang", "trimmed",
     "abjad = 'ab' if i % 3 == 0 else 'abc'\nn = " + dua(4, 8, 14) + " if i < 2 else r.randint(1, 50)\nt = ''.join(r.choice(abjad) for _ in range(n))\nm = r.randint(1, 3)\nif i == 2:\n    p = t\nelif i == 3:\n    p = t + 'a'\nelif i == 4:\n    p = 'd'\nelif r.random() < 0.7 and n >= m:\n    s = r.randint(0, n - m)\n    p = t[s:s + m]\nelse:\n    p = ''.join(r.choice(abjad) for _ in range(m + 1))\nprint(t, p)\n",
     program(r'''
const char *cariTeks(const char *teks, const char *pola) {
    for (const char *t = teks; *t != '\0'; t++) {
        const char *a = t;
        const char *b = pola;
        while (*b != '\0' && *a == *b) {
            a++;
            b++;
        }
        if (*b == '\0') {
            return t;
        }
    }
    return NULL;
}''', r'''    char teks[61];
    char pola[61];
    cin >> teks >> pola;
    const char *hasil = cariTeks(teks, pola);
    if (hasil == NULL) {
        cout << "tidak ada" << endl;
    } else {
        int posisi = hasil - teks;
        int banyak = 0;
        while (hasil != NULL) {
            banyak++;
            hasil = cariTeks(hasil + 1, pola);
        }
        cout << posisi << " " << banyak << endl;
    }''', "cstddef"), wajib=P,
     id=("Mencari Teks di Dalam Teks", "Tulis sendiri (tanpa `strstr` dan tanpa `string`) fungsi\n\n`const char *cariTeks(const char *teks, const char *pola)`\n\nyang mengembalikan pointer ke tempat `pola` **pertama kali** muncul di dalam `teks`, atau `NULL` bila tidak pernah muncul.\n\n"
         "Karena hasilnya pointer ke dalam teks, pencarian bisa **dilanjutkan** dari satu huruf sesudahnya: `cariTeks(hasil + 1, pola)`. Dengan cara itu semua kemunculan bisa dihitung, termasuk yang saling tumpang-tindih.\n\n"
         "Baca `teks` dan `pola`. Bila pola tidak muncul, cetak `tidak ada`. Bila muncul, cetak posisi kemunculan pertama (dihitung dari 0) dan banyaknya kemunculan.\n\n"
         "Contoh: `banana ana` → `1 2` (di posisi 1 dan 3); `banana nab` → `tidak ada`." + P_ID,
         "Satu baris: teks dan pola, masing-masing satu kata dari huruf kecil.", "`tidak ada`, atau dua bilangan: posisi kemunculan pertama dan banyaknya kemunculan.", "Panjang teks 1 sampai 50 huruf; panjang pola 1 sampai 51 huruf."),
     en=("Finding a Text inside a Text", "Write yourself (without `strstr` and without `string`) the function\n\n`const char *cariTeks(const char *teks, const char *pola)`\n\n(cariTeks = find text; pola = pattern) that returns a pointer to the place where `pola` occurs **for the first time** inside `teks`, or `NULL` when it never occurs.\n\n"
         "Because the result is a pointer into the text, the search can be **continued** one letter further: `cariTeks(hasil + 1, pola)`. That way all occurrences can be counted, overlapping ones included.\n\n"
         "Read `teks` and `pola`. If the pattern does not occur, print `tidak ada` (absent). If it does, print the position of the first occurrence (counting from 0) and the number of occurrences.\n\n"
         "Examples: `banana ana` → `1 2` (at positions 1 and 3); `banana nab` → `tidak ada`." + P_EN,
         "One line: the text and the pattern, each a single word of lowercase letters.", "`tidak ada`, or two numbers: the position of the first occurrence and the number of occurrences.", "The text has 1 to 50 letters; the pattern has 1 to 51 letters."),
     ar=("البحث عن نص داخل نص", "اكتب بنفسك (دون `strstr` ودون `string`) الدالة\n\n`const char *cariTeks(const char *teks, const char *pola)`\n\n(cariTeks = ابحث عن نص؛ pola = النمط) التي تُرجع مؤشرًا إلى موضع **أول** ظهور للنمط `pola` داخل `teks`، أو `NULL` إن لم يظهر أبدًا.\n\n"
         "ولأن الناتج مؤشر إلى داخل النص، يمكن **متابعة** البحث من الحرف التالي: `cariTeks(hasil + 1, pola)`. بهذا تُعَدّ كل مرات الظهور حتى المتداخلة منها.\n\n"
         "اقرأ `teks` و `pola`. إن لم يظهر النمط فاطبع `tidak ada` (غير موجود). وإن ظهر فاطبع موضع أول ظهور (العدّ من 0) وعدد مرات الظهور.\n\n"
         "أمثلة: `banana ana` ← `1 2` (في الموضعين 1 و 3)؛ `banana nab` ← `tidak ada`." + P_AR,
         "سطر واحد: النص والنمط، كل منهما كلمة واحدة من حروف صغيرة.", "`tidak ada`، أو عددان: موضع أول ظهور وعدد مرات الظهور.", "طول النص من 1 إلى 50 حرفًا؛ طول النمط من 1 إلى 51 حرفًا."))

soal("tukar-baris-matriks", "sedang", "trimmed",
     "b = {2: 1, 3: 6}.get(i, " + dua(2, 3, 5) + ")\nk = r.randint(1, 5)\nprint(b, k)\nfor _ in range(b):\n    print(*[r.randint(0, 99) for _ in range(k)])\nq = r.randint(1, 6)\nprint(q)\nfor _ in range(q):\n    print(r.randint(1, b), r.randint(1, b))\n",
     cpp(r'''    int b, k, q;
    cin >> b >> k;
    int **m = new int *[b];
    for (int i = 0; i < b; i++) {
        m[i] = new int[k];
        for (int j = 0; j < k; j++) {
            cin >> m[i][j];
        }
    }
    cin >> q;
    for (int t = 0; t < q; t++) {
        int x, y;
        cin >> x >> y;
        int *sementara = m[x - 1];
        m[x - 1] = m[y - 1];
        m[y - 1] = sementara;
    }
    for (int i = 0; i < b; i++) {
        for (int j = 0; j < k; j++) {
            if (j > 0) {
                cout << " ";
            }
            cout << m[i][j];
        }
        cout << endl;
    }
    for (int i = 0; i < b; i++) {
        delete[] m[i];
    }
    delete[] m;'''), wajib=PM,
     id=("Menukar Baris Tanpa Menyalin", "Pada matriks dinamis `int **m`, tiap `m[i]` adalah **pointer ke satu baris**. Untuk menukar dua baris, isinya tidak perlu dipindahkan satu per satu: cukup tukar kedua pointernya, memakai satu variabel `int *` sementara. Berapa pun panjang barisnya, pekerjaannya sama ringannya.\n\n"
         "Baca matriks b × k ke dalam matriks dinamis. Lalu baca q perintah tukar; tiap perintah berisi dua nomor baris x dan y (baris pertama bernomor 1; x boleh sama dengan y). Kerjakan semuanya berurutan dengan menukar pointer baris, lalu cetak matriksnya dan hapus semua memorinya.\n\n"
         "Untuk matriks\n\n```\n1 2\n3 4\n5 6\n```\n\ndan perintah `1 3` lalu `2 3`, keluarannya:\n\n```\n5 6\n1 2\n3 4\n```" + PM_ID,
         "Baris pertama: b dan k. Lalu b baris berisi k bilangan. Lalu q, dan q baris berisi x dan y.", "b baris berisi k bilangan: matriks sesudah semua pertukaran.", "1 ≤ b ≤ 6; 1 ≤ k ≤ 5; 1 ≤ q ≤ 6; 1 ≤ x, y ≤ b; tiap bilangan antara 0 dan 99"),
     en=("Swapping Rows without Copying", "In a dynamic matrix `int **m` every `m[i]` is a **pointer to one row**. To swap two rows their contents need not be moved one by one: just swap the two pointers, using one temporary `int *` variable. However long the rows are, the work stays equally light.\n\n"
         "Read a b × k matrix into a dynamic matrix. Then read q swap commands; each holds two row numbers x and y (the first row has number 1; x may equal y). Carry them out in order by swapping row pointers, then print the matrix and delete all its memory.\n\n"
         "For the matrix\n\n```\n1 2\n3 4\n5 6\n```\n\nand the commands `1 3` then `2 3`, the output is:\n\n```\n5 6\n1 2\n3 4\n```" + PM_EN,
         "First line: b and k. Then b lines of k numbers. Then q, and q lines with x and y.", "b lines of k numbers: the matrix after all swaps.", "1 ≤ b ≤ 6; 1 ≤ k ≤ 5; 1 ≤ q ≤ 6; 1 ≤ x, y ≤ b; each number is between 0 and 99"),
     ar=("تبديل الصفوف دون نسخ", "في المصفوفة الثنائية الديناميكية `int **m` كل `m[i]` **مؤشر إلى صف واحد**. لتبديل صفين لا حاجة إلى نقل محتواهما عنصرًا عنصرًا: يكفي تبديل المؤشرين باستعمال متغير مؤقت واحد من النوع `int *`. ومهما طال الصف يبقى العمل خفيفًا.\n\n"
         "اقرأ مصفوفة b × k في مصفوفة ديناميكية. ثم اقرأ q أمر تبديل؛ في كل أمر رقما صفين x و y (رقم الصف الأول 1؛ ويجوز أن يساوي x العدد y). نفّذها بالترتيب بتبديل مؤشرات الصفوف، ثم اطبع المصفوفة واحذف كل ذاكرتها.\n\n"
         "للمصفوفة\n\n```\n1 2\n3 4\n5 6\n```\n\nوالأمرين `1 3` ثم `2 3` يكون المخرج:\n\n```\n5 6\n1 2\n3 4\n```" + PM_AR,
         "السطر الأول: b و k. ثم b سطرًا فيها k عددًا. ثم q، و q سطرًا فيها x و y.", "b سطرًا فيها k عددًا: المصفوفة بعد كل التبديلات.", "1 ≤ b ≤ 6؛ 1 ≤ k ≤ 5؛ 1 ≤ q ≤ 6؛ 1 ≤ x, y ≤ b؛ كل عدد بين 0 و 99"))

soal("urut-lewat-pointer", "sedang", "trimmed",
     "n = {2: 1, 3: 20}.get(i, " + dua(3, 5, 9) + ")\na = [r.randint(1, 50) for _ in range(n)]\nif i == 4:\n    a = [r.randint(1, 3) for _ in range(n)]\nif i == 5:\n    a = sorted(a, reverse=True)\nprint(n)\nprint(*a)\n",
     cpp(r'''    int a[20];
    int *p[20];
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        p[i] = a + i;
    }
    for (int putaran = 0; putaran < n - 1; putaran++) {
        for (int j = 0; j < n - 1 - putaran; j++) {
            if (*p[j] > *p[j + 1]) {
                int *sementara = p[j];
                p[j] = p[j + 1];
                p[j + 1] = sementara;
            }
        }
    }
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << *p[i];
    }
    cout << endl;
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << p[i] - a;
    }
    cout << endl;
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;'''), wajib=P,
     id=("Mengurutkan Tanpa Memindahkan Data", "Kadang data tidak boleh dipindah-pindah, tetapi tetap perlu dilihat dalam keadaan terurut. Jalan keluarnya: yang diurutkan adalah **array berisi pointer** ke data itu.\n\n"
         "Baca n bilangan ke array `a`. Buat array pointer `int *p[20]` dengan `p[i]` menunjuk ke `a[i]`. Urutkan **pointer-pointernya** dengan bubble sort berdasarkan nilai yang ditunjuk, dari kecil ke besar: dua pointer bertetangga ditukar hanya bila `*p[j] > *p[j + 1]` (jadi nilai yang sama tetap dalam urutan aslinya). Array `a` sendiri tidak diubah.\n\n"
         "Cetak tiga baris: nilai-nilai `*p[i]`; indeks asal tiap nilai itu di `a`, yaitu `p[i] - a`; dan isi `a` yang tidak berubah.\n\n"
         "Untuk `30 10 20 10 40` keluarannya:\n\n```\n10 10 20 30 40\n1 3 2 0 4\n30 10 20 10 40\n```" + P_ID,
         "Baris pertama: n. Baris kedua: n bilangan bulat.", "Tiga baris: nilai terurut, indeks asalnya (dari 0), dan array semula.", "1 ≤ n ≤ 20; tiap bilangan antara 1 dan 50"),
     en=("Sorting without Moving the Data", "Sometimes data must not be moved around but still has to be seen in sorted order. The way out: what gets sorted is an **array of pointers** to the data.\n\n"
         "Read n numbers into an array `a`. Make an array of pointers `int *p[20]` with `p[i]` pointing to `a[i]`. Sort **the pointers** with bubble sort by the values they point to, from small to large: two neighbouring pointers are swapped only when `*p[j] > *p[j + 1]` (so equal values keep their original order). The array `a` itself is not changed.\n\n"
         "Print three lines: the values `*p[i]`; the original index of each of those values in `a`, which is `p[i] - a`; and the unchanged contents of `a`.\n\n"
         "For `30 10 20 10 40` the output is:\n\n```\n10 10 20 30 40\n1 3 2 0 4\n30 10 20 10 40\n```" + P_EN,
         "First line: n. Second line: n integers.", "Three lines: the sorted values, their original indices (from 0), and the original array.", "1 ≤ n ≤ 20; each number is between 1 and 50"),
     ar=("الترتيب دون نقل البيانات", "أحيانًا لا يجوز نقل البيانات من مواضعها، لكن يلزم رؤيتها مرتبة. الحل: ما يُرتَّب هو **مصفوفة مؤشرات** إلى تلك البيانات.\n\n"
         "اقرأ n عددًا في المصفوفة `a`. أنشئ مصفوفة مؤشرات `int *p[20]` حيث `p[i]` يشير إلى `a[i]`. رتّب **المؤشرات** بطريقة الفقاعات بحسب القيم المشار إليها من الأصغر إلى الأكبر: لا يُبدَّل مؤشران متجاوران إلا إذا كان `*p[j] > *p[j + 1]` (فتبقى القيم المتساوية بترتيبها الأصلي). المصفوفة `a` نفسها لا تتغير.\n\n"
         "اطبع ثلاثة أسطر: القيم `*p[i]`؛ والفهرس الأصلي لكل قيمة في `a` أي `p[i] - a`؛ ومحتوى `a` الذي لم يتغير.\n\n"
         "عند `30 10 20 10 40` يكون المخرج:\n\n```\n10 10 20 30 40\n1 3 2 0 4\n30 10 20 10 40\n```" + P_AR,
         "السطر الأول: n. السطر الثاني: n عددًا صحيحًا.", "ثلاثة أسطر: القيم مرتبة، وفهارسها الأصلية (من 0)، والمصفوفة الأصلية.", "1 ≤ n ≤ 20؛ كل عدد بين 1 و 50"))

# ================================== SULIT (4) ==================================

soal("tumpukan-dinamis", "sulit", "trimmed",
     "q = " + dua(6, 8, 11) + " if i < 2 else r.randint(5, 30)\nbaris = []\nfor t in range(q):\n    x = r.random()\n    if i == 3 or x < 0.55:\n        baris.append('push %d' % r.randint(1, 99))\n    elif x < 0.85:\n        baris.append('pop')\n    else:\n        baris.append('puncak')\nif i == 2:\n    baris[0] = 'pop'\n    baris[1] = 'puncak'\nprint(q)\nprint('\\n'.join(baris))\n",
     cpp(r'''    int kapasitas = 2;
    int banyak = 0;
    int *t = new int[kapasitas];
    int q;
    cin >> q;
    for (int langkah = 0; langkah < q; langkah++) {
        string perintah;
        cin >> perintah;
        if (perintah == "push") {
            int x;
            cin >> x;
            if (banyak == kapasitas) {
                int *baru = new int[kapasitas * 2];
                for (int i = 0; i < banyak; i++) {
                    baru[i] = t[i];
                }
                delete[] t;
                t = baru;
                kapasitas = kapasitas * 2;
                cout << "kapasitas " << kapasitas << endl;
            }
            t[banyak] = x;
            banyak++;
        } else if (perintah == "pop") {
            if (banyak == 0) {
                cout << "kosong" << endl;
            } else {
                banyak--;
                cout << t[banyak] << endl;
            }
        } else {
            if (banyak == 0) {
                cout << "kosong" << endl;
            } else {
                cout << t[banyak - 1] << endl;
            }
        }
    }
    cout << "sisa " << banyak << endl;
    delete[] t;''', "string"), wajib=M,
     id=("Tumpukan yang Membesar Sendiri", "Tumpukan (*stack*) menyimpan bilangan seperti tumpukan piring: yang terakhir ditaruh adalah yang pertama diambil. Buat tumpukan bilangan bulat yang **mengurus tempatnya sendiri** dengan array dinamis.\n\n"
         "Perintahnya:\n\n- `push x` — taruh x di puncak. Tidak mencetak apa-apa, kecuali bila tumpukan harus membesar (lihat di bawah).\n- `pop` — ambil bilangan di puncak dan cetak. Bila tumpukan kosong, cetak `kosong`.\n- `puncak` — cetak bilangan di puncak tanpa mengambilnya. Bila tumpukan kosong, cetak `kosong`.\n\n"
         "Aturan tempatnya: kapasitas awal 2. Bila ada `push` padahal banyak isi sama dengan kapasitas, buat array baru berkapasitas **dua kali** yang lama, salin isinya, `delete[]` array lama, cetak `kapasitas K` (K kapasitas baru), baru kemudian taruh x. Kapasitas tidak pernah mengecil.\n\n"
         "Setelah semua perintah, cetak `sisa N` dengan N banyak bilangan yang masih ada, lalu hapus arraynya.\n\n"
         "Untuk masukan\n\n```\n8\npush 5\npush 8\npush 3\npuncak\npop\npop\npop\npop\n```\n\nkeluarannya:\n\n```\nkapasitas 4\n3\n3\n8\n5\nkosong\nsisa 0\n```" + M_ID,
         "Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.", "Keluaran tiap perintah sesuai aturan di atas, lalu baris `sisa N`.", "1 ≤ q ≤ 30; 1 ≤ x ≤ 99"),
     en=("A Stack that Grows by Itself", "A stack keeps numbers like a pile of plates: the last one put on is the first one taken off. Build a stack of integers that **manages its own storage** with a dynamic array.\n\n"
         "The commands:\n\n- `push x` — put x on top. Prints nothing, unless the stack has to grow (see below).\n- `pop` — take the top number off and print it. If the stack is empty, print `kosong` (empty).\n- `puncak` (top) — print the top number without taking it off. If the stack is empty, print `kosong`.\n\n"
         "The storage rule: the initial capacity is 2. When a `push` arrives while the number of items equals the capacity, create a new array with **twice** the old capacity, copy the items, `delete[]` the old array, print `kapasitas K` (K is the new capacity), and only then put x. The capacity never shrinks.\n\n"
         "After all commands print `sisa N` (remaining) where N is the number of items still there, then delete the array.\n\n"
         "For the input\n\n```\n8\npush 5\npush 8\npush 3\npuncak\npop\npop\npop\npop\n```\n\nthe output is:\n\n```\nkapasitas 4\n3\n3\n8\n5\nkosong\nsisa 0\n```" + M_EN,
         "First line: the number of commands q. Then q lines, one command each.", "The output of each command by the rules above, then the line `sisa N`.", "1 ≤ q ≤ 30; 1 ≤ x ≤ 99"),
     ar=("مكدس يكبر تلقائيًّا", "المكدس (*stack*) يحفظ الأعداد كرصّة أطباق: آخر ما يوضع أول ما يُؤخذ. ابنِ مكدسًا لأعداد صحيحة **يدير مساحته بنفسه** بمصفوفة ديناميكية.\n\n"
         "الأوامر:\n\n- `push x` — ضع x في القمة. لا يطبع شيئًا إلا إذا وجب تكبير المكدس (انظر أدناه).\n- `pop` — خذ العدد الذي في القمة واطبعه. إن كان المكدس فارغًا فاطبع `kosong` (فارغ).\n- `puncak` (القمة) — اطبع العدد الذي في القمة دون أخذه. إن كان المكدس فارغًا فاطبع `kosong`.\n\n"
         "قاعدة المساحة: السعة الابتدائية 2. إذا جاء `push` وعدد العناصر يساوي السعة فأنشئ مصفوفة جديدة سعتها **ضعف** القديمة، وانسخ العناصر، ونفّذ `delete[]` للقديمة، واطبع `kapasitas K` (K السعة الجديدة)، وبعد ذلك ضع x. السعة لا تصغر أبدًا.\n\n"
         "بعد كل الأوامر اطبع `sisa N` (الباقي) حيث N عدد العناصر الباقية، ثم احذف المصفوفة.\n\n"
         "للمدخل\n\n```\n8\npush 5\npush 8\npush 3\npuncak\npop\npop\npop\npop\n```\n\nيكون المخرج:\n\n```\nkapasitas 4\n3\n3\n8\n5\nkosong\nsisa 0\n```" + M_AR,
         "السطر الأول: عدد الأوامر q. ثم q سطرًا في كل منها أمر واحد.", "مخرج كل أمر بحسب القواعد أعلاه، ثم السطر `sisa N`.", "1 ≤ q ≤ 30؛ 1 ≤ x ≤ 99"))

soal("antrean-dinamis", "sulit", "trimmed",
     "q = " + dua(6, 8, 11) + " if i < 2 else r.randint(5, 30)\nbaris = []\nfor t in range(q):\n    if i == 3 or r.random() < 0.6:\n        baris.append('masuk %d' % r.randint(1, 99))\n    else:\n        baris.append('keluar')\nif i == 2:\n    baris[0] = 'keluar'\nif i == 4:\n    baris[-1] = 'keluar'\nprint(q)\nprint('\\n'.join(baris))\n",
     cpp(r'''    int kapasitas = 2;
    int banyak = 0;
    int depan = 0;
    int *a = new int[kapasitas];
    int q;
    cin >> q;
    for (int langkah = 0; langkah < q; langkah++) {
        string perintah;
        cin >> perintah;
        if (perintah == "masuk") {
            int x;
            cin >> x;
            if (banyak == kapasitas) {
                int *baru = new int[kapasitas * 2];
                for (int i = 0; i < banyak; i++) {
                    baru[i] = a[(depan + i) % kapasitas];
                }
                delete[] a;
                a = baru;
                depan = 0;
                kapasitas = kapasitas * 2;
                cout << "kapasitas " << kapasitas << endl;
            }
            a[(depan + banyak) % kapasitas] = x;
            banyak++;
        } else {
            if (banyak == 0) {
                cout << "kosong" << endl;
            } else {
                cout << a[depan] << endl;
                depan = (depan + 1) % kapasitas;
                banyak--;
            }
        }
    }
    cout << "sisa:";
    if (banyak == 0) {
        cout << " kosong";
    }
    for (int i = 0; i < banyak; i++) {
        cout << " " << a[(depan + i) % kapasitas];
    }
    cout << endl;
    delete[] a;''', "string"), wajib=M,
     id=("Antrean yang Membesar Sendiri", "Antrean (*queue*) bekerja seperti antrean loket: yang masuk lebih dulu keluar lebih dulu. Buat antrean bilangan bulat di atas array dinamis.\n\n"
         "Perintahnya:\n\n- `masuk x` — x bergabung di belakang antrean. Tidak mencetak apa-apa, kecuali bila antrean harus membesar.\n- `keluar` — bilangan terdepan keluar dan dicetak. Bila antrean kosong, cetak `kosong`.\n\n"
         "Aturan tempatnya: kapasitas awal 2. Antrean disebut penuh bila **banyak bilangan yang sedang mengantre** sama dengan kapasitas; tempat yang ditinggalkan bilangan yang sudah keluar dihitung kosong dan harus bisa dipakai lagi (misalnya dengan indeks yang berputar, `(depan + i) % kapasitas`, atau dengan menggeser isi). "
         "Bila ada `masuk` padahal antrean penuh: buat array baru berkapasitas **dua kali** yang lama, salin isi antrean berurutan dari yang terdepan, `delete[]` array lama, cetak `kapasitas K`, baru kemudian masukkan x.\n\n"
         "Setelah semua perintah, cetak `sisa:` diikuti bilangan-bilangan yang masih mengantre dari depan ke belakang, atau `sisa: kosong`.\n\n"
         "Untuk masukan\n\n```\n8\nmasuk 4\nmasuk 7\nkeluar\nmasuk 1\nmasuk 9\nkeluar\nkeluar\nmasuk 2\n```\n\nkeluarannya:\n\n```\n4\nkapasitas 4\n7\n1\nsisa: 9 2\n```\n\n"
         "`masuk 1` tidak memperbesar antrean karena saat itu hanya satu bilangan yang mengantre." + M_ID,
         "Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.", "Keluaran tiap perintah sesuai aturan di atas, lalu baris `sisa: …`.", "1 ≤ q ≤ 30; 1 ≤ x ≤ 99"),
     en=("A Queue that Grows by Itself", "A queue works like a line at a counter: who comes in first goes out first. Build a queue of integers on top of a dynamic array.\n\n"
         "The commands:\n\n- `masuk x` (enter) — x joins the back of the queue. Prints nothing, unless the queue has to grow.\n- `keluar` (leave) — the front number leaves and is printed. If the queue is empty, print `kosong` (empty).\n\n"
         "The storage rule: the initial capacity is 2. The queue is full when **the number of items currently waiting** equals the capacity; the places left by numbers that have gone count as free and must be usable again (for example with a wrapping index, `(depan + i) % kapasitas`, or by shifting the contents). "
         "When a `masuk` arrives while the queue is full: create a new array with **twice** the old capacity, copy the queue in order starting from the front, `delete[]` the old array, print `kapasitas K`, and only then let x in.\n\n"
         "After all commands print `sisa:` (remaining) followed by the numbers still waiting from front to back, or `sisa: kosong`.\n\n"
         "For the input\n\n```\n8\nmasuk 4\nmasuk 7\nkeluar\nmasuk 1\nmasuk 9\nkeluar\nkeluar\nmasuk 2\n```\n\nthe output is:\n\n```\n4\nkapasitas 4\n7\n1\nsisa: 9 2\n```\n\n"
         "`masuk 1` does not grow the queue because only one number is waiting at that moment." + M_EN,
         "First line: the number of commands q. Then q lines, one command each.", "The output of each command by the rules above, then the line `sisa: …`.", "1 ≤ q ≤ 30; 1 ≤ x ≤ 99"),
     ar=("طابور يكبر تلقائيًّا", "الطابور (*queue*) يعمل كصفّ أمام شبّاك: من يدخل أولًا يخرج أولًا. ابنِ طابورًا لأعداد صحيحة فوق مصفوفة ديناميكية.\n\n"
         "الأوامر:\n\n- `masuk x` (ادخل) — ينضم x إلى آخر الطابور. لا يطبع شيئًا إلا إذا وجب تكبير الطابور.\n- `keluar` (اخرج) — يخرج العدد الذي في المقدمة ويُطبع. إن كان الطابور فارغًا فاطبع `kosong` (فارغ).\n\n"
         "قاعدة المساحة: السعة الابتدائية 2. يُعدّ الطابور ممتلئًا إذا كان **عدد العناصر المنتظرة حاليًّا** يساوي السعة؛ والأماكن التي تركتها الأعداد الخارجة تُحسب فارغة ويجب أن يمكن استعمالها من جديد (مثلًا بفهرس دوّار `(depan + i) % kapasitas` أو بإزاحة المحتوى). "
         "إذا جاء `masuk` والطابور ممتلئ: أنشئ مصفوفة جديدة سعتها **ضعف** القديمة، وانسخ الطابور بالترتيب بدءًا من المقدمة، ونفّذ `delete[]` للقديمة، واطبع `kapasitas K`، وبعد ذلك أدخل x.\n\n"
         "بعد كل الأوامر اطبع `sisa:` (الباقي) تليها الأعداد المنتظرة من المقدمة إلى الآخر، أو `sisa: kosong`.\n\n"
         "للمدخل\n\n```\n8\nmasuk 4\nmasuk 7\nkeluar\nmasuk 1\nmasuk 9\nkeluar\nkeluar\nmasuk 2\n```\n\nيكون المخرج:\n\n```\n4\nkapasitas 4\n7\n1\nsisa: 9 2\n```\n\n"
         "الأمر `masuk 1` لا يكبّر الطابور لأن عددًا واحدًا فقط كان ينتظر عندئذ." + M_AR,
         "السطر الأول: عدد الأوامر q. ثم q سطرًا في كل منها أمر واحد.", "مخرج كل أمر بحسب القواعد أعلاه، ثم السطر `sisa: …`.", "1 ≤ q ≤ 30؛ 1 ≤ x ≤ 99"))

soal("penyangga-teks", "sulit", "trimmed",
     KATA + "q = " + dua(3, 4, 6) + " if i < 2 else r.randint(3, 12)\nprint(q)\nfor t in range(q):\n    if t == 0 or r.random() < 0.7:\n        if i < 2:\n            k = r.choice(KATA)\n        elif i == 3 and t == 0:\n            k = " + HURUF.format("40") + "\n        else:\n            k = " + HURUF.format("r.randint(1, 9)") + "\n        print('tambah', k)\n    else:\n        print('hapus', 100 if i == 4 and t == q - 1 else r.randint(1, 12))\n",
     program(r'''
int panjang(const char *s) {
    const char *p = s;
    while (*p != '\0') {
        p++;
    }
    return p - s;
}

void salin(char *tujuan, const char *sumber) {
    while (*sumber != '\0') {
        *tujuan = *sumber;
        tujuan++;
        sumber++;
    }
    *tujuan = '\0';
}''', r'''    int kapasitas = 8;
    int isi = 0;
    char *teks = new char[kapasitas];
    *teks = '\0';
    int q;
    cin >> q;
    for (int langkah = 0; langkah < q; langkah++) {
        string perintah;
        cin >> perintah;
        if (perintah == "tambah") {
            char kata[41];
            cin >> kata;
            int n = panjang(kata);
            if (isi + n + 1 > kapasitas) {
                while (isi + n + 1 > kapasitas) {
                    kapasitas = kapasitas * 2;
                }
                char *baru = new char[kapasitas];
                salin(baru, teks);
                delete[] teks;
                teks = baru;
                cout << "kapasitas " << kapasitas << endl;
            }
            salin(teks + isi, kata);
            isi = isi + n;
        } else {
            int k;
            cin >> k;
            if (k > isi) {
                k = isi;
            }
            isi = isi - k;
            *(teks + isi) = '\0';
        }
    }
    if (isi == 0) {
        cout << "(kosong)" << endl;
    } else {
        cout << teks << endl;
    }
    cout << "panjang " << isi << " kapasitas " << kapasitas << endl;
    delete[] teks;''', "string"), wajib=M,
     id=("Penyangga Teks", "Tipe `string` bisa memanjang sendiri. Di soal ini kamu membuat versi kecilnya: sebuah **penyangga teks** berupa array `char` dinamis yang selalu diakhiri `'\\0'`. Teksnya sendiri tidak boleh disimpan di `string`.\n\n"
         "Perintahnya:\n\n- `tambah kata` — sambungkan `kata` di ujung teks (tanpa spasi).\n- `hapus k` — buang k huruf terakhir; bila teksnya lebih pendek dari k, teks menjadi kosong. Kapasitas tidak berubah.\n\n"
         "Aturan tempatnya: kapasitas awal 8 `char`, dan satu tempat selalu dipakai `'\\0'`. Jadi `tambah` muat bila panjang teks + panjang kata + 1 ≤ kapasitas. Bila tidak muat: **gandakan** kapasitas berulang-ulang sampai muat, buat **satu** array baru sebesar kapasitas akhir itu, salin teks lama, `delete[]` array lama, dan cetak `kapasitas K` satu kali (K kapasitas baru). Baru kemudian sambungkan katanya.\n\n"
         "Setelah semua perintah, cetak teksnya (atau `(kosong)` bila kosong), lalu `panjang P kapasitas K`.\n\n"
         "Untuk masukan\n\n```\n4\ntambah halo\ntambah dunia\nhapus 3\ntambah pemrograman\n```\n\nkeluarannya:\n\n```\nkapasitas 16\nkapasitas 32\nhalodupemrograman\npanjang 17 kapasitas 32\n```\n\n"
         "Kata yang panjang bisa membuat kapasitas melompat: dari 8 langsung ke 32 bila 16 belum cukup, dan yang dicetak hanya `kapasitas 32`.\n\nTulis sendiri fungsi `panjang` dan `salin` dengan `char *`; jangan memakai `strlen`, `strcpy`, atau `strcat`." + M_ID,
         "Baris pertama: banyak perintah q. Lalu q baris, masing-masing satu perintah.", "Satu baris `kapasitas K` untuk tiap `tambah` yang memperbesar penyangga, lalu teks akhirnya, lalu `panjang P kapasitas K`.", "1 ≤ q ≤ 12; tiap kata terdiri atas 1 sampai 40 huruf kecil; 1 ≤ k ≤ 100"),
     en=("A Text Buffer", "The type `string` can grow by itself. In this problem you build a small version of it: a **text buffer** that is a dynamic `char` array always ended by `'\\0'`. The text itself may not be kept in a `string`.\n\n"
         "The commands:\n\n- `tambah kata` (append word) — join `kata` to the end of the text (no space).\n- `hapus k` (remove) — drop the last k letters; if the text is shorter than k, it becomes empty. The capacity does not change.\n\n"
         "The storage rule: the initial capacity is 8 `char`s, and one place is always used by `'\\0'`. So a `tambah` fits when text length + word length + 1 ≤ capacity. When it does not fit: **double** the capacity again and again until it fits, create **one** new array of that final capacity, copy the old text, `delete[]` the old array, and print `kapasitas K` once (K is the new capacity). Only then append the word.\n\n"
         "After all commands print the text (or `(kosong)` when it is empty), then `panjang P kapasitas K` (length P capacity K).\n\n"
         "For the input\n\n```\n4\ntambah halo\ntambah dunia\nhapus 3\ntambah pemrograman\n```\n\nthe output is:\n\n```\nkapasitas 16\nkapasitas 32\nhalodupemrograman\npanjang 17 kapasitas 32\n```\n\n"
         "A long word can make the capacity jump: from 8 straight to 32 when 16 is not enough, and only `kapasitas 32` is printed.\n\nWrite the functions `panjang` (length) and `salin` (copy) yourself with `char *`; do not use `strlen`, `strcpy` or `strcat`." + M_EN,
         "First line: the number of commands q. Then q lines, one command each.", "One line `kapasitas K` for each `tambah` that enlarges the buffer, then the final text, then `panjang P kapasitas K`.", "1 ≤ q ≤ 12; each word has 1 to 40 lowercase letters; 1 ≤ k ≤ 100"),
     ar=("مخزن نصي", "النوع `string` يطول تلقائيًّا. في هذه المسألة تبني نسخة صغيرة منه: **مخزنًا نصيًّا** هو مصفوفة `char` ديناميكية تنتهي دائمًا بـ `'\\0'`. لا يجوز حفظ النص نفسه في `string`.\n\n"
         "الأوامر:\n\n- `tambah kata` (أضف كلمة) — صِل `kata` بآخر النص (بلا مسافة).\n- `hapus k` (احذف) — احذف آخر k حرفًا؛ وإن كان النص أقصر من k صار فارغًا. السعة لا تتغير.\n\n"
         "قاعدة المساحة: السعة الابتدائية 8 محارف `char`، وموضع واحد يشغله دائمًا `'\\0'`. فالأمر `tambah` يتسع إذا كان طول النص + طول الكلمة + 1 ≤ السعة. وإن لم يتسع: **ضاعف** السعة مرة بعد مرة حتى يتسع، وأنشئ مصفوفة جديدة **واحدة** بتلك السعة النهائية، وانسخ النص القديم، ونفّذ `delete[]` للقديمة، واطبع `kapasitas K` مرة واحدة (K السعة الجديدة). وبعد ذلك صِل الكلمة.\n\n"
         "بعد كل الأوامر اطبع النص (أو `(kosong)` إن كان فارغًا) ثم `panjang P kapasitas K` (الطول P والسعة K).\n\n"
         "للمدخل\n\n```\n4\ntambah halo\ntambah dunia\nhapus 3\ntambah pemrograman\n```\n\nيكون المخرج:\n\n```\nkapasitas 16\nkapasitas 32\nhalodupemrograman\npanjang 17 kapasitas 32\n```\n\n"
         "الكلمة الطويلة قد تجعل السعة تقفز: من 8 إلى 32 مباشرة إذا لم تكفِ 16، ولا يُطبع إلا `kapasitas 32`.\n\nاكتب بنفسك الدالتين `panjang` (الطول) و `salin` (انسخ) باستعمال `char *`؛ لا تستعمل `strlen` ولا `strcpy` ولا `strcat`." + M_AR,
         "السطر الأول: عدد الأوامر q. ثم q سطرًا في كل منها أمر واحد.", "سطر `kapasitas K` لكل `tambah` يكبّر المخزن، ثم النص النهائي، ثم `panjang P kapasitas K`.", "1 ≤ q ≤ 12؛ كل كلمة من 1 إلى 40 حرفًا صغيرًا؛ 1 ≤ k ≤ 100"))

soal("gabung-banyak-array", "sulit", "trimmed",
     "k = (2 + i) if i < 2 else r.randint(2, 5)\nprint(k)\nfor _ in range(k):\n    n = r.randint(1, 4 if i < 2 else 8)\n    a = sorted(r.randint(-20, 30) for _ in range(n))\n    if i == 2:\n        a = [7] * n\n    print(n, *a)\n",
     program(r'''
int *gabung(const int *a, int n, const int *b, int m) {
    int *c = new int[n + m];
    int i = 0;
    int j = 0;
    int k = 0;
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
    return c;
}

void cetak(const int *a, int n) {
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i];
    }
    cout << endl;
}''', r'''    int k;
    cin >> k;
    int **baris = new int *[k];
    int *ukuran = new int[k];
    for (int i = 0; i < k; i++) {
        cin >> ukuran[i];
        baris[i] = new int[ukuran[i]];
        for (int j = 0; j < ukuran[i]; j++) {
            cin >> baris[i][j];
        }
    }
    int *hasil = new int[0];
    int total = 0;
    for (int i = 0; i < k; i++) {
        int *baru = gabung(hasil, total, baris[i], ukuran[i]);
        delete[] hasil;
        hasil = baru;
        total = total + ukuran[i];
    }
    int banyakUnik = 0;
    for (int i = 0; i < total; i++) {
        if (i == 0 || hasil[i] != hasil[i - 1]) {
            banyakUnik++;
        }
    }
    int *unik = new int[banyakUnik];
    int u = 0;
    for (int i = 0; i < total; i++) {
        if (i == 0 || hasil[i] != hasil[i - 1]) {
            unik[u] = hasil[i];
            u++;
        }
    }
    cout << total << endl;
    cetak(hasil, total);
    cout << banyakUnik << endl;
    cetak(unik, banyakUnik);
    for (int i = 0; i < k; i++) {
        delete[] baris[i];
    }
    delete[] baris;
    delete[] ukuran;
    delete[] hasil;
    delete[] unik;'''), wajib=M,
     id=("Menggabung Banyak Array Terurut", "Ada k daftar bilangan, masing-masing **sudah terurut naik** dan panjangnya boleh berbeda-beda. Gabungkan semuanya menjadi satu daftar terurut, lalu buat juga daftar tanpa bilangan kembar.\n\n"
         "Tulis fungsi\n\n`int *gabung(const int *a, int n, const int *b, int m)`\n\nyang membuat array dinamis **baru** berukuran n + m berisi gabungan terurut dari dua array terurut, lalu mengembalikan pointernya. Cara menggabung: bandingkan elemen terdepan kedua array yang belum diambil, ambil yang lebih kecil, ulangi; lalu salin sisanya. Array yang dikembalikan menjadi tanggung jawab pemanggil untuk di-`delete[]`.\n\n"
         "Di `main`: simpan k daftar itu sebagai array bergerigi (`int **`). Mulai dari hasil kosong, gabungkan daftar satu per satu ke hasil; setiap kali, array hasil yang lama dihapus dan diganti yang baru. Setelah itu buat satu array dinamis lagi, **tepat sebesar banyaknya nilai yang berbeda**, berisi hasil tanpa kembaran.\n\n"
         "Cetak empat baris: banyak seluruh bilangan; hasil gabungan; banyak nilai yang berbeda; nilai-nilai berbeda itu.\n\n"
         "Untuk masukan\n\n```\n3\n3 1 4 9\n2 4 4\n1 -2\n```\n\nkeluarannya:\n\n```\n6\n-2 1 4 4 4 9\n4\n-2 1 4 9\n```\n\nSemua memori yang diminta dengan `new[]` harus dikembalikan." + M_ID,
         "Baris pertama: k. Lalu k baris: panjang daftar n, diikuti n bilangan bulat terurut naik.", "Empat baris: banyak seluruh bilangan, gabungan terurut, banyak nilai berbeda, nilai-nilai berbeda terurut.", "2 ≤ k ≤ 5; 1 ≤ n ≤ 8; tiap bilangan antara −20 dan 30"),
     en=("Merging Many Sorted Arrays", "There are k lists of numbers, each **already sorted ascending** and possibly of a different length. Merge them all into one sorted list, then also build a list without repeated numbers.\n\n"
         "Write the function\n\n`int *gabung(const int *a, int n, const int *b, int m)`\n\n(gabung = merge) that creates a **new** dynamic array of size n + m holding the sorted merge of two sorted arrays and returns its pointer. How to merge: compare the first not-yet-taken elements of both arrays, take the smaller one, repeat; then copy what is left. The returned array is the caller's responsibility to `delete[]`.\n\n"
         "In `main`: store the k lists as a jagged array (`int **`). Starting from an empty result, merge the lists one by one into the result; each time the old result array is deleted and replaced by the new one. After that create one more dynamic array, **exactly as large as the number of distinct values**, holding the result without repeats.\n\n"
         "Print four lines: the total number of numbers; the merged result; the number of distinct values; those distinct values.\n\n"
         "For the input\n\n```\n3\n3 1 4 9\n2 4 4\n1 -2\n```\n\nthe output is:\n\n```\n6\n-2 1 4 4 4 9\n4\n-2 1 4 9\n```\n\nAll memory requested with `new[]` must be given back." + M_EN,
         "First line: k. Then k lines: the list length n followed by n integers sorted ascending.", "Four lines: the total count, the sorted merge, the number of distinct values, the distinct values in order.", "2 ≤ k ≤ 5; 1 ≤ n ≤ 8; each number is between −20 and 30"),
     ar=("دمج عدة مصفوفات مرتبة", "توجد k قائمة أعداد، كل منها **مرتبة تصاعديًّا سلفًا** وقد تختلف أطوالها. ادمجها كلها في قائمة مرتبة واحدة، ثم كوّن أيضًا قائمة بلا أعداد مكررة.\n\n"
         "اكتب الدالة\n\n`int *gabung(const int *a, int n, const int *b, int m)`\n\n(gabung = ادمج) التي تنشئ مصفوفة ديناميكية **جديدة** حجمها n + m تحوي الدمج المرتب لمصفوفتين مرتبتين وتُرجع مؤشرها. طريقة الدمج: قارن أول عنصرين لم يؤخذا من المصفوفتين، وخذ الأصغر، وكرّر؛ ثم انسخ الباقي. المصفوفة المُرجَعة مسؤولية المستدعي في `delete[]`.\n\n"
         "في `main`: خزّن القوائم k مصفوفةً متعرجة (`int **`). ابدأ بنتيجة فارغة وادمج القوائم واحدة بعد أخرى في النتيجة؛ وفي كل مرة تُحذف مصفوفة النتيجة القديمة وتحل محلها الجديدة. بعد ذلك أنشئ مصفوفة ديناميكية أخرى **بحجم عدد القيم المختلفة تمامًا** تحوي النتيجة بلا تكرار.\n\n"
         "اطبع أربعة أسطر: عدد الأعداد كلها؛ نتيجة الدمج؛ عدد القيم المختلفة؛ تلك القيم المختلفة.\n\n"
         "للمدخل\n\n```\n3\n3 1 4 9\n2 4 4\n1 -2\n```\n\nيكون المخرج:\n\n```\n6\n-2 1 4 4 4 9\n4\n-2 1 4 9\n```\n\nكل ذاكرة طُلبت بـ `new[]` يجب أن تُعاد." + M_AR,
         "السطر الأول: k. ثم k سطرًا: طول القائمة n يليه n عددًا صحيحًا مرتبة تصاعديًّا.", "أربعة أسطر: العدد الكلي، الدمج المرتب، عدد القيم المختلفة، القيم المختلفة مرتبة.", "2 ≤ k ≤ 5؛ 1 ≤ n ≤ 8؛ كل عدد بين −20 و 30"))

tulis(__file__, "DDP101", 11, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
