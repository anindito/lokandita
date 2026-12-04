"""Perhitungan terpisah untuk PBO301 pertemuan 10, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural — dict, list,
tuple, fungsi biasa — tanpa class, tanpa interface dan tanpa pemanggilan
virtual: "siapa mengimplementasikan interface apa" ditulis sebagai tabel atau
percabangan atas kata jenis, dan pertanyaan `dynamic_cast` menjadi pemeriksaan
keanggotaan di tabel itu. CONTOH memuat setiap contoh yang dikutip di
pernyataan soal.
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


SUARA = {"kucing": "meong", "anjing": "guk", "ayam": "kukuruyuk", "sapi": "moo", "kambing": "mbek"}


def _suara(m):
    jenis, n = m.split()
    return " ".join([SUARA[jenis]] * int(n))


def _luas_keliling(m):
    k = m.split()
    if k[0] == "persegi":
        s = int(k[1])
        return f"Luas: {s * s}\nKeliling: {4 * s}"
    p, l = int(k[1]), int(k[2])
    return f"Luas: {p * l}\nKeliling: {2 * (p + l)}"


def _terbang_berenang(m):
    jenis, nama = m.split()
    tabel = {"elang": ["terbang tinggi"], "ikan": ["berenang di laut"], "bebek": ["terbang rendah", "berenang di kolam"]}
    return "\n".join(f"{nama} {x}" for x in tabel[jenis])


def _tarif(m):
    jenis, km = m.split()
    km = int(km)
    ongkos = {"ojek": max(10000, 2500 * km), "taksi": 7000 + 4500 * km, "bus": 5000}[jenis]
    return f"Ongkos {km} km: {ongkos}"


def _alat(m):
    jenis, nama = m.split()
    kelas, kerja = {"senter": ("Senter", "menyala"), "radio": ("Radio", "berbunyi")}[jenis]
    return f"+{kelas} {nama}\n{nama} {kerja}\n-{kelas} {nama}"


def _aturan(m):
    nama, x = m.split()
    x = int(x)
    lolos = {"genap": x % 2 == 0, "positif": x > 0, "kecil": x < 100}[nama]
    return f"{x} {'lolos' if lolos else 'ditolak'}"


def _dua_pencatat(m):
    jenis, tugas = m.split()
    pola = "LOG: {}" if jenis == "biasa" else "*** {} ***"
    return "\n".join(pola.format(f"{kata} {tugas}") for kata in ("mulai", "selesai"))


def _daftar_bayar(m):
    keluar, total = [], 0
    for k in (b.split() for b in _baris(m)[1:]):
        bayar = int(k[2]) if k[0] == "tetap" else int(k[2]) * int(k[3])
        keluar.append(f"{k[1]}: {bayar}")
        total += bayar
    return "\n".join(keluar + [f"Total: {total}"])


def _amfibi(m):
    data = [b.split() for b in _baris(m)[1:]]
    jalan = {"mobil": "melaju di jalan raya", "amfibi": "melaju di pantai"}
    layar = {"kapal": "berlayar di laut", "amfibi": "berlayar di rawa"}
    darat = [f"{n} {jalan[j]}" for j, n in data if j in jalan]
    air = [f"{n} {layar[j]}" for j, n in data if j in layar]
    return "\n".join([f"Darat: {len(darat)}"] + darat + [f"Air: {len(air)}"] + air)


def _kemampuan(m):
    data = [b.split() for b in _baris(m)[1:]]
    bisa = {"burung": ["terbang"], "ikan": ["berenang"], "bebek": ["terbang", "berenang"], "kucing": []}
    keluar = [f"{n}: {' '.join(bisa[j]) if bisa[j] else '-'}" for j, n in data]
    terbang = sum(1 for j, _ in data if "terbang" in bisa[j])
    berenang = sum(1 for j, _ in data if "berenang" in bisa[j])
    return "\n".join(keluar + [f"Terbang: {terbang}, berenang: {berenang}"])


def _abstrak(m):
    return "\n".join(f"{n} bersuara {SUARA[j]}" for j, n in (b.split() for b in _baris(m)[1:]))


def _kasir(m):
    baris = _baris(m)
    mode = baris[0].split()[0]
    jual = [b.split() for b in baris[1:]]
    keluar = [f"[catat] jual {b} {h}" for b, h in jual] if mode == "layar" else []
    return "\n".join(keluar + [f"Total: {sum(int(h) for _, h in jual)}", f"Catatan: {len(jual)}"])


def _diskon(m):
    baris = _baris(m)
    strategi = baris[0].split()
    keluar, total = [], 0
    for h in (int(x) for x in baris[2].split()):
        if strategi[0] == "tanpa":
            potong = 0
        elif strategi[0] == "persen":
            potong = h * int(strategi[1]) // 100
        else:
            potong = min(int(strategi[1]), h)
        keluar.append(f"{h} -> {h - potong}")
        total += h - potong
    return "\n".join(keluar + [f"Total: {total}"])


def _data_prajurit(m):
    k = m.split()
    if k[0] == "prajurit":
        _, nama, pangkat, umur = k
        return f"Simpan: prajurit_{nama}.dat\nKirim: nama={nama};pangkat={pangkat};umur={umur}\nCatat: [PRAJURIT] {pangkat} {nama}"
    _, jenis, jumlah = k
    return f"Simpan: gudang_{jenis}.dat\nKirim: jenis={jenis};jumlah={jumlah}\nCatat: [GUDANG] {jumlah} {jenis}"


def _pembanding(m):
    baris = _baris(m)
    mode = baris[0].split()[0]
    data = [int(x) for x in baris[1].split()]
    if mode == "naik":
        data.sort()
    elif mode == "turun":
        data.sort(reverse=True)
    else:
        data.sort(key=lambda x: (x % 2, x))
    return " ".join(str(x) for x in data)


def _ambil_dari(isi, jenis):
    """Mengeluarkan satu nilai dari list `isi` menurut jenis wadah."""
    if jenis == "tumpukan":
        return isi.pop()
    if jenis == "antrean":
        return isi.pop(0)
    x = max(isi)
    isi.remove(x)
    return x


def _wadah(m):
    baris = _baris(m)
    jenis = baris[0].split()[0]
    isi, keluar = [], []
    for k in (b.split() for b in baris[1:]):
        if k[0] == "masuk":
            isi.append(int(k[1]))
        elif isi:
            keluar.append(str(_ambil_dari(isi, jenis)))
        else:
            keluar.append("Kosong")
    return "\n".join(keluar + [f"Sisa: {len(isi)}"])


def _pengamat(m):
    baris = _baris(m)
    k = int(baris[0])
    pengamat = [b.split() for b in baris[1:1 + k]]
    suhu = [int(x) for x in baris[2 + k].split()]
    puncak = [None] * k
    keluar = []
    for s in suhu:
        for no, p in enumerate(pengamat):
            if p[0] == "layar":
                keluar.append(f"Layar: {s}")
            elif p[0] == "alarm":
                if s > int(p[1]):
                    keluar.append(f"Alarm: {s} di atas {p[1]}")
            elif puncak[no] is None or s > puncak[no]:
                puncak[no] = s
                keluar.append(f"Puncak baru: {s}")
    return "\n".join(keluar + [f"Selesai: {len(suhu)} pengukuran"])


def _plugin(m):
    baris = _baris(m)
    teks, keluar = baris[0], []
    for k in (b.split() for b in baris[2:]):
        if k[0] == "kapital":
            teks = teks.upper()
        elif k[0] == "balik":
            teks = teks[::-1]
        elif k[0] == "ganda":
            teks = teks * 2
        else:
            teks = teks[:int(k[1])]
        keluar.append(f"{k[0]}: {teks}")
    return "\n".join(keluar + [f"Akhir: {teks}"])


def _penulis(m):
    baris = _baris(m)
    format_ = baris[0].split()[0]
    keluar = []
    for k in (b.split() for b in baris[1:]):
        kolom = ["nama", "pangkat", "umur"] if k[0] == "prajurit" else ["jenis", "jumlah"]
        nilai = k[1:]
        if format_ == "csv":
            keluar.append(",".join(nilai))
        elif format_ == "kunci":
            keluar.append(";".join(f"{a}={b}" for a, b in zip(kolom, nilai)))
        else:
            keluar.append("".join(f"[{b}]" for b in nilai))
    return "\n".join(keluar)


def _perangkat(m):
    baris = _baris(m)
    k = int(baris[0])
    bisa = {"printer": ["cetak"], "pemindai": ["pindai"], "multi": ["cetak", "pindai"], "kantor": ["cetak", "pindai", "faks"]}
    kerja = {"cetak": "mencetak", "pindai": "memindai", "faks": "mengirim faks"}
    jenis = {n: j for j, n in (b.split() for b in baris[1:1 + k])}
    keluar, berhasil, ditolak = [], 0, 0
    for aksi, nama, dok in (b.split() for b in baris[2 + k:]):
        if aksi in bisa[jenis[nama]]:
            keluar.append(f"{nama} {kerja[aksi]} {dok}")
            berhasil += 1
        else:
            keluar.append(f"{nama} tidak bisa {kerja[aksi]}")
            ditolak += 1
    return "\n".join(keluar + [f"Berhasil: {berhasil}, ditolak: {ditolak}"])


def _terurut(m):
    data = []
    for j, nama, angka in (b.split() for b in _baris(m)[1:]):
        label = f"{nama} ({angka})" if j == "mahasiswa" else f"{nama} [{angka} kg]"
        data.append((int(angka), label))
    return "\n".join(label for _, label in sorted(data, key=lambda d: d[0]))  # sorted() stabil


def _pelanggan(m):
    daftar, keluar = [], []  # daftar: [nama, jenis, diterima]
    for k in _perintah(m):
        if k[0] == "langgan":
            daftar.append([k[1], k[2], 0])
        elif k[0] == "berhenti":
            cocok = [p for p in daftar if p[0] == k[1]]
            if cocok:
                keluar.append(f"{k[1]} berhenti setelah {cocok[0][2]} kabar")
                daftar.remove(cocok[0])
            else:
                keluar.append(f"Tidak ada {k[1]}")
        else:
            prioritas, isi = int(k[1]), k[2]
            for p in daftar:
                if p[1] == "semua":
                    keluar.append(f"{p[0]} <- {isi}")
                    p[2] += 1
                elif p[1] == "diam":
                    p[2] += 1
                elif prioritas >= 3:
                    keluar.append(f"{p[0]} <- {isi}!")
                    p[2] += 1
    return "\n".join(keluar + [f"{p[0]}: {p[2]}" for p in daftar] + [f"Pelanggan: {len(daftar)}"])


def _sandi(m):
    baris = _baris(m)
    k = int(baris[0])
    aturan = [b.split() for b in baris[1:1 + k]]
    keluar, sah = [], 0
    kata = baris[2 + k:]
    for s in kata:
        gagal = []
        for a in aturan:
            if a[0] == "panjang":
                ok = len(s) >= int(a[1])
            elif a[0] == "angka":
                ok = any(c in "0123456789" for c in s)
            elif a[0] == "besar":
                ok = any("A" <= c <= "Z" for c in s)
            else:
                ok = all(s[x] != s[x + 1] for x in range(len(s) - 1))
            if not ok:
                gagal.append(a[0])
        if gagal:
            keluar.append(f"{s}: gagal {' '.join(gagal)}")
        else:
            keluar.append(f"{s}: sah")
            sah += 1
    return "\n".join(keluar + [f"Sah: {sah} dari {len(kata)}"])


def _tiga_wadah(m):
    perintah = [b.split() for b in _baris(m)[1:]]
    keluar = []
    for label, jenis in (("Tumpukan", "tumpukan"), ("Antrean", "antrean"), ("Prioritas", "prioritas")):
        isi, bagian = [], [f"{label}:"]
        for k in perintah:
            if k[0] == "masuk":
                isi.append(int(k[1]))
            elif isi:
                bagian.append(str(_ambil_dari(isi, jenis)))
            else:
                bagian.append("-")
        keluar.append(" ".join(bagian + ["|", "sisa", str(len(isi))]))
    return "\n".join(keluar)


def _arsip(m):
    data = [b.split() for b in _baris(m)[1:]]
    log, arsip = [], {}  # dict Python menjaga urutan pertama kali masuk
    for k in data:
        if k[0] == "prajurit":
            log.append(f"{k[2]} {k[1]}")
            arsip[f"prajurit/{k[1]}"] = f"pangkat={k[2]}"
        elif k[0] == "gudang":
            log.append(f"{k[2]} {k[1]}")
            arsip[f"gudang/{k[1]}"] = f"jumlah={k[2]}"
        else:
            log.append(f"catatan: {k[1]}")
    return "\n".join(["Log:"] + log + ["Arsip:"] + [f"{a} = {b}" for a, b in arsip.items()]
                     + [f"Tersimpan {len(arsip)} entri dari {len(data)} objek"])


def _pemutar(m):
    pindah = {("Diam", "putar"): "Putar", ("Putar", "jeda"): "Jeda", ("Putar", "henti"): "Diam",
              ("Jeda", "putar"): "Putar", ("Jeda", "henti"): "Diam"}
    keadaan, banyak, keluar = "Diam", 0, []
    for tombol in _baris(m)[1].split():
        baru = pindah.get((keadaan, tombol))
        if baru is None:
            keluar.append(f"{tombol} diabaikan")
        else:
            keluar.append(f"{keadaan} -> {baru}")
            keadaan = baru
            banyak += 1
    return "\n".join(keluar + [f"Akhir: {keadaan}, {banyak} perpindahan"])


def _kalkulator(m):
    hitung = {"tambah": lambda a, b: a + b, "kurang": lambda a, b: a - b, "kali": lambda a, b: a * b, "maks": max}
    terpasang, keluar = [], []
    for k in _perintah(m):
        if k[0] == "daftar":
            keluar.append("Terpasang: " + (" ".join(terpasang) if terpasang else "-"))
        elif k[0] == "pasang":
            if k[1] in terpasang:
                keluar.append(f"{k[1]} sudah terpasang")
            elif k[1] not in hitung:
                keluar.append(f"Plugin {k[1]} tidak dikenal")
            else:
                terpasang.append(k[1])
                keluar.append(f"{k[1]} terpasang")
        elif k[0] == "lepas":
            if k[1] in terpasang:
                terpasang.remove(k[1])
                keluar.append(f"{k[1]} dilepas")
            else:
                keluar.append(f"{k[1]} belum terpasang")
        elif k[1] in terpasang:
            keluar.append(f"{k[1]}({k[2]}, {k[3]}) = {hitung[k[1]](int(k[2]), int(k[3]))}")
        else:
            keluar.append(f"{k[1]} belum terpasang")
    return "\n".join(keluar)


def _inventaris(m):
    baris = _baris(m)
    kapasitas = int(baris[0])
    tas, keluar, dikenakan = [], [], None  # tas: dict per barang
    for k in _perintah(m, 1):
        if k[0] == "ambil":
            barang = {"jenis": k[1], "nama": k[2], "berat": int(k[3]), "nilai": int(k[4]) if len(k) > 4 else 0}
            berat = sum(b["berat"] for b in tas)
            if berat + barang["berat"] > kapasitas:
                keluar.append(f"Tas penuh: {k[2]}")
            else:
                tas.append(barang)
                keluar.append(f"Ambil {k[2]} ({berat + barang['berat']}/{kapasitas})")
            continue
        cocok = [b for b in tas if b["nama"] == k[1]]
        if not cocok:
            keluar.append(f"Tidak ada {k[1]}")
            continue
        b = cocok[0]
        hapus = False
        if k[0] == "pakai":
            if b["jenis"] == "ramuan":
                b["nilai"] -= 1
                keluar.append(f"Meminum {k[1]}, sisa {b['nilai']}")
                if b["nilai"] == 0:
                    keluar.append(f"{k[1]} habis")
                    hapus = True
            elif b["jenis"] == "jimat":
                b["nilai"] += 1
                keluar.append(f"Menggosok {k[1]}, daya {b['nilai']}")
            else:
                keluar.append(f"{k[1]} tidak bisa dipakai")
        elif k[0] == "kenakan":
            if b["jenis"] in ("pedang", "jimat"):
                dikenakan = b["nama"]
                keluar.append(f"Mengenakan {k[1]} (daya {b['nilai']})")
            else:
                keluar.append(f"{k[1]} tidak bisa dikenakan")
        else:
            keluar.append(f"Buang {k[1]}")
            hapus = True
        if hapus:
            tas.remove(b)
            if dikenakan == b["nama"]:
                dikenakan = None
    keluar.append(f"Tas: {len(tas)} barang, berat {sum(b['berat'] for b in tas)}")
    if dikenakan is None:
        keluar.append("Dikenakan: -")
    else:
        daya = [b["nilai"] for b in tas if b["nama"] == dikenakan][0]
        keluar.append(f"Dikenakan: {dikenakan} (daya {daya})")
    return "\n".join(keluar)


def _berlapis(m):
    baris = _baris(m)
    k = int(baris[0])
    lapisan = [b.split() for b in baris[1:1 + k]]
    nomor = [0] * k
    keluar = []
    saldo = [0, 0, 0]

    def catat(tingkat, pesan):
        for no, l in enumerate(lapisan):  # dari yang paling luar
            if l[0] == "nomor":
                nomor[no] += 1
                pesan = f"#{nomor[no]} {pesan}"
            elif l[0] == "tanda":
                pesan = {1: "[INFO] ", 2: "[AWAS] ", 3: "[GALAT] "}[tingkat] + pesan
            elif tingkat < int(l[1]):
                return
        keluar.append(pesan)

    for p in (b.split() for b in baris[2 + k:]):
        teks = " ".join(p)
        jumlah = int(p[-1])
        asal = int(p[1]) - 1
        if p[0] == "setor":
            saldo[asal] += jumlah
            catat(1, teks)
            continue
        if jumlah > saldo[asal]:
            catat(3, teks + " ditolak")
            continue
        saldo[asal] -= jumlah
        if p[0] == "transfer":
            saldo[int(p[2]) - 1] += jumlah
        catat(1, teks)
        if saldo[asal] < 100:
            catat(2, f"saldo {p[1]} menipis")
    return "\n".join(keluar + [f"Saldo: {saldo[0]} {saldo[1]} {saldo[2]}"])


def _nim(m):
    keluar, menang = [], [0, 0]
    for ja, jb, batu in (b.split() for b in _baris(m)[1:]):
        jenis = [ja, jb]
        sisa = int(batu)
        ke = [0, 0]           # banyak ambilan yang sudah dilakukan tiap pemain
        lawan = [1, 1]        # ambilan terakhir lawan, dilihat dari tiap pemain
        langkah, giliran, pemenang = [], 0, 0
        while sisa > 0:
            j = jenis[giliran]
            if j == "serakah":
                x = min(3, sisa)
            elif j == "hemat":
                x = 1
            elif j == "cerdas":
                x = sisa % 4 if sisa % 4 != 0 else 1
            elif j == "bergilir":
                x = min(ke[giliran] % 3 + 1, sisa)
            else:
                x = min(lawan[giliran], sisa)
            ke[giliran] += 1
            lawan[1 - giliran] = x
            langkah.append(str(x))
            sisa -= x
            if sisa == 0:
                pemenang = giliran
            giliran = 1 - giliran
        menang[pemenang] += 1
        keluar.append(" ".join(langkah) + f" -> {'AB'[pemenang]} {jenis[pemenang]}")
    return "\n".join(keluar + [f"A menang {menang[0]}, B menang {menang[1]}"])


def _koleksi(m):
    semua, keluar = [], []
    for k in (b.split() for b in _baris(m)[1:]):
        v = [int(x) for x in k[1:]]
        if k[0] == "larik":
            isi = v[1:]
        elif k[0] == "rentang":
            isi = list(range(v[0], v[1] + 1, v[2]))
        elif k[0] == "genap":
            isi = [x for x in semua[v[0] - 1] if x % 2 == 0]
        else:
            isi = semua[v[0] - 1] + semua[v[1] - 1]
        semua.append(isi)
    for no, isi in enumerate(semua):
        keluar.append(" ".join([f"K{no + 1}:"] + [str(x) for x in isi] + ["|", f"banyak {len(isi)},", f"jumlah {sum(isi)}"]))
    return "\n".join(keluar)


JAWAB = {
    "antarmuka-pertama": lambda m: (lambda j, t: f"{j.capitalize()}: {t}")(*m.split()),
    "suara-berulang": _suara,
    "luas-dan-keliling": _luas_keliling,
    "terbang-dan-berenang": _terbang_berenang,
    "kontrak-tarif": _tarif,
    "destruktor-antarmuka": _alat,
    "aturan-lolos": _aturan,
    "dua-pencatat": _dua_pencatat,
    "daftar-bayar": _daftar_bayar,
    "kendaraan-amfibi": _amfibi,
    "tanya-kemampuan": _kemampuan,
    "abstrak-di-tengah": _abstrak,
    "kasir-pencatat": _kasir,
    "strategi-diskon": _diskon,
    "data-prajurit": _data_prajurit,
    "urut-dengan-pembanding": _pembanding,
    "tumpukan-atau-antrean": _wadah,
    "pengamat-suhu": _pengamat,
    "plugin-teks": _plugin,
    "penulis-dan-rekaman": _penulis,
    "segregasi-perangkat": _perangkat,
    "urut-apa-saja": _terurut,
    "pelanggan-kabar": _pelanggan,
    "validator-sandi": _sandi,
    "tiga-wadah": _tiga_wadah,
    "arsip-rekaman": _arsip,
    "pemutar-berkeadaan": _pemutar,
    "kalkulator-plugin": _kalkulator,
    "inventaris-petualang": _inventaris,
    "pencatat-berlapis": _berlapis,
    "adu-strategi-nim": _nim,
    "iterator-koleksi": _koleksi,
}

_URUT = "5\n5 2 8 3 6\n"
_WADAH = "masuk 3\nmasuk 7\nkeluar\nmasuk 5\nkeluar\nkeluar\nkeluar\n"

CONTOH = [
    ("antarmuka-pertama", "buku Laskar\n", "Buku: Laskar"), ("antarmuka-pertama", "majalah Tempo\n", "Majalah: Tempo"),
    ("suara-berulang", "kucing 3\n", "meong meong meong"), ("suara-berulang", "ayam 1\n", "kukuruyuk"),
    ("luas-dan-keliling", "persegi 5\n", "Luas: 25\nKeliling: 20"), ("luas-dan-keliling", "panjang 3 4\n", "Luas: 12\nKeliling: 14"),
    ("terbang-dan-berenang", "bebek Donal\n", "Donal terbang rendah\nDonal berenang di kolam"),
    ("terbang-dan-berenang", "ikan Nemo\n", "Nemo berenang di laut"),
    ("kontrak-tarif", "ojek 3\n", "Ongkos 3 km: 10000"), ("kontrak-tarif", "taksi 10\n", "Ongkos 10 km: 52000"),
    ("kontrak-tarif", "bus 25\n", "Ongkos 25 km: 5000"),
    ("destruktor-antarmuka", "senter Kecil\n", "+Senter Kecil\nKecil menyala\n-Senter Kecil"),
    ("aturan-lolos", "genap 14\n", "14 lolos"), ("aturan-lolos", "positif -3\n", "-3 ditolak"), ("aturan-lolos", "kecil 100\n", "100 ditolak"),
    ("dua-pencatat", "biasa cadangan\n", "LOG: mulai cadangan\nLOG: selesai cadangan"),
    ("dua-pencatat", "bintang kirim\n", "*** mulai kirim ***\n*** selesai kirim ***"),
    ("daftar-bayar", "3\ntetap Andi 5000000\nharian Budi 20 150000\nfaktur F03 3 250000\n", "Andi: 5000000\nBudi: 3000000\nF03: 750000\nTotal: 8750000"),
    ("kendaraan-amfibi", "3\nmobil Kijang\namfibi Penyu\nkapal Hiu\n",
     "Darat: 2\nKijang melaju di jalan raya\nPenyu melaju di pantai\nAir: 2\nPenyu berlayar di rawa\nHiu berlayar di laut"),
    ("tanya-kemampuan", "4\nburung Kiki\nbebek Momo\nkucing Oyen\nikan Kopi\n", "Kiki: terbang\nMomo: terbang berenang\nOyen: -\nKopi: berenang\nTerbang: 2, berenang: 2"),
    ("abstrak-di-tengah", "2\nkucing Oyen\nsapi Bruno\n", "Oyen bersuara meong\nBruno bersuara moo"),
    ("kasir-pencatat", "layar 2\npensil 3000\nbuku 12000\n", "[catat] jual pensil 3000\n[catat] jual buku 12000\nTotal: 15000\nCatatan: 2"),
    ("kasir-pencatat", "senyap 2\npensil 3000\nbuku 12000\n", "Total: 15000\nCatatan: 2"),
    ("strategi-diskon", "persen 10\n2\n20000 5000\n", "20000 -> 18000\n5000 -> 4500\nTotal: 22500"),
    ("strategi-diskon", "tetap 8000\n2\n20000 5000\n", "20000 -> 12000\n5000 -> 0\nTotal: 12000"),
    ("data-prajurit", "prajurit Budi sersan 25\n", "Simpan: prajurit_Budi.dat\nKirim: nama=Budi;pangkat=sersan;umur=25\nCatat: [PRAJURIT] sersan Budi"),
    ("data-prajurit", "gudang senapan 40\n", "Simpan: gudang_senapan.dat\nKirim: jenis=senapan;jumlah=40\nCatat: [GUDANG] 40 senapan"),
    ("urut-dengan-pembanding", "naik " + _URUT, "2 3 5 6 8"), ("urut-dengan-pembanding", "turun " + _URUT, "8 6 5 3 2"),
    ("urut-dengan-pembanding", "genap " + _URUT, "2 6 8 3 5"),
    ("tumpukan-atau-antrean", "tumpukan 7\n" + _WADAH, "7\n5\n3\nKosong\nSisa: 0"),
    ("tumpukan-atau-antrean", "antrean 7\n" + _WADAH, "3\n7\n5\nKosong\nSisa: 0"),
    ("pengamat-suhu", "3\nlayar\nalarm 30\npuncak\n3\n28 33 31\n",
     "Layar: 28\nPuncak baru: 28\nLayar: 33\nAlarm: 33 di atas 30\nPuncak baru: 33\nLayar: 31\nAlarm: 31 di atas 30\nSelesai: 3 pengukuran"),
    ("plugin-teks", "lokandita\n4\nbalik\npotong 4\nkapital\nganda\n", "balik: atidnakol\npotong: atid\nkapital: ATID\nganda: ATIDATID\nAkhir: ATIDATID"),
    ("penulis-dan-rekaman", "kunci 2\nprajurit Budi sersan 25\nsenjata senapan 40\n", "nama=Budi;pangkat=sersan;umur=25\njenis=senapan;jumlah=40"),
    ("penulis-dan-rekaman", "csv 2\nprajurit Budi sersan 25\nsenjata senapan 40\n", "Budi,sersan,25\nsenapan,40"),
    ("penulis-dan-rekaman", "kurung 2\nprajurit Budi sersan 25\nsenjata senapan 40\n", "[Budi][sersan][25]\n[senapan][40]"),
    ("segregasi-perangkat", "2\nprinter A1\nkantor A2\n3\ncetak A1 surat\npindai A1 foto\nfaks A2 nota\n",
     "A1 mencetak surat\nA1 tidak bisa memindai\nA2 mengirim faks nota\nBerhasil: 2, ditolak: 1"),
    ("urut-apa-saja", "4\nmahasiswa Budi 80\npaket P02 3\nmahasiswa Citra 3\npaket P04 95\n", "P02 [3 kg]\nCitra (3)\nBudi (80)\nP04 [95 kg]"),
    ("pelanggan-kabar", "langgan Andi semua\nlanggan Budi penting\nkabar 2 hujan\nkabar 4 banjir\nberhenti Andi\nberhenti Citra\nlanggan Dewi diam\nkabar 5 gempa\nselesai\n",
     "Andi <- hujan\nAndi <- banjir\nBudi <- banjir!\nAndi berhenti setelah 2 kabar\nTidak ada Citra\nBudi <- gempa!\nBudi: 2\nDewi: 1\nPelanggan: 2"),
    ("validator-sandi", "3\npanjang 6\nangka\nulang\n4\nkopi7\npass11word\nSenja9\nhalo\n",
     "kopi7: gagal panjang\npass11word: gagal ulang\nSenja9: sah\nhalo: gagal panjang angka\nSah: 1 dari 4"),
    ("tiga-wadah", "9\nmasuk 5\nmasuk 9\nmasuk 2\nkeluar\nkeluar\nmasuk 7\nkeluar\nkeluar\nkeluar\n",
     "Tumpukan: 2 9 7 5 - | sisa 0\nAntrean: 5 9 2 7 - | sisa 0\nPrioritas: 9 5 7 2 - | sisa 0"),
    ("tiga-wadah", "3\nmasuk 4\nmasuk 8\nkeluar\n", "Tumpukan: 8 | sisa 1\nAntrean: 4 | sisa 1\nPrioritas: 8 | sisa 1"),
    ("arsip-rekaman", "4\nprajurit Budi sersan\ncatatan apel\ngudang senapan 40\nprajurit Budi letnan\n",
     "Log:\nsersan Budi\ncatatan: apel\n40 senapan\nletnan Budi\nArsip:\nprajurit/Budi = pangkat=letnan\ngudang/senapan = jumlah=40\nTersimpan 2 entri dari 4 objek"),
    ("pemutar-berkeadaan", "5\njeda putar putar jeda henti\n", "jeda diabaikan\nDiam -> Putar\nputar diabaikan\nPutar -> Jeda\nJeda -> Diam\nAkhir: Diam, 3 perpindahan"),
    ("kalkulator-plugin", "pasang kali\npasang bagi\nhitung kali 6 -7\nhitung tambah 1 2\npasang tambah\npasang kali\ndaftar\nlepas kali\nlepas kali\ndaftar\nselesai\n",
     "kali terpasang\nPlugin bagi tidak dikenal\nkali(6, -7) = -42\ntambah belum terpasang\ntambah terpasang\nkali sudah terpasang\nTerpasang: kali tambah\nkali dilepas\nkali belum terpasang\nTerpasang: tambah"),
    ("inventaris-petualang", "10\nambil pedang Naga 4 7\nambil ramuan Merah 2 2\nambil batu Kali 5\nambil jimat Bulan 1 3\nkenakan Merah\nkenakan Naga\npakai Naga\npakai Merah\npakai Merah\npakai Merah\npakai Bulan\nkenakan Bulan\npakai Bulan\nbuang Naga\nselesai\n",
     "Ambil Naga (4/10)\nAmbil Merah (6/10)\nTas penuh: Kali\nAmbil Bulan (7/10)\nMerah tidak bisa dikenakan\nMengenakan Naga (daya 7)\nNaga tidak bisa dipakai\nMeminum Merah, sisa 1\nMeminum Merah, sisa 0\nMerah habis\nTidak ada Merah\nMenggosok Bulan, daya 4\nMengenakan Bulan (daya 4)\nMenggosok Bulan, daya 5\nBuang Naga\nTas: 1 barang, berat 1\nDikenakan: Bulan (daya 5)"),
    ("pencatat-berlapis", "3\nnomor\nsaring 2\ntanda\n4\nsetor 1 500\ntarik 1 450\ntarik 2 100\ntransfer 1 3 50\n",
     "[AWAS] #3 saldo 1 menipis\n[GALAT] #4 tarik 2 100 ditolak\n[AWAS] #6 saldo 1 menipis\nSaldo: 0 0 50"),
    ("pencatat-berlapis", "2\ntanda\nnomor\n2\nsetor 2 300\ntarik 2 400\n", "#1 [INFO] setor 2 300\n#2 [GALAT] tarik 2 400 ditolak\nSaldo: 0 300 0"),
    ("adu-strategi-nim", "3\nserakah hemat 10\npeniru bergilir 9\ncerdas serakah 8\n", "3 1 3 1 2 -> A serakah\n1 1 1 2 2 2 -> B bergilir\n1 3 1 3 -> B serakah\nA menang 1, B menang 2"),
    ("iterator-koleksi", "5\nlarik 4 3 8 -2 5\nrentang 1 10 3\ngenap 1\ngabung 3 2\ngenap 4\n",
     "K1: 3 8 -2 5 | banyak 4, jumlah 14\nK2: 1 4 7 10 | banyak 4, jumlah 22\nK3: 8 -2 | banyak 2, jumlah 6\nK4: 8 -2 1 4 7 10 | banyak 6, jumlah 28\nK5: 8 -2 4 10 | banyak 4, jumlah 20"),
    ("iterator-koleksi", "1\nlarik 0\n", "K1: | banyak 0, jumlah 0"),
]
