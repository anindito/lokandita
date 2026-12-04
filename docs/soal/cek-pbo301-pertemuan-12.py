"""Perhitungan terpisah untuk PBO301 pertemuan 12, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural — list, dict,
tuple, fungsi biasa — tanpa class dan tanpa meniru template C++-nya: nilai
dibaca menurut kata tipe di masukan lalu diolah langsung dari aturan di
pernyataan soal. Nilai `double` ditulis dengan "%g", sama dengan `cout` tanpa
`fixed` / `setprecision`. CONTOH memuat setiap contoh yang dikutip di
pernyataan soal.
"""


def _baris(m):
    return [b for b in m.split("\n") if b.strip() != ""]


def _nilai(tipe, teks):
    """Nilai Python dari teks masukan menurut kata tipe."""
    if tipe == "int":
        return int(teks)
    if tipe == "double":
        return float(teks)
    return teks


def _t(v):
    """Teks keluaran sebuah nilai: double seperti cout biasa, lainnya apa adanya."""
    if isinstance(v, float):
        return "%g" % v
    return str(v)


def _bertipe(m):
    """(tipe, nilai-nilai) dari masukan berbentuk `<tipe> v1 v2 ...`."""
    kata = m.split()
    return kata[0], [_nilai(kata[0], k) for k in kata[1:]]


def _larik(m):
    """(tipe, larik, sisa kata) dari masukan `<tipe> <n>` lalu n nilai."""
    kata = m.split()
    tipe, n = kata[0], int(kata[1])
    return tipe, [_nilai(tipe, k) for k in kata[2:2 + n]], kata[2 + n:]


def _tanda(a, b):
    if a < b:
        return "<"
    if a > b:
        return ">"
    return "="


def _jumlah(tipe, data):
    total = {"int": 0, "double": 0.0, "string": ""}[tipe]
    for x in data:
        total = total + x
    return total


def _prajurit(nama, kekuatan):
    return f"{nama}({kekuatan})"


def _terbesar_dua(m):
    _, (a, b) = _bertipe(m)
    return _t(b if a < b else a)


def _tukar(m):
    _, (a, b) = _bertipe(m)
    return f"Sebelum: {_t(a)} {_t(b)}\nSesudah: {_t(b)} {_t(a)}"


def _cetak_ulang(m):
    tipe, x, n = m.split()
    return " ".join([_t(_nilai(tipe, x))] * int(n))


def _kotak(m):
    _, (a, b) = _bertipe(m)
    return f"Isi awal: {_t(a)}\nIsi baru: {_t(b)}"


def _deduksi(m):
    n, a, b = m.split()
    n, a, b = int(n), float(a), float(b)
    return f"Deduksi: {_t(a + b)}\nEksplisit int: {int(a) + int(b)}\nCampuran: {_t(n + a)}"


def _pasangan(m):
    nama, umur, tinggi = m.split()
    tinggi = _t(float(tinggi))
    return f"({nama}, {umur})\n({nama}, {tinggi})\n({umur}, {tinggi})"


def _gandakan(m):
    _, (x,) = _bertipe(m)
    return _t(x + x)


def _banding(m):
    _, (a, b) = _bertipe(m)
    return f"{_t(a)} {_tanda(a, b)} {_t(b)}"


def _overload(m):
    _, data, _ = _larik(m)
    label = {2: "dua", 3: "tiga"}.get(len(data), "larik")
    return f"{label}: {_t(max(data))}"


def _balik(m):
    _, data, _ = _larik(m)
    teks = [_t(x) for x in data]
    return "[" + ", ".join(teks) + "]\n[" + ", ".join(reversed(teks)) + "]"


def _cari(m):
    tipe, data, sisa = _larik(m)
    keluar = []
    for k in sisa[1:1 + int(sisa[0])]:
        x = _nilai(tipe, k)
        if x in data:
            keluar.append(f"{_t(x)}: indeks {data.index(x)}")
        else:
            keluar.append(f"{_t(x)}: tidak ada")
    return "\n".join(keluar)


def _beda_tipe(m):
    keluar = []
    for t1, t2, s1, s2 in (b.split() for b in _baris(m)[1:]):
        a, b = _nilai(t1, s1), _nilai(t2, s2)
        keluar.append(f"{_t(a)} {_tanda(a, b)} {_t(b)}")
    return "\n".join(keluar)


def _tumpukan(m):
    _, data, _ = _larik(m)
    return " ".join(_t(x) for x in reversed(data))


def _ukuran_tetap(m):
    b = _baris(m)
    keluar = []
    for tipe, baris in zip(("int", "double", "string"), b):
        kata = baris.split()
        keluar.append(f"Ukuran {len(kata)}: " + " ".join(_t(_nilai(tipe, k)) for k in kata))
    return "\n".join(keluar)


def _pasangan_tukar(m):
    return "\n".join(f"({n}, {v}) -> ({v}, {n})" for n, v in (b.split() for b in _baris(m)[1:]))


def _jumlah_larik(m):
    tipe, data, _ = _larik(m)
    return "Jumlah: " + _t(_jumlah(tipe, data))


def _urutkan(m):
    _, data, _ = _larik(m)
    return " ".join(_t(x) for x in sorted(data))


def _terkuat(m):
    b = _baris(m)
    tipe = b[0].split()[0]
    if tipe == "int":
        data = [int(k) for k in b[1].split()]
        return f"Terkecil: {min(data)}\nTerbesar: {max(data)}"
    data = [(x.split()[0], int(x.split()[1])) for x in b[1:]]
    kecil, besar = data[0], data[0]
    for p in data[1:]:
        if p[1] < kecil[1]:
            kecil = p
        if p[1] > besar[1]:
            besar = p
    return f"Terkecil: {_prajurit(*kecil)}\nTerbesar: {_prajurit(*besar)}"


def _tumpukan_perintah(m):
    b = _baris(m)
    tipe, isi, keluar = b[0].strip(), [], []
    for baris in b[1:]:
        kata = baris.split()
        if kata[0] == "selesai":
            break
        if kata[0] == "dorong":
            isi.append(_nilai(tipe, kata[1]))
        elif kata[0] == "ukuran":
            keluar.append(str(len(isi)))
        elif not isi:
            keluar.append("Kosong")
        elif kata[0] == "ambil":
            keluar.append(_t(isi.pop()))
        else:
            keluar.append(_t(isi[-1]))
    return "\n".join(keluar)


def _penghitung(m):
    hitung = {"int": 0, "double": 0, "string": 0}
    keluar = []
    for tipe, teks in (b.split() for b in _baris(m)[1:]):
        hitung[tipe] += 1
        keluar.append(f"{tipe} ke-{hitung[tipe]}: {_t(_nilai(tipe, teks))}")
    keluar.append(f"int: {hitung['int']}, double: {hitung['double']}, string: {hitung['string']}")
    return "\n".join(keluar)


def _bawaan(m):
    keluar = []
    for tipe, kapasitas, baris in zip(("int", "double", "string"), (3, 3, 5), _baris(m)):
        kata = baris.split()[1:]
        simpan = kata[:kapasitas]
        keluar.append(f"Kapasitas {kapasitas}, terisi {len(simpan)}, ditolak {len(kata) - len(simpan)}: "
                      + " ".join(_t(_nilai(tipe, k)) for k in simpan))
    return "\n".join(keluar)


def _anggota(m):
    keluar = []
    for sa, sb in (b.split() for b in _baris(m)[1:]):
        a, b = int(sa), float(sb)
        c = int(b)  # dipotong ke arah nol, seperti static_cast<int>
        keluar.append(f"{a} > {_t(b)}: {'ya' if a > b else 'tidak'}")
        keluar.append(f"{_t(b)} sebagai int: {c}")
        keluar.append(f"{a} > {c}: {'ya' if a > c else 'tidak'}")
    return "\n".join(keluar)


def _antrean(m):
    b = _baris(m)
    tipe, isi, keluar = b[0].strip(), [], []
    for baris in b[1:]:
        kata = baris.split()
        if kata[0] == "selesai":
            break
        if kata[0] == "masuk":
            if len(isi) == 4:
                keluar.append("Penuh")
            else:
                isi.append(_nilai(tipe, kata[1]))
                keluar.append(f"{_t(isi[-1])} masuk")
        elif isi:
            keluar.append(f"{_t(isi.pop(0))} keluar")
        else:
            keluar.append("Kosong")
    keluar.append("Isi: " + (" ".join(_t(x) for x in isi) if isi else "-"))
    return "\n".join(keluar)


def _dinamis(m):
    _, data, _ = _larik(m)
    keluar, kapasitas = [], 2
    for terisi in range(len(data)):
        if terisi == kapasitas:
            keluar.append(f"Kapasitas: {kapasitas} -> {kapasitas * 2}")
            kapasitas *= 2
    keluar.append(f"Ukuran {len(data)}, kapasitas {kapasitas}")
    keluar.append("Asli: " + " ".join(_t(x) for x in [data[-1]] + data[1:]))
    keluar.append("Salinan: " + " ".join(_t(x) for x in data))
    return "\n".join(keluar)


def _rentang(m):
    b = _baris(m)
    tipe, n = b[0].strip(), int(b[1])

    def baca(baris):
        """(kunci banding, teks cetak) sebuah nilai."""
        if tipe == "prajurit":
            nama, kekuatan = baris.split()
            return int(kekuatan), _prajurit(nama, kekuatan)
        return _nilai(tipe, baris.strip()), baris.strip()

    data = [baca(x) for x in b[2:2 + n]]
    kecil, besar = data[0], data[0]
    for x in data[1:]:
        if x[0] < kecil[0]:
            kecil = x
        if x[0] > besar[0]:
            besar = x
    keluar = [f"Banyak: {n}", f"Terkecil: {kecil[1]}", f"Terbesar: {besar[1]}"]
    q = int(b[2 + n])
    for baris in b[3 + n:3 + n + q]:
        kunci, teks = baca(baris)
        keluar.append(f"{teks}: {'di dalam' if kecil[0] <= kunci <= besar[0] else 'di luar'}")
    return "\n".join(keluar)


def _pembanding(m):
    b = _baris(m)
    tipe, kunci = b[0].split()
    if tipe == "prajurit":
        data = [(x.split()[0], int(x.split()[1])) for x in b[2:]]
        if kunci == "nama":
            data = sorted(data, key=lambda p: p[0])
        else:
            data = sorted(data, key=lambda p: -p[1])
        return " ".join(_prajurit(*p) for p in data)
    data = [_nilai(tipe, k) for k in b[2].split()]
    if kunci == "panjang":
        data = sorted(data, key=len)
    else:
        data = sorted(data, reverse=(kunci == "turun"))
    return " ".join(str(x) for x in data)


def _kamus(m):
    b = _baris(m)
    isi, keluar = {}, []
    for baris in b[1:]:
        kata = baris.split()
        if kata[0] == "selesai":
            break
        if kata[0] == "pasang":
            isi[kata[1]] = kata[2]
        elif kata[1] in isi:
            keluar.append(f"{kata[1]} = {isi[kata[1]]}")
        else:
            keluar.append(f"{kata[1]} tidak ada")
    keluar.append(f"Ukuran: {len(isi)}")
    keluar.extend(f"{k} = {v}" for k, v in isi.items())
    return "\n".join(keluar)


def _gabung(m):
    b = _baris(m)
    tipe = b[0].strip()
    a = [_nilai(tipe, k) for k in b[1].split()]
    dua = [_nilai(tipe, k) for k in b[2].split()]
    c = a + dua
    d = c + a
    keluar = [f"{len(x)}: " + " ".join(_t(v) for v in x) for x in (a, dua, c, d)]
    keluar.append("Jumlah: " + _t(_jumlah(tipe, d)))
    return "\n".join(keluar)


def _kurung(m):
    teks = m.strip()
    pasangan = {")": "(", "]": "[", "}": "{"}
    terbuka, terdalam = [], 0
    for posisi, c in enumerate(teks, start=1):
        if c in "([{":
            terbuka.append((c, posisi))
            terdalam = max(terdalam, len(terbuka))
        elif c in pasangan:
            if not terbuka or terbuka.pop()[0] != pasangan[c]:
                return f"Salah di posisi {posisi}"
    if terbuka:
        return f"Belum ditutup: posisi {terbuka[-1][1]}"
    return f"Seimbang, kedalaman {terdalam}"


def _daftar(m):
    b = _baris(m)
    tipe, isi, keluar = b[0].strip(), [], []
    for baris in b[1:]:
        kata = baris.split()
        if kata[0] == "selesai":
            break
        if kata[0] == "cetak":
            keluar.append("[" + ", ".join(_t(x) for x in isi) + "]")
            continue
        x = _nilai(tipe, kata[1])
        if kata[0] == "sisip":
            isi.append(x)
            isi.sort()
        elif x in isi:
            isi.remove(x)
            keluar.append(f"{_t(x)} dihapus")
        else:
            keluar.append(f"{_t(x)} tidak ada")
    keluar.append(f"Banyak: {len(isi)}")
    return "\n".join(keluar)


def _matriks(m):
    b = _baris(m)
    tipe = b[0].strip()
    a = [[_nilai(tipe, k) for k in baris.split()] for baris in b[1:3]]
    dua = [[_nilai(tipe, k) for k in baris.split()] for baris in b[3:6]]

    def kali(x, y):
        hasil = []
        for baris in x:
            baru = []
            for j in range(len(y[0])):
                total = 0 if tipe == "int" else 0.0
                for k in range(len(y)):
                    total = total + baris[k] * y[k][j]
                baru.append(total)
            hasil.append(baru)
        return hasil

    def tulis(judul, x):
        return [f"{judul} ({len(x)}x{len(x[0])}):"] + [" ".join(_t(v) for v in baris) for baris in x]

    transpos = [[a[brs][kol] for brs in range(2)] for kol in range(3)]
    return "\n".join(tulis("A x B", kali(a, dua)) + tulis("B x A", kali(dua, a)) + tulis("Transpos A", transpos))


def _giliran(m):
    b = _baris(m)
    n, jatah = (int(x) for x in b[0].split())
    antre = [[x.split()[0], int(x.split()[1])] for x in b[1:1 + n]]
    waktu, giliran, keluar, urutan = 0, 0, [], []
    while antre:
        nama, perlu = antre.pop(0)
        jalan = min(jatah, perlu)
        waktu += jalan
        giliran += 1
        if perlu - jalan > 0:
            antre.append([nama, perlu - jalan])
        else:
            keluar.append(f"{nama} selesai pada {waktu}")
            urutan.append(nama)
    keluar.append("Urutan selesai: " + " ".join(urutan))
    keluar.append(f"Total giliran: {giliran}")
    return "\n".join(keluar)


JAWAB = {
    "terbesar-dua": _terbesar_dua,
    "tukar-nilai": _tukar,
    "cetak-berulang": _cetak_ulang,
    "kotak-sederhana": _kotak,
    "deduksi-atau-eksplisit": _deduksi,
    "pasangan-sederhana": _pasangan,
    "gandakan-satu-template": _gandakan,
    "banding-dua-nilai": _banding,
    "terbesar-overload": _overload,
    "balik-larik": _balik,
    "cari-di-larik": _cari,
    "banding-beda-tipe": _beda_tipe,
    "tumpukan-sederhana": _tumpukan,
    "larik-ukuran-tetap": _ukuran_tetap,
    "pasangan-tukar": _pasangan_tukar,
    "jumlah-larik-generik": _jumlah_larik,
    "urutkan-generik": _urutkan,
    "prajurit-terkuat": _terkuat,
    "tumpukan-perintah": _tumpukan_perintah,
    "kotak-penghitung": _penghitung,
    "argumen-bawaan": _bawaan,
    "anggota-template": _anggota,
    "antrean-generik": _antrean,
    "larik-dinamis": _dinamis,
    "rentang-nilai": _rentang,
    "urutkan-dengan-pembanding": _pembanding,
    "kamus-generik": _kamus,
    "larik-gabung": _gabung,
    "kurung-seimbang": _kurung,
    "daftar-terurut": _daftar,
    "matriks-generik": _matriks,
    "antrean-giliran": _giliran,
}

CONTOH = [
    ("terbesar-dua", "int 3 9\n", "9"), ("terbesar-dua", "double 2.5 -1.0\n", "2.5"), ("terbesar-dua", "string apel jeruk\n", "jeruk"),
    ("tukar-nilai", "string kiri kanan\n", "Sebelum: kiri kanan\nSesudah: kanan kiri"),
    ("cetak-berulang", "string hai 3\n", "hai hai hai"), ("cetak-berulang", "int 7 2\n", "7 7"), ("cetak-berulang", "double 1.5 1\n", "1.5"),
    ("kotak-sederhana", "int 4 -7\n", "Isi awal: 4\nIsi baru: -7"),
    ("deduksi-atau-eksplisit", "3 2.5 3.7\n", "Deduksi: 6.2\nEksplisit int: 5\nCampuran: 5.5"),
    ("pasangan-sederhana", "Budi 20 165.5\n", "(Budi, 20)\n(Budi, 165.5)\n(20, 165.5)"),
    ("gandakan-satu-template", "int 7\n", "14"), ("gandakan-satu-template", "double 1.2\n", "2.4"), ("gandakan-satu-template", "string ab\n", "abab"),
    ("banding-dua-nilai", "int 3 9\n", "3 < 9"), ("banding-dua-nilai", "string salak apel\n", "salak > apel"), ("banding-dua-nilai", "double 2.5 2.5\n", "2.5 = 2.5"),
    ("terbesar-overload", "int 2\n4 9\n", "dua: 9"), ("terbesar-overload", "string 3\nsalak apel jeruk\n", "tiga: salak"),
    ("terbesar-overload", "double 4\n1.5 -2.0 7.5 3.0\n", "larik: 7.5"),
    ("balik-larik", "string 3\napel duku salak\n", "[apel, duku, salak]\n[salak, duku, apel]"),
    ("cari-di-larik", "int 4\n5 8 5 2\n3\n5\n7\n2\n", "5: indeks 0\n7: tidak ada\n2: indeks 3"),
    ("banding-beda-tipe", "3\nint double 3 3.5\ndouble int 4.0 4\nint int 7 2\n", "3 < 3.5\n4 = 4\n7 > 2"),
    ("tumpukan-sederhana", "string 3\napel duku salak\n", "salak duku apel"),
    ("larik-ukuran-tetap", "4 -2 7\n1.5 2.0 -0.5 3.2\napel duku salak jeruk melon\n", "Ukuran 3: 4 -2 7\nUkuran 4: 1.5 2 -0.5 3.2\nUkuran 5: apel duku salak jeruk melon"),
    ("pasangan-tukar", "1\nBudi 85\n", "(Budi, 85) -> (85, Budi)"),
    ("jumlah-larik-generik", "int 3\n4 -9 10\n", "Jumlah: 5"), ("jumlah-larik-generik", "double 2\n1.5 2.5\n", "Jumlah: 4"),
    ("jumlah-larik-generik", "string 3\nsa lak ku\n", "Jumlah: salakku"),
    ("urutkan-generik", "int 5\n4 -2 9 0 4\n", "-2 0 4 4 9"), ("urutkan-generik", "string 3\nsalak apel duku\n", "apel duku salak"),
    ("prajurit-terkuat", "prajurit 3\nBudi 70\nCitra 85\nDewi 70\n", "Terkecil: Budi(70)\nTerbesar: Citra(85)"),
    ("prajurit-terkuat", "int 4\n5 -3 9 9\n", "Terkecil: -3\nTerbesar: 9"),
    ("tumpukan-perintah", "int\ndorong 5\ndorong 8\npuncak\nambil\nambil\nambil\nukuran\nselesai\n", "8\n8\n5\nKosong\n0"),
    ("kotak-penghitung", "4\nint 5\nstring apel\nint 9\ndouble 2.5\n", "int ke-1: 5\nstring ke-1: apel\nint ke-2: 9\ndouble ke-1: 2.5\nint: 2, double: 1, string: 1"),
    ("argumen-bawaan", "5 4 8 1 9 3\n2 1.5 2.5\n6 apel duku salak jeruk melon sawo\n",
     "Kapasitas 3, terisi 3, ditolak 2: 4 8 1\nKapasitas 3, terisi 2, ditolak 0: 1.5 2.5\nKapasitas 5, terisi 5, ditolak 1: apel duku salak jeruk melon"),
    ("anggota-template", "1\n7 6.5\n", "7 > 6.5: ya\n6.5 sebagai int: 6\n7 > 6: ya"),
    ("anggota-template", "1\n-2 -2.5\n", "-2 > -2.5: ya\n-2.5 sebagai int: -2\n-2 > -2: tidak"),
    ("antrean-generik", "int\nmasuk 1\nmasuk 2\nmasuk 3\nmasuk 4\nmasuk 5\nkeluar\nmasuk 6\nkeluar\nselesai\n",
     "1 masuk\n2 masuk\n3 masuk\n4 masuk\nPenuh\n1 keluar\n6 masuk\n2 keluar\nIsi: 3 4 6"),
    ("larik-dinamis", "int 5\n4 8 1 9 3\n", "Kapasitas: 2 -> 4\nKapasitas: 4 -> 8\nUkuran 5, kapasitas 8\nAsli: 3 8 1 9 3\nSalinan: 4 8 1 9 3"),
    ("rentang-nilai", "prajurit\n3\nBudi 70\nCitra 40\nDewi 70\n2\nEko 55\nFajar 90\n", "Banyak: 3\nTerkecil: Citra(40)\nTerbesar: Budi(70)\nEko(55): di dalam\nFajar(90): di luar"),
    ("urutkan-dengan-pembanding", "prajurit kekuatan\n4\nBudi 70\nCitra 90\nDewi 70\nEko 80\n", "Citra(90) Eko(80) Budi(70) Dewi(70)"),
    ("urutkan-dengan-pembanding", "string panjang\n4\nsalak apel duku melon\n", "apel duku salak melon"),
    ("kamus-generik", "string int\npasang apel 5\npasang duku 2\nambil apel\npasang apel 9\nambil salak\nselesai\n", "apel = 5\nsalak tidak ada\nUkuran: 2\napel = 9\nduku = 2"),
    ("larik-gabung", "int\n1 2 3\n4 5\n", "3: 1 2 3\n2: 4 5\n5: 1 2 3 4 5\n8: 1 2 3 4 5 1 2 3\nJumlah: 21"),
    ("kurung-seimbang", "a(b[c]{d})\n", "Seimbang, kedalaman 2"), ("kurung-seimbang", "(a]b\n", "Salah di posisi 3"),
    ("kurung-seimbang", "x)\n", "Salah di posisi 2"), ("kurung-seimbang", "((a)[\n", "Belum ditutup: posisi 5"),
    ("daftar-terurut", "int\nsisip 5\nsisip 2\nsisip 8\nsisip 5\ncetak\nhapus 5\nhapus 7\ncetak\nselesai\n", "[2, 5, 5, 8]\n5 dihapus\n7 tidak ada\n[2, 5, 8]\nBanyak: 3"),
    ("matriks-generik", "int\n1 2 3\n4 5 6\n1 0\n0 1\n2 2\n", "A x B (2x2):\n7 8\n16 17\nB x A (3x3):\n1 2 3\n4 5 6\n10 14 18\nTranspos A (3x2):\n1 4\n2 5\n3 6"),
    ("antrean-giliran", "3 2\nAndi 3\nBudi 2\nCitra 5\n", "Budi selesai pada 4\nAndi selesai pada 7\nCitra selesai pada 10\nUrutan selesai: Budi Andi Citra\nTotal giliran: 6"),
]
