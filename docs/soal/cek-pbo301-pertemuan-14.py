"""Perhitungan terpisah untuk PBO301 pertemuan 14, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural — dict, list,
tuple, fungsi biasa — tanpa class dan tanpa exception: setiap "galat" di soal
ditulis sebagai percabangan yang menghasilkan teks pesannya, dan setiap
pemulihan (penjaga, salin-lalu-tukar, transaksi) ditulis sebagai "periksa dulu,
baru ubah" atau "kerjakan pada salinan". Akibat aturan bahasa (urutan blok
catch, urutan destruktor saat pelepasan tumpukan, konstruktor yang gagal)
ditulis langsung dari aturannya.
CONTOH memuat setiap contoh yang dikutip di pernyataan soal.
"""
import re


def _baris(m):
    return [b for b in m.split("\n") if b != ""]


def _potong(a, b):
    """Pembagian bulat yang dipotong ke arah nol."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def _stoi(teks):
    """('ok', nilai), ('bukan', None) atau ('luar', None), menurut aturan stoi."""
    cocok = re.match(r"[+-]?[0-9]+", teks)
    if not cocok:
        return "bukan", None
    nilai = int(cocok.group(0))
    if nilai < -2 ** 31 or nilai > 2 ** 31 - 1:
        return "luar", None
    return "ok", nilai


def _bagi_aman(m):
    a, b = (int(x) for x in m.split())
    return ("Galat: pembagi nol" if b == 0 else f"Hasil: {a // b}") + "\nSelesai"


def _indeks(m):
    b = _baris(m)
    n, data, k = int(b[0]), b[1].split(), int(b[2])
    return f"Nilai: {data[k]}" if 0 <= k < n else f"Galat: indeks {k} di luar 0..{n - 1}"


def _ubah(m):
    status, nilai = _stoi(m.strip())
    return {"ok": f"Angka: {nilai}", "bukan": "Bukan angka", "luar": "Di luar jangkauan"}[status]


def _urutan(m):
    label = ["aman", "out_of_range", "logic_error", "exception", "tak dikenal", "logic_error"]
    return "\n".join(f"{k}: {label[int(k)]}" for k in _baris(m)[1].split())


def _umur(m):
    u = int(m)
    if u < 0:
        return "Ditolak: umur negatif"
    return "Ditolak: umur terlalu besar" if u > 150 else f"Umur {u} diterima"


def _stok(m):
    stok, minta = (int(x) for x in m.split())
    return "Galat: stok tidak cukup" if minta > stok else f"Sisa: {stok - minta}"


def _nilai(m):
    n = int(m)
    return f"Nilai {n} sah" if 0 <= n <= 100 else f"Galat: nilai di luar 0..100 ({n})"


def _pintu(m):
    orang = int(m)
    tengah = ["Pintu ditutup", "Galat: ruang penuh"] if orang > 5 else [f"{orang} orang masuk", "Pintu ditutup"]
    return "\n".join(["Pintu dibuka"] + tengah + ["Selesai"])


def _toko(m):
    b = _baris(m)
    jm = int(b[0])
    stok = {x.split()[0]: int(x.split()[1]) for x in b[1:1 + jm]}
    keluar, ok = [], 0
    for x in b[2 + jm:]:
        nama, jumlah = x.split()[0], int(x.split()[1])
        if nama not in stok:
            keluar.append(f"Gagal: barang {nama} tidak ada")
        elif stok[nama] < jumlah:
            keluar.append(f"Gagal: stok {nama} kurang, tersedia {stok[nama]}")
        else:
            stok[nama] -= jumlah
            ok += 1
            keluar.append(f"{nama} terjual {jumlah}")
    return "\n".join(keluar + [f"Berhasil: {ok}, gagal: {len(keluar) - ok}"])


def _rentang(m):
    b = _baris(m)
    bawah, atas = (int(x) for x in b[0].split())
    keluar, tolak = [], []
    for x in (int(x) for x in b[2].split()):
        if bawah <= x <= atas:
            keluar.append(f"{x} diterima")
        else:
            keluar.append(f"Galat: nilai {x} di luar {bawah}..{atas}")
            tolak.append(x)
    return "\n".join(keluar + [f"Ditolak: {len(tolak)}, jumlahnya {sum(tolak)}"])


def _ulang(m):
    keluar = []
    for x in (int(x) for x in _baris(m)[1].split()):
        if x < 0:
            keluar += [f"catat: {x} bermasalah", "main: invalid_argument negatif"]
        elif x > 100:
            keluar += [f"catat: {x} bermasalah", "main: out_of_range terlalu besar"]
        else:
            keluar += [f"catat: {x} baik", f"main: {x} diterima"]
    return "\n".join(keluar)


def _konfigurasi(m):
    keluar, sah = [], 0
    data = [x.split() for x in _baris(m)[1:]]
    for kunci, teks in data:
        status, nilai = _stoi(teks)
        if status == "ok":
            sah += 1
            keluar.append(f"{kunci} = {nilai}")
        else:
            keluar.append(f"Galat: kunci {kunci}: " + ("bukan angka" if status == "bukan" else "di luar jangkauan"))
    return "\n".join(keluar + [f"Sah: {sah} dari {len(data)}"])


def _mesin(m):
    keluar = []
    for nama, daya in (x.split() for x in _baris(m)[1:]):
        keluar += ["+rangka", "+motor"]
        if int(daya) <= 0:
            keluar += ["-motor", "-rangka", f"Gagal {nama}: daya harus positif"]
        else:
            keluar += [f"+Mesin {nama}", f"{nama} bekerja", f"-Mesin {nama}", "-motor", "-rangka"]
    return "\n".join(keluar)


def _lepas(m):
    keluar = []
    for k in (int(x) for x in _baris(m)[1].split()):
        if k == 0:
            keluar += ["+a", "+b", "+c", "c selesai", "-c", "b selesai", "-b", "a selesai", "-a", "tuntas"]
        else:
            masuk = "abc"[:k]
            keluar += ["+" + x for x in masuk] + ["-" + x for x in reversed(masuk)]
            keluar.append(f"Tertangkap: gagal di {masuk[-1]}")
    return "\n".join(keluar)


def _pemulih(m):
    b = _baris(m)
    saldo, keluar = int(b[0]), []
    for tambah, kali in ([int(y) for y in x.split()] for x in b[2:]):
        if saldo + tambah < 0:
            keluar.append(f"Batal: saldo negatif, saldo {saldo}")
        elif (saldo + tambah) * kali > 1000:
            keluar.append(f"Batal: melebihi 1000, saldo {saldo}")
        else:
            saldo = (saldo + tambah) * kali
            keluar.append(f"Saldo: {saldo}")
    return "\n".join(keluar + [f"Akhir: {saldo}"])


def _tanggal(m):
    keluar, sah = [], 0
    data = [[int(y) for y in x.split()] for x in _baris(m)[1:]]
    for h, b, t in data:
        kabisat = t % 400 == 0 or (t % 4 == 0 and t % 100 != 0)
        if not 1 <= b <= 12:
            keluar.append(f"Galat: bulan {b} tidak sah")
            continue
        panjang = 31 if b in (1, 3, 5, 7, 8, 10, 12) else 30 if b != 2 else 29 if kabisat else 28
        if not 1 <= h <= panjang:
            keluar.append(f"Galat: hari {h} tidak sah")
        else:
            sah += 1
            keluar.append(f"{h}-{b}-{t} sah")
    return "\n".join(keluar + [f"Sah: {sah} dari {len(data)}"])


def _rekening(m):
    b = _baris(m)
    saldo, keluar, tolak = int(b[0]), [], 0
    for p, j in ((x.split()[0], int(x.split()[1])) for x in b[2:]):
        if j <= 0:
            keluar.append("Ditolak: jumlah harus positif")
            tolak += 1
        elif p == "tarik" and j > saldo:
            keluar.append(f"Ditolak: saldo kurang {j - saldo}")
            tolak += 1
        else:
            saldo += j if p == "setor" else -j
            keluar.append(f"Saldo: {saldo}")
    return "\n".join(keluar + [f"Akhir: {saldo}, ditolak {tolak}"])


def _tumpukan(m):
    b = _baris(m)
    kap, isi, keluar, galat = int(b[0]), [], [], 0
    for kata in (x.split() for x in b[2:]):
        if kata[0] == "push" and len(isi) < kap:
            isi.append(kata[1])
            keluar.append(f"push {kata[1]}")
        elif kata[0] == "push":
            keluar.append("Galat: tumpukan penuh")
            galat += 1
        elif not isi:
            keluar.append("Galat: tumpukan kosong")
            galat += 1
        elif kata[0] == "pop":
            keluar.append(f"pop {isi.pop()}")
        else:
            keluar.append(f"puncak {isi[-1]}")
    return "\n".join(keluar + ["Isi: " + (" ".join(isi) if isi else "kosong"), f"Banyak galat: {galat}"])


def _sisip(m):
    isi, keluar = [], []
    for j, x in enumerate(_baris(m)[1:], 1):
        baru = [int(y) for y in x.split()[1:]]
        sebab = None
        for k, v in enumerate(baru):
            if v < 0:
                sebab = f"nilai {v} negatif"
            elif v in isi or v in baru[:k]:
                sebab = f"nilai {v} ganda"
            if sebab:
                break
        if sebab:
            keluar.append(f"Kelompok {j}: batal, {sebab}")
        else:
            isi += baru
            keluar.append(f"Kelompok {j}: masuk {len(baru)}")
    return "\n".join(keluar + ["Isi: " + (" ".join(str(v) for v in isi) if isi else "kosong")])


def _pabrik(m):
    keluar, gagal, banyak, total = [], [], 0, 0
    for nomor, x in enumerate(_baris(m)[1:], 1):
        kata = x.split()
        sebab = None
        if kata[0] == "persegi":
            s = int(kata[1])
            sebab = "sisi harus positif" if s <= 0 else None
            luas = s * s
        elif kata[0] == "panjang":
            p, l = int(kata[1]), int(kata[2])
            sebab = "ukuran harus positif" if p <= 0 or l <= 0 else None
            luas = p * l
        else:
            sebab = f"jenis {kata[0]} tidak dikenal"
        if sebab:
            keluar.append(f"Galat baris {nomor}: {sebab}")
            gagal.append(str(nomor))
        else:
            banyak += 1
            total += luas
    return "\n".join(keluar + [f"Bentuk: {banyak}, total luas: {total}", "Baris gagal: " + (" ".join(gagal) if gagal else "tidak ada")])


def _catatan(m):
    b = _baris(m)
    data = [int(x) for x in b[1].split()]
    hitung = {"out_of_range": 0, "invalid_argument": 0, "runtime_error": 0}
    keluar = []
    for x in b[3:]:
        kata = x.split()
        galat, hasil = None, None
        if kata[0] == "ambil":
            k = int(kata[1])
            if 0 <= k < len(data):
                hasil = data[k]
            else:
                galat = "out_of_range"
        elif kata[0] == "bagi":
            if int(kata[2]) == 0:
                galat = "runtime_error"
            else:
                hasil = int(kata[1]) // int(kata[2])
        else:
            status, nilai = _stoi(kata[-1])
            if status != "ok":
                galat = "invalid_argument" if status == "bukan" else "out_of_range"
            elif kata[0] == "ubah":
                hasil = nilai
            elif 0 <= int(kata[1]) < len(data):
                data[int(kata[1])] = nilai
                hasil = "ok"
            else:
                galat = "out_of_range"
        if galat:
            hitung[galat] += 1
        keluar.append(f"{x}: " + (f"gagal ({galat})" if galat else str(hasil)))
    keluar.append(", ".join(f"{k}: {v}" for k, v in hitung.items()))
    return "\n".join(keluar + ["Data: " + " ".join(str(v) for v in data)])


def _pemegang(m):
    keluar = []
    for j, x in enumerate(_baris(m)[1:], 1):
        kata = x.split()[1:]
        pasangan = list(zip(kata[0::2], kata[1::2]))
        keluar.append(f"Sesi {j}")
        rusak = [k for k, (_, s) in enumerate(pasangan) if s == "rusak"]
        dapat = [n for n, _ in (pasangan[:rusak[0]] if rusak else pasangan)]
        keluar += ["+" + n for n in dapat]
        if not rusak:
            keluar.append(f"bekerja dengan {len(dapat)} sumber")
        keluar += ["-" + n for n in reversed(dapat)]
        keluar.append(f"Sesi {j} gagal: sumber {pasangan[rusak[0]][0]} rusak" if rusak else f"Sesi {j} berhasil")
    return "\n".join(keluar)


def _transfer(m):
    b = _baris(m)
    batas, jm = int(b[0]), int(b[1])
    saldo = {x.split()[0]: int(x.split()[1]) for x in b[2:2 + jm]}
    keluar = []
    for dari, ke, j in ((x.split()[0], x.split()[1], int(x.split()[2])) for x in b[3 + jm:]):
        if dari not in saldo:
            hasil = f"gagal, rekening {dari} tidak ada"
        elif saldo[dari] < j:
            hasil = f"gagal, saldo {dari} kurang"
        elif ke not in saldo:
            hasil = f"gagal, rekening {ke} tidak ada"
        elif saldo[ke] + j > batas:
            hasil = f"gagal, saldo {ke} melebihi batas"
        else:
            saldo[dari] -= j
            saldo[ke] += j
            hasil = "berhasil"
        keluar.append(f"{dari} -> {ke} {j}: {hasil}")
    return "\n".join(keluar + [f"{n} {s}" for n, s in sorted(saldo.items())] + [f"Total: {sum(saldo.values())}"])


def _salin_tukar(m):
    b = _baris(m)
    kuota = int(b[0])
    larik = {"A": [], "B": [], "C": []}
    keluar = []
    for kata in (x.split() for x in b[2:]):
        x = kata[1]
        sisa = kuota - sum(len(v) for v in larik.values())
        baru = [] if kata[0] == "kosongkan" else [int(kata[3])] * int(kata[2]) if kata[0] == "isi" else list(larik[kata[2]])
        if len(baru) > sisa:
            keluar.append(f"Gagal: kuota kurang {len(baru) - sisa}")
            continue
        larik[x] = baru
        keluar.append(f"{x}: {len(baru)} elemen, sisa kuota {kuota - sum(len(v) for v in larik.values())}")
    for n in "ABC":
        keluar.append(f"{n}: " + (" ".join(str(v) for v in larik[n]) if larik[n] else "kosong"))
    return "\n".join(keluar + [f"Kuota kembali: {kuota}"])


def _inventaris(m):
    stok, peran, keluar = {}, "tamu", []
    hitung = {"E1": 0, "E2": 0, "E3": 0}
    kekurangan = 0
    for kata in (x.split() for x in _baris(m)[1:]):
        p, nama = kata[0], kata[1]
        if p == "masuk":
            peran = nama
            keluar.append(f"Peran: {nama}")
            continue
        boleh = {"tambah": peran == "admin", "ambil": peran != "tamu", "lihat": True}[p]
        if not boleh:
            kode, pesan = "E3", f"peran {peran} tidak boleh {p}"
        elif p != "tambah" and nama not in stok:
            kode, pesan = "E1", f"barang {nama} tidak ada"
        elif p == "ambil" and stok[nama] < int(kata[2]):
            kurang = int(kata[2]) - stok[nama]
            kekurangan += kurang
            kode, pesan = "E2", f"stok {nama} kurang {kurang}"
        else:
            if p == "tambah":
                stok[nama] = stok.get(nama, 0) + int(kata[2])
            elif p == "ambil":
                stok[nama] -= int(kata[2])
            keluar.append(f"{nama}: {stok[nama]}")
            continue
        hitung[kode] += 1
        keluar.append(f"[{kode}] {pesan}")
    keluar.append(", ".join(f"{k}: {v}" for k, v in hitung.items()))
    keluar.append(f"Kekurangan total: {kekurangan}")
    return "\n".join(keluar + [f"{n} {s}" for n, s in sorted(stok.items())])


def _pesanan(m):
    b = _baris(m)
    jm = int(b[0])
    stok = {x.split()[0]: int(x.split()[1]) for x in b[1:1 + jm]}
    keluar = []
    for j, x in enumerate(b[2 + jm:], 1):
        kata = x.split()[1:]
        butir = [(kata[k], int(kata[k + 1])) for k in range(0, len(kata), 2)]
        sementara = dict(stok)
        diambil, sebab = [], None
        for nama, banyak in butir:
            if nama not in sementara:
                sebab = f"barang {nama} tidak ada"
            elif sementara[nama] < banyak:
                sebab = f"stok {nama} kurang"
            if sebab:
                break
            sementara[nama] -= banyak
            diambil.append((nama, banyak))
            keluar.append(f"ambil {nama} {banyak}")
        if sebab:
            keluar += [f"kembali {n} {k}" for n, k in reversed(diambil)]
            keluar.append(f"Pesanan {j}: batal, {sebab}")
        else:
            stok = sementara
            keluar.append(f"Pesanan {j}: berhasil")
    return "\n".join(keluar + [f"{n} {s}" for n, s in sorted(stok.items())])


def _satu_rentang(t):
    """(durasi, None, None) atau (None, 'format' / 'nilai', pesan)."""
    for k in range(11):
        angka = k not in (2, 5, 8)
        harus = None if angka else ":-:"[(k - 2) // 3]
        if k >= len(t) or (angka and not ("0" <= t[k] <= "9")) or (not angka and t[k] != harus):
            return None, "format", f"format salah di kolom {k + 1}"
    if len(t) > 11:
        return None, "format", "format salah di kolom 12"
    for awal in (0, 6):
        if int(t[awal:awal + 2]) > 23:
            return None, "nilai", f"jam {t[awal:awal + 2]} tidak sah"
        if int(t[awal + 3:awal + 5]) > 59:
            return None, "nilai", f"menit {t[awal + 3:awal + 5]} tidak sah"
    durasi = int(t[6:8]) * 60 + int(t[9:11]) - int(t[0:2]) * 60 - int(t[3:5])
    if durasi <= 0:
        return None, "nilai", "akhir tidak setelah awal"
    return durasi, None, None


def _urai_waktu(m):
    keluar, total = [], 0
    hitung = {"format": 0, "nilai": 0}
    for t in _baris(m)[1:]:
        durasi, jenis, pesan = _satu_rentang(t)
        if jenis:
            hitung[jenis] += 1
            keluar.append(f"{t}: {pesan}")
        else:
            total += durasi
            keluar.append(f"{t}: {durasi} menit")
    return "\n".join(keluar + [f"Total: {total} menit, galat format: {hitung['format']}, galat nilai: {hitung['nilai']}"])


def _coba_rentang(jadwal, mulai, selesai):
    """Pesan galat, atau None bila rentang boleh masuk."""
    if mulai >= selesai:
        return f"rentang {mulai}-{selesai} tidak sah"
    for a, z in sorted(jadwal):
        if mulai < z and a < selesai:
            return f"{mulai}-{selesai} bentrok dengan {a}-{z}"
    return None


def _jaminan(m):
    jadwal, keluar = [], []
    for j, x in enumerate(_baris(m)[1:], 1):
        kata = x.split()
        mode = kata[0]
        angka = [int(v) for v in kata[2:]]
        kerja = list(jadwal)
        galat = None
        for k in range(0, len(angka), 2):
            galat = _coba_rentang(kerja, angka[k], angka[k + 1])
            if galat:
                break
            kerja.append((angka[k], angka[k + 1]))
        if galat is None or mode == "longgar":
            jadwal = kerja
        keluar.append(f"Kelompok {j} ({mode}): " + (f"gagal, {galat}" if galat else f"masuk {len(angka) // 2}"))
        keluar.append("Jadwal: " + (" ".join(f"{a}-{z}" for a, z in sorted(jadwal)) if jadwal else "kosong"))
    return "\n".join(keluar)


def _bank_satu(saldo, kata):
    """Menjalankan satu perintah pada dict saldo; mengembalikan (kode, pesan) atau None."""
    jenis, a = kata[0], kata[1]
    jumlah = int(kata[-1])
    if jenis == "buka":
        if a in saldo:
            return 2, f"rekening {a} sudah ada"
        saldo[a] = jumlah
        return None
    if a not in saldo:
        return 1, f"rekening {a} tidak ada"
    if jenis == "setor":
        saldo[a] += jumlah
        return None
    if saldo[a] < jumlah:
        return 3, f"saldo {a} kurang {jumlah - saldo[a]}"
    if jenis == "transfer":
        if kata[2] not in saldo:
            return 1, f"rekening {kata[2]} tidak ada"
        saldo[kata[2]] += jumlah
    saldo[a] -= jumlah
    return None


def _bank(m):
    b = [x.split() for x in _baris(m)[1:]]
    saldo, keluar = {}, []
    hitung = {1: 0, 2: 0, 3: 0}
    k = 0
    while k < len(b):
        if b[k][0] != "paket":
            galat = _bank_satu(saldo, b[k])
            keluar.append(f"Gagal [E{galat[0]}]: {galat[1]}" if galat else "Berhasil")
            k += 1
        else:
            isi = b[k + 1:k + 1 + int(b[k][1])]
            k += 1 + len(isi)
            coba = dict(saldo)
            galat = None
            for nomor, kata in enumerate(isi, 1):
                galat = _bank_satu(coba, kata)
                if galat:
                    keluar.append(f"Paket: batal di perintah {nomor} [E{galat[0]}]: {galat[1]}")
                    break
            if not galat:
                saldo = coba
                keluar.append(f"Paket: berhasil ({len(isi)} perintah)")
        if galat:
            hitung[galat[0]] += 1
    keluar += [f"{n} {s}" for n, s in sorted(saldo.items())]
    return "\n".join(keluar + [f"Total: {sum(saldo.values())}", ", ".join(f"E{k}: {v}" for k, v in hitung.items())])


def _pohon(t):
    """Mengurai t menjadi pohon tuple; mengembalikan (pohon, None) atau (None, (kolom, pesan))."""
    pos = [0]
    galat = []

    def salah():
        if not galat:
            galat.append((pos[0] + 1, "ekspresi terputus" if pos[0] >= len(t) else "karakter tak terduga"))

    def ada(pilihan):
        return not galat and pos[0] < len(t) and t[pos[0]] in pilihan

    def faktor():
        if ada("("):
            pos[0] += 1
            dalam = tingkat(0)
            if not ada(")"):
                salah()
            pos[0] += 1
            return dalam
        if not ada("0123456789"):
            salah()
            return None
        awal = pos[0]
        while ada("0123456789"):
            pos[0] += 1
        return int(t[awal:pos[0]])

    def tingkat(k):
        bawah = faktor if k == 1 else (lambda: tingkat(1))
        kiri = bawah()
        while ada("*/" if k == 1 else "+-"):
            op, kolom = t[pos[0]], pos[0] + 1
            pos[0] += 1
            kiri = (op, kolom, kiri, bawah())
        return kiri

    akar = tingkat(0)
    if not galat and pos[0] < len(t):
        salah()
    return (None, galat[0]) if galat else (akar, None)


def _hitung(p):
    """(nilai, None) atau (None, kolom pembagian dengan nol)."""
    if not isinstance(p, tuple):
        return p, None
    a, galat = _hitung(p[2])
    if galat:
        return None, galat
    b, galat = _hitung(p[3])
    if galat:
        return None, galat
    if p[0] == "/":
        return (None, p[1]) if b == 0 else (_potong(a, b), None)
    return {"+": a + b, "-": a - b, "*": a * b}[p[0]], None


def _evaluator(m):
    keluar = []
    hitung = [0, 0, 0]
    for t in _baris(m)[1:]:
        pohon, galat = _pohon(t)
        if galat:
            hitung[1] += 1
            keluar.append(f"Galat sintaks di kolom {galat[0]}: {galat[1]}")
            continue
        nilai, kolom = _hitung(pohon)
        if kolom:
            hitung[2] += 1
            keluar.append(f"Galat hitung di kolom {kolom}: pembagian dengan nol")
        else:
            hitung[0] += 1
            keluar.append(str(nilai))
    return "\n".join(keluar + [f"Benar: {hitung[0]}, galat sintaks: {hitung[1]}, galat hitung: {hitung[2]}"])


def _instruksi(tumpukan, kata):
    """Tumpukan baru (list) atau teks pesan galat (str); tumpukan lama tidak diubah."""
    nama = kata[0]
    if nama == "push":
        return tumpukan + [int(kata[1])]
    perlu = {"pop": 1, "tukar": 2, "tambah": 2, "kurang": 2, "kali": 2, "bagi": 2}
    if nama not in perlu:
        return f"instruksi {nama} tidak dikenal"
    if len(tumpukan) < perlu[nama]:
        return "operan kurang"
    if nama == "pop":
        return tumpukan[:-1]
    a, b = tumpukan[-2], tumpukan[-1]
    if nama == "tukar":
        return tumpukan[:-2] + [b, a]
    if nama == "bagi" and b == 0:
        return "pembagian dengan nol"
    hasil = {"tambah": a + b, "kurang": a - b, "kali": a * b}[nama] if nama != "bagi" else _potong(a, b)
    return tumpukan[:-2] + [hasil]


def _mesin_tumpukan(m):
    prog = [x.split() for x in _baris(m)[1:]]
    tumpukan, potret, keluar, pulih = [], None, [], 0
    k = 0
    while k < len(prog):
        nama = prog[k][0]
        if nama == "mulai":
            potret = list(tumpukan)
        elif nama == "sahkan":
            potret = None
        else:
            hasil = _instruksi(tumpukan, prog[k])
            if not isinstance(hasil, str):
                tumpukan = hasil
            elif potret is None:
                keluar.append(f"Galat baris {k + 1}: {hasil}")
                break
            else:
                keluar.append(f"Pulih baris {k + 1}: {hasil}")
                pulih += 1
                tumpukan, potret = potret, None
                k = next(j for j in range(k, len(prog)) if prog[j][0] == "sahkan")
        k += 1
    keluar.append("Tumpukan: " + (" ".join(str(v) for v in tumpukan) if tumpukan else "kosong"))
    return "\n".join(keluar + [f"Dipulihkan: {pulih}"])


def _galat_pinjam(batas, anggota, buku, nama, kode):
    if nama not in anggota:
        return "anggota", f"anggota {nama} tidak terdaftar"
    if kode not in buku:
        return "buku", f"buku {kode} tidak ada"
    if buku[kode] is not None:
        return "buku", f"buku {kode} sedang dipinjam {buku[kode]}"
    if sum(1 for v in buku.values() if v == nama) >= batas:
        return "anggota", f"anggota {nama} sudah meminjam {batas} buku"
    return None


def _galat_kembali(anggota, buku, nama, kode):
    if nama not in anggota:
        return "anggota", f"anggota {nama} tidak terdaftar"
    if kode not in buku:
        return "buku", f"buku {kode} tidak ada"
    if buku[kode] != nama:
        return "buku", f"buku {kode} tidak dipinjam {nama}"
    return None


def _pustaka(m):
    b = _baris(m)
    batas = int(b[0])
    anggota = b[1].split()[1:]
    buku = {k: None for k in b[2].split()[1:]}
    keluar = []
    hitung = {"anggota": 0, "buku": 0, "lain": 0}
    for kata in (x.split() for x in b[4:]):
        p = kata[0]
        if p == "pinjam":
            galat = _galat_pinjam(batas, anggota, buku, kata[1], kata[2])
            if not galat:
                buku[kata[2]] = kata[1]
                pesan = f"{kata[1]} meminjam {kata[2]}"
        elif p == "kembali":
            galat = _galat_kembali(anggota, buku, kata[1], kata[2])
            if not galat:
                buku[kata[2]] = None
                pesan = f"{kata[1]} mengembalikan {kata[2]}"
        elif p == "alih":
            dari, ke, kode = kata[1:]
            galat = _galat_kembali(anggota, buku, dari, kode)
            if not galat:
                tanpa = dict(buku)
                tanpa[kode] = None
                galat = _galat_pinjam(batas, anggota, tanpa, ke, kode)
            if not galat:
                buku[kode] = ke
                pesan = f"{kode} beralih dari {dari} ke {ke}"
        else:
            galat = ("lain", f"perintah {p} tidak dikenal")
        if galat:
            hitung[galat[0]] += 1
            keluar.append(f"[{galat[0]}] {galat[1]}")
        else:
            keluar.append(pesan)
    keluar += [f"{k}: {v if v else 'tersedia'}" for k, v in sorted(buku.items())]
    return "\n".join(keluar + [f"Galat anggota: {hitung['anggota']}, buku: {hitung['buku']}, lain: {hitung['lain']}"])


JAWAB = {
    "bagi-aman": _bagi_aman,
    "indeks-at": _indeks,
    "ubah-angka": _ubah,
    "urutan-catch": _urutan,
    "umur-valid": _umur,
    "galat-stok": _stok,
    "galat-nilai": _nilai,
    "penjaga-pintu": _pintu,
    "galat-toko": _toko,
    "galat-rentang": _rentang,
    "lempar-ulang": _ulang,
    "galat-konfigurasi": _konfigurasi,
    "konstruktor-gagal": _mesin,
    "pelepasan-tumpukan": _lepas,
    "penjaga-pemulih": _pemulih,
    "tanggal-sah": _tanggal,
    "galat-rekening": _rekening,
    "tumpukan-aman": _tumpukan,
    "sisip-serentak": _sisip,
    "pabrik-bentuk": _pabrik,
    "catatan-galat": _catatan,
    "pemegang-sumber": _pemegang,
    "transfer-rekening": _transfer,
    "salin-tukar": _salin_tukar,
    "inventaris-gudang": _inventaris,
    "pesanan-atomik": _pesanan,
    "urai-rentang-waktu": _urai_waktu,
    "dua-jaminan": _jaminan,
    "bank-paket-transaksi": _bank,
    "evaluator-ekspresi": _evaluator,
    "mesin-tumpukan": _mesin_tumpukan,
    "perpustakaan-bertingkat": _pustaka,
}

CONTOH = [
    ("bagi-aman", "17 5\n", "Hasil: 3\nSelesai"), ("bagi-aman", "8 0\n", "Galat: pembagi nol\nSelesai"),
    ("indeks-at", "3\n10 20 30\n1\n", "Nilai: 20"), ("indeks-at", "3\n10 20 30\n3\n", "Galat: indeks 3 di luar 0..2"),
    ("indeks-at", "3\n10 20 30\n-1\n", "Galat: indeks -1 di luar 0..2"),
    ("ubah-angka", "0042\n", "Angka: 42"), ("ubah-angka", "lima\n", "Bukan angka"), ("ubah-angka", "123456789012\n", "Di luar jangkauan"),
    ("urutan-catch", "6\n0 1 2 3 4 5\n", "0: aman\n1: out_of_range\n2: logic_error\n3: exception\n4: tak dikenal\n5: logic_error"),
    ("umur-valid", "20\n", "Umur 20 diterima"), ("umur-valid", "-3\n", "Ditolak: umur negatif"), ("umur-valid", "200\n", "Ditolak: umur terlalu besar"),
    ("galat-stok", "10 4\n", "Sisa: 6"), ("galat-stok", "10 11\n", "Galat: stok tidak cukup"),
    ("galat-nilai", "80\n", "Nilai 80 sah"), ("galat-nilai", "-5\n", "Galat: nilai di luar 0..100 (-5)"),
    ("penjaga-pintu", "3\n", "Pintu dibuka\n3 orang masuk\nPintu ditutup\nSelesai"),
    ("penjaga-pintu", "8\n", "Pintu dibuka\nPintu ditutup\nGalat: ruang penuh\nSelesai"),
    ("galat-toko", "2\npaku 10\nlem 2\n5\npaku 4\nlem 3\ncat 1\npaku 6\npaku 1\n",
     "paku terjual 4\nGagal: stok lem kurang, tersedia 2\nGagal: barang cat tidak ada\npaku terjual 6\nGagal: stok paku kurang, tersedia 0\nBerhasil: 2, gagal: 3"),
    ("galat-rentang", "1 10\n4\n5 15 0 10\n", "5 diterima\nGalat: nilai 15 di luar 1..10\nGalat: nilai 0 di luar 1..10\n10 diterima\nDitolak: 2, jumlahnya 15"),
    ("lempar-ulang", "3\n5 -2 150\n", "catat: 5 baik\nmain: 5 diterima\ncatat: -2 bermasalah\nmain: invalid_argument negatif\ncatat: 150 bermasalah\nmain: out_of_range terlalu besar"),
    ("galat-konfigurasi", "3\nport 8080\nbatas banyak\nukuran 99999999999\n", "port = 8080\nGalat: kunci batas: bukan angka\nGalat: kunci ukuran: di luar jangkauan\nSah: 1 dari 3"),
    ("konstruktor-gagal", "2\nBor 5\nPompa 0\n", "+rangka\n+motor\n+Mesin Bor\nBor bekerja\n-Mesin Bor\n-motor\n-rangka\n+rangka\n+motor\n-motor\n-rangka\nGagal Pompa: daya harus positif"),
    ("pelepasan-tumpukan", "2\n0 2\n", "+a\n+b\n+c\nc selesai\n-c\nb selesai\n-b\na selesai\n-a\ntuntas\n+a\n+b\n-b\n-a\nTertangkap: gagal di b"),
    ("penjaga-pemulih", "100\n4\n50 2\n-400 1\n100 3\n-100 1\n", "Saldo: 300\nBatal: saldo negatif, saldo 300\nBatal: melebihi 1000, saldo 300\nSaldo: 200\nAkhir: 200"),
    ("tanggal-sah", "3\n29 2 2024\n29 2 2023\n10 13 2020\n", "29-2-2024 sah\nGalat: hari 29 tidak sah\nGalat: bulan 13 tidak sah\nSah: 1 dari 3"),
    ("galat-rekening", "100\n5\nsetor 50\ntarik 200\nsetor 0\ntarik 150\ntarik -5\n", "Saldo: 150\nDitolak: saldo kurang 50\nDitolak: jumlah harus positif\nSaldo: 0\nDitolak: jumlah harus positif\nAkhir: 0, ditolak 3"),
    ("tumpukan-aman", "2\n6\npop\npush 5\npush 7\npush 9\npuncak\npop\n", "Galat: tumpukan kosong\npush 5\npush 7\nGalat: tumpukan penuh\npuncak 7\npop 7\nIsi: 5\nBanyak galat: 2"),
    ("sisip-serentak", "5\n3 5 8 2\n3 9 8 1\n2 4 4\n2 7 -1\n2 9 1\n", "Kelompok 1: masuk 3\nKelompok 2: batal, nilai 8 ganda\nKelompok 3: batal, nilai 4 ganda\nKelompok 4: batal, nilai -1 negatif\nKelompok 5: masuk 2\nIsi: 5 8 2 9 1"),
    ("pabrik-bentuk", "4\npersegi 3\npanjang 2 -5\nlingkaran 7\npanjang 2 5\n", "Galat baris 2: ukuran harus positif\nGalat baris 3: jenis lingkaran tidak dikenal\nBentuk: 2, total luas: 19\nBaris gagal: 2 3"),
    ("catatan-galat", "3\n10 20 30\n6\nambil 1\nambil 3\nubah dua\nbagi 7 0\nisi 0 99999999999\nisi 2 5\n",
     "ambil 1: 20\nambil 3: gagal (out_of_range)\nubah dua: gagal (invalid_argument)\nbagi 7 0: gagal (runtime_error)\nisi 0 99999999999: gagal (out_of_range)\nisi 2 5: ok\nout_of_range: 2, invalid_argument: 1, runtime_error: 1\nData: 10 20 5"),
    ("pemegang-sumber", "2\n2 berkas baik kunci baik\n3 berkas baik soket rusak kunci baik\n", "Sesi 1\n+berkas\n+kunci\nbekerja dengan 2 sumber\n-kunci\n-berkas\nSesi 1 berhasil\nSesi 2\n+berkas\n-berkas\nSesi 2 gagal: sumber soket rusak"),
    ("transfer-rekening", "500\n3\nandi 300\nbudi 400\ncitra 100\n5\nandi citra 200\nandi budi 150\ncitra budi 150\nbudi dodi 50\neko andi 10\n",
     "andi -> citra 200: berhasil\nandi -> budi 150: gagal, saldo andi kurang\ncitra -> budi 150: gagal, saldo budi melebihi batas\nbudi -> dodi 50: gagal, rekening dodi tidak ada\neko -> andi 10: gagal, rekening eko tidak ada\nandi 100\nbudi 400\ncitra 300\nTotal: 800"),
    ("salin-tukar", "10\n6\nisi A 4 7\nsalin B A\nisi A 3 1\nkosongkan B\nisi A 3 1\nsalin C A\n",
     "A: 4 elemen, sisa kuota 6\nB: 4 elemen, sisa kuota 2\nGagal: kuota kurang 1\nB: 0 elemen, sisa kuota 6\nA: 3 elemen, sisa kuota 7\nC: 3 elemen, sisa kuota 4\nA: 1 1 1\nB: kosong\nC: 1 1 1\nKuota kembali: 10"),
    ("inventaris-gudang", "10\ntambah paku 5\nmasuk admin\ntambah paku 5\nmasuk staf\nambil paku 8\nambil baut 1\nambil paku 2\nmasuk tamu\nlihat paku\nambil paku 1\n",
     "[E3] peran tamu tidak boleh tambah\nPeran: admin\npaku: 5\nPeran: staf\n[E2] stok paku kurang 3\n[E1] barang baut tidak ada\npaku: 3\nPeran: tamu\npaku: 3\n[E3] peran tamu tidak boleh ambil\nE1: 1, E2: 1, E3: 2\nKekurangan total: 3\npaku 3"),
    ("pesanan-atomik", "2\ngula 5\nteh 3\n3\n2 gula 2 teh 1\n3 gula 1 teh 1 teh 2\n1 kopi 1\n",
     "ambil gula 2\nambil teh 1\nPesanan 1: berhasil\nambil gula 1\nambil teh 1\nkembali teh 1\nkembali gula 1\nPesanan 2: batal, stok teh kurang\nPesanan 3: batal, barang kopi tidak ada\ngula 3\nteh 2"),
    ("urai-rentang-waktu", "7\n08:30-10:15\n8:30-10:15\n08:30-10:1\n25:00-26:00\n12:60-13:00\n10:00-09:59\n08:30-10:155\n",
     "08:30-10:15: 105 menit\n8:30-10:15: format salah di kolom 2\n08:30-10:1: format salah di kolom 11\n25:00-26:00: jam 25 tidak sah\n12:60-13:00: menit 60 tidak sah\n10:00-09:59: akhir tidak setelah awal\n08:30-10:155: format salah di kolom 12\nTotal: 105 menit, galat format: 3, galat nilai: 3"),
    ("dua-jaminan", "4\nlonggar 2 8 10 13 15\nketat 2 10 12 9 11\nlonggar 2 10 12 9 11\nketat 1 16 16\n",
     "Kelompok 1 (longgar): masuk 2\nJadwal: 8-10 13-15\nKelompok 2 (ketat): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 13-15\nKelompok 3 (longgar): gagal, 9-11 bentrok dengan 8-10\nJadwal: 8-10 10-12 13-15\nKelompok 4 (ketat): gagal, rentang 16-16 tidak sah\nJadwal: 8-10 10-12 13-15"),
    ("bank-paket-transaksi", "7\nbuka andi 100\nbuka andi 50\nbuka budi 20\ntransfer budi andi 50\npaket 3\nsetor budi 100\ntransfer andi citra 30\ntarik budi 10\npaket 2\nbuka citra 0\ntransfer andi citra 30\ntarik citra 40\n",
     "Berhasil\nGagal [E2]: rekening andi sudah ada\nBerhasil\nGagal [E3]: saldo budi kurang 30\nPaket: batal di perintah 2 [E1]: rekening citra tidak ada\nPaket: berhasil (2 perintah)\nGagal [E3]: saldo citra kurang 10\nandi 70\nbudi 20\ncitra 30\nTotal: 120\nE1: 1, E2: 1, E3: 2"),
    ("evaluator-ekspresi", "7\n2+3*4\n(1-8)/2\n2+*3\n(2+3\n2+3)\n8/(4-4)\n1/0+\n",
     "14\n-3\nGalat sintaks di kolom 3: karakter tak terduga\nGalat sintaks di kolom 5: ekspresi terputus\nGalat sintaks di kolom 4: karakter tak terduga\nGalat hitung di kolom 2: pembagian dengan nol\nGalat sintaks di kolom 5: ekspresi terputus\nBenar: 2, galat sintaks: 4, galat hitung: 1"),
    ("mesin-tumpukan", "17\npush 6\npush 3\nbagi\nmulai\npush 5\npop\npop\npop\npush 1\nsahkan\npush 0\nmulai\nbagi\nsahkan\npop\nlompat\npush 9\n",
     "Pulih baris 8: operan kurang\nPulih baris 13: pembagian dengan nol\nGalat baris 16: instruksi lompat tidak dikenal\nTumpukan: 2\nDipulihkan: 2"),
    ("perpustakaan-bertingkat", "1\n2 andi budi\n3 B1 B2 B3\n11\npinjam andi B1\npinjam budi B1\npinjam andi B2\npinjam budi B2\nalih andi budi B1\nkembali budi B1\nkembali budi B2\nalih andi budi B1\npinjam citra B3\npinjam andi B9\nperpanjang andi B1\n",
     "andi meminjam B1\n[buku] buku B1 sedang dipinjam andi\n[anggota] anggota andi sudah meminjam 1 buku\nbudi meminjam B2\n[anggota] anggota budi sudah meminjam 1 buku\n[buku] buku B1 tidak dipinjam budi\nbudi mengembalikan B2\nB1 beralih dari andi ke budi\n[anggota] anggota citra tidak terdaftar\n[buku] buku B9 tidak ada\n[lain] perintah perpanjang tidak dikenal\nB1: budi\nB2: tersedia\nB3: tersedia\nGalat anggota: 3, buku: 3, lain: 1"),
]
