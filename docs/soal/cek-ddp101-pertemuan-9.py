"""Perhitungan terpisah untuk DDP101 pertemuan 9, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python dari aturan di pernyataan soal,
memakai list, irisan, `sorted`, `Counter`, dan bilangan bulat besar bawaan
Python; bukan terjemahan solusi C++. CONTOH memuat setiap contoh yang dikutip
di pernyataan soal.
"""
import itertools
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal


def _baris(m):
    """Tiap baris masukan menjadi satu list bilangan bulat."""
    return [[int(x) for x in b.split()] for b in m.strip().split("\n")]


def _gabung(a):
    return " ".join(str(x) for x in a)


def _terkecil(m):
    _, a = _baris(m)
    return f"{min(a)} {a.index(min(a)) + 1}"


def _kemunculan(m):
    _, a, (x,) = _baris(m)
    return str(a.count(x))


def _hari(m):
    hari = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    x, y = _baris(m)[0]
    return str(sum(hari[b] for b in range(x, y + 1)))


def _di_atas(m):
    _, a = _baris(m)
    return str(len([x for x in a if x * len(a) > sum(a)]))


def _kedua(m):
    _, a = _baris(m)
    beda = sorted(set(a))
    return str(beda[-2]) if len(beda) >= 2 else "Tidak ada"


def _cari(m):
    _, a, (x,) = _baris(m)
    return f"Ditemukan di posisi {a.index(x) + 1}" if x in a else "Tidak ditemukan"


def _rata(m):
    _, a = _baris(m)
    return str((Decimal(sum(a)) / Decimal(len(a))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def _sama(m):
    _, a, b = _baris(m)
    beda = sum(1 for x, y in zip(a, b) if x != y)
    return "Sama" if beda == 0 else f"Berbeda di {beda} posisi"


def _dadu(m):
    _, a = _baris(m)
    c = Counter(a)
    return "\n".join(f"{mata}: {c[mata]}" for mata in range(1, 7))


def _regu(m):
    _, a, _, b = _baris(m)
    ja, jb = sum(a), sum(b)
    return f"{ja}\n{jb}\n" + ("A" if ja > jb else "B" if jb > ja else "Seri")


def _balik_sebagian(m):
    _, a, (x, y) = _baris(m)
    return _gabung(a[:x - 1] + a[x - 1:y][::-1] + a[y:])


def _semua_posisi(m):
    _, a, (x,) = _baris(m)
    posisi = [p + 1 for p, nilai in enumerate(a) if nilai == x]
    return str(len(posisi)) + ("\n" + _gabung(posisi) if posisi else "")


def _sisip(m):
    _, a, (p, x) = _baris(m)
    a.insert(p - 1, x)
    return _gabung(a)


def _hapus(m):
    _, a, (p,) = _baris(m)
    del a[p - 1]
    return _gabung(a)


def _gelembung(m):
    # Satu putaran bubble sort atas k elemen pertama sama dengan "membawa" bilangan
    # terbesar sejauh ini ke kanan: tiap tempat menerima yang lebih kecil dari
    # (bawaan, elemen berikutnya), dan bawaan terakhir mendarat di tempat ke-k.
    _, a = _baris(m)
    hasil = []
    for k in range(len(a), 1, -1):
        bawaan, depan = a[0], []
        for x in a[1:k]:
            depan.append(min(bawaan, x))
            bawaan = max(bawaan, x)
        a = depan + [bawaan] + a[k:]
        hasil.append(_gabung(a))
    return "\n".join(hasil)


def _runtun(m):
    _, a = _baris(m)
    # Kelompok elemen bersebelahan yang sama; runtun terpanjang yang paling kiri.
    terbaik, awal = (0, 0, 0), 0
    for nilai, kelompok in itertools.groupby(a):
        panjang = len(list(kelompok))
        if panjang > terbaik[1]:
            terbaik = (nilai, panjang, awal + 1)
        awal += panjang
    return "%d %d %d" % terbaik


def _seleksi(m):
    _, a = _baris(m)
    hasil, tukar = [], 0
    for langkah in range(len(a) - 1):
        kecil = a.index(min(a[langkah:]), langkah)
        if kecil != langkah:
            a[langkah], a[kecil] = a[kecil], a[langkah]
            tukar += 1
        hasil.append(_gabung(a))
    return "\n".join(hasil) + f"\nPertukaran: {tukar}"


def _putar(m):
    _, a, (k,) = _baris(m)
    k %= len(a)
    return _gabung(a[len(a) - k:] + a[:len(a) - k])


def _gabung_terurut(m):
    _, a, _, b = _baris(m)
    return _gabung(sorted(a + b))


def _rentang(m):
    b = _baris(m)
    a = b[1]
    return "\n".join(str(sum(a[x - 1:y])) for x, y in b[3:])


def _kembar(m):
    _, a = _baris(m)
    unik = list(dict.fromkeys(a))
    return f"{len(unik)}\n{_gabung(unik)}"


def _huruf(m):
    c = Counter(m.strip())
    baris = [f"{h}: {c[h]}" for h in sorted(c)]
    terbanyak = min(h for h in c if c[h] == max(c.values()))
    return "\n".join(baris) + f"\nTerbanyak: {terbanyak}"


def _prima(m):
    n = int(m)
    prima = [p for p in range(2, n + 1) if all(p % d != 0 for d in range(2, p))]
    return f"{len(prima)}\n{_gabung(prima)}"


def _mayoritas(m):
    _, a = _baris(m)
    nilai, banyak = Counter(a).most_common(1)[0]
    return str(nilai) if banyak * 2 > len(a) else "Tidak ada"


def _besar(m):
    x, y = m.split()
    return str(int(x) + int(y))


def _statistik(m):
    _, a = _baris(m)
    a.sort()
    n = len(a)
    dua_kali = 2 * a[n // 2] if n % 2 == 1 else a[n // 2 - 1] + a[n // 2]
    c = Counter(a)
    modus = min(x for x in c if c[x] == max(c.values()))
    return f"{_gabung(a)}\nMedian: {Decimal(dua_kali) / 2:.1f}\nModus: {modus}\nJangkauan: {a[-1] - a[0]}"


JAWAB = {
    "larik-terbalik": lambda m: _gabung(_baris(m)[1][::-1]),
    "jumlah-elemen": lambda m: str(sum(_baris(m)[1])),
    "elemen-ke-k": lambda m: str(_baris(m)[1][_baris(m)[2][0] - 1]),
    "terkecil-dan-posisinya": _terkecil,
    "hitung-kemunculan": _kemunculan,
    "kali-dua-elemen": lambda m: _gabung(2 * x for x in _baris(m)[1]),
    "panjang-kata-manual": lambda m: str(len(m.strip())),
    "hari-antar-bulan": _hari,
    "di-atas-rata-rata": _di_atas,
    "terbesar-kedua": _kedua,
    "cari-berurutan": _cari,
    "rata-rata-larik": _rata,
    "geser-kiri": lambda m: _gabung(_baris(m)[1][1:] + _baris(m)[1][:1]),
    "larik-sama": _sama,
    "frekuensi-dadu": _dadu,
    "fungsi-jumlah-larik": _regu,
    "balik-sebagian": _balik_sebagian,
    "semua-posisi": _semua_posisi,
    "sisip-elemen": _sisip,
    "hapus-elemen": _hapus,
    "urut-gelembung": _gelembung,
    "runtun-terpanjang": _runtun,
    "urut-seleksi": _seleksi,
    "putar-kanan": _putar,
    "gabung-terurut": _gabung_terurut,
    "jumlah-rentang": _rentang,
    "hapus-kembar": _kembar,
    "frekuensi-huruf": _huruf,
    "saringan-prima": _prima,
    "elemen-mayoritas": _mayoritas,
    "jumlah-bilangan-besar": _besar,
    "median-dan-modus": _statistik,
}

CONTOH = [
    ("larik-terbalik", "4\n7 2 9 5\n", "5 9 2 7"),
    ("jumlah-elemen", "4\n7 2 9 5\n", "23"),
    ("elemen-ke-k", "4\n7 2 9 5\n3\n", "9"),
    ("terkecil-dan-posisinya", "5\n8 3 6 3 9\n", "3 2"),
    ("hitung-kemunculan", "6\n4 7 4 1 4 7\n4\n", "3"),
    ("kali-dua-elemen", "4\n7 -2 0 5\n", "14 -4 0 10"),
    ("panjang-kata-manual", "lokakode\n", "8"),
    ("hari-antar-bulan", "1 3\n", "90"), ("hari-antar-bulan", "2 2\n", "28"),
    ("di-atas-rata-rata", "4\n60 70 80 90\n", "2"),
    ("terbesar-kedua", "4\n9 5 9 7\n", "7"), ("terbesar-kedua", "3\n4 4 4\n", "Tidak ada"),
    ("cari-berurutan", "5\n8 3 6 3 9\n3\n", "Ditemukan di posisi 2"), ("cari-berurutan", "5\n8 3 6 3 9\n7\n", "Tidak ditemukan"),
    ("rata-rata-larik", "4\n60 70 80 90\n", "75.00"), ("rata-rata-larik", "3\n70 80 85\n", "78.33"),
    ("geser-kiri", "5\n1 2 3 4 5\n", "2 3 4 5 1"),
    ("larik-sama", "4\n1 2 3 4\n1 2 3 4\n", "Sama"), ("larik-sama", "4\n1 2 3 4\n1 5 3 9\n", "Berbeda di 2 posisi"),
    ("frekuensi-dadu", "5\n3 6 3 1 3\n", "1: 1\n2: 0\n3: 3\n4: 0\n5: 0\n6: 1"),
    ("fungsi-jumlah-larik", "3\n10 20 30\n2\n25 40\n", "60\n65\nB"),
    ("balik-sebagian", "6\n1 2 3 4 5 6\n2 5\n", "1 5 4 3 2 6"),
    ("semua-posisi", "6\n4 7 4 1 4 7\n4\n", "3\n1 3 5"), ("semua-posisi", "6\n4 7 4 1 4 7\n9\n", "0"),
    ("sisip-elemen", "4\n10 20 30 40\n2 500\n", "10 500 20 30 40"),
    ("hapus-elemen", "5\n10 20 30 40 50\n2\n", "10 30 40 50"),
    ("urut-gelembung", "4\n5 1 4 2\n", "1 4 2 5\n1 2 4 5\n1 2 4 5"),
    ("runtun-terpanjang", "7\n1 1 2 2 2 3 3\n", "2 3 3"), ("runtun-terpanjang", "4\n3 1 2 1\n", "3 1 1"),
    ("urut-seleksi", "4\n5 1 4 2\n", "1 5 4 2\n1 2 4 5\n1 2 4 5\nPertukaran: 2"),
    ("putar-kanan", "5\n1 2 3 4 5\n2\n", "4 5 1 2 3"), ("putar-kanan", "5\n1 2 3 4 5\n7\n", "4 5 1 2 3"),
    ("putar-kanan", "5\n1 2 3 4 5\n1\n", "5 1 2 3 4"),
    ("gabung-terurut", "3\n1 4 9\n4\n2 3 9 10\n", "1 2 3 4 9 9 10"),
    ("jumlah-rentang", "5\n3 -1 4 1 5\n2\n2 4\n1 5\n", "4\n12"),
    ("hapus-kembar", "7\n3 5 3 2 5 5 8\n", "4\n3 5 2 8"),
    ("frekuensi-huruf", "banana\n", "a: 3\nb: 1\nn: 2\nTerbanyak: a"),
    ("saringan-prima", "20\n", "8\n2 3 5 7 11 13 17 19"),
    ("elemen-mayoritas", "5\n7 3 7 7 2\n", "7"), ("elemen-mayoritas", "4\n7 3 7 3\n", "Tidak ada"),
    ("jumlah-bilangan-besar", "999\n1\n", "1000"),
    ("jumlah-bilangan-besar", "123456789012345678901234567890\n987654321098765432109876543210\n", "1111111110111111111011111111100"),
    ("median-dan-modus", "6\n7 3 9 3 5 8\n", "3 3 5 7 8 9\nMedian: 6.0\nModus: 3\nJangkauan: 6"),
    ("median-dan-modus", "4\n8 1 2 5\n", "1 2 5 8\nMedian: 3.5\nModus: 1\nJangkauan: 7"),
]
