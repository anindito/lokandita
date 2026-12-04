"""Perhitungan terpisah untuk PBO301 pertemuan 9, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural — dict, list,
tuple, fungsi biasa — tanpa class, tanpa pewarisan dan tanpa method abstrak:
perilaku tiap jenis ditulis sebagai tabel atau percabangan atas kata jenis,
langsung dari aturan di pernyataan soal. Urutan konstruktor / destruktor dan
isi bawaan fungsi virtual murni ditulis dari aturannya.
CONTOH memuat setiap contoh yang dikutip di pernyataan soal.
"""


def _baris(m):
    return [b for b in m.split("\n") if b != ""]


def _perintah(m, awal=0):
    hasil = []
    for b in _baris(m)[awal:]:
        if b == "selesai":
            break
        hasil.append(b.split())
    return hasil


# ----------------------------- bentuk dan pegawai -----------------------------

def _bentuk(kata):
    """(nama, luas, keliling) dari satu baris bentuk."""
    v = [int(x) for x in kata[1:]]
    if kata[0] == "persegi":
        return "persegi", v[0] * v[0], 4 * v[0]
    if kata[0] == "panjang":
        return "persegi panjang", v[0] * v[1], 2 * (v[0] + v[1])
    return "segitiga", v[0] * v[1] // 2, v[0] + v[1] + v[2]


def _pegawai(kata):
    """(nama, jenis, gaji) dari satu baris pegawai."""
    v = [int(x) for x in kata[2:]]
    if kata[0] == "tetap":
        gaji = v[0] + v[1]
    elif kata[0] == "harian":
        gaji = v[0] * v[1]
    else:
        gaji = 1000000 + 100000 * v[0]
    return kata[1], kata[0], gaji


def _bentuk_abstrak(m):
    nama, luas, _ = _bentuk(m.split())
    return f"{nama}: {luas}"


def _luas_keliling(m):
    _, luas, keliling = _bentuk(m.split())
    return f"Luas: {luas}\nKeliling: {keliling}"


def _larik_bentuk(m):
    data = [_bentuk(b.split()) for b in _baris(m)[1:]]
    keluar = [f"{n}: luas {l}, keliling {k}" for n, l, k in data]
    keluar.append(f"Total luas: {sum(d[1] for d in data)}")
    keluar.append(f"Total keliling: {sum(d[2] for d in data)}")
    return "\n".join(keluar)


def _banding(m):
    data = [_bentuk(b.split()) for b in _baris(m)[1:]]
    luas = [d[1] for d in data]
    keliling = [d[2] for d in data]
    a = luas.index(max(luas))
    b = keliling.index(min(keliling))
    return (f"Terluas: bentuk {a + 1} ({data[a][0]}, luas {luas[a]})\n"
            f"Keliling terkecil: bentuk {b + 1} ({data[b][0]}, keliling {keliling[b]})")


def _pabrik(m):
    baris = [b.split() for b in _baris(m)[1:]]
    keluar, dibuat = [], 0
    for jenis, a, b in baris:
        a, b = int(a), int(b)
        if jenis == "persegi":
            keluar.append(f"persegi: {a * a}")
        elif jenis == "panjang":
            keluar.append(f"persegi panjang: {a * b}")
        elif jenis == "segitiga":
            keluar.append(f"segitiga: {a * b // 2}")
        else:
            keluar.append(f"Jenis {jenis} tidak dikenal")
            continue
        dibuat += 1
    return "\n".join(keluar + [f"Dibuat: {dibuat} dari {len(baris)}"])


def _gaji(m):
    nama, _, gaji = _pegawai(m.split())
    return f"{nama}: {gaji}"


def _slip(m):
    data = [_pegawai(b.split()) for b in _baris(m)[1:]]
    keluar = [f"{n} ({j}): {g}" for n, j, g in data]
    tertinggi = max(g for _, _, g in data)
    keluar.append(f"Total: {sum(g for _, _, g in data)}")
    keluar.append("Tertinggi: " + [n for n, _, g in data if g == tertinggi][0])
    return "\n".join(keluar)


def _urut(m):
    data = [_pegawai(b.split()) for b in _baris(m)[1:]]
    data.sort(key=lambda d: -d[2])  # sort Python stabil: yang sama tetap urutan masukan
    return "\n".join(f"{k + 1}. {n} ({j}) {g}" for k, (n, j, g) in enumerate(data))


# -------------------------------- mudah sekali --------------------------------

SUARA = {"kucing": "meong", "anjing": "guk", "burung": "cuit"}
KERAHKAN = {"tank": "bergerak di darat", "kapal": "berlayar di laut", "pesawat": "terbang di udara"}


def _destruktor(m):
    jenis, nama = m.split()
    kelas = jenis.capitalize()
    tugas = {"tank": "menyerang", "zeni": "membangun"}[jenis]
    return f"+Unit {nama}\n+{kelas} {nama}\n{nama} {tugas}\n-{kelas} {nama}\n-Unit {nama}"


def _seduh(m):
    jenis, gelas = m.split()
    tengah = {"kopi": "Seduh kopi bubuk", "teh": "Celup kantong teh", "jahe": "Rebus jahe geprek"}[jenis]
    return f"Rebus air untuk {gelas} gelas\n{tengah}\nTuang ke {gelas} gelas"


def _tiket(m):
    jenis, jumlah = m.split()
    harga = {"reguler": 35000, "premium": 60000, "anak": 20000}[jenis]
    return f"{jumlah} x {harga} = {int(jumlah) * harga}"


# ----------------------------------- mudah -----------------------------------

def _kesiapan(m):
    baris = [b.split() for b in _baris(m)[1:]]
    keluar, siap = [], 0
    for kata in baris:
        jenis, kode = kata[0], kata[1]
        v = [int(x) for x in kata[2:]]
        if jenis == "tank":
            x = v[0]
        elif jenis == "kapal":
            x = min(100, v[0] * 100 // v[1])
        else:
            x = max(0, 100 - v[0])
        if x >= 70:
            siap += 1
            keluar.append(f"{kode} {KERAHKAN[jenis]} (kesiapan {x})")
        else:
            keluar.append(f"{kode} belum siap (kesiapan {x})")
    return "\n".join(keluar + [f"Siap: {siap} dari {len(baris)}"])


def _laporan(m):
    kata = m.split()
    if kata[0] == "rahasia":
        return "== RAHASIA =="
    kepala = f"== {kata[1]} =="
    return kepala + (f"\nHalaman: {kata[2]}" if kata[0] == "lengkap" else "")


def _tetap_abstrak(m):
    tabel = {"bebek": (2, "tret-tet"), "sport": (2, "ngeng"), "mobil": (4, "brum")}
    keluar, roda = [], 0
    for jenis, pemilik in (b.split() for b in _baris(m)[1:]):
        keluar.append(f"{pemilik}: {tabel[jenis][0]} roda, {tabel[jenis][1]}")
        roda += tabel[jenis][0]
    return "\n".join(keluar + [f"Total roda: {roda}"])


def _bayar(m):
    kata = m.split()
    jenis, saldo = kata[0], int(kata[1])
    keluar = []
    for jumlah in (int(x) for x in kata[3:]):
        if jenis == "tunai":
            biaya = 0
        elif jenis == "kartu":
            biaya = jumlah // 50
        else:
            biaya = 1000 if jumlah < 100000 else 0
        if jumlah + biaya > saldo:
            keluar.append(f"{jenis.capitalize()} {jumlah}: ditolak")
        else:
            saldo -= jumlah + biaya
            keluar.append(f"{jenis.capitalize()} {jumlah}: berhasil, sisa {saldo}")
    return "\n".join(keluar + [f"Sisa: {saldo}"])


def _sensor(m):
    keluar = []
    for jenis, tempat, mentah in (b.split() for b in _baris(m)[1:]):
        mentah = int(mentah)
        if jenis == "suhu":
            keluar.append(f"{tempat}: {mentah // 10 - 40} C")
        elif jenis == "jarak":
            keluar.append(f"{tempat}: {mentah * 2} cm")
        else:
            keluar.append(f"{tempat}: {mentah * 100 // 1023} %")
    return "\n".join(keluar)


# -------------------------------- mudah sedang --------------------------------

def _lipat(m):
    baris = _baris(m)
    data = [int(x) for x in baris[1].split()]
    hitung = {
        "jumlah": sum(data),
        "terbesar": max(data),
        "genap": len([x for x in data if x % 2 == 0]),
        "kuadrat": sum(x * x for x in data),
    }
    return "\n".join(f"{nama}: {hitung[nama]}" for nama in baris[3].split())


def _diskon(m):
    baris = _baris(m)
    harga = int(baris[0])
    keluar = []
    for kata in (b.split() for b in baris[2:]):
        if kata[0] == "persen":
            nama, p = "Persen", harga * int(kata[1]) // 100
        elif kata[0] == "tetap":
            nama, p = "Tetap", int(kata[1])
        else:
            nama, p = "Bertingkat", (int(kata[2]) if harga >= int(kata[1]) else 0)
        p = min(p, harga)
        harga -= p
        keluar.append(f"{nama}: -{p}, harga {harga}")
    return "\n".join(keluar + [f"Bayar: {harga}"])


def _notifikasi(m):
    keluar = []
    for jenis, tujuan, pesan in (b.split() for b in _baris(m)[1:]):
        if jenis == "senyap":
            keluar.append(f"({tujuan} tidak diganggu)")
            continue
        if jenis == "darurat":
            keluar.append("!!! DARURAT !!!")
        if jenis == "sms":
            pesan = pesan[:10]
        keluar.append(f"Kepada {tujuan}: {pesan}")
    return "\n".join(keluar)


def _tangki(m):
    baris = _baris(m)
    jenis, bbm = baris[0].split()
    bbm = int(bbm)
    boros, kapasitas = {"motor": (25, 4000), "mobil": (80, 40000), "truk": (250, 100000)}[jenis]
    jarak, keluar = 0, []
    for perintah, x in (b.split() for b in baris[2:]):
        x = int(x)
        if perintah == "jalan":
            tempuh = min(x, bbm // boros)
            bbm -= tempuh * boros
            jarak += tempuh
            keluar.append(f"Jalan {tempuh} km, sisa {bbm} ml")
            if tempuh < x:
                keluar.append("Bensin tidak cukup")
        else:
            bbm = min(kapasitas, bbm + x)
            keluar.append(f"Tangki {bbm} ml")
    return "\n".join(keluar + [f"Total jarak: {jarak} km"])


# ----------------------------------- sedang -----------------------------------

def _gudang(m):
    tabel = {"tank": ("bergerak di darat", 20), "pesawat": ("terbang di udara", 30), "radar": ("memindai langit", 5)}
    daftar = []  # [id, jenis, kesiapan] menurut urutan pendaftaran
    keluar = []
    for kata in _perintah(m):
        if kata[0] == "tambah":
            _, jenis, kode, kesiapan = kata
            if any(a[0] == kode for a in daftar):
                keluar.append(f"{kode} sudah ada")
            elif jenis not in tabel:
                keluar.append(f"Jenis {jenis} tidak dikenal")
            else:
                daftar.append([kode, jenis, int(kesiapan)])
                keluar.append(f"{kode} terdaftar")
            continue
        kode = kata[1]
        cocok = [a for a in daftar if a[0] == kode]
        if not cocok:
            keluar.append(f"{kode} tidak ada")
            continue
        aset = cocok[0]
        if kata[0] == "kerahkan":
            if aset[2] < 70:
                keluar.append(f"{kode} belum siap ({aset[2]})")
            else:
                keluar.append(f"{kode} {tabel[aset[1]][0]}")
                aset[2] -= tabel[aset[1]][1]
        elif kata[0] == "rawat":
            aset[2] = 100
            keluar.append(f"{kode} dirawat")
        else:
            daftar.remove(aset)
            keluar.append(f"{kode} dibongkar")
    keluar += [f"{a[0]} {a[1]} {a[2]}" for a in daftar]
    keluar.append(f"Sisa: {len(daftar)}")
    keluar += [f"{a[0]} dibongkar" for a in daftar]
    return "\n".join(keluar)


def _duel(m):
    baris = _baris(m)
    orang = []
    for kata in (baris[0].split(), baris[1].split()):
        orang.append({"jenis": kata[0], "nama": kata[1], "hp": int(kata[2]), "k": int(kata[3]),
                      "panah": int(kata[4]) if kata[0] == "pemanah" else 0})
    batas = int(baris[2])
    keluar = []

    def kerusakan(p, ronde):
        if p["jenis"] == "kesatria":
            return p["k"]
        if p["jenis"] == "penyihir":
            return 2 * p["k"] if ronde % 2 == 0 else p["k"]
        if p["panah"] > 0:
            p["panah"] -= 1
            return p["k"]
        return 1

    pemenang = None
    for ronde in range(1, batas + 1):
        for penyerang, sasaran in ((orang[0], orang[1]), (orang[1], orang[0])):
            d = kerusakan(penyerang, ronde)
            sasaran["hp"] = max(0, sasaran["hp"] - d)
            keluar.append(f"R{ronde} {penyerang['nama']} -> {sasaran['nama']}: {d}, sisa {sasaran['hp']}")
            if sasaran["hp"] == 0:
                pemenang = penyerang["nama"]
                break
        if pemenang:
            break
    keluar.append(f"Pemenang: {pemenang}" if pemenang else "Belum ada pemenang")
    return "\n".join(keluar)


def _saring(m):
    baris = _baris(m)
    kata = baris[1].split()
    keluar = []
    for jenis, x in (b.split() for b in baris[3:]):
        if jenis == "panjang":
            kata = [k for k in kata if len(k) >= int(x)]
            nama = f"panjang>={x}"
        elif jenis == "awalan":
            kata = [k for k in kata if k.startswith(x)]
            nama = f"awalan={x}"
        else:
            kata = [k for k in kata if x in k]
            nama = f"memuat={x}"
        keluar.append(nama + ": " + (" ".join(kata) if kata else "(kosong)"))
    return "\n".join(keluar)


def _rekening(m):
    baris = _baris(m)
    n = int(baris[0])
    rek = []  # [nomor, jenis, saldo]
    for jenis, nomor, saldo in (b.split() for b in baris[1:1 + n]):
        rek.append([nomor, jenis, int(saldo)])
    keluar = []
    for kata in (b.split() for b in baris[2 + n:]):
        if kata[0] == "bulan":
            for r in rek:
                if r[1] == "tabungan":
                    r[2] = r[2] + r[2] // 100 - 5000
                elif r[1] == "giro":
                    r[2] -= 15000
                else:
                    r[2] += r[2] // 50
                keluar.append(f"{r[0]} akhir bulan: saldo {r[2]}")
            continue
        nomor, jumlah = kata[1], int(kata[2])
        cocok = [r for r in rek if r[0] == nomor]
        if not cocok:
            keluar.append(f"{nomor} tidak ada")
            continue
        r = cocok[0]
        if kata[0] == "setor":
            r[2] += jumlah
            keluar.append(f"{nomor} setor {jumlah}: saldo {r[2]}")
            continue
        batas = {"tabungan": 50000, "giro": -1000000, "deposito": r[2]}[r[1]]
        if r[2] - jumlah < batas:
            keluar.append(f"{nomor} tarik {jumlah}: ditolak")
        else:
            r[2] -= jumlah
            keluar.append(f"{nomor} tarik {jumlah}: saldo {r[2]}")
    return "\n".join(keluar + [f"Total saldo: {sum(r[2] for r in rek)}"])


def _tiga_tingkat(m):
    data = []  # (id, jenis, kesiapan)
    for kata in (b.split() for b in _baris(m)[1:]):
        v = [int(x) for x in kata[2:]]
        if kata[0] in ("tank", "truk"):
            perlu = 4 if kata[0] == "tank" else 2
            data.append((kata[1], kata[0], min(v[0], min(100, v[1] * 100 // perlu))))
        else:
            batas = 200 if kata[0] == "jet" else 500
            nama = "jet" if kata[0] == "jet" else "helikopter"
            data.append((kata[1], nama, max(0, 100 - v[0] * 100 // batas)))
    keluar = [f"{i} {j}: {k}" for i, j, k in data]
    tertinggi = max(k for _, _, k in data)
    keluar.append(f"Rata-rata: {sum(k for _, _, k in data) // len(data)}")
    keluar.append("Paling siap: " + [i for i, _, k in data if k == tertinggi][0])
    return "\n".join(keluar)


def _pintu(m):
    pindah = {
        ("Terkunci", "koin"): "Terbuka", ("Terkunci", "tendang"): "Rusak",
        ("Terbuka", "dorong"): "Terkunci", ("Terbuka", "tendang"): "Rusak",
        ("Rusak", "perbaiki"): "Terkunci",
    }
    keadaan, lewat, keluar = "Terkunci", 0, []
    for peristiwa in _baris(m)[1].split():
        if (keadaan, peristiwa) in pindah:
            if keadaan == "Terbuka" and peristiwa == "dorong":
                lewat += 1
            keadaan = pindah[(keadaan, peristiwa)]
            keluar.append(f"{peristiwa}: {keadaan}")
        else:
            keluar.append(f"{peristiwa}: tetap {keadaan}")
    return "\n".join(keluar + [f"Lewat: {lewat}", f"Akhir: {keadaan}"])


# ----------------------------------- sulit -----------------------------------

def _mesin(m):
    prog = [b.split() for b in _baris(m)[1:]]
    reg = {"a": 0, "b": 0, "c": 0, "d": 0}
    pc, langkah, keluar = 1, 0, []
    while pc <= len(prog):
        if langkah == 50:
            keluar.append("Batas langkah")
            break
        kata = prog[pc - 1]
        lanjut = pc + 1
        if kata[0] == "isi":
            reg[kata[1]] = int(kata[2])
        elif kata[0] == "tambah":
            reg[kata[1]] += reg[kata[2]]
        elif kata[0] == "kurang":
            reg[kata[1]] -= int(kata[2])
        elif kata[0] == "cetak":
            keluar.append(str(reg[kata[1]]))
        elif reg[kata[1]] != 0:
            lanjut = int(kata[2])
        pc = lanjut
        langkah += 1
    keluar.append(" ".join(f"{x}={reg[x]}" for x in "abcd"))
    return "\n".join(keluar)


def _berjenjang(m):
    data = [b.split() for b in _baris(m)[1:]]  # jabatan, nama, angka, atasan
    bawahan = {nama: [] for _, nama, _, _ in data}
    info = {}
    for jabatan, nama, angka, atasan in data:
        info[nama] = (jabatan, int(angka))
        if atasan != "-":
            bawahan[atasan].append(nama)

    def gaji(nama):
        jabatan, angka = info[nama]
        if jabatan == "staf":
            return angka
        if jabatan == "programmer":
            return angka * 100000
        if jabatan == "desainer":
            return angka * 80000
        return angka + sum(gaji(b) for b in bawahan[nama]) // 10

    keluar = []

    def cetak(nama, tingkat):
        keluar.append("--" * tingkat + f"{nama} ({info[nama][0]}): {gaji(nama)}")
        for b in bawahan[nama]:
            cetak(b, tingkat + 1)

    for _, nama, _, atasan in data:
        if atasan == "-":
            cetak(nama, 0)
    keluar.append(f"Total: {sum(gaji(nama) for _, nama, _, _ in data)}")
    return "\n".join(keluar)


def _regu(m):
    baris = _baris(m)
    na, nb, batas = (int(x) for x in baris[0].split())
    unit = [{"jenis": k[0], "nama": k[1], "hp": int(k[2]), "kuat": int(k[3])} for k in (b.split() for b in baris[1:])]
    regu = {"A": unit[:na], "B": unit[na:na + nb]}
    keluar = []

    def hidup(r):
        return [u for u in regu[r] if u["hp"] > 0]

    def serang(u, lawan, ronde):
        if u["jenis"] == "artileri":
            d = 2 * u["kuat"] if ronde % 3 == 0 else 0
        else:
            d = u["kuat"]
        if d == 0:
            return
        calon = hidup(lawan)
        if u["jenis"] == "infanteri":
            s = calon[0]
        elif u["jenis"] == "penembak":
            s = [c for c in calon if c["hp"] == min(x["hp"] for x in calon)][0]
        else:
            s = [c for c in calon if c["hp"] == max(x["hp"] for x in calon)][0]
        s["hp"] = max(0, s["hp"] - d)
        keluar.append(f"R{ronde} {u['nama']} -> {s['nama']}: {d}, sisa {s['hp']}")
        if s["hp"] == 0:
            keluar.append(f"{s['nama']} gugur")

    selesai = False
    for ronde in range(1, batas + 1):
        for k in range(4):
            for r, lawan in (("A", "B"), ("B", "A")):
                if selesai or k >= len(regu[r]) or regu[r][k]["hp"] == 0:
                    continue
                serang(regu[r][k], lawan, ronde)
                if not hidup(lawan):
                    selesai = True
        if selesai:
            break
    if not hidup("B"):
        keluar.append("Pemenang: A")
    elif not hidup("A"):
        keluar.append("Pemenang: B")
    else:
        keluar.append(f"Seri: A {len(hidup('A'))}, B {len(hidup('B'))}")
    return "\n".join(keluar)


def _sewa(m):
    baris = _baris(m)
    n = int(baris[0])
    armada = []  # [kode, jenis, tarif, janji atau None]
    for kata in (b.split() for b in baris[1:1 + n]):
        tarif = {"mobil": 300000, "motor": 75000, "sepeda": 20000}.get(kata[0])
        if kata[0] == "bus":
            tarif = 500000 + 10000 * int(kata[2])
        armada.append([kata[1], kata[0], tarif, None])
    keluar, pendapatan = [], 0
    for kata in _perintah(m, 1 + n):
        if kata[0] == "daftar":
            bebas = [f"{k[0]} {k[1]} {k[2]}" for k in armada if k[3] is None]
            keluar += bebas if bebas else ["Semua disewa"]
            continue
        kode, hari = kata[1], int(kata[2])
        cocok = [k for k in armada if k[0] == kode]
        if not cocok:
            keluar.append(f"{kode} tidak ada")
            continue
        k = cocok[0]
        if kata[0] == "sewa":
            if k[3] is not None:
                keluar.append(f"{kode} sedang disewa")
            else:
                k[3] = hari
                keluar.append(f"{kode} disewa {hari} hari")
            continue
        if k[3] is None:
            keluar.append(f"{kode} tidak sedang disewa")
            continue
        telat = max(0, hari - k[3])
        denda = {"mobil": 100000 * telat, "motor": min(100000, 25000 * telat), "sepeda": 0, "bus": 2 * k[2] * telat}[k[1]]
        k[3] = None
        pendapatan += k[2] * hari + denda
        keluar.append(f"{kode} kembali: {k[2] * hari + denda}")
    keluar.append(f"Pendapatan: {pendapatan}")
    keluar.append(f"Masih disewa: {len([k for k in armada if k[3] is not None])}")
    return "\n".join(keluar)


JAWAB = {
    "bentuk-abstrak": _bentuk_abstrak,
    "luas-dan-keliling": _luas_keliling,
    "suara-wajib": lambda m: (lambda j, n: f"{n} berkata {SUARA[j]}")(*m.split()),
    "aset-dikerahkan": lambda m: (lambda j, k: f"[{k}] {KERAHKAN[j]}")(*m.split()),
    "gaji-pegawai": _gaji,
    "destruktor-abstrak": _destruktor,
    "seduh-minuman": _seduh,
    "tiket-bioskop": _tiket,
    "larik-bentuk-abstrak": _larik_bentuk,
    "aset-kesiapan": _kesiapan,
    "murni-berbadan": _laporan,
    "tetap-abstrak": _tetap_abstrak,
    "slip-pegawai": _slip,
    "pabrik-bentuk": _pabrik,
    "bayar-abstrak": _bayar,
    "baca-sensor": _sensor,
    "lipat-data": _lipat,
    "banding-bentuk": _banding,
    "diskon-berlapis": _diskon,
    "notifikasi-bawaan": _notifikasi,
    "urut-gaji": _urut,
    "tangki-kendaraan": _tangki,
    "gudang-aset": _gudang,
    "duel-petarung": _duel,
    "saring-kata": _saring,
    "rekening-abstrak": _rekening,
    "aset-tiga-tingkat": _tiga_tingkat,
    "pintu-putar": _pintu,
    "mesin-instruksi": _mesin,
    "gaji-berjenjang": _berjenjang,
    "pertempuran-regu": _regu,
    "sewa-kendaraan": _sewa,
}

CONTOH = [
    ("bentuk-abstrak", "persegi 7\n", "persegi: 49"), ("bentuk-abstrak", "panjang 3 5\n", "persegi panjang: 15"),
    ("luas-dan-keliling", "segitiga 6 8 10\n", "Luas: 24\nKeliling: 24"), ("luas-dan-keliling", "panjang 3 5\n", "Luas: 15\nKeliling: 16"),
    ("suara-wajib", "kucing Oyen\n", "Oyen berkata meong"), ("suara-wajib", "burung Kiki\n", "Kiki berkata cuit"),
    ("aset-dikerahkan", "tank T-12\n", "[T-12] bergerak di darat"), ("aset-dikerahkan", "kapal K-7\n", "[K-7] berlayar di laut"),
    ("gaji-pegawai", "tetap Budi 4000000 500000\n", "Budi: 4500000"), ("gaji-pegawai", "harian Citra 20 150000\n", "Citra: 3000000"),
    ("destruktor-abstrak", "tank Garuda\n", "+Unit Garuda\n+Tank Garuda\nGaruda menyerang\n-Tank Garuda\n-Unit Garuda"),
    ("seduh-minuman", "teh 3\n", "Rebus air untuk 3 gelas\nCelup kantong teh\nTuang ke 3 gelas"),
    ("tiket-bioskop", "premium 3\n", "3 x 60000 = 180000"), ("tiket-bioskop", "anak 2\n", "2 x 20000 = 40000"),
    ("larik-bentuk-abstrak", "3\npersegi 4\npanjang 2 5\nsegitiga 3 4 5\n", "persegi: luas 16, keliling 16\npersegi panjang: luas 10, keliling 14\nsegitiga: luas 6, keliling 12\nTotal luas: 32\nTotal keliling: 42"),
    ("aset-kesiapan", "3\ntank T-1 80\nkapal K-2 30 60\npesawat P-3 20\n", "T-1 bergerak di darat (kesiapan 80)\nK-2 belum siap (kesiapan 50)\nP-3 terbang di udara (kesiapan 80)\nSiap: 2 dari 3"),
    ("murni-berbadan", "singkat Keuangan\n", "== Keuangan =="), ("murni-berbadan", "rahasia Operasi\n", "== RAHASIA =="),
    ("murni-berbadan", "lengkap Logistik 12\n", "== Logistik ==\nHalaman: 12"),
    ("tetap-abstrak", "3\nbebek Andi\nmobil Budi\nsport Citra\n", "Andi: 2 roda, tret-tet\nBudi: 4 roda, brum\nCitra: 2 roda, ngeng\nTotal roda: 8"),
    ("slip-pegawai", "3\ntetap Budi 4000000 500000\nharian Citra 20 150000\nmagang Eko 3\n", "Budi (tetap): 4500000\nCitra (harian): 3000000\nEko (magang): 1300000\nTotal: 8800000\nTertinggi: Budi"),
    ("pabrik-bentuk", "3\npersegi 4 9\nlingkaran 2 2\nsegitiga 6 3\n", "persegi: 16\nJenis lingkaran tidak dikenal\nsegitiga: 9\nDibuat: 2 dari 3"),
    ("bayar-abstrak", "kartu 200000\n3\n100000 150000 50000\n", "Kartu 100000: berhasil, sisa 98000\nKartu 150000: ditolak\nKartu 50000: berhasil, sisa 47000\nSisa: 47000"),
    ("baca-sensor", "3\nsuhu dapur 655\njarak garasi 120\ncahaya teras 512\n", "dapur: 25 C\ngarasi: 240 cm\nteras: 50 %"),
    ("lipat-data", "4\n3 -4 7 10\n4\njumlah terbesar genap kuadrat\n", "jumlah: 16\nterbesar: 10\ngenap: 2\nkuadrat: 174"),
    ("banding-bentuk", "3\npersegi 4\npanjang 8 5\nsegitiga 3 4 5\n", "Terluas: bentuk 2 (persegi panjang, luas 40)\nKeliling terkecil: bentuk 3 (segitiga, keliling 12)"),
    ("diskon-berlapis", "200000\n4\npersen 10\nbertingkat 150000 20000\nbertingkat 170000 5000\ntetap 500000\n", "Persen: -20000, harga 180000\nBertingkat: -20000, harga 160000\nBertingkat: -0, harga 160000\nTetap: -160000, harga 0\nBayar: 0"),
    ("notifikasi-bawaan", "4\nsurel Budi rapat\nsms Citra latihan_menembak\ndarurat Eko siaga\nsenyap Dewi pulang\n", "Kepada Budi: rapat\nKepada Citra: latihan_me\n!!! DARURAT !!!\nKepada Eko: siaga\n(Dewi tidak diganggu)"),
    ("urut-gaji", "3\nmagang Eko 10\ntetap Budi 4000000 500000\nharian Citra 10 200000\n", "1. Budi (tetap) 4500000\n2. Eko (magang) 2000000\n3. Citra (harian) 2000000"),
    ("tangki-kendaraan", "motor 1000\n4\njalan 30\njalan 20\nisi 5000\njalan 100\n", "Jalan 30 km, sisa 250 ml\nJalan 10 km, sisa 0 ml\nBensin tidak cukup\nTangki 4000 ml\nJalan 100 km, sisa 1500 ml\nTotal jarak: 140 km"),
    ("gudang-aset", "tambah tank T-1 90\ntambah kapal K-1 80\ntambah radar T-1 100\ntambah radar R-1 69\nkerahkan T-1\nkerahkan T-1\nkerahkan T-1\nkerahkan R-1\nrawat R-1\nkerahkan R-1\nhapus T-1\nhapus T-1\nselesai\n", "T-1 terdaftar\nJenis kapal tidak dikenal\nT-1 sudah ada\nR-1 terdaftar\nT-1 bergerak di darat\nT-1 bergerak di darat\nT-1 belum siap (50)\nR-1 belum siap (69)\nR-1 dirawat\nR-1 memindai langit\nT-1 dibongkar\nT-1 tidak ada\nR-1 radar 95\nSisa: 1\nR-1 dibongkar"),
    ("duel-petarung", "kesatria Andi 20 6\npenyihir Budi 15 4\n5\n", "R1 Andi -> Budi: 6, sisa 9\nR1 Budi -> Andi: 4, sisa 16\nR2 Andi -> Budi: 6, sisa 3\nR2 Budi -> Andi: 8, sisa 8\nR3 Andi -> Budi: 6, sisa 0\nPemenang: Andi"),
    ("saring-kata", "5\nkapal kuda sapi kereta bus\n4\npanjang 4\nawalan k\nmemuat a\nmemuat x\n", "panjang>=4: kapal kuda sapi kereta\nawalan=k: kapal kuda kereta\nmemuat=a: kapal kuda kereta\nmemuat=x: (kosong)"),
    ("rekening-abstrak", "3\ntabungan R1 200000\ngiro R2 100000\ndeposito R3 1000000\n6\ntarik R1 160000\ntarik R1 150000\ntarik R2 300000\ntarik R3 10000\nsetor R9 50000\nbulan\n", "R1 tarik 160000: ditolak\nR1 tarik 150000: saldo 50000\nR2 tarik 300000: saldo -200000\nR3 tarik 10000: ditolak\nR9 tidak ada\nR1 akhir bulan: saldo 45500\nR2 akhir bulan: saldo -215000\nR3 akhir bulan: saldo 1020000\nTotal saldo: 850500"),
    ("aset-tiga-tingkat", "4\ntank T-1 80 3\ntruk T-2 60 2\njet J-3 50\nheli H-4 600\n", "T-1 tank: 75\nT-2 truk: 60\nJ-3 jet: 75\nH-4 helikopter: 0\nRata-rata: 52\nPaling siap: T-1"),
    ("pintu-putar", "7\ndorong koin koin dorong tendang koin perbaiki\n", "dorong: tetap Terkunci\nkoin: Terbuka\nkoin: tetap Terbuka\ndorong: Terkunci\ntendang: Rusak\nkoin: tetap Rusak\nperbaiki: Terkunci\nLewat: 1\nAkhir: Terkunci"),
    ("mesin-instruksi", "6\nisi a 3\nisi b 5\ntambah c b\ncetak c\nkurang a 1\nlompat a 3\n", "5\n10\n15\na=0 b=5 c=15 d=0"),
    ("mesin-instruksi", "2\nisi a 1\nlompat a 2\n", "Batas langkah\na=1 b=0 c=0 d=0"),
    ("gaji-berjenjang", "5\nmanajer Andi 8000000 -\nstaf Budi 4000000 Andi\nmanajer Citra 6000000 Andi\nprogrammer Dewi 40 Citra\ndesainer Eko 50 -\n", "Andi (manajer): 9040000\n--Budi (staf): 4000000\n--Citra (manajer): 6400000\n----Dewi (programmer): 4000000\nEko (desainer): 4000000\nTotal: 27440000"),
    ("pertempuran-regu", "2 2 3\ninfanteri Alfa 20 5\nartileri Bravo 10 6\npenembak Elang 12 4\ninfanteri Garuda 8 3\n", "R1 Alfa -> Elang: 5, sisa 7\nR1 Elang -> Bravo: 4, sisa 6\nR1 Garuda -> Alfa: 3, sisa 17\nR2 Alfa -> Elang: 5, sisa 2\nR2 Elang -> Bravo: 4, sisa 2\nR2 Garuda -> Alfa: 3, sisa 14\nR3 Alfa -> Elang: 5, sisa 0\nElang gugur\nR3 Bravo -> Garuda: 12, sisa 0\nGaruda gugur\nPemenang: A"),
    ("sewa-kendaraan", "3\nmobil K1\nmotor K2\nbus K3 30\nsewa K1 2\nsewa K1 3\nsewa K2 1\ndaftar\nkembali K1 4\nkembali K2 9\nkembali K2 1\nsewa K9 1\nsewa K3 2\nselesai\n", "K1 disewa 2 hari\nK1 sedang disewa\nK2 disewa 1 hari\nK3 bus 800000\nK1 kembali: 1400000\nK2 kembali: 775000\nK2 tidak sedang disewa\nK9 tidak ada\nK3 disewa 2 hari\nPendapatan: 2175000\nMasih disewa: 1"),
]
