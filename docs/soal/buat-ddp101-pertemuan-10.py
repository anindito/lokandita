#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-10.json.

DDP101 pertemuan 10 — Array Multidimensi. Konsep yang diizinkan: konsep
pertemuan 1–9 ditambah ARRAY_2D. Tanpa pointer dan `new` (ukuran array adalah
konstanta, misalnya `int a[10][10];`, ukuran sebenarnya dibaca dari masukan),
tanpa struct, kelas, berkas, exception, `auto`, range-for, variabel referensi.
32 soal: 8 / 8 / 6 / 6 / 4. Tidak ada konsep yang disyaratkan di kode mahasiswa.

Silabus pertemuan 10: deklarasi dan inisialisasi array multidimensi; akses dan
manipulasi elemen; array multidimensi sebagai parameter fungsi; operasi matriks
(penjumlahan, perkalian, transpose); aplikasi (operasi matriks, simulasi papan
permainan sederhana, pengolahan data tabular).

Tidak dibuatkan soal, karena tidak bisa dinilai dari keluaran: bentuk
inisialisasi dengan kurung kurawal (`int a[2][3] = {{1, 2, 3}, {4, 5, 6}};`),
dan apakah mahasiswa benar-benar memakai fungsi berparameter array 2-D
(pernyataan soal memintanya, tetapi keluaran yang benar tanpa fungsi tetap
diterima).

    python3 docs/soal/buat-ddp101-pertemuan-10.py
"""
from bangun import cpp, program, soal, tulis

# ------------------------- potongan generator (Python) -------------------------

ALAT = '''
def mat(n, m, a, b):
    return [[r.randint(a, b) for _ in range(m)] for _ in range(n)]


def cetak(t):
    for baris in t:
        print(*baris)


def petak(t):
    for baris in t:
        print("".join(baris))

'''

# Ukuran n × m: dua tes contoh kecil dan berbeda, lalu 1 × 1, 10 × 10, lalu acak.
UK = '''if i < 2:
    n, m = 2 + i, r.randint(2, 4)
elif i == 2:
    n, m = 1, 1
elif i == 3:
    n, m = 10, 10
else:
    n, m = r.randint(1, 10), r.randint(1, 10)
'''

# Ukuran matriks persegi n × n.
UKP = '''if i < 2:
    n = 3 + i
elif i == 2:
    n = 1
elif i == 3:
    n = 10
else:
    n = r.randint(1, 10)
'''

# --------------------------- potongan solusi (C++) ---------------------------


def baca(nama="a", n="n", m="m"):
    """Perulangan bersarang yang membaca matriks `nama` berukuran n × m."""
    return ('''    for (int i = 0; i < N; i++) {
        for (int j = 0; j < M; j++) {
            cin >> A[i][j];
        }
    }
''').replace("N", n).replace("M", m).replace("A", nama)


def tampil(nama="a", n="n", m="m"):
    """Mencetak matriks: satu baris per baris matriks, dipisah satu spasi."""
    return ('''    for (int i = 0; i < N; i++) {
        for (int j = 0; j < M; j++) {
            if (j > 0) {
                cout << " ";
            }
            cout << A[i][j];
        }
        cout << endl;
    }
''').replace("N", n).replace("M", m).replace("A", nama)


BUKA = "    int n, m;\n    int a[10][10];\n    cin >> n >> m;\n" + baca()
BUKA_P = "    int n;\n    int a[10][10];\n    cin >> n;\n" + baca(m="n")

# ------------------------------ potongan teks ------------------------------

F_ID = "Baris pertama: n dan m. Lalu n baris, masing-masing berisi m bilangan bulat."
F_EN = "First line: n and m. Then n lines, each with m integers."
F_AR = "السطر الأول: n و m. ثم n سطرًا في كل منها m عددًا صحيحًا."
P_ID = "Baris pertama: n. Lalu n baris, masing-masing berisi n bilangan bulat."
P_EN = "First line: n. Then n lines, each with n integers."
P_AR = "السطر الأول: n. ثم n سطرًا في كل منها n عددًا صحيحًا."


def b_id(a, b):
    return f"1 ≤ n, m ≤ 10; tiap elemen antara {a} dan {b}".replace("-", "−")


def b_en(a, b):
    return f"1 ≤ n, m ≤ 10; each element is between {a} and {b}".replace("-", "−")


def b_ar(a, b):
    return f"1 ≤ n, m ≤ 10؛ كل عنصر بين {a} و {b}".replace("-", "−")


def bp_id(a, b):
    return f"1 ≤ n ≤ 10; tiap elemen antara {a} dan {b}".replace("-", "−")


def bp_en(a, b):
    return f"1 ≤ n ≤ 10; each element is between {a} and {b}".replace("-", "−")


def bp_ar(a, b):
    return f"1 ≤ n ≤ 10؛ كل عنصر بين {a} و {b}".replace("-", "−")


def contoh(bahasa, masuk, keluar):
    """Contoh masukan dan keluaran dalam blok kode, untuk akhir pernyataan soal."""
    kata = {"id": ("Contoh masukan:", "Keluarannya:"), "en": ("Example input:", "Its output:"),
            "ar": ("مثال على المدخل:", "مخرجه:")}[bahasa]
    return f"\n\n{kata[0]}\n\n```\n{masuk}\n```\n\n{kata[1]}\n\n```\n{keluar}\n```"


# ============================== MUDAH SEKALI (8) ==============================

soal("matriks-berurutan", "mudah_sekali", "trimmed", UK + "print(n, m)\n",
     cpp(r'''    int n, m;
    int a[10][10];
    cin >> n >> m;
    int nilai = 1;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            a[i][j] = nilai;
            nilai++;
        }
    }
''' + tampil()),
     id=("Matriks Berurutan", "Array dua dimensi menyimpan data dalam **baris dan kolom**, seperti tabel. Deklarasi `int a[10][10];` menyediakan 10 baris × 10 kolom, dan `a[i][j]` adalah elemen di baris i, kolom j (keduanya dihitung dari 0).\n\n"
         "Baca n dan m. Isi matriks n baris × m kolom dengan bilangan 1, 2, 3, … berurutan, **baris demi baris**, lalu cetak matriks itu: satu baris matriks per baris keluaran, antarbilangan dipisah satu spasi."
         + contoh("id", "2 3", "1 2 3\n4 5 6"),
         "Satu baris berisi n dan m.", "n baris, masing-masing m bilangan dipisah satu spasi.", "1 ≤ n, m ≤ 10"),
     en=("Matrix in Order", "A two-dimensional array stores data in **rows and columns**, like a table. The declaration `int a[10][10];` provides 10 rows × 10 columns, and `a[i][j]` is the element in row i, column j (both counted from 0).\n\n"
         "Read n and m. Fill a matrix of n rows × m columns with the numbers 1, 2, 3, … in order, **row by row**, then print the matrix: one matrix row per output line, numbers separated by single spaces."
         + contoh("en", "2 3", "1 2 3\n4 5 6"),
         "One line with n and m.", "n lines, each with m numbers separated by single spaces.", "1 ≤ n, m ≤ 10"),
     ar=("مصفوفة مرتبة", "المصفوفة ثنائية الأبعاد تخزن البيانات في **صفوف وأعمدة** مثل الجدول. التصريح `int a[10][10];` يوفّر 10 صفوف × 10 أعمدة، و `a[i][j]` هو العنصر في الصف i والعمود j (كلاهما يُعدّ من 0).\n\n"
         "اقرأ n و m. املأ مصفوفة من n صفًّا × m عمودًا بالأعداد 1، 2، 3، … بالترتيب **صفًّا بعد صف**، ثم اطبع المصفوفة: كل صف منها في سطر، وبين الأعداد مسافة واحدة."
         + contoh("ar", "2 3", "1 2 3\n4 5 6"),
         "سطر واحد فيه n و m.", "n سطرًا في كل منها m عددًا تفصل بينها مسافة واحدة.", "1 ≤ n, m ≤ 10"))

soal("jumlah-semua-elemen", "mudah_sekali", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\n",
     cpp(BUKA + r'''    int jumlah = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            jumlah += a[i][j];
        }
    }
    cout << jumlah << endl;'''),
     id=("Jumlah Semua Elemen", "Baca sebuah matriks n baris × m kolom ke dalam array dua dimensi, lalu cetak jumlah semua elemennya.\n\n"
         "Matriks dibaca dengan dua perulangan bersarang: perulangan luar untuk baris, perulangan dalam untuk kolom."
         + contoh("id", "2 3\n1 2 3\n4 5 6", "21"),
         F_ID, "Satu bilangan bulat: jumlah semua elemen.", b_id(-100, 100)),
     en=("Sum of All Elements", "Read a matrix of n rows × m columns into a two-dimensional array, then print the sum of all its elements.\n\n"
         "A matrix is read with two nested loops: the outer loop over the rows, the inner loop over the columns."
         + contoh("en", "2 3\n1 2 3\n4 5 6", "21"),
         F_EN, "One integer: the sum of all elements.", b_en(-100, 100)),
     ar=("مجموع كل العناصر", "اقرأ مصفوفة من n صفًّا × m عمودًا في مصفوفة ثنائية الأبعاد، ثم اطبع مجموع عناصرها كلها.\n\n"
         "تُقرأ المصفوفة بحلقتين متداخلتين: الخارجية للصفوف والداخلية للأعمدة."
         + contoh("ar", "2 3\n1 2 3\n4 5 6", "21"),
         F_AR, "عدد صحيح واحد: مجموع كل العناصر.", b_ar(-100, 100)))

soal("jumlah-tiap-baris", "mudah_sekali", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\n",
     cpp(BUKA + r'''    for (int i = 0; i < n; i++) {
        int jumlah = 0;
        for (int j = 0; j < m; j++) {
            jumlah += a[i][j];
        }
        cout << jumlah << endl;
    }'''),
     id=("Jumlah Tiap Baris", "Baca sebuah matriks n × m, lalu cetak jumlah elemen **tiap baris**, satu jumlah per baris keluaran, mulai dari baris paling atas."
         + contoh("id", "2 3\n1 2 3\n4 5 6", "6\n15"),
         F_ID, "n baris: jumlah baris ke-1, ke-2, …, ke-n.", b_id(-100, 100)),
     en=("Sum of Each Row", "Read an n × m matrix, then print the sum of the elements of **each row**, one sum per output line, starting with the top row."
         + contoh("en", "2 3\n1 2 3\n4 5 6", "6\n15"),
         F_EN, "n lines: the sum of row 1, row 2, …, row n.", b_en(-100, 100)),
     ar=("مجموع كل صف", "اقرأ مصفوفة n × m ثم اطبع مجموع عناصر **كل صف**، كل مجموع في سطر، بدءًا من الصف الأعلى."
         + contoh("ar", "2 3\n1 2 3\n4 5 6", "6\n15"),
         F_AR, "n سطرًا: مجموع الصف 1 ثم 2 … ثم n.", b_ar(-100, 100)))

soal("jumlah-tiap-kolom", "mudah_sekali", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\n",
     cpp(BUKA + r'''    for (int j = 0; j < m; j++) {
        int jumlah = 0;
        for (int i = 0; i < n; i++) {
            jumlah += a[i][j];
        }
        if (j > 0) {
            cout << " ";
        }
        cout << jumlah;
    }
    cout << endl;'''),
     id=("Jumlah Tiap Kolom", "Baca sebuah matriks n × m, lalu cetak jumlah elemen **tiap kolom** dalam satu baris, dari kolom paling kiri, dipisah satu spasi.\n\n"
         "Kali ini perulangan luar berjalan pada kolom, dan perulangan dalam pada baris."
         + contoh("id", "2 3\n1 2 3\n4 5 6", "5 7 9"),
         F_ID, "Satu baris: m bilangan, yaitu jumlah kolom ke-1 sampai ke-m.", b_id(-100, 100)),
     en=("Sum of Each Column", "Read an n × m matrix, then print the sum of the elements of **each column** on one line, starting with the leftmost column, separated by single spaces.\n\n"
         "This time the outer loop runs over the columns and the inner loop over the rows."
         + contoh("en", "2 3\n1 2 3\n4 5 6", "5 7 9"),
         F_EN, "One line: m numbers, the sums of column 1 to column m.", b_en(-100, 100)),
     ar=("مجموع كل عمود", "اقرأ مصفوفة n × m ثم اطبع مجموع عناصر **كل عمود** في سطر واحد، بدءًا من العمود الأيسر، تفصل بينها مسافة واحدة.\n\n"
         "هذه المرة تمر الحلقة الخارجية على الأعمدة والداخلية على الصفوف."
         + contoh("ar", "2 3\n1 2 3\n4 5 6", "5 7 9"),
         F_AR, "سطر واحد: m عددًا هي مجاميع الأعمدة من 1 إلى m.", b_ar(-100, 100)))

soal("elemen-terbesar-matriks", "mudah_sekali", "trimmed",
     ALAT + UK + "print(n, m)\ncetak(mat(n, m, -1000, -1) if i == 4 else mat(n, m, -1000, 1000))\n",
     cpp(BUKA + r'''    int terbesar = a[0][0];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (a[i][j] > terbesar) {
                terbesar = a[i][j];
            }
        }
    }
    cout << terbesar << endl;'''),
     id=("Elemen Terbesar", "Baca sebuah matriks n × m dan cetak elemen terbesarnya.\n\nHati-hati: semua elemen boleh jadi negatif, jadi jangan memulai pencarian dari 0. Mulailah dari elemen pertama, `a[0][0]`."
         + contoh("id", "2 3\n4 -2 7\n0 7 -5", "7"),
         F_ID, "Satu bilangan bulat: elemen terbesar.", b_id(-1000, 1000)),
     en=("Largest Element", "Read an n × m matrix and print its largest element.\n\nCareful: all elements may be negative, so do not start the search from 0. Start from the first element, `a[0][0]`."
         + contoh("en", "2 3\n4 -2 7\n0 7 -5", "7"),
         F_EN, "One integer: the largest element.", b_en(-1000, 1000)),
     ar=("أكبر عنصر", "اقرأ مصفوفة n × m واطبع أكبر عناصرها.\n\nانتبه: قد تكون كل العناصر سالبة، فلا تبدأ البحث من 0. ابدأ من العنصر الأول `a[0][0]`."
         + contoh("ar", "2 3\n4 -2 7\n0 7 -5", "7"),
         F_AR, "عدد صحيح واحد: أكبر عنصر.", b_ar(-1000, 1000)))

soal("diagonal-utama", "mudah_sekali", "trimmed", ALAT + UKP + "print(n)\ncetak(mat(n, n, -100, 100))\n",
     cpp(BUKA_P + r'''    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i][i];
    }
    cout << endl;'''),
     id=("Diagonal Utama", "Pada matriks persegi (banyak baris = banyak kolom), **diagonal utama** adalah elemen-elemen dari sudut kiri atas ke sudut kanan bawah: `a[0][0]`, `a[1][1]`, `a[2][2]`, … — elemen yang nomor baris dan nomor kolomnya sama.\n\n"
         "Baca matriks n × n dan cetak elemen diagonal utamanya dalam satu baris, dari kiri atas, dipisah satu spasi."
         + contoh("id", "3\n1 2 3\n4 5 6\n7 8 9", "1 5 9"),
         P_ID, "Satu baris: n bilangan dipisah satu spasi.", bp_id(-100, 100)),
     en=("Main Diagonal", "In a square matrix (as many rows as columns) the **main diagonal** is the elements from the top-left corner to the bottom-right corner: `a[0][0]`, `a[1][1]`, `a[2][2]`, … — the elements whose row number equals their column number.\n\n"
         "Read an n × n matrix and print the elements of its main diagonal on one line, from the top left, separated by single spaces."
         + contoh("en", "3\n1 2 3\n4 5 6\n7 8 9", "1 5 9"),
         P_EN, "One line: n numbers separated by single spaces.", bp_en(-100, 100)),
     ar=("القطر الرئيسي", "في المصفوفة المربعة (عدد الصفوف = عدد الأعمدة) **القطر الرئيسي** هو العناصر من الزاوية العليا اليسرى إلى الزاوية السفلى اليمنى: `a[0][0]`، `a[1][1]`، `a[2][2]`، … أي العناصر التي يتساوى رقم صفها ورقم عمودها.\n\n"
         "اقرأ مصفوفة n × n واطبع عناصر قطرها الرئيسي في سطر واحد، بدءًا من أعلى اليسار، تفصل بينها مسافة واحدة."
         + contoh("ar", "3\n1 2 3\n4 5 6\n7 8 9", "1 5 9"),
         P_AR, "سطر واحد: n عددًا تفصل بينها مسافة واحدة.", bp_ar(-100, 100)))

soal("hitung-kemunculan", "mudah_sekali", "trimmed",
     ALAT + UK + "print(n, m)\ncetak(mat(n, m, 0, 9))\nprint(10 if i == 5 else r.randint(0, 9))\n",
     cpp(BUKA + r'''    int x;
    cin >> x;
    int banyak = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (a[i][j] == x) {
                banyak++;
            }
        }
    }
    cout << banyak << endl;'''),
     id=("Hitung Kemunculan", "Baca sebuah matriks n × m, lalu satu bilangan x. Cetak berapa kali x muncul di dalam matriks itu (boleh jadi 0)."
         + contoh("id", "2 3\n1 2 1\n3 1 2\n1", "3"),
         F_ID + " Baris terakhir: x.", "Satu bilangan bulat: banyak elemen yang sama dengan x.", "1 ≤ n, m ≤ 10; tiap elemen antara 0 dan 9; 0 ≤ x ≤ 10"),
     en=("Count the Occurrences", "Read an n × m matrix, then one number x. Print how many times x occurs in the matrix (possibly 0)."
         + contoh("en", "2 3\n1 2 1\n3 1 2\n1", "3"),
         F_EN + " Last line: x.", "One integer: how many elements are equal to x.", "1 ≤ n, m ≤ 10; each element is between 0 and 9; 0 ≤ x ≤ 10"),
     ar=("عدّ مرات الظهور", "اقرأ مصفوفة n × m ثم عددًا واحدًا x. اطبع كم مرة يظهر x في المصفوفة (وقد يكون 0)."
         + contoh("ar", "2 3\n1 2 1\n3 1 2\n1", "3"),
         F_AR + " السطر الأخير: x.", "عدد صحيح واحد: عدد العناصر المساوية لـ x.", "1 ≤ n, m ≤ 10؛ كل عنصر بين 0 و 9؛ 0 ≤ x ≤ 10"))

soal("ambil-baris-kolom", "mudah_sekali", "trimmed",
     ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\nprint(r.randint(1, n), r.randint(1, m))\n",
     cpp(BUKA + r'''    int b, k;
    cin >> b >> k;
    for (int j = 0; j < m; j++) {
        if (j > 0) {
            cout << " ";
        }
        cout << a[b - 1][j];
    }
    cout << endl;
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << a[i][k - 1];
    }
    cout << endl;'''),
     id=("Ambil Baris dan Kolom", "Baca sebuah matriks n × m, lalu dua bilangan b dan k. Di soal ini baris dan kolom **dinomori dari 1** (baris paling atas adalah baris 1), padahal indeks array mulai dari 0.\n\n"
         "Cetak dua baris: seluruh elemen baris ke-b (dari kiri ke kanan), lalu seluruh elemen kolom ke-k (dari atas ke bawah). Antarbilangan dipisah satu spasi."
         + contoh("id", "2 3\n1 2 3\n4 5 6\n2 3", "4 5 6\n3 6"),
         F_ID + " Baris terakhir: b dan k.", "Baris pertama: elemen baris ke-b. Baris kedua: elemen kolom ke-k.", b_id(-100, 100) + "; 1 ≤ b ≤ n; 1 ≤ k ≤ m"),
     en=("Take a Row and a Column", "Read an n × m matrix, then two numbers b and k. In this problem rows and columns are **numbered from 1** (the top row is row 1), while array indices start at 0.\n\n"
         "Print two lines: all elements of row b (left to right), then all elements of column k (top to bottom). Numbers are separated by single spaces."
         + contoh("en", "2 3\n1 2 3\n4 5 6\n2 3", "4 5 6\n3 6"),
         F_EN + " Last line: b and k.", "First line: the elements of row b. Second line: the elements of column k.", b_en(-100, 100) + "; 1 ≤ b ≤ n; 1 ≤ k ≤ m"),
     ar=("استخراج صف وعمود", "اقرأ مصفوفة n × m ثم عددين b و k. في هذه المسألة **تُرقَّم الصفوف والأعمدة من 1** (الصف الأعلى هو الصف 1)، مع أن فهارس المصفوفة تبدأ من 0.\n\n"
         "اطبع سطرين: كل عناصر الصف b (من اليسار إلى اليمين)، ثم كل عناصر العمود k (من الأعلى إلى الأسفل). تفصل بين الأعداد مسافة واحدة."
         + contoh("ar", "2 3\n1 2 3\n4 5 6\n2 3", "4 5 6\n3 6"),
         F_AR + " السطر الأخير: b و k.", "السطر الأول: عناصر الصف b. السطر الثاني: عناصر العمود k.", b_ar(-100, 100) + "؛ 1 ≤ b ≤ n؛ 1 ≤ k ≤ m"))

# ================================= MUDAH (8) =================================

soal("transpose", "mudah", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\n",
     cpp(BUKA + r'''    int t[10][10];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            t[j][i] = a[i][j];
        }
    }
''' + tampil("t", "m", "n")),
     id=("Transpose", "**Transpose** sebuah matriks diperoleh dengan menukar baris dan kolomnya: baris pertama menjadi kolom pertama, baris kedua menjadi kolom kedua, dan seterusnya. Elemen `a[i][j]` pindah ke `t[j][i]`. Transpose matriks n × m berukuran m × n.\n\n"
         "Baca matriks n × m, simpan transposenya di array kedua, lalu cetak transpose itu."
         + contoh("id", "2 3\n1 2 3\n4 5 6", "1 4\n2 5\n3 6"),
         F_ID, "m baris, masing-masing n bilangan dipisah satu spasi.", b_id(-100, 100)),
     en=("Transpose", "The **transpose** of a matrix is obtained by swapping its rows and columns: the first row becomes the first column, the second row the second column, and so on. Element `a[i][j]` moves to `t[j][i]`. The transpose of an n × m matrix is m × n.\n\n"
         "Read an n × m matrix, store its transpose in a second array, then print the transpose."
         + contoh("en", "2 3\n1 2 3\n4 5 6", "1 4\n2 5\n3 6"),
         F_EN, "m lines, each with n numbers separated by single spaces.", b_en(-100, 100)),
     ar=("المنقول", "**منقول** المصفوفة ينتج من تبديل صفوفها بأعمدتها: يصير الصف الأول عمودًا أول، والصف الثاني عمودًا ثانيًا، وهكذا. العنصر `a[i][j]` ينتقل إلى `t[j][i]`. منقول مصفوفة n × m حجمه m × n.\n\n"
         "اقرأ مصفوفة n × m وخزّن منقولها في مصفوفة ثانية ثم اطبع المنقول."
         + contoh("ar", "2 3\n1 2 3\n4 5 6", "1 4\n2 5\n3 6"),
         F_AR, "m سطرًا في كل منها n عددًا تفصل بينها مسافة واحدة.", b_ar(-100, 100)))

soal("jumlah-dua-matriks", "mudah", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\ncetak(mat(n, m, -100, 100))\n",
     cpp(r'''    int n, m;
    int a[10][10], b[10][10], c[10][10];
    cin >> n >> m;
''' + baca("a") + baca("b") + r'''    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            c[i][j] = a[i][j] + b[i][j];
        }
    }
''' + tampil("c")),
     id=("Jumlah Dua Matriks", "Dua matriks yang ukurannya sama dijumlahkan elemen demi elemen: `c[i][j] = a[i][j] + b[i][j]`.\n\n"
         "Baca matriks A lalu matriks B, keduanya n × m, dan cetak matriks A + B."
         + contoh("id", "2 2\n1 2\n3 4\n10 20\n30 40", "11 22\n33 44"),
         "Baris pertama: n dan m. Lalu n baris matriks A, disusul n baris matriks B; tiap baris berisi m bilangan bulat.", "n baris, masing-masing m bilangan dipisah satu spasi: matriks A + B.", b_id(-100, 100)),
     en=("Sum of Two Matrices", "Two matrices of the same size are added element by element: `c[i][j] = a[i][j] + b[i][j]`.\n\n"
         "Read matrix A and then matrix B, both n × m, and print the matrix A + B."
         + contoh("en", "2 2\n1 2\n3 4\n10 20\n30 40", "11 22\n33 44"),
         "First line: n and m. Then the n rows of matrix A, followed by the n rows of matrix B; each row has m integers.", "n lines, each with m numbers separated by single spaces: the matrix A + B.", b_en(-100, 100)),
     ar=("مجموع مصفوفتين", "تُجمع مصفوفتان متساويتا الحجم عنصرًا بعنصر: `c[i][j] = a[i][j] + b[i][j]`.\n\n"
         "اقرأ المصفوفة A ثم المصفوفة B، وكلتاهما n × m، واطبع المصفوفة A + B."
         + contoh("ar", "2 2\n1 2\n3 4\n10 20\n30 40", "11 22\n33 44"),
         "السطر الأول: n و m. ثم صفوف المصفوفة A وعددها n، تليها صفوف المصفوفة B وعددها n؛ في كل صف m عددًا صحيحًا.", "n سطرًا في كل منها m عددًا تفصل بينها مسافة واحدة: المصفوفة A + B.", b_ar(-100, 100)))

soal("dua-diagonal", "mudah", "trimmed", ALAT + UKP + "print(n)\ncetak(mat(n, n, -100, 100))\n",
     cpp(BUKA_P + r'''    int utama = 0;
    int kedua = 0;
    for (int i = 0; i < n; i++) {
        utama += a[i][i];
        kedua += a[i][n - 1 - i];
    }
    cout << utama << endl;
    cout << kedua << endl;'''),
     id=("Dua Diagonal", "Matriks persegi punya dua diagonal. **Diagonal utama** berjalan dari kiri atas ke kanan bawah; jumlah elemennya disebut *trace*. **Diagonal kedua** berjalan dari kanan atas ke kiri bawah: di baris i, elemennya ada di kolom n − 1 − i.\n\n"
         "Baca matriks n × n. Cetak trace-nya, lalu di baris berikutnya jumlah elemen diagonal kedua."
         + contoh("id", "3\n1 2 3\n4 5 6\n7 8 10", "16\n15")
         + "\n\nTrace = 1 + 5 + 10 = 16; diagonal kedua = 3 + 5 + 7 = 15.",
         P_ID, "Baris pertama: trace. Baris kedua: jumlah diagonal kedua.", bp_id(-100, 100)),
     en=("Two Diagonals", "A square matrix has two diagonals. The **main diagonal** runs from the top left to the bottom right; the sum of its elements is called the *trace*. The **secondary diagonal** runs from the top right to the bottom left: in row i its element is in column n − 1 − i.\n\n"
         "Read an n × n matrix. Print its trace, then on the next line the sum of the secondary diagonal."
         + contoh("en", "3\n1 2 3\n4 5 6\n7 8 10", "16\n15")
         + "\n\nTrace = 1 + 5 + 10 = 16; secondary diagonal = 3 + 5 + 7 = 15.",
         P_EN, "First line: the trace. Second line: the sum of the secondary diagonal.", bp_en(-100, 100)),
     ar=("القطران", "للمصفوفة المربعة قطران. **القطر الرئيسي** يمتد من أعلى اليسار إلى أسفل اليمين، ومجموع عناصره يسمى *الأثر* (trace). **القطر الثانوي** يمتد من أعلى اليمين إلى أسفل اليسار: في الصف i يقع عنصره في العمود n − 1 − i.\n\n"
         "اقرأ مصفوفة n × n. اطبع أثرها، ثم في السطر التالي مجموع عناصر القطر الثانوي."
         + contoh("ar", "3\n1 2 3\n4 5 6\n7 8 10", "16\n15")
         + "\n\nالأثر = 1 + 5 + 10 = 16؛ القطر الثانوي = 3 + 5 + 7 = 15.",
         P_AR, "السطر الأول: الأثر. السطر الثاني: مجموع القطر الثانوي.", bp_ar(-100, 100)))

soal("posisi-terbesar", "mudah", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -9, 9) if i % 2 == 0 else mat(n, m, -50, 50))\n",
     cpp(BUKA + r'''    int baris = 0;
    int kolom = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (a[i][j] > a[baris][kolom]) {
                baris = i;
                kolom = j;
            }
        }
    }
    cout << a[baris][kolom] << endl;
    cout << baris + 1 << " " << kolom + 1 << endl;'''),
     id=("Posisi Elemen Terbesar", "Baca matriks n × m. Cetak elemen terbesarnya, lalu di baris berikutnya **posisinya**: nomor baris dan nomor kolom, keduanya dihitung dari 1.\n\n"
         "Bila elemen terbesar muncul lebih dari sekali, cetak posisi yang pertama ditemui ketika matriks dibaca baris demi baris dari kiri ke kanan."
         + contoh("id", "2 3\n4 -2 7\n0 7 -5", "7\n1 3"),
         F_ID, "Baris pertama: elemen terbesar. Baris kedua: nomor baris dan nomor kolomnya.", b_id(-50, 50)),
     en=("Position of the Largest Element", "Read an n × m matrix. Print its largest element, then on the next line **its position**: the row number and the column number, both counted from 1.\n\n"
         "If the largest element occurs more than once, print the position met first when the matrix is read row by row from left to right."
         + contoh("en", "2 3\n4 -2 7\n0 7 -5", "7\n1 3"),
         F_EN, "First line: the largest element. Second line: its row number and column number.", b_en(-50, 50)),
     ar=("موضع أكبر عنصر", "اقرأ مصفوفة n × m. اطبع أكبر عناصرها، ثم في السطر التالي **موضعه**: رقم الصف ورقم العمود، وكلاهما يُعدّ من 1.\n\n"
         "إذا تكرر أكبر عنصر فاطبع أول موضع يُصادَف عند قراءة المصفوفة صفًّا بعد صف من اليسار إلى اليمين."
         + contoh("ar", "2 3\n4 -2 7\n0 7 -5", "7\n1 3"),
         F_AR, "السطر الأول: أكبر عنصر. السطر الثاني: رقم صفه ورقم عموده.", b_ar(-50, 50)))

soal("rata-rata-siswa", "mudah", "trimmed",
     ALAT + "if i < 2:\n    n, m = 2 + i, 4 - i\nelse:\n    n, m = r.randint(1, 10), r.randint(2, 6)\nprint(n, m)\ncetak(mat(n, m, 0, 100))\n",
     cpp(BUKA + r'''    cout << fixed << setprecision(2);
    for (int i = 0; i < n; i++) {
        int jumlah = 0;
        for (int j = 0; j < m; j++) {
            jumlah += a[i][j];
        }
        double rata = (double) jumlah / m;
        cout << rata << endl;
    }''', "iomanip"),
     id=("Rata-rata Tiap Siswa", "Sebuah tabel nilai menyimpan nilai n siswa untuk m mata kuliah: tiap baris adalah satu siswa, tiap kolom satu mata kuliah.\n\n"
         "Baca tabel itu dan cetak rata-rata nilai tiap siswa, satu per baris, dengan **tepat dua angka di belakang koma** (`fixed` dan `setprecision(2)`).\n\n"
         "Ingat: jumlah nilai harus diubah dulu ke `double` sebelum dibagi, supaya pembagiannya bukan pembagian bulat."
         + contoh("id", "2 4\n80 75 90 70\n60 65 70 62", "78.75\n64.25"),
         "Baris pertama: n dan m. Lalu n baris, masing-masing m nilai bulat.", "n baris: rata-rata siswa ke-1 sampai ke-n, dua angka desimal.", "1 ≤ n ≤ 10; 2 ≤ m ≤ 6; tiap nilai antara 0 dan 100"),
     en=("Average of Each Student", "A table of marks holds the marks of n students in m subjects: each row is one student, each column one subject.\n\n"
         "Read the table and print the average mark of each student, one per line, with **exactly two digits after the decimal point** (`fixed` and `setprecision(2)`).\n\n"
         "Remember: the sum must be converted to `double` before dividing, otherwise the division is an integer division."
         + contoh("en", "2 4\n80 75 90 70\n60 65 70 62", "78.75\n64.25"),
         "First line: n and m. Then n lines, each with m integer marks.", "n lines: the average of student 1 to student n, two decimals.", "1 ≤ n ≤ 10; 2 ≤ m ≤ 6; each mark is between 0 and 100"),
     ar=("معدل كل طالب", "جدول درجات يحفظ درجات n طالبًا في m مادة: كل صف طالب واحد، وكل عمود مادة واحدة.\n\n"
         "اقرأ الجدول واطبع معدل درجات كل طالب، كل معدل في سطر، **برقمين بالضبط بعد الفاصلة العشرية** (`fixed` و `setprecision(2)`).\n\n"
         "تذكّر: يجب تحويل المجموع إلى `double` قبل القسمة، وإلا كانت القسمة قسمة صحيحة."
         + contoh("ar", "2 4\n80 75 90 70\n60 65 70 62", "78.75\n64.25"),
         "السطر الأول: n و m. ثم n سطرًا في كل منها m درجة صحيحة.", "n سطرًا: معدل الطالب 1 إلى الطالب n برقمين عشريين.", "1 ≤ n ≤ 10؛ 2 ≤ m ≤ 6؛ كل درجة بين 0 و 100"))

soal("cermin-mendatar", "mudah", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, -100, 100))\n",
     cpp(BUKA + r'''    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m / 2; j++) {
            int simpan = a[i][j];
            a[i][j] = a[i][m - 1 - j];
            a[i][m - 1 - j] = simpan;
        }
    }
''' + tampil()),
     id=("Cermin Mendatar", "Sebuah gambar disimpan sebagai matriks n × m. Gambar itu dicerminkan kiri–kanan: pada tiap baris, elemen paling kiri bertukar dengan yang paling kanan, elemen kedua dengan yang kedua dari kanan, dan seterusnya.\n\n"
         "Baca matriksnya, cerminkan, lalu cetak hasilnya."
         + contoh("id", "2 3\n1 2 3\n4 5 6", "3 2 1\n6 5 4"),
         F_ID, "n baris, masing-masing m bilangan dipisah satu spasi: matriks setelah dicerminkan.", b_id(-100, 100)),
     en=("Horizontal Mirror", "A picture is stored as an n × m matrix. The picture is mirrored left–right: in every row the leftmost element swaps with the rightmost, the second with the second from the right, and so on.\n\n"
         "Read the matrix, mirror it, then print the result."
         + contoh("en", "2 3\n1 2 3\n4 5 6", "3 2 1\n6 5 4"),
         F_EN, "n lines, each with m numbers separated by single spaces: the mirrored matrix.", b_en(-100, 100)),
     ar=("انعكاس أفقي", "صورة مخزنة في مصفوفة n × m. تُعكس الصورة يمينًا ويسارًا: في كل صف يتبادل العنصر الأيسر مع الأيمن، والثاني مع الثاني من اليمين، وهكذا.\n\n"
         "اقرأ المصفوفة واعكسها ثم اطبع الناتج."
         + contoh("ar", "2 3\n1 2 3\n4 5 6", "3 2 1\n6 5 4"),
         F_AR, "n سطرًا في كل منها m عددًا تفصل بينها مسافة واحدة: المصفوفة بعد العكس.", b_ar(-100, 100)))

soal("cari-di-tabel", "mudah", "trimmed",
     ALAT + UK + "t = mat(n, m, 0, 20)\nprint(n, m)\ncetak(t)\nif i % 2 == 0:\n    x = t[r.randint(0, n - 1)][r.randint(0, m - 1)]\nelif i % 4 == 1:\n    x = r.randint(21, 25)\nelse:\n    x = r.randint(0, 20)\nprint(x)\n",
     cpp(BUKA + r'''    int x;
    cin >> x;
    int baris = -1;
    int kolom = -1;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (baris == -1 && a[i][j] == x) {
                baris = i;
                kolom = j;
            }
        }
    }
    if (baris == -1) {
        cout << "tidak ada" << endl;
    } else {
        cout << baris + 1 << " " << kolom + 1 << endl;
    }'''),
     id=("Cari di Tabel", "Baca matriks n × m, lalu bilangan x yang dicari. Cetak posisi x: nomor baris dan nomor kolom (dihitung dari 1). Bila x muncul beberapa kali, cetak posisi yang pertama ditemui ketika matriks dibaca baris demi baris dari kiri ke kanan. Bila x tidak ada, cetak `tidak ada`."
         + contoh("id", "2 3\n5 8 2\n8 1 8\n8", "1 2")
         + "\n\nDengan matriks yang sama dan x = 7, keluarannya `tidak ada`.",
         F_ID + " Baris terakhir: x.", "Nomor baris dan nomor kolom dipisah satu spasi, atau `tidak ada`.", "1 ≤ n, m ≤ 10; tiap elemen antara 0 dan 20; 0 ≤ x ≤ 25"),
     en=("Search in a Table", "Read an n × m matrix, then the number x to look for. Print the position of x: its row number and column number (counted from 1). If x occurs several times, print the position met first when the matrix is read row by row from left to right. If x is absent, print `tidak ada` (\"not there\")."
         + contoh("en", "2 3\n5 8 2\n8 1 8\n8", "1 2")
         + "\n\nWith the same matrix and x = 7 the output is `tidak ada`.",
         F_EN + " Last line: x.", "The row number and the column number separated by one space, or `tidak ada`.", "1 ≤ n, m ≤ 10; each element is between 0 and 20; 0 ≤ x ≤ 25"),
     ar=("البحث في جدول", "اقرأ مصفوفة n × m ثم العدد x المطلوب. اطبع موضع x: رقم الصف ورقم العمود (يُعدّان من 1). إذا ظهر x عدة مرات فاطبع أول موضع يُصادَف عند قراءة المصفوفة صفًّا بعد صف من اليسار إلى اليمين. وإذا لم يوجد x فاطبع `tidak ada` (أي «غير موجود»)."
         + contoh("ar", "2 3\n5 8 2\n8 1 8\n8", "1 2")
         + "\n\nمع المصفوفة نفسها و x = 7 يكون المخرج `tidak ada`.",
         F_AR + " السطر الأخير: x.", "رقم الصف ورقم العمود تفصل بينهما مسافة، أو `tidak ada`.", "1 ≤ n, m ≤ 10؛ كل عنصر بين 0 و 20؛ 0 ≤ x ≤ 25"))

soal("matriks-simetris", "mudah", "trimmed",
     ALAT + UKP + "t = mat(n, n, 0, 9)\nfor b in range(n):\n    for k in range(b):\n        t[b][k] = t[k][b]\nif i % 2 == 1 and n > 1:\n    b = r.randint(1, n - 1)\n    k = r.randint(0, b - 1)\n    t[b][k] += r.randint(1, 5)\nprint(n)\ncetak(t)\n",
     cpp(BUKA_P + r'''    bool simetris = true;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < i; j++) {
            if (a[i][j] != a[j][i]) {
                simetris = false;
            }
        }
    }
    if (simetris) {
        cout << "simetris" << endl;
    } else {
        cout << "tidak simetris" << endl;
    }'''),
     id=("Matriks Simetris", "Matriks persegi disebut **simetris** bila sama dengan transposenya: `a[i][j] == a[j][i]` untuk semua i dan j. Dengan kata lain, bagian di bawah diagonal utama adalah cerminan bagian di atasnya.\n\n"
         "Baca matriks n × n dan cetak `simetris` atau `tidak simetris`."
         + contoh("id", "3\n1 2 3\n2 5 6\n3 6 9", "simetris")
         + "\n\nMatriks 2 × 2 dengan baris `1 2` dan `3 1` tidak simetris, karena 2 ≠ 3.",
         P_ID, "Satu baris: `simetris` atau `tidak simetris`.", bp_id(0, 15)),
     en=("Symmetric Matrix", "A square matrix is **symmetric** when it equals its transpose: `a[i][j] == a[j][i]` for all i and j. In other words, the part below the main diagonal mirrors the part above it.\n\n"
         "Read an n × n matrix and print `simetris` (symmetric) or `tidak simetris` (not symmetric)."
         + contoh("en", "3\n1 2 3\n2 5 6\n3 6 9", "simetris")
         + "\n\nThe 2 × 2 matrix with rows `1 2` and `3 1` is not symmetric, because 2 ≠ 3.",
         P_EN, "One line: `simetris` or `tidak simetris`.", bp_en(0, 15)),
     ar=("مصفوفة متماثلة", "تسمى المصفوفة المربعة **متماثلة** إذا ساوت منقولها: `a[i][j] == a[j][i]` لكل i و j. أي أن الجزء الواقع تحت القطر الرئيسي صورة مرآة للجزء الواقع فوقه.\n\n"
         "اقرأ مصفوفة n × n واطبع `simetris` (متماثلة) أو `tidak simetris` (غير متماثلة)."
         + contoh("ar", "3\n1 2 3\n2 5 6\n3 6 9", "simetris")
         + "\n\nالمصفوفة 2 × 2 ذات الصفين `1 2` و `3 1` غير متماثلة لأن 2 ≠ 3.",
         P_AR, "سطر واحد: `simetris` أو `tidak simetris`.", bp_ar(0, 15)))

# ============================== MUDAH SEDANG (6) ==============================

soal("kali-dua-matriks", "mudah_sedang", "trimmed",
     ALAT + "if i < 2:\n    n, m, p = 2 + i, r.randint(2, 3), r.randint(2, 3)\nelif i == 2:\n    n, m, p = 1, 1, 1\nelif i == 3:\n    n, m, p = 10, 10, 10\nelse:\n    n, m, p = r.randint(1, 10), r.randint(1, 10), r.randint(1, 10)\n"
     "print(n, m, p)\ncetak(mat(n, m, -9, 9))\ncetak(mat(m, p, -9, 9))\n",
     program(r'''
void kali(int a[][10], int b[][10], int c[][10], int n, int m, int p) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < p; j++) {
            c[i][j] = 0;
            for (int k = 0; k < m; k++) {
                c[i][j] += a[i][k] * b[k][j];
            }
        }
    }
}''', r'''    int n, m, p;
    int a[10][10], b[10][10], c[10][10];
    cin >> n >> m >> p;
''' + baca("a", "n", "m") + baca("b", "m", "p") + "    kali(a, b, c, n, m, p);\n" + tampil("c", "n", "p")),
     id=("Kali Dua Matriks", "Matriks A berukuran n × m dapat dikalikan dengan matriks B berukuran m × p. Hasilnya matriks C berukuran n × p: elemen `c[i][j]` adalah jumlah hasil kali elemen **baris i dari A** dengan elemen **kolom j dari B**:\n\n"
         "c[i][j] = a[i][0] × b[0][j] + a[i][1] × b[1][j] + … + a[i][m−1] × b[m−1][j]\n\n"
         "Tulis fungsi `void kali(int a[][10], int b[][10], int c[][10], int n, int m, int p)` yang mengisi C. Pada parameter array dua dimensi, ukuran kolom (`[10]`) wajib ditulis; ukuran baris boleh dikosongkan.\n\n"
         "Baca n, m, p, matriks A, lalu matriks B, dan cetak C."
         + contoh("id", "2 3 2\n1 2 3\n4 5 6\n1 0\n0 1\n1 1", "4 5\n10 11")
         + "\n\nMisalnya c[0][0] = 1 × 1 + 2 × 0 + 3 × 1 = 4.",
         "Baris pertama: n, m, p. Lalu n baris berisi m bilangan (matriks A), disusul m baris berisi p bilangan (matriks B).", "n baris, masing-masing p bilangan dipisah satu spasi: matriks A × B.", "1 ≤ n, m, p ≤ 10; tiap elemen antara −9 dan 9"),
     en=("Product of Two Matrices", "A matrix A of size n × m can be multiplied by a matrix B of size m × p. The result is a matrix C of size n × p: element `c[i][j]` is the sum of the products of the elements of **row i of A** with the elements of **column j of B**:\n\n"
         "c[i][j] = a[i][0] × b[0][j] + a[i][1] × b[1][j] + … + a[i][m−1] × b[m−1][j]\n\n"
         "Write a function `void kali(int a[][10], int b[][10], int c[][10], int n, int m, int p)` that fills C. In a two-dimensional array parameter the column size (`[10]`) must be written; the row size may be left empty.\n\n"
         "Read n, m, p, matrix A, then matrix B, and print C."
         + contoh("en", "2 3 2\n1 2 3\n4 5 6\n1 0\n0 1\n1 1", "4 5\n10 11")
         + "\n\nFor instance c[0][0] = 1 × 1 + 2 × 0 + 3 × 1 = 4.",
         "First line: n, m, p. Then n lines of m numbers (matrix A), followed by m lines of p numbers (matrix B).", "n lines, each with p numbers separated by single spaces: the matrix A × B.", "1 ≤ n, m, p ≤ 10; each element is between −9 and 9"),
     ar=("ضرب مصفوفتين", "يمكن ضرب مصفوفة A حجمها n × m في مصفوفة B حجمها m × p. الناتج مصفوفة C حجمها n × p: العنصر `c[i][j]` هو مجموع حواصل ضرب عناصر **الصف i من A** في عناصر **العمود j من B**:\n\n"
         "c[i][j] = a[i][0] × b[0][j] + a[i][1] × b[1][j] + … + a[i][m−1] × b[m−1][j]\n\n"
         "اكتب دالة `void kali(int a[][10], int b[][10], int c[][10], int n, int m, int p)` تملأ C. في وسيط المصفوفة ثنائية الأبعاد يجب كتابة حجم الأعمدة (`[10]`)، ويجوز ترك حجم الصفوف فارغًا.\n\n"
         "اقرأ n و m و p ثم المصفوفة A ثم المصفوفة B واطبع C."
         + contoh("ar", "2 3 2\n1 2 3\n4 5 6\n1 0\n0 1\n1 1", "4 5\n10 11")
         + "\n\nمثلًا c[0][0] = 1 × 1 + 2 × 0 + 3 × 1 = 4.",
         "السطر الأول: n و m و p. ثم n سطرًا في كل منها m عددًا (المصفوفة A)، تليها m سطرًا في كل منها p عددًا (المصفوفة B).", "n سطرًا في كل منها p عددًا تفصل بينها مسافة واحدة: المصفوفة A × B.", "1 ≤ n, m, p ≤ 10؛ كل عنصر بين −9 و 9"))

soal("putar-90", "mudah_sedang", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, 0, 99))\n",
     cpp(BUKA + r'''    int t[10][10];
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            t[j][n - 1 - i] = a[i][j];
        }
    }
''' + tampil("t", "m", "n")),
     id=("Putar 90 Derajat", "Sebuah gambar disimpan sebagai matriks n × m dan diputar **90° searah jarum jam**. Hasilnya berukuran m × n: baris paling atas gambar asal menjadi kolom paling kanan, dan kolom paling kiri gambar asal menjadi baris paling atas (terbaca dari bawah ke atas).\n\n"
         "Baca matriksnya, simpan hasil putaran di array kedua, lalu cetak. Carilah dulu di kertas ke mana elemen `a[i][j]` berpindah."
         + contoh("id", "2 3\n1 2 3\n4 5 6", "4 1\n5 2\n6 3"),
         F_ID, "m baris, masing-masing n bilangan dipisah satu spasi: matriks setelah diputar.", b_id(0, 99)),
     en=("Rotate by 90 Degrees", "A picture is stored as an n × m matrix and rotated **90° clockwise**. The result is m × n: the top row of the original becomes the rightmost column, and the leftmost column of the original becomes the top row (read from bottom to top).\n\n"
         "Read the matrix, store the rotated picture in a second array, then print it. First work out on paper where element `a[i][j]` moves to."
         + contoh("en", "2 3\n1 2 3\n4 5 6", "4 1\n5 2\n6 3"),
         F_EN, "m lines, each with n numbers separated by single spaces: the rotated matrix.", b_en(0, 99)),
     ar=("تدوير 90 درجة", "صورة مخزنة في مصفوفة n × m تُدار **90° في اتجاه عقارب الساعة**. الناتج حجمه m × n: الصف الأعلى من الأصل يصير العمود الأيمن، والعمود الأيسر من الأصل يصير الصف الأعلى (مقروءًا من الأسفل إلى الأعلى).\n\n"
         "اقرأ المصفوفة وخزّن الصورة المدارة في مصفوفة ثانية ثم اطبعها. استنتج أولًا على الورق إلى أين ينتقل العنصر `a[i][j]`."
         + contoh("ar", "2 3\n1 2 3\n4 5 6", "4 1\n5 2\n6 3"),
         F_AR, "m سطرًا في كل منها n عددًا تفصل بينها مسافة واحدة: المصفوفة بعد التدوير.", b_ar(0, 99)))

soal("jenis-matriks", "mudah_sedang", "trimmed",
     ALAT + "jenis = (i + 1) % 5\nn = 3 + i if i < 2 else r.randint(2, 10)\nt = [[0] * n for _ in range(n)]\nfor b in range(n):\n    for k in range(n):\n        if b == k:\n            t[b][k] = 1 if jenis == 0 else r.randint(0, 9)\n"
     "        elif (k > b and jenis in (1, 2)) or (k < b and jenis in (2, 3)):\n            t[b][k] = r.randint(0, 9)\nif jenis in (1, 2):\n    t[0][n - 1] = r.randint(1, 9)\nif jenis in (2, 3):\n    t[n - 1][0] = r.randint(1, 9)\n"
     "if jenis == 4:\n    t[0][0] = r.randint(2, 9)\nif i == 7:\n    n = 1\n    t = [[r.randint(0, 2)]]\nprint(n)\ncetak(t)\n",
     cpp(BUKA_P + r'''    bool atasNol = true;
    bool bawahNol = true;
    bool diagonalSatu = true;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (j > i && a[i][j] != 0) {
                atasNol = false;
            }
            if (j < i && a[i][j] != 0) {
                bawahNol = false;
            }
            if (j == i && a[i][j] != 1) {
                diagonalSatu = false;
            }
        }
    }
    if (atasNol && bawahNol && diagonalSatu) {
        cout << "identitas" << endl;
    } else if (atasNol && bawahNol) {
        cout << "diagonal" << endl;
    } else if (bawahNol) {
        cout << "segitiga atas" << endl;
    } else if (atasNol) {
        cout << "segitiga bawah" << endl;
    } else {
        cout << "biasa" << endl;
    }'''),
     id=("Jenis Matriks", "Beberapa matriks persegi punya nama khusus, dilihat dari letak angka nolnya:\n\n"
         "- **segitiga atas**: semua elemen di **bawah** diagonal utama bernilai 0;\n- **segitiga bawah**: semua elemen di **atas** diagonal utama bernilai 0;\n"
         "- **diagonal**: segitiga atas sekaligus segitiga bawah (yang bukan nol hanya boleh di diagonal utama);\n- **identitas**: matriks diagonal yang semua elemen diagonal utamanya 1.\n\n"
         "Baca matriks n × n dan cetak nama yang **paling khusus**: `identitas`, kalau bukan maka `diagonal`, kalau bukan maka `segitiga atas` atau `segitiga bawah`, dan kalau tidak satu pun cocok cetak `biasa`."
         + contoh("id", "3\n2 5 0\n0 1 7\n0 0 4", "segitiga atas")
         + "\n\nMatriks 2 × 2 dengan baris `1 0` dan `0 1` adalah `identitas`; dengan baris `3 0` dan `0 1` adalah `diagonal`.",
         P_ID, "Satu baris: `identitas`, `diagonal`, `segitiga atas`, `segitiga bawah`, atau `biasa`.", bp_id(0, 9)),
     en=("Kind of Matrix", "Some square matrices have special names, depending on where their zeros are:\n\n"
         "- **upper triangular** (`segitiga atas`): all elements **below** the main diagonal are 0;\n- **lower triangular** (`segitiga bawah`): all elements **above** the main diagonal are 0;\n"
         "- **diagonal** (`diagonal`): upper and lower triangular at once (non-zeros only on the main diagonal);\n- **identity** (`identitas`): a diagonal matrix whose main diagonal elements are all 1.\n\n"
         "Read an n × n matrix and print the **most specific** name: `identitas`, otherwise `diagonal`, otherwise `segitiga atas` or `segitiga bawah`, and if none fits print `biasa` (ordinary)."
         + contoh("en", "3\n2 5 0\n0 1 7\n0 0 4", "segitiga atas")
         + "\n\nThe 2 × 2 matrix with rows `1 0` and `0 1` is `identitas`; with rows `3 0` and `0 1` it is `diagonal`.",
         P_EN, "One line: `identitas`, `diagonal`, `segitiga atas`, `segitiga bawah` or `biasa`.", bp_en(0, 9)),
     ar=("نوع المصفوفة", "لبعض المصفوفات المربعة أسماء خاصة بحسب مواضع أصفارها:\n\n"
         "- **مثلثية عليا** (`segitiga atas`): كل العناصر **تحت** القطر الرئيسي تساوي 0؛\n- **مثلثية سفلى** (`segitiga bawah`): كل العناصر **فوق** القطر الرئيسي تساوي 0؛\n"
         "- **قطرية** (`diagonal`): مثلثية عليا وسفلى معًا (لا يجوز غير الصفر إلا على القطر الرئيسي)؛\n- **مصفوفة الوحدة** (`identitas`): مصفوفة قطرية كل عناصر قطرها الرئيسي 1.\n\n"
         "اقرأ مصفوفة n × n واطبع الاسم **الأخص**: `identitas`، وإلا `diagonal`، وإلا `segitiga atas` أو `segitiga bawah`، وإذا لم ينطبق أي منها فاطبع `biasa` (عادية)."
         + contoh("ar", "3\n2 5 0\n0 1 7\n0 0 4", "segitiga atas")
         + "\n\nالمصفوفة 2 × 2 ذات الصفين `1 0` و `0 1` هي `identitas`؛ وذات الصفين `3 0` و `0 1` هي `diagonal`.",
         P_AR, "سطر واحد: `identitas` أو `diagonal` أو `segitiga atas` أو `segitiga bawah` أو `biasa`.", bp_ar(0, 9)))

soal("penjualan-toko", "mudah_sedang", "trimmed",
     ALAT + "if i < 2:\n    t, b = 2 + i, 3 + i\nelse:\n    t, b = r.randint(1, 10), r.randint(1, 12)\nprint(t, b)\ncetak(mat(t, b, 0, 3) if i % 4 == 2 else mat(t, b, 0, 500))\n",
     program(r'''
int jumlahBaris(int d[][12], int baris, int b) {
    int jumlah = 0;
    for (int j = 0; j < b; j++) {
        jumlah += d[baris][j];
    }
    return jumlah;
}

int jumlahKolom(int d[][12], int kolom, int t) {
    int jumlah = 0;
    for (int i = 0; i < t; i++) {
        jumlah += d[i][kolom];
    }
    return jumlah;
}''', r'''    int t, b;
    int d[10][12];
    cin >> t >> b;
    for (int i = 0; i < t; i++) {
        for (int j = 0; j < b; j++) {
            cin >> d[i][j];
        }
    }
    int terlaris = 0;
    for (int i = 0; i < t; i++) {
        cout << "Toko " << i + 1 << ": " << jumlahBaris(d, i, b) << endl;
        if (jumlahBaris(d, i, b) > jumlahBaris(d, terlaris, b)) {
            terlaris = i;
        }
    }
    int teramai = 0;
    for (int j = 0; j < b; j++) {
        if (jumlahKolom(d, j, t) > jumlahKolom(d, teramai, t)) {
            teramai = j;
        }
    }
    cout << "Toko terlaris: " << terlaris + 1 << endl;
    cout << "Bulan teramai: " << teramai + 1 << endl;'''),
     id=("Penjualan Toko", "Sebuah usaha punya t toko dan mencatat banyak barang terjual tiap toko selama b bulan. Datanya berbentuk tabel: baris = toko, kolom = bulan.\n\n"
         "Tulis dua fungsi:\n\n- `int jumlahBaris(int d[][12], int baris, int b)` — total penjualan satu toko;\n- `int jumlahKolom(int d[][12], int kolom, int t)` — total penjualan satu bulan di semua toko.\n\n"
         "Cetak total tiap toko dengan format `Toko 1: 60`, lalu `Toko terlaris: ` diikuti nomor toko yang totalnya terbesar, lalu `Bulan teramai: ` diikuti nomor bulan yang totalnya terbesar. Toko dan bulan dinomori dari 1. Bila ada yang sama besar, pilih nomor terkecil."
         + contoh("id", "2 3\n10 20 30\n25 5 40", "Toko 1: 60\nToko 2: 70\nToko terlaris: 2\nBulan teramai: 3"),
         "Baris pertama: t dan b. Lalu t baris, masing-masing b bilangan bulat.", "t baris total tiap toko, lalu baris `Toko terlaris: …`, lalu baris `Bulan teramai: …`.", "1 ≤ t ≤ 10; 1 ≤ b ≤ 12; tiap penjualan antara 0 dan 500"),
     en=("Shop Sales", "A business has t shops and records how many items each shop sold during b months. The data is a table: row = shop (`Toko`), column = month (`Bulan`).\n\n"
         "Write two functions:\n\n- `int jumlahBaris(int d[][12], int baris, int b)` — the total sales of one shop;\n- `int jumlahKolom(int d[][12], int kolom, int t)` — the total sales of one month over all shops.\n\n"
         "Print the total of each shop in the format `Toko 1: 60`, then `Toko terlaris: ` (best-selling shop) followed by the number of the shop with the largest total, then `Bulan teramai: ` (busiest month) followed by the number of the month with the largest total. Shops and months are numbered from 1. On a tie choose the smallest number."
         + contoh("en", "2 3\n10 20 30\n25 5 40", "Toko 1: 60\nToko 2: 70\nToko terlaris: 2\nBulan teramai: 3"),
         "First line: t and b. Then t lines, each with b integers.", "t lines with the total of each shop, then the line `Toko terlaris: …`, then the line `Bulan teramai: …`.", "1 ≤ t ≤ 10; 1 ≤ b ≤ 12; each sales figure is between 0 and 500"),
     ar=("مبيعات المتاجر", "لمشروع تجاري t متجرًا، ويسجّل عدد السلع التي باعها كل متجر خلال b شهرًا. البيانات جدول: الصف = متجر (`Toko`)، والعمود = شهر (`Bulan`).\n\n"
         "اكتب دالتين:\n\n- `int jumlahBaris(int d[][12], int baris, int b)` — مجموع مبيعات متجر واحد؛\n- `int jumlahKolom(int d[][12], int kolom, int t)` — مجموع مبيعات شهر واحد في كل المتاجر.\n\n"
         "اطبع مجموع كل متجر بالصيغة `Toko 1: 60`، ثم `Toko terlaris: ` (المتجر الأكثر مبيعًا) يليه رقم المتجر صاحب أكبر مجموع، ثم `Bulan teramai: ` (الشهر الأكثر ازدحامًا) يليه رقم الشهر صاحب أكبر مجموع. تُرقَّم المتاجر والأشهر من 1. عند التساوي اختر أصغر رقم."
         + contoh("ar", "2 3\n10 20 30\n25 5 40", "Toko 1: 60\nToko 2: 70\nToko terlaris: 2\nBulan teramai: 3"),
         "السطر الأول: t و b. ثم t سطرًا في كل منها b عددًا صحيحًا.", "t سطرًا فيها مجموع كل متجر، ثم السطر `Toko terlaris: …`، ثم السطر `Bulan teramai: …`.", "1 ≤ t ≤ 10؛ 1 ≤ b ≤ 12؛ كل رقم مبيعات بين 0 و 500"))

soal("denah-kursi", "mudah_sedang", "trimmed",
     ALAT + "if i < 2:\n    n, m = 3 + i, 4 + i\nelse:\n    n, m = r.randint(1, 10), r.randint(1, 10)\npeluang = [0.35, 0.25, 0.0, 0.5, 0.1, 0.15, 1.0, 0.3, 0.1, 0.2, 0.05, 0.4][i]\n"
     "print(n, m)\npetak([['.' if r.random() < peluang else 'X' for _ in range(m)] for _ in range(n)])\n",
     cpp(r'''    int n, m;
    char d[10][10];
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> d[i][j];
        }
    }
    int kosong = 0;
    int baris = -1;
    int kursi = -1;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (d[i][j] == '.') {
                kosong++;
                if (baris == -1 && j + 1 < m && d[i][j + 1] == '.') {
                    baris = i;
                    kursi = j;
                }
            }
        }
    }
    cout << kosong << endl;
    if (baris == -1) {
        cout << "tidak ada" << endl;
    } else {
        cout << "Baris " << baris + 1 << " kursi " << kursi + 1 << " dan " << kursi + 2 << endl;
    }'''),
     id=("Denah Kursi", "Denah kursi sebuah ruang bioskop berupa petak n baris × m kursi. Tiap petak berisi satu karakter: `X` untuk kursi yang sudah terisi dan `.` untuk kursi kosong. Denah ini disimpan di array dua dimensi bertipe `char`; `cin >> d[i][j]` membaca satu karakter.\n\n"
         "Cetak banyak kursi kosong. Lalu carikan tempat untuk dua orang yang ingin duduk bersebelahan: **dua kursi kosong yang berdampingan di baris yang sama**. Pilih baris yang paling depan (nomor terkecil), dan di baris itu pasangan yang paling kiri. Cetak `Baris 3 kursi 2 dan 3` (baris dan kursi dinomori dari 1), atau `tidak ada` bila tidak ada pasangan seperti itu."
         + contoh("id", "3 4\nXX.X\n.XX.\nX..X", "5\nBaris 3 kursi 2 dan 3"),
         "Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `X` atau `.` tanpa spasi.", "Baris pertama: banyak kursi kosong. Baris kedua: `Baris r kursi c dan c+1`, atau `tidak ada`.", "1 ≤ n, m ≤ 10"),
     en=("Seating Plan", "The seating plan of a cinema hall is a grid of n rows × m seats. Each cell holds one character: `X` for a taken seat and `.` for a free seat. The plan is stored in a two-dimensional array of `char`; `cin >> d[i][j]` reads one character.\n\n"
         "Print the number of free seats. Then find a place for two people who want to sit together: **two free seats next to each other in the same row**. Choose the front-most row (smallest number), and in that row the leftmost pair. Print `Baris 3 kursi 2 dan 3` (\"row 3 seats 2 and 3\"; rows and seats are numbered from 1), or `tidak ada` (\"none\") when there is no such pair."
         + contoh("en", "3 4\nXX.X\n.XX.\nX..X", "5\nBaris 3 kursi 2 dan 3"),
         "First line: n and m. Then n lines, each with m characters `X` or `.` without spaces.", "First line: the number of free seats. Second line: `Baris r kursi c dan c+1`, or `tidak ada`.", "1 ≤ n, m ≤ 10"),
     ar=("مخطط المقاعد", "مخطط مقاعد قاعة سينما شبكة من n صفًّا × m مقعدًا. في كل خانة محرف واحد: `X` للمقعد المشغول و `.` للمقعد الشاغر. يُخزَّن المخطط في مصفوفة ثنائية الأبعاد من النوع `char`؛ و `cin >> d[i][j]` يقرأ محرفًا واحدًا.\n\n"
         "اطبع عدد المقاعد الشاغرة. ثم ابحث عن مكان لشخصين يريدان الجلوس متجاورين: **مقعدان شاغران متجاوران في الصف نفسه**. اختر الصف الأقرب إلى الأمام (أصغر رقم)، وفي ذلك الصف الزوج الأيسر. اطبع `Baris 3 kursi 2 dan 3` (أي «الصف 3 المقعدان 2 و 3»؛ تُرقَّم الصفوف والمقاعد من 1)، أو `tidak ada` (أي «لا يوجد») إذا لم يوجد زوج كهذا."
         + contoh("ar", "3 4\nXX.X\n.XX.\nX..X", "5\nBaris 3 kursi 2 dan 3"),
         "السطر الأول: n و m. ثم n سطرًا في كل منها m محرفًا `X` أو `.` بلا مسافات.", "السطر الأول: عدد المقاعد الشاغرة. السطر الثاني: `Baris r kursi c dan c+1` أو `tidak ada`.", "1 ≤ n, m ≤ 10"))

soal("gedung-parkir", "mudah_sedang", "trimmed",
     ALAT + "if i < 2:\n    l, n, m = 2 + i, 2, 3 - i\nelse:\n    l, n, m = r.randint(1, 5), r.randint(1, 6), r.randint(1, 6)\nprint(l, n, m)\nfor _ in range(l):\n    cetak(mat(n, m, 0, 1))\n",
     cpp(r'''    int l, n, m;
    int p[5][6][6];
    cin >> l >> n >> m;
    for (int k = 0; k < l; k++) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                cin >> p[k][i][j];
            }
        }
    }
    int total = 0;
    for (int k = 0; k < l; k++) {
        int terisi = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                terisi += p[k][i][j];
            }
        }
        cout << "Lantai " << k + 1 << ": " << terisi << endl;
        total += terisi;
    }
    cout << "Total: " << total << endl;'''),
     id=("Gedung Parkir", "Array boleh berdimensi lebih dari dua. Sebuah gedung parkir punya l lantai; tiap lantai adalah petak n baris × m kolom. Seluruhnya dapat disimpan di **array tiga dimensi** `int p[5][6][6];`, dengan `p[k][i][j]` = petak di lantai k, baris i, kolom j. Nilainya 1 bila petak itu terisi mobil dan 0 bila kosong.\n\n"
         "Baca isi gedung lantai demi lantai (tiga perulangan bersarang). Cetak banyak mobil di tiap lantai dengan format `Lantai 1: 3`, lalu `Total: ` diikuti banyak mobil di seluruh gedung."
         + contoh("id", "2 2 3\n1 0 1\n0 0 1\n1 1 1\n0 1 0", "Lantai 1: 3\nLantai 2: 4\nTotal: 7"),
         "Baris pertama: l, n, m. Lalu untuk tiap lantai, n baris berisi m bilangan 0 atau 1.", "l baris `Lantai k: banyak`, lalu satu baris `Total: banyak`.", "1 ≤ l ≤ 5; 1 ≤ n, m ≤ 6"),
     en=("Car Park", "An array may have more than two dimensions. A car park has l floors; each floor is a grid of n rows × m columns. All of it fits in a **three-dimensional array** `int p[5][6][6];`, where `p[k][i][j]` is the bay on floor k, row i, column j. Its value is 1 when a car stands there and 0 when it is empty.\n\n"
         "Read the building floor by floor (three nested loops). Print the number of cars on each floor in the format `Lantai 1: 3` (`Lantai` = floor), then `Total: ` followed by the number of cars in the whole building."
         + contoh("en", "2 2 3\n1 0 1\n0 0 1\n1 1 1\n0 1 0", "Lantai 1: 3\nLantai 2: 4\nTotal: 7"),
         "First line: l, n, m. Then for each floor, n lines of m numbers 0 or 1.", "l lines `Lantai k: count`, then one line `Total: count`.", "1 ≤ l ≤ 5; 1 ≤ n, m ≤ 6"),
     ar=("مبنى المواقف", "يجوز أن يكون للمصفوفة أكثر من بُعدين. مبنى مواقف سيارات فيه l طابقًا؛ كل طابق شبكة من n صفًّا × m عمودًا. يمكن تخزين ذلك كله في **مصفوفة ثلاثية الأبعاد** `int p[5][6][6];` حيث `p[k][i][j]` هو الموقف في الطابق k والصف i والعمود j. قيمته 1 إذا كانت فيه سيارة و 0 إذا كان فارغًا.\n\n"
         "اقرأ المبنى طابقًا بعد طابق (ثلاث حلقات متداخلة). اطبع عدد السيارات في كل طابق بالصيغة `Lantai 1: 3` (`Lantai` = الطابق)، ثم `Total: ` يليه عدد السيارات في المبنى كله."
         + contoh("ar", "2 2 3\n1 0 1\n0 0 1\n1 1 1\n0 1 0", "Lantai 1: 3\nLantai 2: 4\nTotal: 7"),
         "السطر الأول: l و n و m. ثم لكل طابق n سطرًا في كل منها m عددًا 0 أو 1.", "l سطرًا `Lantai k: العدد`، ثم سطر واحد `Total: العدد`.", "1 ≤ l ≤ 5؛ 1 ≤ n, m ≤ 6"))

# ================================= SEDANG (6) =================================

soal("urutan-spiral", "sedang", "trimmed", ALAT + UK + "print(n, m)\ncetak(mat(n, m, 0, 99))\n",
     cpp(BUKA + r'''    int urut[100];
    int banyak = 0;
    int atas = 0, bawah = n - 1, kiri = 0, kanan = m - 1;
    while (atas <= bawah && kiri <= kanan) {
        for (int j = kiri; j <= kanan; j++) {
            urut[banyak] = a[atas][j];
            banyak++;
        }
        atas++;
        for (int i = atas; i <= bawah; i++) {
            urut[banyak] = a[i][kanan];
            banyak++;
        }
        kanan--;
        if (atas <= bawah) {
            for (int j = kanan; j >= kiri; j--) {
                urut[banyak] = a[bawah][j];
                banyak++;
            }
            bawah--;
        }
        if (kiri <= kanan) {
            for (int i = bawah; i >= atas; i--) {
                urut[banyak] = a[i][kiri];
                banyak++;
            }
            kiri++;
        }
    }
    for (int i = 0; i < banyak; i++) {
        if (i > 0) {
            cout << " ";
        }
        cout << urut[i];
    }
    cout << endl;'''),
     id=("Urutan Spiral", "Cetak semua elemen matriks n × m dalam **urutan spiral searah jarum jam**: mulai dari sudut kiri atas ke kanan sepanjang baris teratas, turun sepanjang kolom paling kanan, ke kiri sepanjang baris terbawah, naik sepanjang kolom paling kiri, lalu masuk ke lapisan berikutnya, sampai semua elemen tercetak tepat satu kali.\n\n"
         "Petunjuk: simpan empat batas (atas, bawah, kiri, kanan) dan geser satu batas ke dalam setiap kali satu sisi selesai dicetak. Periksa matriks yang hanya punya satu baris atau satu kolom."
         + contoh("id", "3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12", "1 2 3 4 8 12 11 10 9 5 6 7"),
         F_ID, "Satu baris: n × m bilangan dipisah satu spasi.", b_id(0, 99)),
     en=("Spiral Order", "Print all elements of an n × m matrix in **clockwise spiral order**: start at the top-left corner and go right along the top row, down the rightmost column, left along the bottom row, up the leftmost column, then into the next layer, until every element has been printed exactly once.\n\n"
         "Hint: keep four bounds (top, bottom, left, right) and move one bound inwards each time a side has been printed. Check matrices with only one row or one column."
         + contoh("en", "3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12", "1 2 3 4 8 12 11 10 9 5 6 7"),
         F_EN, "One line: n × m numbers separated by single spaces.", b_en(0, 99)),
     ar=("الترتيب الحلزوني", "اطبع كل عناصر مصفوفة n × m **بترتيب حلزوني في اتجاه عقارب الساعة**: ابدأ من الزاوية العليا اليسرى يمينًا على طول الصف الأعلى، ثم نزولًا على طول العمود الأيمن، ثم يسارًا على طول الصف الأسفل، ثم صعودًا على طول العمود الأيسر، ثم ادخل إلى الطبقة التالية، حتى يُطبع كل عنصر مرة واحدة بالضبط.\n\n"
         "تلميح: احفظ أربعة حدود (أعلى، أسفل، يسار، يمين) وحرّك حدًّا واحدًا إلى الداخل كلما طُبع ضلع. اختبر المصفوفات ذات الصف الواحد أو العمود الواحد."
         + contoh("ar", "3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12", "1 2 3 4 8 12 11 10 9 5 6 7"),
         F_AR, "سطر واحد: n × m عددًا تفصل بينها مسافة واحدة.", b_ar(0, 99)))

soal("titik-pelana", "sedang", "trimmed",
     ALAT + "if i < 2:\n    n, m = 3, 3 + i\nelif i == 4:\n    n, m = 1, 1\nelse:\n    n, m = r.randint(1, 8), r.randint(1, 8)\nif i % 2 == 0:\n    u = [r.randint(0, 30) for _ in range(n)]\n    v = [r.randint(0, 30) for _ in range(m)]\n"
     "    t = [[u[b] + v[k] for k in range(m)] for b in range(n)]\nelse:\n    t = mat(n, m, 1, 50)\nprint(n, m)\ncetak(t)\n",
     cpp(BUKA + r'''    bool ada = false;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            bool pelana = true;
            for (int k = 0; k < m; k++) {
                if (a[i][k] < a[i][j]) {
                    pelana = false;
                }
            }
            for (int k = 0; k < n; k++) {
                if (a[k][j] > a[i][j]) {
                    pelana = false;
                }
            }
            if (pelana) {
                cout << i + 1 << " " << j + 1 << " " << a[i][j] << endl;
                ada = true;
            }
        }
    }
    if (!ada) {
        cout << "tidak ada" << endl;
    }'''),
     id=("Titik Pelana", "**Titik pelana** sebuah matriks adalah elemen yang **terkecil di barisnya** sekaligus **terbesar di kolomnya**: tidak ada elemen yang lebih kecil di baris yang sama, dan tidak ada elemen yang lebih besar di kolom yang sama.\n\n"
         "Baca matriks n × m dan cetak semua titik pelananya, satu per baris, dalam urutan baca (baris demi baris, dari kiri ke kanan). Tiap baris keluaran berisi nomor baris, nomor kolom (dihitung dari 1), dan nilainya. Bila tidak ada titik pelana, cetak `tidak ada`."
         + contoh("id", "3 3\n1 2 3\n4 5 6\n7 8 9", "3 1 7")
         + "\n\nAngka 7 adalah yang terkecil di baris 3 dan yang terbesar di kolom 1. Matriks 2 × 2 dengan baris `1 2` dan `2 1` tidak punya titik pelana.",
         F_ID, "Satu baris `baris kolom nilai` untuk tiap titik pelana, atau `tidak ada`.", "1 ≤ n, m ≤ 8; tiap elemen antara 0 dan 60"),
     en=("Saddle Point", "A **saddle point** of a matrix is an element that is the **smallest in its row** and at the same time the **largest in its column**: no element in the same row is smaller, and no element in the same column is larger.\n\n"
         "Read an n × m matrix and print all its saddle points, one per line, in reading order (row by row, left to right). Each output line holds the row number, the column number (counted from 1) and the value. If there is no saddle point, print `tidak ada` (\"none\")."
         + contoh("en", "3 3\n1 2 3\n4 5 6\n7 8 9", "3 1 7")
         + "\n\nThe number 7 is the smallest in row 3 and the largest in column 1. The 2 × 2 matrix with rows `1 2` and `2 1` has no saddle point.",
         F_EN, "One line `row column value` for each saddle point, or `tidak ada`.", "1 ≤ n, m ≤ 8; each element is between 0 and 60"),
     ar=("نقطة السرج", "**نقطة السرج** في مصفوفة هي عنصر هو **الأصغر في صفه** وفي الوقت نفسه **الأكبر في عموده**: لا يوجد في الصف نفسه عنصر أصغر منه، ولا في العمود نفسه عنصر أكبر منه.\n\n"
         "اقرأ مصفوفة n × m واطبع كل نقاط السرج فيها، كل نقطة في سطر، بترتيب القراءة (صفًّا بعد صف، من اليسار إلى اليمين). في كل سطر رقم الصف ورقم العمود (يُعدّان من 1) والقيمة. إذا لم توجد نقطة سرج فاطبع `tidak ada` (أي «لا يوجد»)."
         + contoh("ar", "3 3\n1 2 3\n4 5 6\n7 8 9", "3 1 7")
         + "\n\nالعدد 7 هو الأصغر في الصف 3 والأكبر في العمود 1. المصفوفة 2 × 2 ذات الصفين `1 2` و `2 1` ليس فيها نقطة سرج.",
         F_AR, "سطر `الصف العمود القيمة` لكل نقطة سرج، أو `tidak ada`.", "1 ≤ n, m ≤ 8؛ كل عنصر بين 0 و 60"))

soal("persegi-ajaib", "sedang", "trimmed",
     ALAT + '''

def siam(n):
    t = [[0] * n for _ in range(n)]
    b, k = 0, n // 2
    for x in range(1, n * n + 1):
        t[b][k] = x
        b2, k2 = (b - 1) % n, (k + 1) % n
        if t[b2][k2]:
            b2, k2 = (b + 1) % n, k
        b, k = b2, k2
    return t


pilih = i % 4
if pilih < 2:
    n = 3 if i < 2 else r.choice([3, 5, 7, 9])
    t = siam(n)
elif i == 2:
    n = 4
    t = [[16, 3, 2, 13], [5, 10, 11, 8], [9, 6, 7, 12], [4, 15, 14, 1]]
elif i == 6:
    n = r.randint(2, 8)
    t = [[(k - b) % n + 1 for k in range(n)] for b in range(n)]
elif pilih == 2:
    n = r.randint(1, 10)
    sama = r.randint(1, 9)
    t = [[sama] * n for _ in range(n)]
else:
    n = r.randint(2, 6)
    t = mat(n, n, 1, 9)
tambah = r.randint(0, 20)
t = [[x + tambah for x in baris] for baris in t]
if r.random() < 0.5:
    t = [[t[k][b] for k in range(n)] for b in range(n)]
if r.random() < 0.5:
    t.reverse()
if pilih == 1:
    b = r.randint(0, n - 1)
    k1, k2 = r.sample(range(n), 2)
    t[b][k1], t[b][k2] = t[b][k2], t[b][k1]
print(n)
cetak(t)
''',
     cpp(BUKA_P + r'''    int target = 0;
    for (int j = 0; j < n; j++) {
        target += a[0][j];
    }
    bool ajaib = true;
    int utama = 0;
    int kedua = 0;
    for (int i = 0; i < n; i++) {
        int baris = 0;
        int kolom = 0;
        for (int j = 0; j < n; j++) {
            baris += a[i][j];
            kolom += a[j][i];
        }
        if (baris != target || kolom != target) {
            ajaib = false;
        }
        utama += a[i][i];
        kedua += a[i][n - 1 - i];
    }
    if (utama != target || kedua != target) {
        ajaib = false;
    }
    if (ajaib) {
        cout << "ajaib " << target << endl;
    } else {
        cout << "bukan ajaib" << endl;
    }'''),
     id=("Persegi Ajaib", "Sebuah matriks n × n disebut **persegi ajaib** bila jumlah tiap baris, jumlah tiap kolom, jumlah diagonal utama, dan jumlah diagonal kedua **semuanya sama**. (Di soal ini hanya jumlah-jumlah itu yang diperiksa; bilangannya tidak harus berbeda-beda.)\n\n"
         "Baca matriksnya. Bila ajaib, cetak `ajaib` diikuti jumlah itu; bila tidak, cetak `bukan ajaib`."
         + contoh("id", "3\n2 7 6\n9 5 1\n4 3 8", "ajaib 15")
         + "\n\nMatriks 2 × 2 dengan baris `1 2` dan `3 4` menghasilkan `bukan ajaib`.",
         P_ID, "Satu baris: `ajaib S` dengan S jumlah yang sama itu, atau `bukan ajaib`.", bp_id(1, 110)),
     en=("Magic Square", "An n × n matrix is called a **magic square** when the sum of every row, the sum of every column, the sum of the main diagonal and the sum of the secondary diagonal are **all equal**. (In this problem only those sums are checked; the numbers need not be different.)\n\n"
         "Read the matrix. If it is magic, print `ajaib` (magic) followed by that sum; otherwise print `bukan ajaib` (not magic)."
         + contoh("en", "3\n2 7 6\n9 5 1\n4 3 8", "ajaib 15")
         + "\n\nThe 2 × 2 matrix with rows `1 2` and `3 4` gives `bukan ajaib`.",
         P_EN, "One line: `ajaib S` where S is the common sum, or `bukan ajaib`.", bp_en(1, 110)),
     ar=("المربع السحري", "تسمى المصفوفة n × n **مربعًا سحريًّا** إذا كان مجموع كل صف ومجموع كل عمود ومجموع القطر الرئيسي ومجموع القطر الثانوي **كلها متساوية**. (في هذه المسألة تُفحص هذه المجاميع فقط؛ ولا يشترط اختلاف الأعداد.)\n\n"
         "اقرأ المصفوفة. إذا كانت سحرية فاطبع `ajaib` (سحري) يليه ذلك المجموع؛ وإلا فاطبع `bukan ajaib` (غير سحري)."
         + contoh("ar", "3\n2 7 6\n9 5 1\n4 3 8", "ajaib 15")
         + "\n\nالمصفوفة 2 × 2 ذات الصفين `1 2` و `3 4` تعطي `bukan ajaib`.",
         P_AR, "سطر واحد: `ajaib S` حيث S المجموع المشترك، أو `bukan ajaib`.", bp_ar(1, 110)))

soal("tetangga-ranjau", "sedang", "trimmed",
     ALAT + "if i < 2:\n    n, m = 3 + i, 4\nelse:\n    n, m = r.randint(1, 10), r.randint(1, 10)\npeluang = [0.25, 0.2, 0.0, 1.0, 0.5, 0.1, 0.3, 0.15, 0.4, 0.2, 0.05, 0.3][i]\n"
     "print(n, m)\npetak([['*' if r.random() < peluang else '.' for _ in range(m)] for _ in range(n)])\n",
     cpp(r'''    int n, m;
    char p[10][10];
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> p[i][j];
        }
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (p[i][j] == '*') {
                cout << '*';
            } else {
                int banyak = 0;
                for (int di = -1; di <= 1; di++) {
                    for (int dj = -1; dj <= 1; dj++) {
                        int b = i + di;
                        int k = j + dj;
                        if (b >= 0 && b < n && k >= 0 && k < m && p[b][k] == '*') {
                            banyak++;
                        }
                    }
                }
                cout << banyak;
            }
        }
        cout << endl;
    }'''),
     id=("Tetangga Ranjau", "Dalam permainan *Minesweeper*, papan berupa petak n × m. Sebagian petak berisi ranjau (`*`), sisanya kosong (`.`). Setiap petak kosong menampilkan **banyak ranjau di petak-petak tetangganya**. Tetangga adalah sampai delapan petak di sekelilingnya: atas, bawah, kiri, kanan, dan keempat arah serong. Petak di tepi papan punya lebih sedikit tetangga.\n\n"
         "Baca papan itu ke array `char` dua dimensi dan cetak papan yang sama, dengan setiap `.` diganti satu angka (0 sampai 8). Ranjau tetap dicetak `*`. Tidak ada spasi di antara karakter.\n\n"
         "Hati-hati: jangan mengakses indeks di luar papan."
         + contoh("id", "3 3\n*..\n...\n..*", "*10\n121\n01*"),
         "Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `*` atau `.` tanpa spasi.", "n baris, masing-masing m karakter.", "1 ≤ n, m ≤ 10"),
     en=("Neighbouring Mines", "In the game *Minesweeper* the board is a grid of n × m cells. Some cells hold a mine (`*`), the others are empty (`.`). Every empty cell shows the **number of mines in its neighbouring cells**. The neighbours are the up to eight cells around it: up, down, left, right and the four diagonals. A cell on the edge of the board has fewer neighbours.\n\n"
         "Read the board into a two-dimensional `char` array and print the same board with every `.` replaced by one digit (0 to 8). Mines are still printed as `*`. There are no spaces between the characters.\n\n"
         "Careful: do not access an index outside the board."
         + contoh("en", "3 3\n*..\n...\n..*", "*10\n121\n01*"),
         "First line: n and m. Then n lines, each with m characters `*` or `.` without spaces.", "n lines, each with m characters.", "1 ≤ n, m ≤ 10"),
     ar=("الألغام المجاورة", "في لعبة *كاسحة الألغام* اللوحة شبكة من n × m خانة. بعض الخانات فيها لغم (`*`) والباقي فارغ (`.`). كل خانة فارغة تعرض **عدد الألغام في الخانات المجاورة لها**. الجيران هم الخانات المحيطة بها، وعددها ثمانٍ على الأكثر: فوق، تحت، يسار، يمين، والاتجاهات القطرية الأربعة. الخانة على حافة اللوحة جيرانها أقل.\n\n"
         "اقرأ اللوحة في مصفوفة `char` ثنائية الأبعاد واطبع اللوحة نفسها مع استبدال رقم واحد (من 0 إلى 8) بكل `.`. تُطبع الألغام `*` كما هي. لا مسافات بين المحارف.\n\n"
         "انتبه: لا تصل إلى فهرس خارج اللوحة."
         + contoh("ar", "3 3\n*..\n...\n..*", "*10\n121\n01*"),
         "السطر الأول: n و m. ثم n سطرًا في كل منها m محرفًا `*` أو `.` بلا مسافات.", "n سطرًا في كل منها m محرفًا.", "1 ≤ n, m ≤ 10"))

soal("pemenang-tic-tac-toe", "sedang", "trimmed",
     ALAT + '''
GARIS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def main_acak(langkah):
    p = ['.'] * 9
    urut = list(range(9))
    r.shuffle(urut)
    for no in range(langkah):
        p[urut[no]] = 'XO'[no % 2]
        if any(p[a] != '.' and p[a] == p[b] == p[c] for a, b, c in GARIS):
            break
    return p


if i == 5:
    p = list(r.choice(['XOXXOOOXX', 'XXOOOXXOX', 'OXXXOOXOX', 'XOXOOXXXO']))
elif i == 6:
    p = main_acak(0)
elif i == 1:
    p = main_acak(r.randint(2, 4))
else:
    p = main_acak(9 if i % 2 == 0 else r.randint(5, 8))
petak([p[0:3], p[3:6], p[6:9]])
''',
     program(r'''
bool menang(char p[][3], char s) {
    for (int i = 0; i < 3; i++) {
        if (p[i][0] == s && p[i][1] == s && p[i][2] == s) {
            return true;
        }
        if (p[0][i] == s && p[1][i] == s && p[2][i] == s) {
            return true;
        }
    }
    if (p[0][0] == s && p[1][1] == s && p[2][2] == s) {
        return true;
    }
    if (p[0][2] == s && p[1][1] == s && p[2][0] == s) {
        return true;
    }
    return false;
}''', r'''    char p[3][3];
    int kosong = 0;
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            cin >> p[i][j];
            if (p[i][j] == '.') {
                kosong++;
            }
        }
    }
    if (menang(p, 'X')) {
        cout << "X menang" << endl;
    } else if (menang(p, 'O')) {
        cout << "O menang" << endl;
    } else if (kosong == 0) {
        cout << "seri" << endl;
    } else {
        cout << "belum selesai" << endl;
    }'''),
     id=("Pemenang Tic-Tac-Toe", "Tic-tac-toe dimainkan di papan 3 × 3. Pemain `X` dan `O` bergantian mengisi petak; yang lebih dulu punya **tiga tanda segaris** — mendatar, menurun, atau serong — menang.\n\n"
         "Baca keadaan papan: tiga baris, masing-masing tiga karakter `X`, `O`, atau `.` (petak kosong). Cetak salah satu:\n\n"
         "- `X menang` atau `O menang` bila pemain itu punya tiga segaris;\n- `seri` bila tidak ada pemenang dan papan sudah penuh;\n- `belum selesai` bila tidak ada pemenang dan masih ada petak kosong.\n\n"
         "Papan dijamin tidak pernah memuat dua pemenang sekaligus. Tulis fungsi `bool menang(char p[][3], char s)` yang memeriksa apakah tanda s punya tiga segaris."
         + contoh("id", "XOX\n.XO\nO.X", "X menang")
         + "\n\nPapan `XO.` / `.X.` / `..O` menghasilkan `belum selesai`; papan `XOX` / `XOO` / `OXX` menghasilkan `seri`.",
         "Tiga baris, masing-masing tiga karakter `X`, `O`, atau `.` tanpa spasi.", "Satu baris: `X menang`, `O menang`, `seri`, atau `belum selesai`.", "Paling banyak satu pemain punya tiga segaris."),
     en=("Tic-Tac-Toe Winner", "Tic-tac-toe is played on a 3 × 3 board. The players `X` and `O` take turns filling a cell; the first to have **three marks in a line** — a row, a column or a diagonal — wins.\n\n"
         "Read the state of the board: three lines of three characters each, `X`, `O` or `.` (an empty cell). Print one of:\n\n"
         "- `X menang` or `O menang` (\"wins\") when that player has three in a line;\n- `seri` (draw) when nobody has won and the board is full;\n- `belum selesai` (not finished) when nobody has won and an empty cell remains.\n\n"
         "The board is guaranteed never to contain two winners at once. Write a function `bool menang(char p[][3], char s)` that checks whether mark s has three in a line."
         + contoh("en", "XOX\n.XO\nO.X", "X menang")
         + "\n\nThe board `XO.` / `.X.` / `..O` gives `belum selesai`; the board `XOX` / `XOO` / `OXX` gives `seri`.",
         "Three lines, each with three characters `X`, `O` or `.` without spaces.", "One line: `X menang`, `O menang`, `seri` or `belum selesai`.", "At most one player has three in a line."),
     ar=("الفائز في إكس-أو", "تُلعب إكس-أو على لوحة 3 × 3. يتناوب اللاعبان `X` و `O` على ملء الخانات؛ ومن يحصل أولًا على **ثلاث علامات على خط واحد** — أفقيًّا أو عموديًّا أو قطريًّا — يفوز.\n\n"
         "اقرأ حالة اللوحة: ثلاثة أسطر في كل منها ثلاثة محارف `X` أو `O` أو `.` (خانة فارغة). اطبع واحدًا مما يلي:\n\n"
         "- `X menang` أو `O menang` (أي «يفوز») إذا كان لذلك اللاعب ثلاث على خط؛\n- `seri` (تعادل) إذا لم يفز أحد وامتلأت اللوحة؛\n- `belum selesai` (لم تنتهِ) إذا لم يفز أحد وبقيت خانة فارغة.\n\n"
         "اللوحة مضمون ألا يكون فيها فائزان معًا. اكتب دالة `bool menang(char p[][3], char s)` تفحص هل للعلامة s ثلاث على خط."
         + contoh("ar", "XOX\n.XO\nO.X", "X menang")
         + "\n\nاللوحة `XO.` / `.X.` / `..O` تعطي `belum selesai`؛ واللوحة `XOX` / `XOO` / `OXX` تعطي `seri`.",
         "ثلاثة أسطر في كل منها ثلاثة محارف `X` أو `O` أو `.` بلا مسافات.", "سطر واحد: `X menang` أو `O menang` أو `seri` أو `belum selesai`.", "لاعب واحد على الأكثر له ثلاث على خط."))

soal("satu-generasi", "sedang", "trimmed",
     ALAT + "if i < 2:\n    n, m = 3 + i, 4 + i\nelse:\n    n, m = r.randint(1, 10), r.randint(1, 10)\npeluang = [0.45, 0.4, 0.0, 1.0, 0.5, 0.3, 0.35, 0.6, 0.4, 0.2, 0.5, 0.45][i]\n"
     "print(n, m)\npetak([['#' if r.random() < peluang else '.' for _ in range(m)] for _ in range(n)])\n",
     program(r'''
int tetangga(char p[][10], int n, int m, int b, int k) {
    int banyak = 0;
    for (int i = b - 1; i <= b + 1; i++) {
        for (int j = k - 1; j <= k + 1; j++) {
            if (i >= 0 && i < n && j >= 0 && j < m && (i != b || j != k) && p[i][j] == '#') {
                banyak++;
            }
        }
    }
    return banyak;
}''', r'''    int n, m;
    char p[10][10], baru[10][10];
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> p[i][j];
        }
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            int t = tetangga(p, n, m, i, j);
            if (p[i][j] == '#' && (t == 2 || t == 3)) {
                baru[i][j] = '#';
            } else if (p[i][j] == '.' && t == 3) {
                baru[i][j] = '#';
            } else {
                baru[i][j] = '.';
            }
        }
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cout << baru[i][j];
        }
        cout << endl;
    }'''),
     id=("Satu Generasi", "*Game of Life* adalah simulasi di petak n × m. Tiap sel hidup (`#`) atau mati (`.`). Tetangga sebuah sel adalah sampai delapan sel di sekelilingnya (termasuk arah serong); sel di luar petak dianggap mati.\n\n"
         "Dari satu generasi ke generasi berikutnya, **semua sel berubah serentak**:\n\n- sel hidup dengan 2 atau 3 tetangga hidup tetap hidup;\n- sel mati dengan tepat 3 tetangga hidup menjadi hidup;\n- sel lainnya mati.\n\n"
         "Baca satu generasi dan cetak generasi berikutnya. Karena perubahannya serentak, hasilnya harus ditulis ke **array kedua**; mengubah array asal sambil menghitung memberi jawaban yang salah.\n\n"
         "Tulis fungsi `int tetangga(char p[][10], int n, int m, int b, int k)` yang menghitung tetangga hidup sel (b, k)."
         + contoh("id", "3 3\n.#.\n.#.\n.#.", "...\n###\n..."),
         "Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `#` atau `.` tanpa spasi.", "n baris, masing-masing m karakter: generasi berikutnya.", "1 ≤ n, m ≤ 10"),
     en=("One Generation", "The *Game of Life* is a simulation on a grid of n × m cells. Each cell is alive (`#`) or dead (`.`). The neighbours of a cell are the up to eight cells around it (diagonals included); cells outside the grid count as dead.\n\n"
         "From one generation to the next **all cells change at the same time**:\n\n- a live cell with 2 or 3 live neighbours stays alive;\n- a dead cell with exactly 3 live neighbours becomes alive;\n- every other cell is dead.\n\n"
         "Read one generation and print the next one. Because the change is simultaneous, the result must be written to a **second array**; changing the original array while counting gives a wrong answer.\n\n"
         "Write a function `int tetangga(char p[][10], int n, int m, int b, int k)` that counts the live neighbours of cell (b, k)."
         + contoh("en", "3 3\n.#.\n.#.\n.#.", "...\n###\n..."),
         "First line: n and m. Then n lines, each with m characters `#` or `.` without spaces.", "n lines, each with m characters: the next generation.", "1 ≤ n, m ≤ 10"),
     ar=("جيل واحد", "*لعبة الحياة* محاكاة على شبكة من n × m خلية. كل خلية حية (`#`) أو ميتة (`.`). جيران الخلية هم الخلايا المحيطة بها، وعددها ثمانٍ على الأكثر (ومنها القطرية)؛ والخلايا خارج الشبكة تُعدّ ميتة.\n\n"
         "من جيل إلى الجيل التالي **تتغير كل الخلايا في آن واحد**:\n\n- الخلية الحية التي لها 2 أو 3 جيران أحياء تبقى حية؛\n- الخلية الميتة التي لها 3 جيران أحياء بالضبط تصير حية؛\n- كل خلية أخرى ميتة.\n\n"
         "اقرأ جيلًا واحدًا واطبع الجيل التالي. ولأن التغير متزامن يجب كتابة الناتج في **مصفوفة ثانية**؛ فتغيير المصفوفة الأصلية أثناء العدّ يعطي جوابًا خاطئًا.\n\n"
         "اكتب دالة `int tetangga(char p[][10], int n, int m, int b, int k)` تعدّ الجيران الأحياء للخلية (b, k)."
         + contoh("ar", "3 3\n.#.\n.#.\n.#.", "...\n###\n..."),
         "السطر الأول: n و m. ثم n سطرًا في كل منها m محرفًا `#` أو `.` بلا مسافات.", "n سطرًا في كل منها m محرفًا: الجيل التالي.", "1 ≤ n, m ≤ 10"))

# ================================= SULIT (4) =================================

soal("hitung-pulau", "sulit", "trimmed",
     ALAT + "if i < 2:\n    n, m = 4 - i, 5 + i\nelse:\n    n, m = r.randint(1, 10), r.randint(1, 10)\nif i == 3:\n    n, m = 10, 10\npeluang = [0.5, 0.45, 0.0, 1.0, 0.5, 0.3, 0.6, 0.7, 0.4, 0.2, 0.55, 0.8][i]\n"
     "print(n, m)\npetak([['#' if r.random() < peluang else '.' for _ in range(m)] for _ in range(n)])\n",
     program(r'''
int luas(char p[][10], int n, int m, int b, int k) {
    if (b < 0 || b >= n || k < 0 || k >= m) {
        return 0;
    }
    if (p[b][k] != '#') {
        return 0;
    }
    p[b][k] = '.';
    return 1 + luas(p, n, m, b - 1, k) + luas(p, n, m, b + 1, k) + luas(p, n, m, b, k - 1) + luas(p, n, m, b, k + 1);
}''', r'''    int n, m;
    char p[10][10];
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> p[i][j];
        }
    }
    int pulau = 0;
    int terluas = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (p[i][j] == '#') {
                int l = luas(p, n, m, i, j);
                pulau++;
                if (l > terluas) {
                    terluas = l;
                }
            }
        }
    }
    cout << pulau << endl;
    cout << terluas << endl;'''),
     id=("Hitung Pulau", "Sebuah peta berupa petak n × m: `#` adalah daratan dan `.` adalah laut. Dua petak daratan termasuk **pulau yang sama** bila bersebelahan atas, bawah, kiri, atau kanan (arah serong tidak dihitung), langsung atau lewat petak daratan lain.\n\n"
         "Cetak banyak pulau, lalu di baris berikutnya luas pulau terluas (banyak petaknya); 0 bila tidak ada daratan.\n\n"
         "Petunjuk: tulis fungsi rekursif `int luas(char p[][10], int n, int m, int b, int k)`. Bila (b, k) di luar peta atau bukan daratan, hasilnya 0. Bila daratan, **ubah petak itu menjadi laut** supaya tidak terhitung dua kali, lalu hasilnya 1 ditambah luas dari keempat tetangganya. Di `main`, setiap kali menemukan `#`, satu pulau baru ditemukan dan fungsi itu menenggelamkan seluruh pulaunya."
         + contoh("id", "4 5\n##..#\n#...#\n..#..\n.##.#", "4\n3"),
         "Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `#` atau `.` tanpa spasi.", "Baris pertama: banyak pulau. Baris kedua: luas pulau terluas.", "1 ≤ n, m ≤ 10"),
     en=("Counting Islands", "A map is a grid of n × m cells: `#` is land and `.` is sea. Two land cells belong to the **same island** when they are adjacent up, down, left or right (diagonals do not count), directly or through other land cells.\n\n"
         "Print the number of islands, then on the next line the area of the largest island (its number of cells); 0 when there is no land.\n\n"
         "Hint: write a recursive function `int luas(char p[][10], int n, int m, int b, int k)`. If (b, k) is outside the map or is not land, the result is 0. If it is land, **turn that cell into sea** so that it is not counted twice; the result is then 1 plus the area from its four neighbours. In `main`, every time a `#` is found a new island has been found, and the function sinks the whole island."
         + contoh("en", "4 5\n##..#\n#...#\n..#..\n.##.#", "4\n3"),
         "First line: n and m. Then n lines, each with m characters `#` or `.` without spaces.", "First line: the number of islands. Second line: the area of the largest island.", "1 ≤ n, m ≤ 10"),
     ar=("عدّ الجزر", "خريطة على شكل شبكة من n × m خانة: `#` يابسة و `.` بحر. تنتمي خانتا يابسة إلى **الجزيرة نفسها** إذا تجاورتا من فوق أو تحت أو يسار أو يمين (الاتجاهات القطرية لا تُحسب)، مباشرة أو عبر خانات يابسة أخرى.\n\n"
         "اطبع عدد الجزر، ثم في السطر التالي مساحة أكبر جزيرة (عدد خاناتها)؛ و 0 إذا لم توجد يابسة.\n\n"
         "تلميح: اكتب دالة عودية `int luas(char p[][10], int n, int m, int b, int k)`. إذا كانت (b, k) خارج الخريطة أو ليست يابسة فالناتج 0. وإذا كانت يابسة **فحوّل الخانة إلى بحر** كي لا تُعدّ مرتين، ثم الناتج 1 زائد المساحة من جيرانها الأربعة. في `main`، كلما وُجد `#` فقد وُجدت جزيرة جديدة، والدالة تُغرق الجزيرة كلها."
         + contoh("ar", "4 5\n##..#\n#...#\n..#..\n.##.#", "4\n3"),
         "السطر الأول: n و m. ثم n سطرًا في كل منها m محرفًا `#` أو `.` بلا مسافات.", "السطر الأول: عدد الجزر. السطر الثاني: مساحة أكبر جزيرة.", "1 ≤ n, m ≤ 10"))

soal("robot-penjelajah", "sulit", "trimmed",
     ALAT + "if i < 2:\n    n, m = 3, 4 + i\nelse:\n    n, m = r.randint(1, 10), r.randint(1, 10)\npeluang = [0.15, 0.2, 0.0, 0.3, 0.1, 0.25][i % 6]\nt = [['#' if r.random() < peluang else '.' for _ in range(m)] for _ in range(n)]\n"
     "t[r.randint(0, n - 1)][r.randint(0, m - 1)] = 'R'\npanjang = r.randint(4, 8) if i < 2 else r.randint(1, 50)\nprint(n, m)\npetak(t)\nprint(''.join(r.choice('USTB') for _ in range(panjang)))\n",
     cpp(r'''    int n, m;
    char p[10][10];
    string perintah;
    int br = 0, kr = 0;
    cin >> n >> m;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> p[i][j];
            if (p[i][j] == 'R') {
                br = i;
                kr = j;
            }
        }
    }
    cin >> perintah;
    int panjang = perintah.length();
    for (int t = 0; t < panjang; t++) {
        int b = br;
        int k = kr;
        if (perintah[t] == 'U') {
            b--;
        } else if (perintah[t] == 'S') {
            b++;
        } else if (perintah[t] == 'T') {
            k++;
        } else {
            k--;
        }
        if (b >= 0 && b < n && k >= 0 && k < m && p[b][k] != '#') {
            p[br][kr] = '*';
            br = b;
            kr = k;
        }
    }
    p[br][kr] = 'R';
    int dikunjungi = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cout << p[i][j];
            if (p[i][j] == '*' || p[i][j] == 'R') {
                dikunjungi++;
            }
        }
        cout << endl;
    }
    cout << dikunjungi << endl;''', "string"),
     id=("Robot Penjelajah", "Sebuah robot bergerak di petak n × m. Petak `.` kosong, petak `#` adalah tembok, dan `R` adalah posisi awal robot (tepat satu).\n\n"
         "Robot menerima serangkaian perintah, satu huruf per langkah: `U` (utara: naik satu baris), `S` (selatan: turun satu baris), `T` (timur: ke kanan satu kolom), `B` (barat: ke kiri satu kolom). Bila petak tujuan berada di luar petak atau berupa tembok, perintah itu **diabaikan** dan robot tetap di tempat.\n\n"
         "Cetak petak setelah semua perintah dijalankan: posisi akhir robot ditandai `R`, setiap petak lain yang pernah diinjak robot (termasuk posisi awalnya) ditandai `*`, tembok dan petak yang tak pernah diinjak tetap seperti semula. Lalu cetak banyak petak berbeda yang pernah diinjak robot, termasuk posisi awal dan posisi akhir."
         + contoh("id", "3 4\nR...\n.#..\n....\nTTSSB", "***.\n.#*.\n.R*.\n6"),
         "Baris pertama: n dan m. Lalu n baris, masing-masing m karakter `.`, `#`, atau `R` tanpa spasi. Baris terakhir: rangkaian perintah tanpa spasi.", "n baris petak akhir, lalu satu baris berisi banyak petak yang pernah diinjak.", "1 ≤ n, m ≤ 10; banyak perintah antara 1 dan 50"),
     en=("Exploring Robot", "A robot moves on a grid of n × m cells. A `.` cell is empty, a `#` cell is a wall, and `R` is the robot's starting position (exactly one).\n\n"
         "The robot receives a series of commands, one letter per step: `U` (*utara*, north: up one row), `S` (*selatan*, south: down one row), `T` (*timur*, east: right one column), `B` (*barat*, west: left one column). If the target cell is outside the grid or is a wall, the command is **ignored** and the robot stays where it is.\n\n"
         "Print the grid after all commands: the robot's final position is marked `R`, every other cell the robot has ever stood on (its starting position included) is marked `*`, walls and cells never visited stay as they were. Then print the number of different cells the robot has stood on, including the starting and the final position."
         + contoh("en", "3 4\nR...\n.#..\n....\nTTSSB", "***.\n.#*.\n.R*.\n6"),
         "First line: n and m. Then n lines, each with m characters `.`, `#` or `R` without spaces. Last line: the commands without spaces.", "The n lines of the final grid, then one line with the number of cells visited.", "1 ≤ n, m ≤ 10; between 1 and 50 commands"),
     ar=("الروبوت المستكشف", "يتحرك روبوت على شبكة من n × m خانة. الخانة `.` فارغة، والخانة `#` جدار، و `R` موضع بداية الروبوت (واحد بالضبط).\n\n"
         "يتلقى الروبوت سلسلة أوامر، حرف لكل خطوة: `U` (*utara* أي الشمال: صف واحد إلى الأعلى)، `S` (*selatan* أي الجنوب: صف واحد إلى الأسفل)، `T` (*timur* أي الشرق: عمود واحد إلى اليمين)، `B` (*barat* أي الغرب: عمود واحد إلى اليسار). إذا كانت الخانة المقصودة خارج الشبكة أو جدارًا **يُهمل** الأمر ويبقى الروبوت في مكانه.\n\n"
         "اطبع الشبكة بعد تنفيذ كل الأوامر: يُعلَّم الموضع النهائي للروبوت بـ `R`، وكل خانة أخرى وقف عليها الروبوت (ومنها موضع البداية) بـ `*`، وتبقى الجدران والخانات التي لم يزرها كما هي. ثم اطبع عدد الخانات المختلفة التي وقف عليها الروبوت، ومنها موضع البداية والموضع النهائي."
         + contoh("ar", "3 4\nR...\n.#..\n....\nTTSSB", "***.\n.#*.\n.R*.\n6"),
         "السطر الأول: n و m. ثم n سطرًا في كل منها m محرفًا `.` أو `#` أو `R` بلا مسافات. السطر الأخير: الأوامر بلا مسافات.", "أسطر الشبكة النهائية وعددها n، ثم سطر فيه عدد الخانات التي زارها الروبوت.", "1 ≤ n, m ≤ 10؛ عدد الأوامر بين 1 و 50"))

SUDOKU = ("1 2 3 4 5 6 7 8 9\n4 5 6 7 8 9 1 2 3\n7 8 9 1 2 3 4 5 6\n2 3 4 5 6 7 8 9 1\n5 6 7 8 9 1 2 3 4\n"
          "8 9 1 2 3 4 5 6 7\n3 4 5 6 7 8 9 1 2\n6 7 8 9 1 2 3 4 5\n9 1 2 3 4 5 6 7 8")

soal("periksa-sudoku", "sulit", "trimmed",
     ALAT + '''t = [[(3 * (b % 3) + b // 3 + k) % 9 + 1 for k in range(9)] for b in range(9)]
angka = list(range(1, 10))
r.shuffle(angka)
t = [[angka[x - 1] for x in baris] for baris in t]
urut = []
for pita in r.sample(range(3), 3):
    urut += [3 * pita + x for x in r.sample(range(3), 3)]
t = [t[b] for b in urut]
if r.random() < 0.5:
    t = [[t[k][b] for k in range(9)] for b in range(9)]
if i % 3 == 1:
    b = r.randint(0, 8)
    k1, k2 = r.sample(range(9), 2)
    t[b][k1], t[b][k2] = t[b][k2], t[b][k1]
elif i % 3 == 2:
    for _ in range(r.randint(1, 3)):
        b, k = r.randint(0, 8), r.randint(0, 8)
        t[b][k] = t[b][k] % 9 + 1
cetak(t)
''',
     program(r'''
bool lengkap(int s[][9], int b0, int k0, int tinggi, int lebar) {
    int hitung[10] = {0};
    for (int i = b0; i < b0 + tinggi; i++) {
        for (int j = k0; j < k0 + lebar; j++) {
            hitung[s[i][j]]++;
        }
    }
    for (int d = 1; d <= 9; d++) {
        if (hitung[d] != 1) {
            return false;
        }
    }
    return true;
}''', r'''    int s[9][9];
    for (int i = 0; i < 9; i++) {
        for (int j = 0; j < 9; j++) {
            cin >> s[i][j];
        }
    }
    int baris = 0;
    int kolom = 0;
    int kotak = 0;
    for (int i = 0; i < 9; i++) {
        if (!lengkap(s, i, 0, 1, 9)) {
            baris++;
        }
        if (!lengkap(s, 0, i, 9, 1)) {
            kolom++;
        }
    }
    for (int i = 0; i < 9; i += 3) {
        for (int j = 0; j < 9; j += 3) {
            if (!lengkap(s, i, j, 3, 3)) {
                kotak++;
            }
        }
    }
    if (baris + kolom + kotak == 0) {
        cout << "sah" << endl;
    } else {
        cout << "tidak sah" << endl;
    }
    cout << baris << " " << kolom << " " << kotak << endl;'''),
     id=("Periksa Sudoku", "Sudoku yang sudah terisi adalah petak 9 × 9 berisi angka 1 sampai 9. Isinya **sah** bila setiap baris, setiap kolom, dan setiap kotak 3 × 3 (ada sembilan kotak, tidak saling tumpang-tindih) memuat angka 1 sampai 9 **masing-masing tepat sekali**.\n\n"
         "Baca petaknya. Cetak `sah` atau `tidak sah`, lalu di baris kedua tiga bilangan: banyak baris yang salah, banyak kolom yang salah, dan banyak kotak 3 × 3 yang salah.\n\n"
         "Petunjuk: satu fungsi cukup untuk ketiganya, misalnya `bool lengkap(int s[][9], int b0, int k0, int tinggi, int lebar)` yang memeriksa daerah mulai dari (b0, k0) dengan menghitung kemunculan tiap angka di array satu dimensi. Sebuah baris adalah daerah 1 × 9, kolom 9 × 1, kotak 3 × 3."
         + contoh("id", SUDOKU, "sah\n0 0 0")
         + "\n\nBila dua angka pertama di baris pertama ditukar (menjadi `2 1 3 4 5 6 7 8 9`), keluarannya `tidak sah` lalu `0 2 0`: semua baris masih lengkap, tetapi kolom 1 dan kolom 2 masing-masing memuat angka kembar.",
         "Sembilan baris, masing-masing sembilan bilangan bulat.", "Baris pertama: `sah` atau `tidak sah`. Baris kedua: banyak baris, kolom, dan kotak yang salah.", "Tiap bilangan antara 1 dan 9."),
     en=("Check a Sudoku", "A filled-in sudoku is a 9 × 9 grid of digits 1 to 9. It is **valid** when every row, every column and every 3 × 3 box (there are nine boxes, not overlapping) contains the digits 1 to 9 **exactly once each**.\n\n"
         "Read the grid. Print `sah` (valid) or `tidak sah` (not valid), then on the second line three numbers: how many rows are wrong, how many columns are wrong, and how many 3 × 3 boxes are wrong.\n\n"
         "Hint: one function is enough for all three, for instance `bool lengkap(int s[][9], int b0, int k0, int tinggi, int lebar)` that checks the region starting at (b0, k0) by counting the occurrences of each digit in a one-dimensional array. A row is a 1 × 9 region, a column 9 × 1, a box 3 × 3."
         + contoh("en", SUDOKU, "sah\n0 0 0")
         + "\n\nIf the first two numbers of the first row are swapped (giving `2 1 3 4 5 6 7 8 9`), the output is `tidak sah` and then `0 2 0`: all rows are still complete, but column 1 and column 2 each contain a repeated digit.",
         "Nine lines, each with nine integers.", "First line: `sah` or `tidak sah`. Second line: the number of wrong rows, columns and boxes.", "Each number is between 1 and 9."),
     ar=("فحص سودوكو", "السودوكو المملوء شبكة 9 × 9 من الأرقام 1 إلى 9. يكون **صحيحًا** إذا احتوى كل صف وكل عمود وكل مربع 3 × 3 (المربعات تسعة غير متداخلة) على الأرقام من 1 إلى 9 **كل رقم مرة واحدة بالضبط**.\n\n"
         "اقرأ الشبكة. اطبع `sah` (صحيح) أو `tidak sah` (غير صحيح)، ثم في السطر الثاني ثلاثة أعداد: عدد الصفوف الخاطئة، وعدد الأعمدة الخاطئة، وعدد المربعات 3 × 3 الخاطئة.\n\n"
         "تلميح: تكفي دالة واحدة للثلاثة، مثل `bool lengkap(int s[][9], int b0, int k0, int tinggi, int lebar)` تفحص المنطقة التي تبدأ عند (b0, k0) بعدّ مرات ظهور كل رقم في مصفوفة أحادية البعد. الصف منطقة 1 × 9، والعمود 9 × 1، والمربع 3 × 3."
         + contoh("ar", SUDOKU, "sah\n0 0 0")
         + "\n\nإذا بُدّل العددان الأولان في الصف الأول (فصار `2 1 3 4 5 6 7 8 9`) كان المخرج `tidak sah` ثم `0 2 0`: كل الصفوف ما زالت كاملة، لكن في كل من العمود 1 والعمود 2 رقمًا مكررًا.",
         "تسعة أسطر في كل منها تسعة أعداد صحيحة.", "السطر الأول: `sah` أو `tidak sah`. السطر الثاني: عدد الصفوف والأعمدة والمربعات الخاطئة.", "كل عدد بين 1 و 9."))

soal("empat-sebaris", "sulit", "trimmed",
     ALAT + '''isi = [0] * 7
langkah = []
if i == 0:
    k1, k2 = r.sample(range(7), 2)
    langkah = [k1, k2, k1, k2, k1, k2, k1]
    isi[k1], isi[k2] = 4, 3
    banyak = 7 + r.randint(0, 2)
elif i in (1, 7):
    banyak = r.randint(3, 6)
elif i == 2:
    banyak = 42
else:
    banyak = r.randint(7, 42)
while len(langkah) < banyak:
    k = r.choice([x for x in range(7) if isi[x] < 6])
    isi[k] += 1
    langkah.append(k)
print(banyak)
print(*[k + 1 for k in langkah])
''',
     program(r'''
int searah(int p[][7], int b, int k, int db, int dk) {
    int banyak = 0;
    int i = b + db;
    int j = k + dk;
    while (i >= 0 && i < 6 && j >= 0 && j < 7 && p[i][j] == p[b][k]) {
        banyak++;
        i += db;
        j += dk;
    }
    return banyak;
}

bool menang(int p[][7], int b, int k) {
    if (searah(p, b, k, 0, 1) + searah(p, b, k, 0, -1) >= 3) {
        return true;
    }
    if (searah(p, b, k, 1, 0) + searah(p, b, k, -1, 0) >= 3) {
        return true;
    }
    if (searah(p, b, k, 1, 1) + searah(p, b, k, -1, -1) >= 3) {
        return true;
    }
    if (searah(p, b, k, 1, -1) + searah(p, b, k, -1, 1) >= 3) {
        return true;
    }
    return false;
}''', r'''    int p[6][7];
    for (int i = 0; i < 6; i++) {
        for (int j = 0; j < 7; j++) {
            p[i][j] = 0;
        }
    }
    int banyak;
    cin >> banyak;
    int pemenang = 0;
    int langkahMenang = 0;
    for (int t = 1; t <= banyak; t++) {
        int kolom;
        cin >> kolom;
        kolom--;
        if (pemenang == 0) {
            int pemain = 2;
            if (t % 2 == 1) {
                pemain = 1;
            }
            int b = 5;
            while (p[b][kolom] != 0) {
                b--;
            }
            p[b][kolom] = pemain;
            if (menang(p, b, kolom)) {
                pemenang = pemain;
                langkahMenang = t;
            }
        }
    }
    if (pemenang == 0) {
        cout << "Belum ada pemenang" << endl;
    } else {
        cout << "Pemain " << pemenang << " menang pada langkah " << langkahMenang << endl;
    }
    for (int i = 0; i < 6; i++) {
        for (int j = 0; j < 7; j++) {
            if (p[i][j] == 0) {
                cout << ".";
            } else {
                cout << p[i][j];
            }
        }
        cout << endl;
    }'''),
     id=("Empat Sebaris", "*Empat Sebaris* (Connect Four) dimainkan di papan tegak berukuran 6 baris × 7 kolom. Dua pemain bergantian menjatuhkan keping ke salah satu kolom; pemain 1 jalan lebih dulu. Keping **jatuh** sampai petak kosong paling bawah di kolom itu. Pemain yang lebih dulu punya **empat keping berurutan** — mendatar, tegak, atau serong — menang, dan permainan langsung berhenti.\n\n"
         "Masukan berisi banyak langkah, lalu nomor kolom (1 sampai 7, dari kiri) tiap langkah. Jalankan langkah demi langkah. Begitu ada pemenang, langkah-langkah sesudahnya **tidak dijalankan**.\n\n"
         "Cetak `Pemain 1 menang pada langkah 7` (nomor pemain dan nomor langkah yang membuatnya menang), atau `Belum ada pemenang` bila semua langkah habis tanpa pemenang. Lalu cetak papan pada saat itu: 6 baris × 7 karakter, baris teratas lebih dulu, `.` untuk petak kosong, `1` atau `2` untuk keping pemain."
         + contoh("id", "7\n1 2 1 2 1 2 1", "Pemain 1 menang pada langkah 7\n.......\n.......\n1......\n12.....\n12.....\n12.....")
         + "\n\nUntuk masukan `4` lalu `4 4 5 3`, keluarannya `Belum ada pemenang` diikuti papan yang dua baris terbawahnya `...2...` dan `..211..`.",
         "Baris pertama: banyak langkah. Baris kedua: nomor kolom tiap langkah.", "Satu baris hasil, lalu 6 baris papan.", "Banyak langkah antara 1 dan 42; tidak pernah ada lebih dari 6 keping di satu kolom."),
     en=("Four in a Row", "*Four in a Row* (Connect Four) is played on an upright board of 6 rows × 7 columns. Two players take turns dropping a disc into one of the columns; player 1 moves first. The disc **falls** to the lowest empty cell of that column. The first player to have **four discs in a line** — horizontal, vertical or diagonal — wins, and the game stops at once.\n\n"
         "The input holds the number of moves, then the column number (1 to 7, from the left) of each move. Play the moves one by one. As soon as there is a winner, the later moves are **not played**.\n\n"
         "Print `Pemain 1 menang pada langkah 7` (\"player 1 wins at move 7\": the player's number and the number of the winning move), or `Belum ada pemenang` (\"no winner yet\") when all moves are used up without a winner. Then print the board at that moment: 6 lines × 7 characters, top row first, `.` for an empty cell, `1` or `2` for a player's disc."
         + contoh("en", "7\n1 2 1 2 1 2 1", "Pemain 1 menang pada langkah 7\n.......\n.......\n1......\n12.....\n12.....\n12.....")
         + "\n\nFor the input `4` and then `4 4 5 3` the output is `Belum ada pemenang` followed by a board whose two bottom rows are `...2...` and `..211..`.",
         "First line: the number of moves. Second line: the column number of each move.", "One result line, then the 6 lines of the board.", "Between 1 and 42 moves; a column never receives more than 6 discs."),
     ar=("أربعة في صف", "*أربعة في صف* (Connect Four) تُلعب على لوحة قائمة من 6 صفوف × 7 أعمدة. يتناوب لاعبان على إسقاط قرص في أحد الأعمدة؛ واللاعب 1 يبدأ. **يسقط** القرص إلى أدنى خانة فارغة في ذلك العمود. أول لاعب يحصل على **أربعة أقراص متتالية** — أفقيًّا أو عموديًّا أو قطريًّا — يفوز، وتتوقف اللعبة فورًا.\n\n"
         "في المدخل عدد الحركات ثم رقم العمود (من 1 إلى 7 من اليسار) لكل حركة. نفّذ الحركات واحدة بعد أخرى. وما إن يوجد فائز حتى **لا تُنفَّذ** الحركات التالية.\n\n"
         "اطبع `Pemain 1 menang pada langkah 7` (أي «اللاعب 1 يفوز في الحركة 7»: رقم اللاعب ورقم الحركة الفائزة)، أو `Belum ada pemenang` (أي «لا فائز بعد») إذا انتهت كل الحركات بلا فائز. ثم اطبع اللوحة في تلك اللحظة: 6 أسطر × 7 محارف، الصف الأعلى أولًا، `.` للخانة الفارغة، و `1` أو `2` لقرص اللاعب."
         + contoh("ar", "7\n1 2 1 2 1 2 1", "Pemain 1 menang pada langkah 7\n.......\n.......\n1......\n12.....\n12.....\n12.....")
         + "\n\nللمدخل `4` ثم `4 4 5 3` يكون المخرج `Belum ada pemenang` تليه لوحة صفّاها السفليان `...2...` و `..211..`.",
         "السطر الأول: عدد الحركات. السطر الثاني: رقم العمود لكل حركة.", "سطر النتيجة، ثم أسطر اللوحة الستة.", "عدد الحركات بين 1 و 42؛ ولا يستقبل عمود أكثر من 6 أقراص."))

tulis(__file__, "DDP101", 10, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
