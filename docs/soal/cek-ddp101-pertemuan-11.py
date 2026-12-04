"""Perhitungan terpisah untuk DDP101 pertemuan 11, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python biasa (list, str, potongan,
sorted, str.find) dari aturan di pernyataan soal, tanpa meniru pointer atau
alokasi di solusi C++. CONTOH memuat setiap contoh yang dikutip di pernyataan.
"""


def _angka(m):
    return [int(x) for x in m.split()]


def _baris(m):
    return [b.split() for b in m.strip().split("\n")]


def _gabung(a):
    return " ".join(str(x) for x in a)


def _ubah(m):
    a, k = _angka(m)
    return str((a + k) * 2)


def _dua_pointer(m):
    x, a, b = _angka(m)
    return _gabung([(x + a) * b] * 3)


def _pindah(m):
    a, b, k = _angka(m)
    return f"{a + k} {b - k}"


def _tukar(m):
    a, b = _angka(m)
    return f"{b} {a}"


def _dua_nilai(m):
    a, b = _angka(m)
    return f"{a + b} {a * b}"


def _deret(m):
    """Masukan "n lalu n bilangan": kembalikan bilangannya saja."""
    x = _angka(m)
    assert len(x) == x[0] + 1
    return x[1:]


def _nolkan(m):
    a, b = _angka(m)
    return f"{a} 0" if b > a else f"0 {b}"


def _berjalan(m):
    hasil, total = [], 0
    for x in _deret(m):
        total += x
        hasil.append(total)
    return _gabung(hasil)


def _jarak(m):
    a = _deret(m)
    return f"{min(a)} {max(a)} {a.index(max(a)) - a.index(min(a))}"


def _ptr_ptr(m):
    a, b, k = _angka(m)
    return f"{a + k} {b * k}"


def _sambung(m):
    b = _baris(m)
    return " ".join(b[1] + b[3])


def _saring(m):
    genap = [x for x in _deret(m) if x % 2 == 0]
    return f"{len(genap)}\n" + (_gabung(genap) if genap else "kosong")


def _hitung_huruf(m):
    kata, huruf = m.split()
    return str(kata.count(huruf))


def _balik_ruas(m):
    b = _baris(m)
    a = b[1]
    kiri, kanan = int(b[2][0]), int(b[2][1])
    return " ".join(a[:kiri - 1] + a[kiri - 1:kanan][::-1] + a[kanan:])


def _ulang(m):
    kata, k = m.split()
    return kata * int(k)


def _cari_pertama(m):
    b = _baris(m)
    a = [int(x) for x in b[1]]
    hasil = []
    for x in (int(y) for y in b[3]):
        if x in a:
            hasil.append(f"{x} di indeks {a.index(x)}")
            a[a.index(x)] = 0
        else:
            hasil.append(f"{x} tidak ada")
    return "\n".join(hasil + [_gabung(a)])


def _pangkas(m):
    b = _baris(m)
    a = [int(x) for x in b[1]]
    diambil = []
    for _ in range(int(b[2][0])):
        besar = max(a)
        diambil.append(besar)
        a[a.index(besar)] = besar // 2
    return _gabung(diambil) + "\n" + _gabung(a)


def _kapasitas_sesudah(banyak, awal=2):
    """Kapasitas-kapasitas yang dicetak selama `banyak` data masuk berturut-turut."""
    hasil, kap = [], awal
    while kap < banyak:
        kap *= 2
        hasil.append(kap)
    return hasil


def _tumbuh(m):
    a = _angka(m)[:-1]
    return "\n".join([f"kapasitas {k}" for k in _kapasitas_sesudah(len(a))] + [f"banyak {len(a)}", _gabung(a)])


def _transpos(m):
    b = _baris(m)[1:]
    return "\n".join(" ".join(kolom) for kolom in zip(*b))


def _bergerigi(m):
    hasil = []
    for b in reversed(_baris(m)[1:]):
        isi = b[1:]
        hasil.append(" ".join(isi) + " = " + str(sum(int(x) for x in isi)))
    return "\n".join(hasil)


def _pascal(m):
    import math
    return "\n".join(_gabung([math.comb(i, j) for j in range(i + 1)]) for i in range(int(m)))


def _sisip(m):
    a = _deret(m)
    return "\n".join(_gabung(sorted(a[:t + 1])) for t in range(len(a)))


def _cari_teks(m):
    teks, pola = m.split()
    pertama = teks.find(pola)
    if pertama < 0:
        return "tidak ada"
    banyak = sum(1 for s in range(len(teks)) if teks.startswith(pola, s))
    return f"{pertama} {banyak}"


def _tukar_baris(m):
    b = _baris(m)
    banyak = int(b[0][0])
    matriks = b[1:1 + banyak]
    urutan = list(range(banyak))  # urutan[i] = baris asal yang kini berada di posisi i
    for x, y in b[2 + banyak:]:
        x, y = int(x) - 1, int(y) - 1
        urutan[x], urutan[y] = urutan[y], urutan[x]
    return "\n".join(" ".join(matriks[u]) for u in urutan)


def _urut(m):
    a = _deret(m)
    pasangan = sorted((x, j) for j, x in enumerate(a))  # nilai kembar: indeks kecil dulu = urutan asli
    return "\n".join([_gabung([x for x, _ in pasangan]), _gabung([j for _, j in pasangan]), _gabung(a)])


def _tumpukan(m):
    isi, hasil, kap = [], [], 2
    for b in _baris(m)[1:]:
        if b[0] == "push":
            if len(isi) == kap:
                kap *= 2
                hasil.append(f"kapasitas {kap}")
            isi.append(b[1])
        elif not isi:
            hasil.append("kosong")
        elif b[0] == "pop":
            hasil.append(isi.pop())
        else:
            hasil.append(isi[-1])
    return "\n".join(hasil + [f"sisa {len(isi)}"])


def _antrean(m):
    isi, hasil, kap = [], [], 2
    for b in _baris(m)[1:]:
        if b[0] == "masuk":
            if len(isi) == kap:
                kap *= 2
                hasil.append(f"kapasitas {kap}")
            isi.append(b[1])
        elif not isi:
            hasil.append("kosong")
        else:
            hasil.append(isi.pop(0))
    return "\n".join(hasil + ["sisa: " + (" ".join(isi) if isi else "kosong")])


def _penyangga(m):
    teks, hasil, kap = "", [], 8
    for b in _baris(m)[1:]:
        if b[0] == "tambah":
            perlu = len(teks) + len(b[1]) + 1
            if perlu > kap:
                while kap < perlu:
                    kap *= 2
                hasil.append(f"kapasitas {kap}")
            teks += b[1]
        else:
            teks = teks[:max(0, len(teks) - int(b[1]))]
    return "\n".join(hasil + [teks if teks else "(kosong)", f"panjang {len(teks)} kapasitas {kap}"])


def _gabung_banyak(m):
    semua = []
    for b in _baris(m)[1:]:
        assert len(b) == int(b[0]) + 1
        semua += [int(x) for x in b[1:]]
    semua.sort()
    unik = sorted(set(semua))
    return f"{len(semua)}\n{_gabung(semua)}\n{len(unik)}\n{_gabung(unik)}"


JAWAB = {
    "ubah-lewat-pointer": _ubah,
    "dua-pointer-satu-variabel": _dua_pointer,
    "pointer-pindah-sasaran": _pindah,
    "tukar-lewat-pointer": _tukar,
    "dua-nilai-dinamis": _dua_nilai,
    "balik-urutan-dinamis": lambda m: _gabung(_deret(m)[::-1]),
    "jumlah-lewat-pointer": lambda m: str(sum(_deret(m))),
    "nolkan-yang-besar": _nolkan,
    "jumlah-berjalan": _berjalan,
    "jarak-min-maks": _jarak,
    "panjang-teks": lambda m: str(len(m.strip())),
    "pointer-ke-pointer": _ptr_ptr,
    "sambung-dua-array": _sambung,
    "saring-genap": _saring,
    "hitung-huruf": _hitung_huruf,
    "balik-ruas": _balik_ruas,
    "balik-teks": lambda m: m.strip()[::-1],
    "ulang-teks": _ulang,
    "cari-pertama": _cari_pertama,
    "pangkas-terbesar": _pangkas,
    "array-tumbuh": _tumbuh,
    "transpos-dinamis": _transpos,
    "baris-bergerigi": _bergerigi,
    "segitiga-pascal-dinamis": _pascal,
    "sisip-terurut": _sisip,
    "cari-teks": _cari_teks,
    "tukar-baris-matriks": _tukar_baris,
    "urut-lewat-pointer": _urut,
    "tumpukan-dinamis": _tumpukan,
    "antrean-dinamis": _antrean,
    "penyangga-teks": _penyangga,
    "gabung-banyak-array": _gabung_banyak,
}

CONTOH = [
    ("ubah-lewat-pointer", "5 3\n", "16"),
    ("dua-pointer-satu-variabel", "4 3 2\n", "14 14 14"),
    ("pointer-pindah-sasaran", "10 20 3\n", "13 17"),
    ("tukar-lewat-pointer", "3 8\n", "8 3"),
    ("dua-nilai-dinamis", "6 7\n", "13 42"),
    ("balik-urutan-dinamis", "4\n3 1 4 2\n", "2 4 1 3"),
    ("jumlah-lewat-pointer", "4\n3 1 4 2\n", "10"),
    ("nolkan-yang-besar", "7 12\n", "7 0"), ("nolkan-yang-besar", "5 5\n", "0 5"),
    ("jumlah-berjalan", "4\n3 1 4 2\n", "3 4 8 10"),
    ("jarak-min-maks", "5\n4 9 2 7 9\n", "2 9 -1"),
    ("panjang-teks", "kampus\n", "6"),
    ("pointer-ke-pointer", "5 7 3\n", "8 21"),
    ("sambung-dua-array", "3\n1 2 3\n2\n9 8\n", "1 2 3 9 8"),
    ("saring-genap", "5\n3 8 -2 7 10\n", "3\n8 -2 10"),
    ("hitung-huruf", "matematika a\n", "3"),
    ("balik-ruas", "6\n1 2 3 4 5 6\n2 5\n", "1 5 4 3 2 6"),
    ("balik-teks", "kampus\n", "supmak"),
    ("ulang-teks", "aku 3\n", "akuakuaku"),
    ("cari-pertama", "5\n3 7 3 9 7\n4\n3 3 3 8\n", "3 di indeks 0\n3 di indeks 2\n3 tidak ada\n8 tidak ada\n0 7 0 9 7"),
    ("pangkas-terbesar", "4\n5 12 8 12\n3\n", "12 12 8\n5 6 4 6"),
    ("array-tumbuh", "5 3 8 1 9 0\n", "kapasitas 4\nkapasitas 8\nbanyak 5\n5 3 8 1 9"),
    ("transpos-dinamis", "2 3\n1 2 3\n4 5 6\n", "1 4\n2 5\n3 6"),
    ("baris-bergerigi", "3\n2 5 1\n4 2 2 2 2\n1 -7\n", "-7 = -7\n2 2 2 2 = 8\n5 1 = 6"),
    ("segitiga-pascal-dinamis", "5\n", "1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1"),
    ("sisip-terurut", "4\n5 2 8 2\n", "5\n2 5\n2 5 8\n2 2 5 8"),
    ("cari-teks", "banana ana\n", "1 2"), ("cari-teks", "banana nab\n", "tidak ada"),
    ("tukar-baris-matriks", "3 2\n1 2\n3 4\n5 6\n2\n1 3\n2 3\n", "5 6\n1 2\n3 4"),
    ("urut-lewat-pointer", "5\n30 10 20 10 40\n", "10 10 20 30 40\n1 3 2 0 4\n30 10 20 10 40"),
    ("tumpukan-dinamis", "8\npush 5\npush 8\npush 3\npuncak\npop\npop\npop\npop\n", "kapasitas 4\n3\n3\n8\n5\nkosong\nsisa 0"),
    ("antrean-dinamis", "8\nmasuk 4\nmasuk 7\nkeluar\nmasuk 1\nmasuk 9\nkeluar\nkeluar\nmasuk 2\n", "4\nkapasitas 4\n7\n1\nsisa: 9 2"),
    ("penyangga-teks", "4\ntambah halo\ntambah dunia\nhapus 3\ntambah pemrograman\n", "kapasitas 16\nkapasitas 32\nhalodupemrograman\npanjang 17 kapasitas 32"),
    ("gabung-banyak-array", "3\n3 1 4 9\n2 4 4\n1 -2\n", "6\n-2 1 4 4 4 9\n4\n-2 1 4 9"),
]
