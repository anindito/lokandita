"""Perhitungan terpisah untuk DDP101 pertemuan 12, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python biasa (list, dict, tuple, pustaka
standar seperti fractions dan sorted dengan kunci) langsung dari aturan di
pernyataan soal, tanpa menerjemahkan solusi C++. CONTOH memuat setiap contoh
yang dikutip di pernyataan soal.
"""
from fractions import Fraction


def _angka(m):
    return [int(x) for x in m.split()]


def _baris(m):
    return [b.split() for b in m.strip().split("\n")]


HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]


# ------------------------------ mudah sekali ------------------------------

def _titik(m):
    x, y = _angka(m)
    return f"({x}, {y})\n{abs(x) + abs(y)}"


def _mahasiswa(m):
    nama, umur, nilai = m.split()
    return f"Nama: {nama}\nUmur: {umur}\nNilai: {nilai}\nStatus: " + ("lulus" if int(nilai) >= 60 else "mengulang")


def _luas(m):
    p, l = _angka(m)
    return f"Luas: {p * l}\nKeliling: {2 * p + 2 * l}"


def _selesai(m):
    t = 7 * 60 + 30 + int(m)
    return f"Mulai 07:30\nSelesai {t // 60:02d}:{t % 60:02d}"


def _salinan(m):
    x, y, dx, dy = _angka(m)
    return f"a = ({x}, {y})\nb = ({x + dx}, {y + dy})"


def _tua(m):
    (a, u), (b, v) = _baris(m)
    if int(u) == int(v):
        return "sebaya"
    return (a if int(u) > int(v) else b) + " lebih tua"


def _hari(m):
    k, n = _angka(m)
    return HARI[k] + "\n" + HARI[(k + n) % 7]


def _total(m):
    nama, harga, jumlah = m.split()
    return f"{nama} x {jumlah} = {int(harga) * int(jumlah)}"


# --------------------------------- mudah ---------------------------------

def _jarak(m):
    x1, y1, x2, y2 = _angka(m)
    return f"{(x1 - x2) ** 2 + (y1 - y2) ** 2}\n{abs(x1 - x2) + abs(y1 - y2)}"


def _geser(m):
    v = _angka(m)
    x, y, hasil = v[0], v[1], []
    for k in range(v[2]):
        x += v[3 + 2 * k]
        y += v[4 + 2 * k]
        hasil.append(f"({x}, {y})")
    return "\n".join(hasil)


def _detik(m):
    menit, detik = divmod(int(m), 60)
    jam, menit = divmod(menit, 60)
    return f"{jam} jam {menit} menit {detik} detik"


def _kelas(m):
    """Baris "nama nilai" setelah baris pertama, sebagai daftar (nama, nilai)."""
    return [(b[0], int(b[1])) for b in _baris(m)[1:]]


def _tertinggi(m):
    data = _kelas(m)
    puncak = max(nilai for _, nilai in data)
    return next(f"{nama} {nilai}" for nama, nilai in data if nilai == puncak)


def _rata(m):
    nilai = [v for _, v in _kelas(m)]
    rata = Fraction(sum(nilai), len(nilai))
    return f"Rata-rata: {float(rata):.2f}\nDi atas rata-rata: {sum(v > rata for v in nilai)}"


def _nim(m):
    b = _baris(m)
    n = int(b[0][0])
    daftar = {x[0]: x[1] for x in b[1:n + 1]}
    return "\n".join(daftar.get(x[0], "tidak ada") for x in b[n + 2:])


def _pesanan(m):
    kata = ["diproses", "dikirim", "selesai", "batal"]
    b = _baris(m)[1:]
    return "\n".join([f"Pesanan {x[0]}: {kata[int(x[1])]}" for x in b] + [f"Selesai: {sum(x[1] == '2' for x in b)}"])


def _diskon(m):
    (a, u), (b, v), (p,) = _baris(m)
    u, v, p = int(u), int(v), int(p)
    if v > u:
        v -= p
    else:
        u -= p
    return f"{a} {u}\n{b} {v}"


# ------------------------------ mudah sedang ------------------------------

def _pegawai(m):
    data = [(b[0], int(b[1]), int(b[2]), int(b[3])) for b in _baris(m)[1:]]
    awal = min((thn, bln, hr) for _, hr, bln, thn in data)
    nama = next(n for n, hr, bln, thn in data if (thn, bln, hr) == awal)
    sama = sum(thn == awal[0] for _, _, _, thn in data)
    return f"{nama} {awal[2]:02d}-{awal[1]:02d}-{awal[0]}\nTahun yang sama: {sama}"


def _persegi(m):
    v = _angka(m)
    x1, y1, x2, y2, q = v[:5]
    hasil = [f"Luas: {(x2 - x1) * (y2 - y1)}"]
    for k in range(q):
        x, y = v[5 + 2 * k], v[6 + 2 * k]
        if x in range(x1 + 1, x2) and y in range(y1 + 1, y2):
            hasil.append("dalam")
        elif x in range(x1, x2 + 1) and y in range(y1, y2 + 1):
            hasil.append("tepi")
        else:
            hasil.append("luar")
    return "\n".join(hasil)


def _urut_harga(m):
    return "\n".join(f"{nama} {harga}" for nama, harga in sorted(_kelas(m), key=lambda d: d[1]))


def _terjauh(m):
    v = _angka(m)
    titik = [(v[1 + 2 * k], v[2 + 2 * k]) for k in range(v[0])]
    jarak = [x * x + y * y for x, y in titik]
    jauh, dekat = titik[jarak.index(max(jarak))], titik[jarak.index(min(jarak))]
    return f"Terjauh: ({jauh[0]}, {jauh[1]})\nTerdekat: ({dekat[0]}, {dekat[1]})"


def _campuran(m):
    hasil, total = [], 0
    for kode, isi in _baris(m)[1:]:
        if kode == "A":
            b = sum(int(isi) >= batas for batas in (40, 55, 70, 85))
            hasil.append(f"angka {isi} -> {b}")
        else:
            b = "EDCBA".index(isi)
            hasil.append(f"huruf {isi} -> {b}")
        total += b
    return "\n".join(hasil + [f"Total bobot: {total}"])


def _durasi(m):
    v = _angka(m)[1:]
    detik = sum(v[0::3]) * 3600 + sum(v[1::3]) * 60 + sum(v[2::3])
    return f"{detik // 3600}:{detik // 60 % 60:02d}:{detik % 60:02d}"


# --------------------------------- sedang ---------------------------------

def _peringkat(m):
    urut = sorted(_kelas(m), key=lambda d: (-d[1], d[0]))
    return "\n".join(f"{k}. {nama} {nilai}" for k, (nama, nilai) in enumerate(urut, 1))


def _pecahan(m):
    a, b, op, c, d = m.split()
    x, y = Fraction(int(a), int(b)), Fraction(int(c), int(d))
    hasil = {"+": x + y, "-": x - y, "*": x * y}[op] if op != "/" else x / y
    return str(hasil)  # Fraction mencetak "p/q", atau "p" saja bila q = 1


def _rekap(m):
    b = _baris(m)
    n = int(b[0][0])
    harga = {x[0]: int(x[1]) for x in b[1:n + 1]}
    terjual = {nama: 0 for nama in harga}
    asing = 0
    for nama, jumlah in b[n + 2:]:
        if nama in terjual:
            terjual[nama] += int(jumlah)
        else:
            asing += 1
    pendapatan = {nama: harga[nama] * terjual[nama] for nama in harga}
    hasil = [f"{nama} {terjual[nama]} {pendapatan[nama]}" for nama in harga]
    total = sum(pendapatan.values())
    laris = max(harga, key=lambda nama: pendapatan[nama]) if total else "-"  # max: yang pertama bila sama
    return "\n".join(hasil + [f"Total: {total}", f"Terlaris: {laris}", f"Tidak dikenal: {asing}"])


def _postfix(m):
    # Ganti berulang-ulang tiga token "bilangan bilangan operator" paling kiri dengan hasilnya.
    token = m.split()[1:]
    while len(token) > 1:
        j = next(k for k, t in enumerate(token) if t in "+-*")
        kiri, kanan = int(token[j - 2]), int(token[j - 1])
        nilai = {"+": kiri + kanan, "-": kiri - kanan, "*": kiri * kanan}[token[j]]
        token[j - 2:j + 1] = [str(nilai)]
    return str(int(token[0]))


def _antrean(m):
    antre, hasil = [], []
    for b in _baris(m)[1:]:
        if b[0] == "datang":
            if len(antre) == 5:
                hasil.append("penuh")
            else:
                antre.append(b[1])
        elif b[0] == "layani":
            hasil.append(antre.pop(0) if antre else "kosong")
        else:
            hasil.append(str(len(antre)))
    hasil.append("sisa: " + (" ".join(antre) if antre else "-"))
    return "\n".join(hasil)


def _jadwal(m):
    data = []
    for nama, hari, jam, menit, lama in _baris(m)[1:]:
        mulai = int(jam) * 60 + int(menit)
        data.append((int(hari), mulai, nama, mulai + int(lama)))
    data.sort()
    hasil = [f"{HARI[h]} {a // 60:02d}:{a % 60:02d}-{z // 60:02d}:{z % 60:02d} {nama}" for h, a, nama, z in data]
    bentrok = sum(1 for x in range(len(data)) for y in range(x + 1, len(data))
                  if data[x][0] == data[y][0] and max(data[x][1], data[y][1]) < min(data[x][3], data[y][3]))
    return "\n".join(hasil + [f"Bentrok: {bentrok}"])


# ---------------------------------- sulit ----------------------------------

def _gudang(m):
    stok, hasil = {}, []
    for b in _baris(m)[1:]:
        nama = b[1]
        if b[0] == "masuk":
            stok[nama] = stok.get(nama, 0) + int(b[2])
            hasil.append(f"{nama}: {stok[nama]}")
        elif nama not in stok:
            hasil.append(f"{nama} tidak ada")
        elif b[0] == "keluar" and stok[nama] < int(b[2]):
            hasil.append(f"stok {nama} kurang")
        else:
            if b[0] == "keluar":
                stok[nama] -= int(b[2])
            hasil.append(f"{nama}: {stok[nama]}")
    ada = sorted((nama, s) for nama, s in stok.items() if s > 0)
    hasil.append("Laporan:")
    hasil += [f"{nama} {s}" for nama, s in ada]
    hasil += [f"Jenis: {len(ada)}", f"Total: {sum(s for _, s in ada)}"]
    return "\n".join(hasil)


def _berantai(m):
    isi, hasil = [], []
    for b in _baris(m)[1:]:
        if b[0] == "depan":
            isi.insert(0, b[1])
        elif b[0] == "belakang":
            isi.append(b[1])
        elif b[0] == "hapus":
            if b[1] in isi:
                isi.remove(b[1])
            else:
                hasil.append(f"{b[1]} tidak ada")
        else:
            hasil.append(" -> ".join(isi) if isi else "kosong")
    hasil.append(f"dibebaskan {len(isi)}")
    return "\n".join(hasil)


def _pinjam(m):
    b = _baris(m)
    n = int(b[0][0])
    judul = {x[0]: x[1] for x in b[1:n + 1]}
    stok = {x[0]: int(x[2]) for x in b[1:n + 1]}
    aktif, hasil = set(), []   # pasangan (nama, kode) yang sedang dipinjam
    for perintah, nama, kode in b[n + 2:]:
        if perintah == "pinjam":
            if kode not in stok:
                hasil.append("buku tidak ada")
            elif (nama, kode) in aktif:
                hasil.append("sudah pinjam")
            elif sum(1 for a in aktif if a[0] == nama) == 2:
                hasil.append("batas")
            elif stok[kode] == 0:
                hasil.append("habis")
            else:
                stok[kode] -= 1
                aktif.add((nama, kode))
                hasil.append("ok")
        elif (nama, kode) in aktif:
            aktif.remove((nama, kode))
            stok[kode] += 1
            hasil.append("ok")
        else:
            hasil.append("tidak meminjam")
    hasil += [f"{kode} {judul[kode]} {stok[kode]}" for kode in judul]
    hasil.append(f"Dipinjam: {len(aktif)}")
    return "\n".join(hasil)


def _klasemen(m):
    b = _baris(m)
    n = int(b[0][0])
    # nama -> [tanding, menang, seri, kalah, gol, bobol]
    t = {x[0]: [0, 0, 0, 0, 0, 0] for x in b[1:n + 1]}
    for a, ga, gb, z in b[n + 2:]:
        for nama, sendiri, lawan in ((a, int(ga), int(gb)), (z, int(gb), int(ga))):
            t[nama][0] += 1
            t[nama][1 if sendiri > lawan else 2 if sendiri == lawan else 3] += 1
            t[nama][4] += sendiri
            t[nama][5] += lawan
    poin = {nama: 3 * v[1] + v[2] for nama, v in t.items()}
    urut = sorted(t, key=lambda nama: (-poin[nama], -(t[nama][4] - t[nama][5]), -t[nama][4], nama))
    return "\n".join(f"{k}. {nama} {t[nama][0]} {t[nama][1]}-{t[nama][2]}-{t[nama][3]} {t[nama][4]}:{t[nama][5]} {poin[nama]}"
                     for k, nama in enumerate(urut, 1))


JAWAB = {
    "titik-di-bidang": _titik,
    "data-mahasiswa": _mahasiswa,
    "luas-dan-keliling": _luas,
    "jam-selesai-kuliah": _selesai,
    "salinan-struct": _salinan,
    "siapa-lebih-tua": _tua,
    "hari-berikutnya": _hari,
    "total-harga-barang": _total,
    "jarak-dua-titik": _jarak,
    "geser-titik": _geser,
    "detik-ke-waktu": _detik,
    "nilai-tertinggi-kelas": _tertinggi,
    "rata-rata-kelas": _rata,
    "cari-nim": _nim,
    "status-pesanan": _pesanan,
    "diskon-lewat-pointer": _diskon,
    "pegawai-terlama": _pegawai,
    "titik-dalam-persegi-panjang": _persegi,
    "urut-harga": _urut_harga,
    "titik-terjauh": _terjauh,
    "nilai-angka-atau-huruf": _campuran,
    "total-durasi": _durasi,
    "peringkat-kelas": _peringkat,
    "hitung-pecahan": _pecahan,
    "rekap-penjualan": _rekap,
    "kalkulator-postfix": _postfix,
    "antrean-loket": _antrean,
    "jadwal-kuliah": _jadwal,
    "inventaris-gudang": _gudang,
    "daftar-berantai": _berantai,
    "pinjam-buku": _pinjam,
    "klasemen-liga": _klasemen,
}

CONTOH = [
    ("titik-di-bidang", "3 -4\n", "(3, -4)\n7"),
    ("data-mahasiswa", "Budi 19 85\n", "Nama: Budi\nUmur: 19\nNilai: 85\nStatus: lulus"),
    ("luas-dan-keliling", "5 3\n", "Luas: 15\nKeliling: 16"),
    ("jam-selesai-kuliah", "100\n", "Mulai 07:30\nSelesai 09:10"),
    ("salinan-struct", "2 5 3 -1\n", "a = (2, 5)\nb = (5, 4)"),
    ("siapa-lebih-tua", "Andi 19\nBudi 21\n", "Budi lebih tua"),
    ("hari-berikutnya", "2 3\n", "Rabu\nSabtu"), ("hari-berikutnya", "5 9\n", "Sabtu\nSenin"),
    ("total-harga-barang", "pensil 2500 4\n", "pensil x 4 = 10000"),
    ("jarak-dua-titik", "1 2\n4 6\n", "25\n7"),
    ("geser-titik", "0 0\n2\n3 4\n-1 2\n", "(3, 4)\n(2, 6)"),
    ("detik-ke-waktu", "3725\n", "1 jam 2 menit 5 detik"), ("detik-ke-waktu", "59\n", "0 jam 0 menit 59 detik"),
    ("nilai-tertinggi-kelas", "4\nAndi 70\nBudi 92\nCitra 85\nDewi 92\n", "Budi 92"),
    ("rata-rata-kelas", "4\nAndi 80\nBudi 70\nCitra 65\nDewi 90\n", "Rata-rata: 76.25\nDi atas rata-rata: 2"),
    ("cari-nim", "3\n2301 Andi\n2317 Budi\n2309 Citra\n3\n2317\n2400\n2301\n", "Budi\ntidak ada\nAndi"),
    ("status-pesanan", "3\n101 1\n102 2\n103 2\n", "Pesanan 101: dikirim\nPesanan 102: selesai\nPesanan 103: selesai\nSelesai: 2"),
    ("diskon-lewat-pointer", "buku 12000\ntas 85000\n5000\n", "buku 12000\ntas 80000"),
    ("pegawai-terlama", "3\nAndi 5 3 2019\nBudi 17 11 2015\nCitra 2 1 2015\n", "Citra 02-01-2015\nTahun yang sama: 2"),
    ("titik-dalam-persegi-panjang", "0 0 4 3\n4\n2 1\n4 2\n5 5\n0 0\n", "Luas: 12\ndalam\ntepi\nluar\ntepi"),
    ("urut-harga", "4\ntas 85000\npensil 2500\nbuku 12000\nlem 7000\n", "pensil 2500\nlem 7000\nbuku 12000\ntas 85000"),
    ("titik-terjauh", "4\n1 1\n-6 8\n0 2\n3 -4\n", "Terjauh: (-6, 8)\nTerdekat: (1, 1)"),
    ("nilai-angka-atau-huruf", "3\nA 85\nH B\nA 39\n", "angka 85 -> 4\nhuruf B -> 3\nangka 39 -> 0\nTotal bobot: 7"),
    ("total-durasi", "2\n1 50 40\n0 20 30\n", "2:11:10"),
    ("peringkat-kelas", "4\nDewi 80\nAndi 90\nCitra 80\nBudi 70\n", "1. Andi 90\n2. Citra 80\n3. Dewi 80\n4. Budi 70"),
    ("hitung-pecahan", "1 2 + 1 3\n", "5/6"), ("hitung-pecahan", "2 4 * 2 1\n", "1"),
    ("hitung-pecahan", "1 2 / -3 4\n", "-2/3"), ("hitung-pecahan", "1 3 - 1 3\n", "0"),
    ("rekap-penjualan", "2\nbuku 12000\npensil 2500\n4\npensil 3\nbuku 1\ntinta 2\npensil 2\n",
     "buku 1 12000\npensil 5 12500\nTotal: 24500\nTerlaris: pensil\nTidak dikenal: 1"),
    ("kalkulator-postfix", "5\n3 4 + 2 *\n", "14"), ("kalkulator-postfix", "3\n7 2 -\n", "5"),
    ("antrean-loket", "7\ndatang Andi\ndatang Budi\nlayani\njumlah\nlayani\nlayani\ndatang Citra\n", "Andi\n1\nBudi\nkosong\nsisa: Citra"),
    ("jadwal-kuliah", "3\nKalkulus 0 9 0 100\nAlgoritma 0 7 30 100\nFisika 2 13 0 50\n",
     "Senin 07:30-09:10 Algoritma\nSenin 09:00-10:40 Kalkulus\nRabu 13:00-13:50 Fisika\nBentrok: 1"),
    ("inventaris-gudang", "7\nmasuk pensil 10\nmasuk buku 4\nkeluar pensil 3\nkeluar buku 9\nkeluar tinta 1\ncek buku\nkeluar buku 4\n",
     "pensil: 10\nbuku: 4\npensil: 7\nstok buku kurang\ntinta tidak ada\nbuku: 4\nbuku: 0\nLaporan:\npensil 7\nJenis: 1\nTotal: 7"),
    ("daftar-berantai", "8\nbelakang 5\nbelakang 8\ndepan 3\ncetak\nhapus 5\nhapus 9\ncetak\nhapus 3\n", "3 -> 5 -> 8\n9 tidak ada\n3 -> 8\ndibebaskan 1"),
    ("pinjam-buku", "2\nB01 Laskar 1\nB02 Bumi 2\n7\npinjam Andi B01\npinjam Budi B01\npinjam Andi B01\npinjam Andi B07\nkembali Budi B01\nkembali Andi B01\npinjam Budi B01\n",
     "ok\nhabis\nsudah pinjam\nbuku tidak ada\ntidak meminjam\nok\nok\nB01 Laskar 0\nB02 Bumi 2\nDipinjam: 1"),
    ("klasemen-liga", "3\nGaruda\nElang\nCamar\n3\nGaruda 2 1 Elang\nElang 0 0 Camar\nCamar 1 3 Garuda\n",
     "1. Garuda 2 2-0-0 5:2 6\n2. Elang 2 0-1-1 1:2 1\n3. Camar 2 0-1-1 1:3 1"),
]
