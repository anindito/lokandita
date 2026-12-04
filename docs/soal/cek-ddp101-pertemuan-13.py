"""Perhitungan terpisah untuk DDP101 pertemuan 13, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural dari aturan di
pernyataan soal: tanpa kelas, dengan dict, list, Fraction dan fungsi biasa.
CONTOH memuat setiap contoh yang dikutip di pernyataan soal.
"""
from fractions import Fraction
from math import gcd


def _angka(m):
    return [int(x) for x in m.split()]


def _baris(m):
    return [b.split() for b in m.strip().split("\n")]


def _pecahan(f):
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def _persegi_panjang(m):
    p, l = _angka(m)
    return f"Luas: {p * l}\nKeliling: {2 * p + 2 * l}"


def _kartu(m):
    nama, angkatan = m.split()
    return f"Halo, saya {nama}, angkatan {angkatan}."


def _dua_persegi(m):
    return "\n".join(f"Persegi {k + 1}: luas {s ** 2}, keliling {4 * s}" for k, s in enumerate(_angka(m)))


def _pencacah(m):
    awal, tombol = m.split()
    return str(int(awal) + tombol.count("+") - tombol.count("-"))


def _durasi(m):
    menit, detik = divmod(int(m), 60)
    jam, menit = divmod(menit, 60)
    return f"{jam} jam {menit} menit {detik} detik"


def _titik_pindah(m):
    b = [[int(v) for v in x] for x in _baris(m)]
    x, y = b[0]
    hasil = [f"({x}, {y})"]
    for dx, dy in b[2:]:
        x, y = x + dx, y + dy
        hasil.append(f"({x}, {y})")
    return "\n".join(hasil)


def _lulus(m):
    nama, nilai = m.split()
    return nama + (" LULUS" if int(nilai) > 59 else " TIDAK LULUS")


def _dompet(m):
    a, b, x = _angka(m)
    return f"Dompet 1: {a - x}\nDompet 2: {b + x}"


def _umur(m):
    v = _angka(m)
    umur, hasil = v[0], []
    for u in v[2:]:
        if u in range(0, 121):
            umur = u
        hasil.append(str(umur))
    return "\n".join(hasil)


def _rekening(m):
    b = _baris(m)
    saldo, hasil = int(b[0][0]), []
    for perintah, x in b[2:]:
        x = int(x)
        if perintah == "setor":
            saldo += x
        elif saldo - x < 0:
            hasil.append("Gagal")
        else:
            saldo -= x
    return "\n".join(hasil + [f"Saldo: {saldo}"])


def _lebih_luas(m):
    p1, l1, p2, l2 = _angka(m)
    selisih = p1 * l1 - p2 * l2
    return "Sama" if selisih == 0 else "Pertama" if selisih > 0 else "Kedua"


def _manhattan(a, b):
    return sum(abs(u - v) for u, v in zip(a, b))


def _jam_maju(m):
    j, mnt, t = _angka(m)
    jam, menit = divmod((j * 60 + mnt + t) % 1440, 60)
    return f"{jam:02d}:{menit:02d}"


def _nilai_huruf(m):
    nama, *nilai = m.split()
    rata = sum(int(v) for v in nilai) // 3
    huruf = "DDDDDDCBAAA"[rata // 10]
    return f"{nama} {rata} {huruf}"


def _kotak(m):
    hasil = []
    for p, l, t in [[int(v) for v in x] for x in _baris(m)[1:]]:
        hasil.append(f"Volume: {p * l * t}, luas permukaan: {2 * (p * l + p * t + l * t)}")
    return "\n".join(hasil)


def _dua_tim(m):
    b = _baris(m)
    skor = {b[0][0]: 0, b[0][1]: 0}
    for nama, poin in b[2:]:
        skor[nama] += int(poin)
    (a, sa), (c, sc) = skor.items()
    akhir = "Seri" if sa == sc else "Pemenang: " + (a if sa > sc else c)
    return f"{a} {sa}\n{c} {sc}\n{akhir}"


def _tangki(m):
    b = _baris(m)
    kapasitas, bensin = int(b[0][0]), int(b[0][1])
    jarak, hasil = 0, []
    for perintah, x in b[2:]:
        x = int(x)
        if perintah == "isi":
            masuk = min(x, kapasitas - bensin)
            bensin += masuk
            hasil.append(f"Masuk {masuk} liter")
        elif x <= bensin * 10:
            bensin -= x // 10
            jarak += x
            hasil.append(f"Jalan {x} km")
        else:
            hasil.append("Bensin kurang")
    return "\n".join(hasil + [f"Sisa: {bensin} liter", f"Jarak: {jarak} km"])


def _tertinggi(m):
    data = [(nama, int(v)) for nama, v in _baris(m)[1:]]
    nilai = [v for _, v in data]
    terbaik = data[nilai.index(max(nilai))]
    rata = Fraction(sum(nilai), len(nilai))
    return f"Tertinggi: {terbaik[0]} {terbaik[1]}\nTotal: {sum(nilai)}\nDi atas rata-rata: {len([v for v in nilai if v > rata])}"


def _tambah_waktu(m):
    j1, m1, d1, j2, m2, d2 = _angka(m)
    menit, detik = divmod(d1 + d2, 60)
    jam, menit = divmod(m1 + m2 + menit, 60)
    return f"{jam + j1 + j2:02d}:{menit:02d}:{detik:02d}"


def _produk(m):
    b = _baris(m)
    nilai = {"harga": int(b[0][0]), "stok": int(b[0][1])}
    terendah = {"harga": 1, "stok": 0}
    ditolak = 0
    for apa, x in b[2:]:
        if int(x) < terendah[apa]:
            ditolak += 1
        else:
            nilai[apa] = int(x)
    return f"Harga: {nilai['harga']}\nStok: {nilai['stok']}\nDitolak: {ditolak}"


def _terjauh(m):
    titik = [[int(v) for v in x] for x in _baris(m)[1:]]
    jarak = [_manhattan(titik[0], t) for t in titik[1:]]
    return f"Titik {jarak.index(max(jarak)) + 2}: jarak {max(jarak)}"


def _riwayat(m):
    b = _baris(m)
    saldo, catatan, hasil = int(b[0][0]), [], []
    for perintah, x in b[2:]:
        x = int(x) if perintah == "setor" else -int(x)
        if saldo + x < 0:
            hasil.append("Saldo tidak cukup")
        else:
            saldo += x
            catatan.append(f"{x:+d}")
    return "\n".join(hasil + [f"Saldo akhir: {saldo}", f"Transaksi berhasil: {len(catatan)}"] + catatan)


def _tumpukan(m):
    isi, hasil = [], []
    for b in _baris(m)[1:]:
        if b[0] == "push":
            isi.append(b[1])
        elif b[0] == "ukuran":
            hasil.append(str(len(isi)))
        elif not isi:
            hasil.append("Kosong")
        else:
            hasil.append(isi[-1])
            if b[0] == "pop":
                del isi[-1]
    return "\n".join(hasil + [f"Sisa: {len(isi)}"])


def _antrean(m):
    b = _baris(m)
    kapasitas, isi, hasil = int(b[0][0]), [], []
    for p in b[1:]:
        if p[0] == "datang":
            if len(isi) < kapasitas:
                isi.append(p[1])
            else:
                hasil.append("Penuh")
        else:
            hasil.append("Melayani " + isi.pop(0) if isi else "Kosong")
    return "\n".join(hasil + [f"Sisa: {len(isi)}"])


def _transfer(m):
    b = _baris(m)
    saldo = {k + 1: int(v) for k, v in enumerate(b[1])}
    hasil, gagal = [], 0
    for p in b[3:]:
        a, x = int(p[1]), int(p[-1])
        if p[0] == "setor":
            saldo[a] += x
        elif x > saldo[a]:
            hasil.append("Gagal")
            gagal += 1
        else:
            saldo[a] -= x
            if p[0] == "transfer":
                saldo[int(p[2])] += x
    return "\n".join(hasil + [" ".join(str(v) for v in saldo.values()), f"Gagal: {gagal}"])


def _inventaris(m):
    b = _baris(m)
    n = int(b[0][0])
    barang = {kode: {"nama": nama, "stok": int(stok), "harga": int(harga)} for kode, nama, stok, harga in b[1:n + 1]}
    pendapatan, hasil = 0, []
    for perintah, kode, jumlah in b[n + 2:]:
        jumlah = int(jumlah)
        x = barang.get(kode)
        if x is None:
            hasil.append("Tidak ada")
        elif perintah == "tambah":
            x["stok"] += jumlah
            hasil.append(f"Stok {x['nama']}: {x['stok']}")
        elif jumlah > x["stok"]:
            hasil.append("Stok kurang")
        else:
            x["stok"] -= jumlah
            pendapatan += jumlah * x["harga"]
            hasil.append(f"Terjual: {jumlah * x['harga']}")
    return "\n".join(hasil + [f"Pendapatan: {pendapatan}"])


def _stopwatch(m):
    # Selang-selang berjalan disimpan sebagai pasangan (mulai, berhenti);
    # selang terakhir yang belum ditutup berarti stopwatch sedang berjalan.
    selang, hasil = [], []
    for perintah, t in _baris(m)[1:]:
        t = int(t)
        jalan = bool(selang) and selang[-1][1] is None
        if perintah == "mulai":
            if jalan:
                hasil.append("Sudah berjalan")
            else:
                selang.append([t, None])
        elif perintah == "berhenti":
            if jalan:
                selang[-1][1] = t
            else:
                hasil.append("Belum berjalan")
        elif perintah == "reset":
            selang = []
        else:
            d = sum((t if akhir is None else akhir) - awal for awal, akhir in selang)
            hasil.append(f"{d // 60:02d}:{d % 60:02d}")
    return "\n".join(hasil)


GARIS = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]


def _tictactoe(m):
    petak, hasil, pemain, akhir = ["."] * 9, [], "XO", "Belum selesai"
    for b, k in [[int(v) for v in x] for x in _baris(m)[1:]]:
        p = 3 * b + k - 4
        if petak[p] != ".":
            hasil.append("Petak terisi")
            continue
        petak[p] = pemain[0]
        if any(all(petak[g] == pemain[0] for g in garis) for garis in GARIS):
            akhir = "Pemenang: " + pemain[0]
            break
        if "." not in petak:
            akhir = "Seri"
            break
        pemain = pemain[::-1]
    papan = ["".join(petak[k:k + 3]) for k in (0, 3, 6)]
    return "\n".join(hasil + papan + [akhir])


def _kalkulator(m):
    b = _baris(m)
    nilai, hasil = Fraction(int(b[0][0]), int(b[0][1])), []
    for op, c, d in b[2:]:
        lain = Fraction(int(c), int(d))
        if op == "/" and lain == 0:
            hasil.append("Tidak bisa dibagi nol")
            continue
        nilai = {"+": nilai + lain, "-": nilai - lain, "*": nilai * lain}[op] if op != "/" else nilai / lain
        hasil.append(_pecahan(nilai))
    return "\n".join(hasil)


def _perpustakaan(m):
    b = _baris(m)
    nb = int(b[0][0])
    judul = [x[0] for x in b[1:nb + 1]]
    na = int(b[nb + 1][0])
    nama = [x[0] for x in b[nb + 2:nb + 2 + na]]
    pinjaman, hasil = {}, []  # nomor buku -> nomor anggota
    for p in b[nb + na + 3:]:
        buku = int(p[-1])
        if p[0] == "pinjam":
            if buku in pinjaman:
                hasil.append("Sedang dipinjam")
            elif list(pinjaman.values()).count(int(p[1])) >= 2:
                hasil.append("Batas pinjam")
            else:
                pinjaman[buku] = int(p[1])
                hasil.append("OK")
        elif buku in pinjaman:
            del pinjaman[buku]
            hasil.append("OK")
        else:
            hasil.append("Tidak dipinjam")
    for k, j in enumerate(judul):
        hasil.append(f"{j}: dipinjam {nama[pinjaman[k + 1] - 1]}" if k + 1 in pinjaman else f"{j}: tersedia")
    return "\n".join(hasil)


def _polinom(m):
    b = [[int(v) for v in x] for x in _baris(m)]
    # dict pangkat -> koefisien
    p = {b[0][0] - k: v for k, v in enumerate(b[0][1:])}
    q = {b[1][0] - k: v for k, v in enumerate(b[1][1:])}
    x = b[2][0]
    jumlah, kali = {}, {}
    for pangkat in set(p) | set(q):
        jumlah[pangkat] = p.get(pangkat, 0) + q.get(pangkat, 0)
    for pa, ka in p.items():
        for pb, kb in q.items():
            kali[pa + pb] = kali.get(pa + pb, 0) + ka * kb

    def teks(pol):
        derajat = max([pangkat for pangkat, k in pol.items() if k != 0], default=0)
        return " ".join(str(pol.get(pangkat, 0)) for pangkat in range(derajat, -1, -1))

    def nilai(pol):
        return sum(k * x ** pangkat for pangkat, k in pol.items())

    return f"Jumlah: {teks(jumlah)}\nKali: {teks(kali)}\nNilai: {nilai(p)} {nilai(q)}"


def _pecahan_sederhana(m):
    a, b = _angka(m)
    g = gcd(a, b)
    return str(a // g) if b == g else f"{a // g}/{b // g}"


JAWAB = {
    "luas-persegi-panjang": _persegi_panjang,
    "kartu-mahasiswa": _kartu,
    "dua-persegi": _dua_persegi,
    "pencacah": _pencacah,
    "durasi": _durasi,
    "titik-pindah": _titik_pindah,
    "lulus-ujian": _lulus,
    "dua-dompet": _dompet,
    "setter-umur": _umur,
    "rekening-sederhana": _rekening,
    "lebih-luas": _lebih_luas,
    "jarak-dua-titik": lambda m: (lambda v: str(_manhattan(v[:2], v[2:])))(_angka(m)),
    "jam-maju": _jam_maju,
    "nilai-huruf": _nilai_huruf,
    "laporan-kotak": _kotak,
    "skor-dua-tim": _dua_tim,
    "tangki-bensin": _tangki,
    "nilai-tertinggi": _tertinggi,
    "pecahan-sederhana": _pecahan_sederhana,
    "tambah-waktu": _tambah_waktu,
    "setter-produk": _produk,
    "titik-terjauh": _terjauh,
    "rekening-riwayat": _riwayat,
    "tumpukan": _tumpukan,
    "antrean-loket": _antrean,
    "transfer-rekening": _transfer,
    "inventaris-toko": _inventaris,
    "stopwatch": _stopwatch,
    "papan-tic-tac-toe": _tictactoe,
    "kalkulator-pecahan": _kalkulator,
    "perpustakaan-mini": _perpustakaan,
    "polinom": _polinom,
}

CONTOH = [
    ("luas-persegi-panjang", "4 3\n", "Luas: 12\nKeliling: 14"),
    ("kartu-mahasiswa", "Budi 2026\n", "Halo, saya Budi, angkatan 2026."),
    ("dua-persegi", "3 5\n", "Persegi 1: luas 9, keliling 12\nPersegi 2: luas 25, keliling 20"),
    ("pencacah", "5 ++-+\n", "7"),
    ("durasi", "3725\n", "1 jam 2 menit 5 detik"),
    ("titik-pindah", "2 3\n2\n1 -1\n-5 0\n", "(2, 3)\n(3, 2)\n(-2, 2)"),
    ("lulus-ujian", "Rina 75\n", "Rina LULUS"), ("lulus-ujian", "Tono 59\n", "Tono TIDAK LULUS"),
    ("dua-dompet", "50 20 15\n", "Dompet 1: 35\nDompet 2: 35"),
    ("setter-umur", "20\n4\n21\n-4\n130\n22\n", "21\n21\n21\n22"),
    ("rekening-sederhana", "1000\n3\nsetor 500\ntarik 2000\ntarik 700\n", "Gagal\nSaldo: 800"),
    ("lebih-luas", "4 5\n3 6\n", "Pertama"), ("lebih-luas", "2 6\n3 4\n", "Sama"),
    ("jarak-dua-titik", "1 2\n4 -2\n", "7"),
    ("jam-maju", "9 5 30\n", "09:35"), ("jam-maju", "23 50 20\n", "00:10"),
    ("nilai-huruf", "Rina 80 75 90\n", "Rina 81 A"), ("nilai-huruf", "Tono 60 60 59\n", "Tono 59 D"),
    ("laporan-kotak", "1\n1 2 3\n", "Volume: 6, luas permukaan: 22"),
    ("skor-dua-tim", "Elang Macan\n4\nElang 2\nMacan 3\nElang 2\nElang 1\n", "Elang 5\nMacan 3\nPemenang: Elang"),
    ("tangki-bensin", "40 10\n4\njalan 150\nisi 50\njalan 150\njalan 300\n",
     "Bensin kurang\nMasuk 30 liter\nJalan 150 km\nBensin kurang\nSisa: 25 liter\nJarak: 150 km"),
    ("nilai-tertinggi", "4\nAdi 70\nBudi 90\nCitra 90\nDewi 50\n", "Tertinggi: Budi 90\nTotal: 300\nDi atas rata-rata: 2"),
    ("pecahan-sederhana", "6 8\n", "3/4"), ("pecahan-sederhana", "10 5\n", "2"),
    ("pecahan-sederhana", "-4 6\n", "-2/3"), ("pecahan-sederhana", "0 7\n", "0"),
    ("tambah-waktu", "1 50 40\n0 15 30\n", "02:06:10"),
    ("setter-produk", "5000 10\n4\nharga 6000\nharga 0\nstok -3\nstok 7\n", "Harga: 6000\nStok: 7\nDitolak: 2"),
    ("titik-terjauh", "4\n0 0\n1 1\n-3 0\n2 -1\n", "Titik 3: jarak 3"),
    ("rekening-riwayat", "1000\n4\nsetor 500\ntarik 2000\ntarik 300\nsetor 50\n",
     "Saldo tidak cukup\nSaldo akhir: 1250\nTransaksi berhasil: 3\n+500\n-300\n+50"),
    ("tumpukan", "7\npush 5\npush 8\npuncak\npop\npop\npop\nukuran\n", "8\n8\n5\nKosong\n0\nSisa: 0"),
    ("antrean-loket", "2 6\ndatang 11\ndatang 12\ndatang 13\nlayani\nlayani\nlayani\n", "Penuh\nMelayani 11\nMelayani 12\nKosong\nSisa: 0"),
    ("transfer-rekening", "3\n100 50 0\n4\ntransfer 1 3 70\ntarik 2 80\ntransfer 1 2 40\nsetor 3 5\n", "Gagal\nGagal\n30 50 75\nGagal: 2"),
    ("inventaris-toko", "2\nB01 Pensil 10 2000\nB02 Buku 3 5000\n5\njual B01 4\njual B02 5\njual B09 1\ntambah B02 10\njual B02 5\n",
     "Terjual: 8000\nStok kurang\nTidak ada\nStok Buku: 13\nTerjual: 25000\nPendapatan: 33000"),
    ("stopwatch", "6\nmulai 10\nlihat 25\nmulai 30\nberhenti 70\nberhenti 80\nlihat 200\n", "00:15\nSudah berjalan\nBelum berjalan\n01:00"),
    ("papan-tic-tac-toe", "7\n2 2\n1 1\n2 2\n1 2\n3 1\n3 2\n3 3\n", "Petak terisi\nOX.\n.X.\nOX.\nPemenang: X"),
    ("kalkulator-pecahan", "1 2\n4\n+ 1 3\n* 3 5\n/ 0 4\n- 3 2\n", "5/6\n1/2\nTidak bisa dibagi nol\n-1"),
    ("perpustakaan-mini", "2\nAlgoritma\nKalkulus\n2\nAdi\nBudi\n5\npinjam 1 1\npinjam 2 1\nkembali 2\nkembali 1\npinjam 2 1\n",
     "OK\nSedang dipinjam\nTidak dipinjam\nOK\nOK\nAlgoritma: dipinjam Budi\nKalkulus: tersedia"),
    ("polinom", "2 1 2 -3\n2 -1 0 4\n2\n", "Jumlah: 2 1\nKali: -1 -2 7 8 -12\nNilai: 5 0"),
]
