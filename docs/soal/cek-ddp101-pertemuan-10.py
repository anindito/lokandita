"""Perhitungan terpisah untuk DDP101 pertemuan 10, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python dari aturan di pernyataan soal,
bukan terjemahan solusi C++: irisan daftar, zip, sum, max, himpunan posisi,
dan penelusuran tanpa rekursi. CONTOH memuat setiap contoh yang dikutip di
pernyataan soal.
"""


def _angka(m):
    return [int(x) for x in m.split()]


def _matriks(a, n, m):
    """n × m bilangan pertama dari daftar a sebagai daftar baris."""
    return [a[b * m:(b + 1) * m] for b in range(n)]


def _nm(masukan):
    """Masukan `n m` + matriks (+ sisa): mengembalikan matriks dan sisanya."""
    a = _angka(masukan)
    n, m = a[0], a[1]
    return _matriks(a[2:], n, m), a[2 + n * m:]


def _persegi(masukan):
    a = _angka(masukan)
    return _matriks(a[1:], a[0], a[0])


def _tulis(t):
    return "\n".join(" ".join(map(str, baris)) for baris in t)


def _petak(masukan):
    """Masukan `n m` + n baris karakter (+ sisa): daftar baris teks dan sisanya."""
    kata = masukan.split()
    n = int(kata[0])
    return kata[2:2 + n], kata[2 + n:]


def _posisi_terbesar(masukan):
    t, _ = _nm(masukan)
    besar = max(max(baris) for baris in t)
    for b, baris in enumerate(t):
        if besar in baris:
            return f"{besar}\n{b + 1} {baris.index(besar) + 1}"


def _cari(masukan):
    t, sisa = _nm(masukan)
    for b, baris in enumerate(t):
        if sisa[0] in baris:
            return f"{b + 1} {baris.index(sisa[0]) + 1}"
    return "tidak ada"


def _kali(masukan):
    a = _angka(masukan)
    n, m, p = a[:3]
    kiri = _matriks(a[3:], n, m)
    kanan = _matriks(a[3 + n * m:], m, p)
    kolom = list(zip(*kanan))
    return _tulis([[sum(x * y for x, y in zip(baris, k)) for k in kolom] for baris in kiri])


def _jenis(masukan):
    t = _persegi(masukan)
    n = len(t)
    atas = [t[b][k] for b in range(n) for k in range(b + 1, n)]
    bawah = [t[b][k] for b in range(n) for k in range(b)]
    diagonal = [t[b][b] for b in range(n)]
    if not any(atas) and not any(bawah):
        return "identitas" if set(diagonal) == {1} else "diagonal"
    if not any(bawah):
        return "segitiga atas"
    if not any(atas):
        return "segitiga bawah"
    return "biasa"


def _toko(masukan):
    t, _ = _nm(masukan)
    per_toko = [sum(baris) for baris in t]
    per_bulan = [sum(kolom) for kolom in zip(*t)]
    hasil = [f"Toko {no}: {jumlah}" for no, jumlah in enumerate(per_toko, 1)]
    hasil.append(f"Toko terlaris: {per_toko.index(max(per_toko)) + 1}")
    hasil.append(f"Bulan teramai: {per_bulan.index(max(per_bulan)) + 1}")
    return "\n".join(hasil)


def _kursi(masukan):
    denah, _ = _petak(masukan)
    kosong = sum(baris.count(".") for baris in denah)
    for no, baris in enumerate(denah, 1):
        di = baris.find("..")
        if di >= 0:
            return f"{kosong}\nBaris {no} kursi {di + 1} dan {di + 2}"
    return f"{kosong}\ntidak ada"


def _parkir(masukan):
    a = _angka(masukan)
    l, n, m = a[:3]
    per_lantai = [sum(a[3 + k * n * m:3 + (k + 1) * n * m]) for k in range(l)]
    hasil = [f"Lantai {no}: {x}" for no, x in enumerate(per_lantai, 1)]
    return "\n".join(hasil + [f"Total: {sum(per_lantai)}"])


def _spiral(masukan):
    # Ambil baris teratas, lalu putar sisanya seperempat putaran berlawanan
    # jarum jam, sehingga kolom paling kanan menjadi baris teratas.
    t, _ = _nm(masukan)
    hasil = []
    while t:
        hasil += t[0]
        t = [list(kolom) for kolom in zip(*t[1:])][::-1]
    return " ".join(map(str, hasil))


def _pelana(masukan):
    t, _ = _nm(masukan)
    kecil = [min(baris) for baris in t]
    besar = [max(kolom) for kolom in zip(*t)]
    hasil = [f"{b + 1} {k + 1} {x}" for b, baris in enumerate(t) for k, x in enumerate(baris) if x == kecil[b] and x == besar[k]]
    return "\n".join(hasil) if hasil else "tidak ada"


def _ajaib(masukan):
    t = _persegi(masukan)
    n = len(t)
    jumlah = {sum(baris) for baris in t} | {sum(kolom) for kolom in zip(*t)}
    jumlah |= {sum(t[b][b] for b in range(n)), sum(t[b][n - 1 - b] for b in range(n))}
    return f"ajaib {jumlah.pop()}" if len(jumlah) == 1 else "bukan ajaib"


def _sekitar(hidup, b, k):
    """Banyak posisi di himpunan `hidup` yang bertetangga (8 arah) dengan (b, k)."""
    return sum((b + db, k + dk) in hidup for db in (-1, 0, 1) for dk in (-1, 0, 1) if (db, dk) != (0, 0))


def _ranjau(masukan):
    papan, _ = _petak(masukan)
    ranjau = {(b, k) for b, baris in enumerate(papan) for k, c in enumerate(baris) if c == "*"}
    return "\n".join("".join("*" if (b, k) in ranjau else str(_sekitar(ranjau, b, k)) for k in range(len(baris)))
                     for b, baris in enumerate(papan))


def _tictactoe(masukan):
    p = "".join(masukan.split())
    garis = [p[0:3], p[3:6], p[6:9], p[0::3], p[1::3], p[2::3], p[0::4], p[2:7:2]]
    for s in "XO":
        if s * 3 in garis:
            return f"{s} menang"
    return "belum selesai" if "." in p else "seri"


def _generasi(masukan):
    papan, _ = _petak(masukan)
    hidup = {(b, k) for b, baris in enumerate(papan) for k, c in enumerate(baris) if c == "#"}
    hasil = []
    for b, baris in enumerate(papan):
        teks = ""
        for k in range(len(baris)):
            t = _sekitar(hidup, b, k)
            teks += "#" if t == 3 or (t == 2 and (b, k) in hidup) else "."
        hasil.append(teks)
    return "\n".join(hasil)


def _pulau(masukan):
    # Penelusuran dengan tumpukan (tanpa rekursi) atas himpunan petak daratan.
    peta, _ = _petak(masukan)
    darat = {(b, k) for b, baris in enumerate(peta) for k, c in enumerate(baris) if c == "#"}
    luas = []
    while darat:
        tumpukan = [darat.pop()]
        banyak = 0
        while tumpukan:
            b, k = tumpukan.pop()
            banyak += 1
            for t in ((b - 1, k), (b + 1, k), (b, k - 1), (b, k + 1)):
                if t in darat:
                    darat.remove(t)
                    tumpukan.append(t)
        luas.append(banyak)
    return f"{len(luas)}\n{max(luas, default=0)}"


def _robot(masukan):
    peta, sisa = _petak(masukan)
    n, m = len(peta), len(peta[0])
    tembok = {(b, k) for b in range(n) for k in range(m) if peta[b][k] == "#"}
    di = [(b, k) for b in range(n) for k in range(m) if peta[b][k] == "R"][0]
    jejak = {di}
    arah = {"U": (-1, 0), "S": (1, 0), "T": (0, 1), "B": (0, -1)}
    for huruf in sisa[0]:
        tuju = (di[0] + arah[huruf][0], di[1] + arah[huruf][1])
        if 0 <= tuju[0] < n and 0 <= tuju[1] < m and tuju not in tembok:
            di = tuju
            jejak.add(di)
    hasil = []
    for b in range(n):
        hasil.append("".join("R" if (b, k) == di else "*" if (b, k) in jejak else "#" if (b, k) in tembok else "."
                             for k in range(m)))
    return "\n".join(hasil + [str(len(jejak))])


def _sudoku(masukan):
    t = _matriks(_angka(masukan), 9, 9)
    semua = set(range(1, 10))
    baris = sum(set(x) != semua for x in t)
    kolom = sum(set(x) != semua for x in zip(*t))
    kotak = sum({t[b + i][k + j] for i in range(3) for j in range(3)} != semua for b in (0, 3, 6) for k in (0, 3, 6))
    return ("sah" if baris + kolom + kotak == 0 else "tidak sah") + f"\n{baris} {kolom} {kotak}"


def _empat(masukan):
    # Papan disimpan per kolom (teks yang tumbuh ke atas); sesudah tiap langkah
    # seluruh papan diperiksa: adakah empat petak segaris milik pemain itu.
    a = _angka(masukan)
    kolom = [""] * 7
    hasil = "Belum ada pemenang"

    def milik(b, k, s):
        return 0 <= k < 7 and 0 <= b < len(kolom[k]) and kolom[k][b] == s

    for no, k in enumerate(a[1:1 + a[0]], 1):
        s = "12"[(no - 1) % 2]
        kolom[k - 1] += s
        if any(all(milik(b + t * db, x + t * dk, s) for t in range(4))
               for b in range(6) for x in range(7) for db, dk in ((0, 1), (1, 0), (1, 1), (1, -1))):
            hasil = f"Pemain {s} menang pada langkah {no}"
            break
    papan = ["".join(kolom[k][b] if b < len(kolom[k]) else "." for k in range(7)) for b in range(5, -1, -1)]
    return "\n".join([hasil] + papan)


JAWAB = {
    "matriks-berurutan": lambda m: (lambda n, k: _tulis(_matriks(list(range(1, n * k + 1)), n, k)))(*_angka(m)),
    "jumlah-semua-elemen": lambda m: str(sum(sum(b) for b in _nm(m)[0])),
    "jumlah-tiap-baris": lambda m: "\n".join(str(sum(b)) for b in _nm(m)[0]),
    "jumlah-tiap-kolom": lambda m: " ".join(str(sum(k)) for k in zip(*_nm(m)[0])),
    "elemen-terbesar-matriks": lambda m: str(max(_angka(m)[2:])),
    "diagonal-utama": lambda m: (lambda t: " ".join(str(t[b][b]) for b in range(len(t))))(_persegi(m)),
    "hitung-kemunculan": lambda m: (lambda t, s: str(sum(b.count(s[0]) for b in t)))(*_nm(m)),
    "ambil-baris-kolom": lambda m: (lambda t, s: " ".join(map(str, t[s[0] - 1])) + "\n" + " ".join(str(b[s[1] - 1]) for b in t))(*_nm(m)),
    "transpose": lambda m: _tulis(zip(*_nm(m)[0])),
    "jumlah-dua-matriks": lambda m: (lambda t, s: _tulis([[x + s[b * len(t[0]) + k] for k, x in enumerate(baris)] for b, baris in enumerate(t)]))(*_nm(m)),
    "dua-diagonal": lambda m: (lambda t: f"{sum(t[b][b] for b in range(len(t)))}\n{sum(baris[-1 - b] for b, baris in enumerate(t))}")(_persegi(m)),
    "posisi-terbesar": _posisi_terbesar,
    "rata-rata-siswa": lambda m: "\n".join(f"{sum(b) / len(b):.2f}" for b in _nm(m)[0]),
    "cermin-mendatar": lambda m: _tulis([b[::-1] for b in _nm(m)[0]]),
    "cari-di-tabel": _cari,
    "matriks-simetris": lambda m: (lambda t: "simetris" if t == [list(k) for k in zip(*t)] else "tidak simetris")(_persegi(m)),
    "kali-dua-matriks": _kali,
    "putar-90": lambda m: _tulis(zip(*_nm(m)[0][::-1])),
    "jenis-matriks": _jenis,
    "penjualan-toko": _toko,
    "denah-kursi": _kursi,
    "gedung-parkir": _parkir,
    "urutan-spiral": _spiral,
    "titik-pelana": _pelana,
    "persegi-ajaib": _ajaib,
    "tetangga-ranjau": _ranjau,
    "pemenang-tic-tac-toe": _tictactoe,
    "satu-generasi": _generasi,
    "hitung-pulau": _pulau,
    "robot-penjelajah": _robot,
    "periksa-sudoku": _sudoku,
    "empat-sebaris": _empat,
}

M23 = "2 3\n1 2 3\n4 5 6\n"
SUDOKU = ("1 2 3 4 5 6 7 8 9\n4 5 6 7 8 9 1 2 3\n7 8 9 1 2 3 4 5 6\n2 3 4 5 6 7 8 9 1\n5 6 7 8 9 1 2 3 4\n"
          "8 9 1 2 3 4 5 6 7\n3 4 5 6 7 8 9 1 2\n6 7 8 9 1 2 3 4 5\n9 1 2 3 4 5 6 7 8\n")

CONTOH = [
    ("matriks-berurutan", "2 3\n", "1 2 3\n4 5 6"),
    ("jumlah-semua-elemen", M23, "21"),
    ("jumlah-tiap-baris", M23, "6\n15"),
    ("jumlah-tiap-kolom", M23, "5 7 9"),
    ("elemen-terbesar-matriks", "2 3\n4 -2 7\n0 7 -5\n", "7"),
    ("diagonal-utama", "3\n1 2 3\n4 5 6\n7 8 9\n", "1 5 9"),
    ("hitung-kemunculan", "2 3\n1 2 1\n3 1 2\n1\n", "3"),
    ("ambil-baris-kolom", M23 + "2 3\n", "4 5 6\n3 6"),
    ("transpose", M23, "1 4\n2 5\n3 6"),
    ("jumlah-dua-matriks", "2 2\n1 2\n3 4\n10 20\n30 40\n", "11 22\n33 44"),
    ("dua-diagonal", "3\n1 2 3\n4 5 6\n7 8 10\n", "16\n15"),
    ("posisi-terbesar", "2 3\n4 -2 7\n0 7 -5\n", "7\n1 3"),
    ("rata-rata-siswa", "2 4\n80 75 90 70\n60 65 70 62\n", "78.75\n64.25"),
    ("cermin-mendatar", M23, "3 2 1\n6 5 4"),
    ("cari-di-tabel", "2 3\n5 8 2\n8 1 8\n8\n", "1 2"), ("cari-di-tabel", "2 3\n5 8 2\n8 1 8\n7\n", "tidak ada"),
    ("matriks-simetris", "3\n1 2 3\n2 5 6\n3 6 9\n", "simetris"), ("matriks-simetris", "2\n1 2\n3 1\n", "tidak simetris"),
    ("kali-dua-matriks", "2 3 2\n1 2 3\n4 5 6\n1 0\n0 1\n1 1\n", "4 5\n10 11"),
    ("putar-90", M23, "4 1\n5 2\n6 3"),
    ("jenis-matriks", "3\n2 5 0\n0 1 7\n0 0 4\n", "segitiga atas"), ("jenis-matriks", "2\n1 0\n0 1\n", "identitas"),
    ("jenis-matriks", "2\n3 0\n0 1\n", "diagonal"),
    ("penjualan-toko", "2 3\n10 20 30\n25 5 40\n", "Toko 1: 60\nToko 2: 70\nToko terlaris: 2\nBulan teramai: 3"),
    ("denah-kursi", "3 4\nXX.X\n.XX.\nX..X\n", "5\nBaris 3 kursi 2 dan 3"),
    ("gedung-parkir", "2 2 3\n1 0 1\n0 0 1\n1 1 1\n0 1 0\n", "Lantai 1: 3\nLantai 2: 4\nTotal: 7"),
    ("urutan-spiral", "3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n", "1 2 3 4 8 12 11 10 9 5 6 7"),
    ("titik-pelana", "3 3\n1 2 3\n4 5 6\n7 8 9\n", "3 1 7"), ("titik-pelana", "2 2\n1 2\n2 1\n", "tidak ada"),
    ("persegi-ajaib", "3\n2 7 6\n9 5 1\n4 3 8\n", "ajaib 15"), ("persegi-ajaib", "2\n1 2\n3 4\n", "bukan ajaib"),
    ("tetangga-ranjau", "3 3\n*..\n...\n..*\n", "*10\n121\n01*"),
    ("pemenang-tic-tac-toe", "XOX\n.XO\nO.X\n", "X menang"), ("pemenang-tic-tac-toe", "XO.\n.X.\n..O\n", "belum selesai"),
    ("pemenang-tic-tac-toe", "XOX\nXOO\nOXX\n", "seri"),
    ("satu-generasi", "3 3\n.#.\n.#.\n.#.\n", "...\n###\n..."),
    ("hitung-pulau", "4 5\n##..#\n#...#\n..#..\n.##.#\n", "4\n3"),
    ("robot-penjelajah", "3 4\nR...\n.#..\n....\nTTSSB\n", "***.\n.#*.\n.R*.\n6"),
    ("periksa-sudoku", SUDOKU, "sah\n0 0 0"), ("periksa-sudoku", "2 1" + SUDOKU[3:], "tidak sah\n0 2 0"),
    ("empat-sebaris", "7\n1 2 1 2 1 2 1\n", "Pemain 1 menang pada langkah 7\n.......\n.......\n1......\n12.....\n12.....\n12....."),
    ("empat-sebaris", "4\n4 4 5 3\n", "Belum ada pemenang\n.......\n.......\n.......\n.......\n...2...\n..211.."),
]
