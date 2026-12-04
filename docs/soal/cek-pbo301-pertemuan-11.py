"""Perhitungan terpisah untuk PBO301 pertemuan 11, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural — bilangan bulat
Python, tuple, list, set, `fractions.Fraction` dan `datetime.date` dari pustaka
baku — tanpa class dan tanpa operator buatan sendiri. Akibat aturan bahasa
(nilai `a++` dibanding `++a`, `+=` yang dirantai, versi `operator[]` yang
terpilih) ditulis langsung dari aturannya.
CONTOH memuat setiap contoh yang dikutip di pernyataan soal.
"""
from datetime import date, timedelta
from fractions import Fraction


def _angka(m):
    return [int(x) for x in m.split()]


def _baris(m):
    return [b for b in m.split("\n") if b != ""]


def _ya(nilai):
    return "ya" if nilai else "tidak"


def _jam(total):
    return f"{total // 60:02d}:{total % 60:02d}"


def _menit(teks):
    j, m = teks.split(":")
    return int(j) * 60 + int(m)


def _pec(teks):
    a, b = teks.split("/")
    return Fraction(int(a), int(b))


def _tulis_pec(f):
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _titik(m):
    x1, y1, x2, y2 = _angka(m)
    sama = (x1, y1) == (x2, y2)
    return f"a == b: {_ya(sama)}\na != b: {_ya(not sama)}"


def _pendek(m):
    n1, t1, n2, t2 = m.split()
    if int(t1) == int(t2):
        return "Sama tinggi"
    return (n1 if int(t1) < int(t2) else n2) + " lebih pendek"


def _awalan(m):
    b = _baris(m)
    a = int(b[0].split()[0])
    keluar = []
    for p in b[1:]:
        lama = a
        a += 1 if "++" in p else -1
        hasil = lama if p.startswith("a") else a
        keluar.append(f"{p}: hasil {hasil}, a {a}")
    return "\n".join(keluar)


def _skalar(m):
    kata = m.split()
    v = [int(x) for x in kata[1:]]
    if kata[0] == "kiri":
        k, x, y = v
        return f"{k} * ({x}, {y}) = ({k * x}, {k * y})"
    x, y, k = v
    return f"({x}, {y}) * {k} = ({k * x}, {k * y})"


def _rantai(m):
    s, a, b, c = _angka(m)
    return f"Setelah setor: Rp{s + a + b}\nSetelah tarik: Rp{s + a + b - 2 * c}"


def _versi(m):
    ta, tb = m.split()
    a = tuple(int(x) for x in ta.split("."))
    b = tuple(int(x) for x in tb.split("."))
    hasil = [("==", a == b), ("!=", a != b), ("<", a < b), (">", a > b), ("<=", a <= b), (">=", a >= b)]
    return "\n".join(f"{ta} {s} {tb}: {'benar' if h else 'salah'}" for s, h in hasil)


def _ubah_larik(m, tambah):
    b = _baris(m)
    data = _angka(b[1])
    for ubah in b[3:]:
        pos, nilai = _angka(ubah)
        data[pos] = data[pos] + nilai if tambah else nilai
    return data, len(b) - 3


def _deret(m):
    data, _ = _ubah_larik(m, False)
    return " ".join(str(x) for x in data) + f"\nJumlah: {sum(data)}"


def _rentang(m):
    v = _angka(m)
    lo, hi, data = v[0], v[1], v[3:]
    keluar = [f"{x}: {_ya(lo <= x <= hi)}" for x in data]
    return "\n".join(keluar + [f"Banyak: {sum(1 for x in data if lo <= x <= hi)}"])


def _stok(m):
    kata = m.split()
    nama, sisa = kata[0], int(kata[1])
    keluar = []
    for minta in kata[3:]:
        if sisa > 0:
            jual = min(int(minta), sisa)
            sisa -= jual
            keluar.append(f"Terjual {jual}")
        else:
            keluar.append("Habis")
    return "\n".join(keluar + [f"Sisa {nama}: {sisa}"])


def _hitung_pec(m):
    ta, op, tb = m.split()
    a, b = _pec(ta), _pec(tb)
    hasil = {"+": a + b, "-": a - b, "*": a * b}[op] if op != "/" else a / b
    return f"{_tulis_pec(a)} {op} {_tulis_pec(b)} = {_tulis_pec(hasil)}"


def _jadwal(m):
    b = _baris(m)
    waktu = [_menit(x) for x in b[1:-1]]
    lama = int(b[-1])
    return (f"Paling awal: {_jam(min(waktu))}\nPaling akhir: {_jam(max(waktu))}\n"
            f"Rentang: {max(waktu) - min(waktu)} menit\nSelesai: {_jam((max(waktu) + lama) % 1440)}")


def _kompleks(m):
    a, b, c, d = _angka(m)

    def t(re, im):
        return f"{re}{'+' if im >= 0 else '-'}{abs(im)}i"

    p, q = t(a, b), t(c, d)
    return "\n".join([f"({p}) + ({q}) = {t(a + c, b + d)}", f"({p}) - ({q}) = {t(a - c, b - d)}",
                      f"({p}) * ({q}) = {t(a * c - b * d, a * d + b * c)}", f"Sama: {_ya((a, b) == (c, d))}"])


def _jarak(m):
    data = _angka(m)[1:]

    def t(cm):
        return f"{cm} cm = {cm // 100}.{cm % 100:02d} m"

    return f"Total: {t(sum(data))}\nTerpanjang: {t(max(data))}"


def _indeks_const(m):
    data, q = _ubah_larik(m, True)
    n = len(data)
    return (f"Isi: {' '.join(str(x) for x in data)}\nJumlah: {sum(data)}\n"
            f"operator[] biasa: {n + q} kali\noperator[] const: {2 * n} kali")


def _vektor3(m):
    v = _angka(m)
    a, b, k = v[0:3], v[3:6], v[6]

    def t(u):
        return f"({u[0]}, {u[1]}, {u[2]})"

    return "\n".join([
        "a + b = " + t([x + y for x, y in zip(a, b)]), "a - b = " + t([x - y for x, y in zip(a, b)]),
        f"a * {k} = " + t([x * k for x in a]), f"{k} * b = " + t([x * k for x in b]),
        f"a . b = {sum(x * y for x, y in zip(a, b))}", f"|a|^2 = {sum(x * x for x in a)}", f"a == b: {_ya(a == b)}"])


def _matriks(m):
    v = _angka(m)
    a, b, n = v[0:4], v[4:8], v[8]

    def kali(p, q):
        return [p[0] * q[0] + p[1] * q[2], p[0] * q[1] + p[1] * q[3], p[2] * q[0] + p[3] * q[2], p[2] * q[1] + p[3] * q[3]]

    def t(p):
        return f"{p[0]} {p[1]}\n{p[2]} {p[3]}"

    pangkat = [1, 0, 0, 1]
    for _ in range(n):
        pangkat = kali(pangkat, a)
    return "\n".join(["A + B:", t([x + y for x, y in zip(a, b)]), "A * B:", t(kali(a, b)), "B * A:", t(kali(b, a)),
                      f"Komutatif: {_ya(kali(a, b) == kali(b, a))}", f"A^{n}:", t(pangkat)])


def _polinom(m):
    b = _baris(m)
    # dict pangkat -> koefisien
    p = {len(b[0].split()) - 2 - k: c for k, c in enumerate(_angka(b[0])[1:])}
    q = {len(b[1].split()) - 2 - k: c for k, c in enumerate(_angka(b[1])[1:])}
    x = int(b[2])
    jumlah = {e: p.get(e, 0) + q.get(e, 0) for e in set(p) | set(q)}
    kali = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            kali[e1 + e2] = kali.get(e1 + e2, 0) + c1 * c2

    def t(pol):
        suku = [f"{pol[e]}x^{e}" for e in sorted(pol, reverse=True) if pol[e] != 0]
        return " + ".join(suku) if suku else "0"

    def nilai(pol):
        return sum(c * x ** e for e, c in pol.items())

    return "\n".join([f"P = {t(p)}", f"Q = {t(q)}", f"P + Q = {t(jumlah)}", f"P * Q = {t(kali)}",
                      f"P({x}) = {nilai(p)}", f"(P * Q)({x}) = {nilai(p) * nilai(q)}"])


def _urut_pec(m):
    data = sorted(_pec(x) for x in m.split()[1:])
    return (f"Urut: {' '.join(_tulis_pec(f) for f in data)}\nJumlah: {_tulis_pec(sum(data, Fraction(0)))}\n"
            f"Nilai berbeda: {len(set(data))}")


def _himpunan(m):
    b = _baris(m)
    a, c = set(_angka(b[0])[1:]), set(_angka(b[1])[1:])

    def t(s):
        return "{" + ", ".join(str(x) for x in sorted(s)) + "}"

    return "\n".join([f"A = {t(a)}", f"B = {t(c)}", f"A | B = {t(a | c)}", f"A & B = {t(a & c)}", f"A - B = {t(a - c)}",
                      f"B - A = {t(c - a)}", f"A <= B: {_ya(a.issubset(c))}", f"A == B: {_ya(a == c)}",
                      f"Terkecil: {min(a | c)}"])


def _rp(x):
    return "Rp" + f"{x:,}".replace(",", ".")


def _dompet(m):
    b = _baris(m)
    awal = int(b[0].split()[0])
    saldo = awal
    keluar = []
    for perintah, x in (r.split() for r in b[1:]):
        x = int(x)
        if perintah == "tarik" and x > saldo:
            keluar.append(f"Ditolak: saldo {_rp(saldo)}")
            continue
        if perintah == "setor":
            saldo += x
        elif perintah == "tarik":
            saldo -= x
        else:
            saldo += saldo * x // 100
        keluar.append(f"Saldo: {_rp(saldo)}")
    if saldo == awal:
        keluar.append("Tetap")
    else:
        keluar.append(("Naik " if saldo > awal else "Turun ") + _rp(abs(saldo - awal)))
    return "\n".join(keluar)


def _pembanding(m):
    data = _angka(m)[1:]

    def t(label, urut):
        return f"{label}: {' '.join(str(x) for x in urut)}"

    return "\n".join([t("naik", sorted(data)), t("turun", sorted(data, reverse=True)),
                      t("satuan", sorted(data, key=lambda x: (x % 10, x)))])


def _besar(m):
    a, b = (int(x) for x in m.split())
    simbol = "<" if a < b else ("==" if a == b else ">")
    return f"A + B = {a + b}\nA * B = {a * b}\nBanding: A {simbol} B\nSelisih: {abs(a - b)}"


def _tanggal(teks):
    h, b, t = (int(x) for x in teks.split("/"))
    return date(t, b, h)


def _kalender(m):
    b = _baris(m)
    t = _tanggal(b[0].split()[0])
    sehari = timedelta(days=1)
    keluar = []
    for kata in (r.split() for r in b[1:]):
        if kata[0] == "besok":
            t += sehari
            keluar.append(t.strftime("%d/%m/%Y"))
        elif kata[0] == "kemarin":
            t -= sehari
            keluar.append(t.strftime("%d/%m/%Y"))
        elif kata[0] == "catat":
            keluar.append("Dicatat: " + t.strftime("%d/%m/%Y"))
            t += sehari
        elif kata[0] == "maju":
            t += timedelta(days=int(kata[1]))
            keluar.append(t.strftime("%d/%m/%Y"))
        elif kata[0] == "selisih":
            keluar.append(f"Selisih: {(_tanggal(kata[1]) - t).days} hari")
        else:
            lain = _tanggal(kata[1])
            keluar.append("Lebih awal" if t < lain else ("Sama" if t == lain else "Lebih akhir"))
    return "\n".join(keluar)


def _teks(m):
    t = {1: "", 2: "", 3: ""}
    keluar = []
    for kata in (r.split() for r in _baris(m)[1:]):
        a = int(kata[1])
        if kata[0] == "gabung":
            g = t[a] + t[int(kata[2])]
            keluar.append(f'"{g}" ({len(g)})')
            continue
        if kata[0] == "banding":
            x, y = t[a], t[int(kata[2])]
            keluar.append(f'"{x}" {"<" if x < y else ("==" if x == y else ">")} "{y}"')
            continue
        if kata[0] == "isi":
            t[a] = kata[2]
        elif kata[0] == "salin":
            t[a] = t[int(kata[2])]
        elif kata[0] == "tambah":
            t[a] = t[a] + t[int(kata[2])]
        else:
            t[a] = t[a][:1].upper() + t[a][1:]
        keluar.append(f'{a}: "{t[a]}" ({len(t[a])})')
    return "\n".join(keluar)


def _kalkulator(m):
    var = {"a": Fraction(0), "b": Fraction(0), "c": Fraction(0)}
    keluar = []
    for kata in (r.split() for r in _baris(m)[1:]):
        perintah, v = kata[0], kata[1]
        if perintah == "banding":
            x, y = var[v], var[kata[2]]
            keluar.append(f"{_tulis_pec(x)} {'<' if x < y else ('==' if x == y else '>')} {_tulis_pec(y)}")
            continue
        if perintah == "naik":
            var[v] += 1
        elif perintah == "turun":
            var[v] -= 1
        elif perintah == "negatif":
            var[v] = -var[v]
        else:
            f = _pec(kata[2])
            if perintah == "bagi" and f == 0:
                keluar.append("Tidak bisa dibagi nol")
                continue
            var[v] = {"isi": lambda: f, "tambah": lambda: var[v] + f, "kurang": lambda: var[v] - f,
                      "kali": lambda: var[v] * f, "bagi": lambda: var[v] / f}[perintah]()
        keluar.append(f"{v} = {_tulis_pec(var[v])}")
    return "\n".join(keluar)


JAWAB = {
    "tambah-vektor": lambda m: (lambda a, b, c, d: f"({a + c}, {b + d})")(*_angka(m)),
    "titik-sama-atau-beda": _titik,
    "cetak-waktu": lambda m: (lambda j, mn: f"Sekarang pukul {j:02d}:{mn:02d}")(*_angka(m)),
    "setor-uang": lambda m: f"Saldo: Rp{sum(_angka(m))}",
    "negatif-vektor": lambda m: (lambda x, y: f"-({x}, {y}) = ({-x}, {-y})")(*_angka(m)),
    "kali-skalar": lambda m: (lambda x, y, k: f"({x * k}, {y * k})")(*_angka(m)),
    "siapa-lebih-pendek": _pendek,
    "objek-pengali": lambda m: (lambda f, x: f"{f * x}\n{f * f * x}")(*_angka(m)),
    "awalan-atau-akhiran": _awalan,
    "baca-tulis-waktu": lambda m: "\n".join(f"Jadwal {k}: {_jam(_menit(w))}" for k, w in enumerate(_baris(m)[1:], 1)),
    "skalar-kiri-kanan": _skalar,
    "rantai-setoran": _rantai,
    "banding-versi": _versi,
    "indeks-deret": _deret,
    "saringan-rentang": _rentang,
    "stok-masih-ada": _stok,
    "hitung-pecahan": _hitung_pec,
    "jadwal-waktu": _jadwal,
    "kompleks-bulat": _kompleks,
    "jarak-ke-meter": _jarak,
    "indeks-const-atau-bukan": _indeks_const,
    "vektor-tiga-dimensi": _vektor3,
    "matriks-dua-kali-dua": _matriks,
    "polinom": _polinom,
    "urut-pecahan": _urut_pec,
    "operasi-himpunan": _himpunan,
    "dompet-uang": _dompet,
    "urut-dengan-pembanding": _pembanding,
    "bilangan-besar": _besar,
    "kalender-tanggal": _kalender,
    "teks-dinamis": _teks,
    "kalkulator-pecahan": _kalkulator,
}

CONTOH = [
    ("tambah-vektor", "3 4 1 -6\n", "(4, -2)"),
    ("titik-sama-atau-beda", "2 5 2 5\n", "a == b: ya\na != b: tidak"), ("titik-sama-atau-beda", "2 5 2 7\n", "a == b: tidak\na != b: ya"),
    ("cetak-waktu", "7 5\n", "Sekarang pukul 07:05"), ("cetak-waktu", "13 40\n", "Sekarang pukul 13:40"),
    ("setor-uang", "150000 25000\n", "Saldo: Rp175000"),
    ("negatif-vektor", "3 -4\n", "-(3, -4) = (-3, 4)"),
    ("kali-skalar", "2 -3 4\n", "(8, -12)"),
    ("siapa-lebih-pendek", "Andi 170 Budi 165\n", "Budi lebih pendek"), ("siapa-lebih-pendek", "Citra 160 Dewi 160\n", "Sama tinggi"),
    ("objek-pengali", "3 7\n", "21\n63"),
    ("awalan-atau-akhiran", "5 4\na++\n++a\na--\n--a\n", "a++: hasil 5, a 6\n++a: hasil 7, a 7\na--: hasil 7, a 6\n--a: hasil 5, a 5"),
    ("baca-tulis-waktu", "2\n7:5\n13:40\n", "Jadwal 1: 07:05\nJadwal 2: 13:40"),
    ("skalar-kiri-kanan", "kiri 3 1 2\n", "3 * (1, 2) = (3, 6)"), ("skalar-kiri-kanan", "kanan 1 2 3\n", "(1, 2) * 3 = (3, 6)"),
    ("rantai-setoran", "100000 20000 30000 10000\n", "Setelah setor: Rp150000\nSetelah tarik: Rp130000"),
    ("banding-versi", "2.10 2.9\n", "2.10 == 2.9: salah\n2.10 != 2.9: benar\n2.10 < 2.9: salah\n2.10 > 2.9: benar\n2.10 <= 2.9: salah\n2.10 >= 2.9: benar"),
    ("indeks-deret", "4\n5 1 4 2\n2\n0 9\n3 7\n", "9 1 4 7\nJumlah: 21"),
    ("saringan-rentang", "10 20\n5\n5 10 15 20 25\n", "5: tidak\n10: ya\n15: ya\n20: ya\n25: tidak\nBanyak: 3"),
    ("stok-masih-ada", "pensil 5\n3\n2 4 1\n", "Terjual 2\nTerjual 3\nHabis\nSisa pensil: 0"),
    ("hitung-pecahan", "1/2 + 1/3\n", "1/2 + 1/3 = 5/6"), ("hitung-pecahan", "2/4 * 6/3\n", "1/2 * 2 = 1"),
    ("hitung-pecahan", "1/2 / -1/4\n", "1/2 / -1/4 = -2"),
    ("jadwal-waktu", "3\n9:30\n7:5\n16:45\n50\n", "Paling awal: 07:05\nPaling akhir: 16:45\nRentang: 580 menit\nSelesai: 17:35"),
    ("kompleks-bulat", "3 4 1 -2\n", "(3+4i) + (1-2i) = 4+2i\n(3+4i) - (1-2i) = 2+6i\n(3+4i) * (1-2i) = 11-2i\nSama: tidak"),
    ("jarak-ke-meter", "3\n150 200 25\n", "Total: 375 cm = 3.75 m\nTerpanjang: 200 cm = 2.00 m"),
    ("indeks-const-atau-bukan", "3\n1 2 3\n2\n0 5\n2 -1\n", "Isi: 6 2 2\nJumlah: 10\noperator[] biasa: 5 kali\noperator[] const: 6 kali"),
    ("vektor-tiga-dimensi", "1 2 3\n4 -5 6\n2\n", "a + b = (5, -3, 9)\na - b = (-3, 7, -3)\na * 2 = (2, 4, 6)\n2 * b = (8, -10, 12)\na . b = 12\n|a|^2 = 14\na == b: tidak"),
    ("matriks-dua-kali-dua", "1 2 3 4\n0 1 1 0\n2\n", "A + B:\n1 3\n4 4\nA * B:\n2 1\n4 3\nB * A:\n3 4\n1 2\nKomutatif: tidak\nA^2:\n7 10\n15 22"),
    ("polinom", "2 3 -2 5\n1 1 -1\n2\n", "P = 3x^2 + -2x^1 + 5x^0\nQ = 1x^1 + -1x^0\nP + Q = 3x^2 + -1x^1 + 4x^0\nP * Q = 3x^3 + -5x^2 + 7x^1 + -5x^0\nP(2) = 13\n(P * Q)(2) = 13"),
    ("urut-pecahan", "4\n1/2 3/4 2/4 1/3\n", "Urut: 1/3 1/2 1/2 3/4\nJumlah: 25/12\nNilai berbeda: 3"),
    ("operasi-himpunan", "3 1 3 5\n4 3 4 5 6\n", "A = {1, 3, 5}\nB = {3, 4, 5, 6}\nA | B = {1, 3, 4, 5, 6}\nA & B = {3, 5}\nA - B = {1}\nB - A = {4, 6}\nA <= B: tidak\nA == B: tidak\nTerkecil: 1"),
    ("dompet-uang", "1000000 4\nsetor 250000\ntarik 2000000\nbunga 10\ntarik 375500\n", "Saldo: Rp1.250.000\nDitolak: saldo Rp1.250.000\nSaldo: Rp1.375.000\nSaldo: Rp999.500\nTurun Rp500"),
    ("urut-dengan-pembanding", "5\n12 7 30 21 9\n", "naik: 7 9 12 21 30\nturun: 30 21 12 9 7\nsatuan: 30 21 12 7 9"),
    ("bilangan-besar", "999\n1\n", "A + B = 1000\nA * B = 999\nBanding: A > B\nSelisih: 998"),
    ("bilangan-besar", "123456789012345678901234567890\n987654321098765432109876543210\n", "A + B = 1111111110111111111011111111100\nA * B = 121932631137021795226185032733622923332237463801111263526900\nBanding: A < B\nSelisih: 864197532086419753208641975320"),
    ("kalender-tanggal", "28/2/2024 6\nbesok\ncatat\nkemarin\nmaju 365\nselisih 1/1/2025\nbanding 28/2/2025\n", "29/02/2024\nDicatat: 29/02/2024\n29/02/2024\n28/02/2025\nSelisih: -58 hari\nSama"),
    ("teks-dinamis", "7\nisi 1 lokan\nisi 2 dita\ngabung 1 2\ntambah 1 2\ntambah 1 1\nbesar 1\nbanding 2 1\n", "1: \"lokan\" (5)\n2: \"dita\" (4)\n\"lokandita\" (9)\n1: \"lokandita\" (9)\n1: \"lokanditalokandita\" (18)\n1: \"Lokanditalokandita\" (18)\n\"dita\" > \"Lokanditalokandita\""),
    ("kalkulator-pecahan", "7\nisi a 1/2\ntambah a 1/3\nisi b 5/6\nbanding a b\nbagi a 0/5\nnaik b\nnegatif b\n", "a = 1/2\na = 5/6\nb = 5/6\n5/6 == 5/6\nTidak bisa dibagi nol\nb = 11/6\nb = -11/6"),
]
