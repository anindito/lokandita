"""Perhitungan terpisah untuk DDP101 pertemuan 14, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python biasa (list, dict, str) dari aturan
di pernyataan soal. Tidak ada berkas yang dibuat dan tidak ada exception yang
dilempar di sini: "isi berkas" hanyalah list di memori, dan galat ditentukan
dengan percabangan biasa. CONTOH memuat setiap contoh yang dikutip di
pernyataan soal.
"""


def _angka(m):
    return [int(x) for x in m.split()]


def _baris(m):
    return m.rstrip("\n").split("\n")


def _digit(s):
    return s != "" and all(c in "0123456789" for c in s)


def _bagi(a, b):
    # Pembagian bulat C++: dipotong ke arah nol.
    h = abs(a) // abs(b)
    return h if (a >= 0) == (b >= 0) else -h


def _berkas_tidak_ada(m):
    x, nama = m.split()
    return "Isi: " + x if nama == "catatan.txt" else "Gagal membuka berkas"


def _bagi_aman(m):
    a, b = _angka(m)
    return "Galat: Tidak bisa membagi dengan nol" if b == 0 else f"Hasil: {a // b}"


def _kode_galat(m):
    n = int(m)
    return "Galat kode 1" if n < 0 else "Galat kode 2" if n > 100 else f"Nilai diterima: {n}"


def _stok(m):
    s, t = _angka(m)
    return "Galat: Stok tidak cukup" if t > s else f"Sisa stok: {s - t}"


def _nomori(m):
    b = _baris(m)[1:]
    return "\n".join([f"{k + 1}: {x}" for k, x in enumerate(b)] + [f"Banyak baris: {len(b)}"])


def _tambah(m):
    a = _angka(m)
    semua = a[1:1 + a[0]] + a[2 + a[0]:]
    return " ".join(map(str, semua)) + f"\nBanyak: {len(semua)}"


def _genap(m):
    g = [x for x in _angka(m)[1:] if x % 2 == 0]
    return "\n".join([str(x) for x in g] + [f"Banyak: {len(g)}"])


def _tertinggi(m):
    c = [(x.split()[0], int(x.split()[1])) for x in _baris(m)[1:]]
    puncak = max(n for _, n in c)
    nama = [a for a, n in c if n == puncak][0]
    return f"Tertinggi: {nama} {puncak}\nJumlah: {sum(n for _, n in c)}"


def _tiga_catch(m):
    n = int(m)
    if n < 0:
        return f"Galat int: {n}"
    if n == 0:
        return "Galat teks: nol"
    if n > 1000:
        return "Galat baku: terlalu besar"
    return f"Hasil: {2 * n}"


def _indeks(m):
    b = _baris(m)
    a, t = _angka(b[1]), _angka(b[3])
    h = [f"a[{k}] = {a[k]}" if 0 <= k < len(a) else "Galat: Indeks di luar batas" for k in t]
    return "\n".join(h + [f"Gagal: {sum(1 for k in t if not 0 <= k < len(a))}"])


def _angka_bukan(m):
    t = m.split()[1:]
    buruk = [x for x in t if not _digit(x)]
    return "\n".join([x + ": Bukan angka" for x in buruk]
                     + [f"Jumlah: {sum(int(x) for x in t if _digit(x))}", f"Tidak valid: {len(buruk)}"])


def _tangkap(m):
    t = _angka(m)[1:]
    h = [f"{x} negatif" if x < 0 else f"{x} galat lain" if x == 0 or x > 100 else f"{x} baik" for x in t]
    return "\n".join(h + [f"Galat: {sum(1 for x in t if x <= 0 or x > 100)} dari {len(t)}"])


def _cari(m):
    b = _baris(m)
    n = int(b[0])
    data = {x.split()[0]: " ".join(x.split()[1:]) for x in b[1:1 + n]}
    return "\n".join(data.get(k, "Tidak ditemukan") for k in b[2 + n].split())


def _statistik(m):
    b = _baris(m)[1:]
    teks = "\n".join(b)
    return f"Baris: {len(b)}\nKata: {len(teks.split())}\nHuruf: {sum(1 for c in teks if c.isascii() and c.isalpha())}"


def _lulus(m):
    c = [x.split() for x in _baris(m)[1:]]
    lulus = [" ".join(x) for x in c if int(x[1]) >= 60]
    gagal = [" ".join(x) for x in c if int(x[1]) < 60]
    return "\n".join([f"Lulus: {len(lulus)}"] + lulus + [f"Tidak lulus: {len(gagal)}"] + gagal)


def _kalkulator(m):
    h, baik = [], 0
    for x in _baris(m)[1:]:
        a, op, b = x.split()
        a, b = int(a), int(b)
        if op not in "+-*/%":
            h.append("Galat: Operator tidak dikenal")
        elif op in "/%" and b == 0:
            h.append("Galat: Pembagian dengan nol")
        else:
            h.append(str({"+": a + b, "-": a - b, "*": a * b, "/": a // max(b, 1), "%": a % max(b, 1)}[op]))
            baik += 1
    return "\n".join(h + [f"Berhasil: {baik}, gagal: {len(h) - baik}"])


def _tarik(m):
    b = _baris(m)
    saldo, h = int(b[0]), []
    for x in b[2:]:
        perintah, jumlah = x.split()[0], int(x.split()[1])
        if jumlah <= 0:
            h.append("Ditolak: Jumlah harus positif")
        elif perintah == "tarik" and jumlah > saldo:
            h.append("Gagal: Saldo tidak cukup")
        else:
            saldo += jumlah if perintah == "setor" else -jumlah
            h.append(f"Saldo: {saldo}")
    return "\n".join(h + [f"Saldo akhir: {saldo}"])


def _turun(m):
    batas, bom = _angka(m)
    if 1 <= bom <= batas:
        return "\n".join([f"Masuk {k}" for k in range(1, bom + 1)] + [f"Tertangkap: galat di tingkat {bom}"])
    return "\n".join([f"Masuk {k}" for k in range(1, batas + 1)] + [f"Keluar {k}" for k in range(batas, 0, -1)]
                     + ["Selesai tanpa galat"])


def _biner(m):
    b = _baris(m)
    a = _angka(b[1])
    h = [f"Banyak rekaman: {len(a)}"]
    for k in _angka(b[3]):
        h.append(f"Rekaman {k}: {a[k - 1]}" if 1 <= k <= len(a) else f"Rekaman {k} tidak ada")
    return "\n".join(h)


def _perbarui(m):
    b = _baris(m)
    n = int(b[0])
    stok = {x.split()[0]: int(x.split()[1]) for x in b[1:1 + n]}
    h = []
    for x in b[2 + n:]:
        nama, ubah = x.split()[0], int(x.split()[1])
        if nama not in stok:
            h.append(f"Barang {nama} tidak ada")
        elif stok[nama] + ubah < 0:
            h.append(f"Stok {nama} tidak cukup")
        else:
            stok[nama] += ubah
            h.append(f"{nama}: {stok[nama]}")
    return "\n".join(h + ["Isi stok.txt:"] + [f"{k} {v}" for k, v in stok.items()])


def _lempar_ulang(m):
    h, gagal = [], 0
    for x in _baris(m)[1:]:
        total, anggota = _angka(x)
        if total < 0:
            h.append("main: Total negatif")
            gagal += 1
        elif anggota == 0:
            h += ["rata: Pembagi nol, dilempar lagi", "main: Pembagi nol"]
            gagal += 1
        else:
            h.append(f"Rata-rata: {total // anggota}")
    return "\n".join(h + [f"Gagal: {gagal}"])


def _tumpukan(m):
    b = _baris(m)
    kap = int(b[0].split()[0])
    isi, h = [], []
    for x in b[1:]:
        k = x.split()
        if k[0] == "taruh":
            if len(isi) == kap:
                h.append("Galat 1: Tumpukan penuh")
            else:
                isi.append(k[1])
                h.append("Taruh " + k[1])
        elif not isi:
            h.append("Galat 2: Tumpukan kosong")
        elif k[0] == "ambil":
            h.append("Ambil " + isi.pop())
        else:
            h.append("Puncak " + isi[-1])
    return "\n".join(h + ["Isi: " + (" ".join(isi) if isi else "kosong")])


def _rusak(m):
    h, valid, jumlah = [], 0, 0
    b = _baris(m)[1:]
    for k, x in enumerate(b, 1):
        if " " not in x:
            h.append(f"Baris {k}: Kolom kurang")
        elif not _digit(x.split(" ", 1)[1]):
            h.append(f"Baris {k}: Nilai bukan angka")
        elif int(x.split(" ", 1)[1]) > 100:
            h.append(f"Baris {k}: Nilai di luar rentang")
        else:
            valid += 1
            jumlah += int(x.split(" ", 1)[1])
    return "\n".join(h + [f"Valid: {valid}", f"Rusak: {len(b) - valid}", f"Jumlah nilai: {jumlah}"])


def _jumlah_berkas(m):
    b = m.split("\n")
    isi = {"a.txt": _angka(b[1]), "b.txt": _angka(b[3])}
    q = int(b[4])
    h, baik = [], 0
    for nama in b[5:5 + q]:
        if nama not in isi:
            h.append("Galat: Gagal membuka " + nama)
        elif not isi[nama]:
            h.append("Galat: Berkas kosong: " + nama)
        else:
            h.append(f"{nama}: {sum(isi[nama])}")
            baik += 1
    return "\n".join(h + [f"Berhasil: {baik} dari {q}"])


def _gabung(m):
    b = m.split("\n")
    semua = sorted(_angka(b[1]) + _angka(b[3]))
    return " ".join(map(str, semua)) + f"\nBanyak: {len(semua)}"


def _postfix_satu(baris):
    t = []
    for token in baris.split():
        if token in ("+", "-", "*", "/"):
            if len(t) < 2:
                return None, "Operand kurang"
            kanan, kiri = t.pop(), t.pop()
            if token == "/" and kanan == 0:
                return None, "Pembagian dengan nol"
            t.append(kiri + kanan if token == "+" else kiri - kanan if token == "-" else kiri * kanan if token == "*"
                     else _bagi(kiri, kanan))
        elif _digit(token):
            t.append(int(token))
        else:
            return None, "Token tidak dikenal: " + token
    if len(t) != 1:
        return None, "Operand berlebih"
    return t[0], None


def _postfix(m):
    b = _baris(m)[1:]
    hasil = [_postfix_satu(x) for x in b]
    h = [str(nilai) if galat is None else "Galat: " + galat for nilai, galat in hasil]
    return "\n".join(h + [f"Berhasil: {sum(1 for _, g in hasil if g is None)} dari {len(b)}"])


def _kas(m):
    memori, berkas, h, galat = {}, {}, [], 0
    for x in _baris(m)[1:]:
        k = x.split()
        pesan = None
        if k[0] == "tambah":
            if int(k[2]) <= 0:
                pesan = "Jumlah harus positif"
            elif k[1] in memori:
                pesan = "Nama sudah ada"
            else:
                memori[k[1]] = int(k[2])
                h.append("Ditambah: " + k[1])
        elif k[0] == "hapus":
            if k[1] not in memori:
                pesan = "Nama tidak ditemukan"
            else:
                del memori[k[1]]
                h.append("Dihapus: " + k[1])
        elif k[0] == "simpan":
            berkas = dict(memori)
            h.append(f"Tersimpan: {len(berkas)}")
        elif k[0] == "muat":
            memori = dict(berkas)
            h.append(f"Dimuat: {len(memori)}")
        elif k[0] == "daftar":
            h += [f"{a} {b}" for a, b in memori.items()] or ["(kosong)"]
        elif k[0] == "total":
            h.append(f"Total: {sum(memori.values())}")
        else:
            pesan = "Perintah tidak dikenal"
        if pesan is not None:
            h.append("Galat: " + pesan)
            galat += 1
    return "\n".join(h + [f"Banyak galat: {galat}"])


def _transfer(m):
    b = _baris(m)
    n = int(b[0])
    saldo = {x.split()[0]: int(x.split()[1]) for x in b[1:1 + n]}
    h, log = [], []
    for t, x in enumerate(b[2 + n:], 1):
        dari, ke, jumlah = x.split()[0], x.split()[1], int(x.split()[2])
        pesan = ("Jumlah harus positif" if jumlah <= 0 else "Rekening sama" if dari == ke
                 else "Rekening asal tidak ada" if dari not in saldo else "Rekening tujuan tidak ada" if ke not in saldo
                 else "Saldo tidak cukup" if saldo[dari] < jumlah else None)
        if pesan is None:
            saldo[dari] -= jumlah
            saldo[ke] += jumlah
            h.append(f"Transfer {t} berhasil")
        else:
            log.append(f"Transfer {t}: {pesan}")
            h.append(f"Transfer {t} gagal")
    return "\n".join(h + ["Rekening:"] + [f"{a} {s}" for a, s in saldo.items()] + ["Log galat:"] + log)


JAWAB = {
    "tulis-lalu-baca": lambda m: f"Isi berkas: {int(m)}",
    "simpan-nama": lambda m: "Halo, " + m.rstrip("\n") + "!",
    "jumlah-dari-berkas": lambda m: f"Jumlah: {sum(_angka(m)[1:])}",
    "berkas-tidak-ada": _berkas_tidak_ada,
    "bagi-aman": _bagi_aman,
    "umur-valid": lambda m: f"Umur: {int(m)} tahun" if 0 <= int(m) <= 150 else "Galat: Umur tidak valid",
    "kode-galat": _kode_galat,
    "stok-tidak-cukup": _stok,
    "nomori-baris": _nomori,
    "tambah-ke-berkas": _tambah,
    "salin-genap": _genap,
    "nilai-tertinggi": _tertinggi,
    "tiga-catch": _tiga_catch,
    "indeks-aman": _indeks,
    "angka-atau-bukan": _angka_bukan,
    "tangkap-semua": _tangkap,
    "cari-di-berkas": _cari,
    "statistik-teks": _statistik,
    "lulus-dan-gagal": _lulus,
    "kalkulator-aman": _kalkulator,
    "tarik-tunai": _tarik,
    "turun-tingkat": _turun,
    "rekaman-biner": _biner,
    "perbarui-stok": _perbarui,
    "lempar-ulang": _lempar_ulang,
    "tumpukan-aman": _tumpukan,
    "data-rusak": _rusak,
    "jumlah-berkas": _jumlah_berkas,
    "gabung-berkas-terurut": _gabung,
    "kalkulator-postfix": _postfix,
    "buku-kas": _kas,
    "transfer-rekening": _transfer,
}

CONTOH = [
    ("tulis-lalu-baca", "42\n", "Isi berkas: 42"),
    ("simpan-nama", "Citra Lestari\n", "Halo, Citra Lestari!"),
    ("jumlah-dari-berkas", "3\n4 -1 7\n", "Jumlah: 10"),
    ("berkas-tidak-ada", "25\ncatatan.txt\n", "Isi: 25"), ("berkas-tidak-ada", "25\ntidak-ada.txt\n", "Gagal membuka berkas"),
    ("bagi-aman", "17 5\n", "Hasil: 3"), ("bagi-aman", "8 0\n", "Galat: Tidak bisa membagi dengan nol"),
    ("umur-valid", "19\n", "Umur: 19 tahun"), ("umur-valid", "-3\n", "Galat: Umur tidak valid"),
    ("kode-galat", "85\n", "Nilai diterima: 85"), ("kode-galat", "120\n", "Galat kode 2"), ("kode-galat", "-7\n", "Galat kode 1"),
    ("stok-tidak-cukup", "10 4\n", "Sisa stok: 6"), ("stok-tidak-cukup", "10 15\n", "Galat: Stok tidak cukup"),
    ("nomori-baris", "2\nkopi pagi\nhujan\n", "1: kopi pagi\n2: hujan\nBanyak baris: 2"),
    ("tambah-ke-berkas", "2\n5 8\n2\n3 9\n", "5 8 3 9\nBanyak: 4"),
    ("salin-genap", "5\n7 4 10 3 6\n", "4\n10\n6\nBanyak: 3"),
    ("nilai-tertinggi", "3\nani 70\nbudi 85\ncitra 60\n", "Tertinggi: budi 85\nJumlah: 215"),
    ("tiga-catch", "21\n", "Hasil: 42"), ("tiga-catch", "-5\n", "Galat int: -5"),
    ("tiga-catch", "0\n", "Galat teks: nol"), ("tiga-catch", "2000\n", "Galat baku: terlalu besar"),
    ("indeks-aman", "3\n10 20 15\n3\n2 3 0\n", "a[2] = 15\nGalat: Indeks di luar batas\na[0] = 10\nGagal: 1"),
    ("angka-atau-bukan", "4\n12 abc 30 -5\n", "abc: Bukan angka\n-5: Bukan angka\nJumlah: 42\nTidak valid: 2"),
    ("tangkap-semua", "4\n40 -3 0 250\n", "40 baik\n-3 negatif\n0 galat lain\n250 galat lain\nGalat: 3 dari 4"),
    ("cari-di-berkas", "2\n101 ani 80\n105 budi 65\n2\n105 103\n", "budi 65\nTidak ditemukan"),
    ("statistik-teks", "2\nKopi pagi, 2 gelas\nhujan!\n", "Baris: 2\nKata: 5\nHuruf: 18"),
    ("lulus-dan-gagal", "3\nani 80\nbudi 45\ncitra 60\n", "Lulus: 2\nani 80\ncitra 60\nTidak lulus: 1\nbudi 45"),
    ("kalkulator-aman", "3\n7 + 5\n9 / 0\n4 ^ 2\n", "12\nGalat: Pembagian dengan nol\nGalat: Operator tidak dikenal\nBerhasil: 1, gagal: 2"),
    ("tarik-tunai", "100\n3\ntarik 30\ntarik 500\nsetor -5\n", "Saldo: 70\nGagal: Saldo tidak cukup\nDitolak: Jumlah harus positif\nSaldo akhir: 70"),
    ("turun-tingkat", "3 2\n", "Masuk 1\nMasuk 2\nTertangkap: galat di tingkat 2"),
    ("turun-tingkat", "2 0\n", "Masuk 1\nMasuk 2\nKeluar 2\nKeluar 1\nSelesai tanpa galat"),
    ("rekaman-biner", "3\n50 -7 1200\n3\n3 1 4\n", "Banyak rekaman: 3\nRekaman 3: 1200\nRekaman 1: 50\nRekaman 4 tidak ada"),
    ("perbarui-stok", "2\ngula 10\nkopi 4\n3\nkopi 6\nteh 5\ngula -25\n",
     "kopi: 10\nBarang teh tidak ada\nStok gula tidak cukup\nIsi stok.txt:\ngula 10\nkopi 10"),
    ("lempar-ulang", "3\n90 4\n90 0\n-5 3\n", "Rata-rata: 22\nrata: Pembagi nol, dilempar lagi\nmain: Pembagi nol\nmain: Total negatif\nGagal: 2"),
    ("tumpukan-aman", "2 5\ntaruh 5\ntaruh 8\ntaruh 3\nlihat\nambil\n", "Taruh 5\nTaruh 8\nGalat 1: Tumpukan penuh\nPuncak 8\nAmbil 8\nIsi: 5"),
    ("data-rusak", "4\nani 80\nbudi\ncitra 8o\ndedi 250\n",
     "Baris 2: Kolom kurang\nBaris 3: Nilai bukan angka\nBaris 4: Nilai di luar rentang\nValid: 1\nRusak: 3\nJumlah nilai: 80"),
    ("jumlah-berkas", "3\n4 5 6\n0\n\n3\na.txt\nhilang.txt\nb.txt\n",
     "a.txt: 15\nGalat: Gagal membuka hilang.txt\nGalat: Berkas kosong: b.txt\nBerhasil: 1 dari 3"),
    ("gabung-berkas-terurut", "3\n2 5 9\n2\n1 5\n", "1 2 5 5 9\nBanyak: 5"),
    ("kalkulator-postfix", "6\n3 4 +\n2 3 4 * -\n8 0 /\n5 +\n1 2\n4 x 2\n",
     "7\n-10\nGalat: Pembagian dengan nol\nGalat: Operand kurang\nGalat: Operand berlebih\nGalat: Token tidak dikenal: x\nBerhasil: 2 dari 6"),
    ("buku-kas", "7\ntambah ani 50\ntambah budi 20\nsimpan\nhapus ani\ntambah ani 0\nmuat\ndaftar\n",
     "Ditambah: ani\nDitambah: budi\nTersimpan: 2\nDihapus: ani\nGalat: Jumlah harus positif\nDimuat: 2\nani 50\nbudi 20\nBanyak galat: 1"),
    ("transfer-rekening", "2\n11 100\n22 50\n3\n11 22 30\n22 33 10\n22 11 500\n",
     "Transfer 1 berhasil\nTransfer 2 gagal\nTransfer 3 gagal\nRekening:\n11 70\n22 80\nLog galat:\nTransfer 2: Rekening tujuan tidak ada\nTransfer 3: Saldo tidak cukup"),
]
