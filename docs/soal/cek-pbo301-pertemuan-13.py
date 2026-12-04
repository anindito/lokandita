"""Perhitungan terpisah untuk PBO301 pertemuan 13, dipakai oleh periksa.py.

JAWAB[slug](masukan) dihitung dengan Python secara prosedural — list, dict,
set, tuple, fungsi biasa — tanpa class, tanpa template dan tanpa pointer:
pilihan spesialisasi ditulis sebagai percabangan atas kata jenis; kontainer
buatan sendiri (tumpukan, antrean, daftar berantai) digantikan list biasa;
kepemilikan smart pointer ditulis sebagai hitungan pemilik dan baris `-nama`
dicetak tepat ketika hitungan itu menjadi nol, menurut aturan bahasanya.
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


def _nilai(jenis, teks):
    """Nilai Python dari kata masukan: bilangan untuk 'int', selain itu teksnya."""
    return int(teks) if jenis == "int" else teks


def _tampil(m):
    jenis, nilai = m.split()
    if jenis == "bool":
        return "Nilai: benar" if nilai == "1" else "Nilai: salah"
    return f"Nilai: {nilai}"


def _terbalik(m):
    k = m.split()
    return " ".join(reversed(k[2:2 + int(k[1])]))


def _stack(m):
    angka = m.split()
    angka = angka[:angka.index("0")]
    keluar = [f"Banyak: {len(angka)}"]
    if angka:
        keluar.append(" ".join(reversed(angka)))
    return "\n".join(keluar)


def _urut(m):
    data = sorted(int(x) for x in m.split()[1:])
    naik = " ".join(str(x) for x in data)
    turun = " ".join(str(x) for x in reversed(data))
    return f"Naik: {naik}\nTurun: {turun}"


def _unik(m):
    data = sorted(set(int(x) for x in m.split()[1:]))
    return f"Berbeda: {len(data)}\n" + " ".join(str(x) for x in data)


def _posisi(m):
    k = [int(x) for x in m.split()]
    data, x = k[1:1 + k[0]], k[1 + k[0]]
    for p, d in enumerate(data):
        if d == x:
            return f"Posisi: {p + 1}"
    return "Tidak ditemukan"


def _statistik(m):
    data = [int(x) for x in m.split()[1:]]
    return f"Jumlah: {sum(data)}\nTertinggi: {max(data)}\nTerendah: {min(data)}"


def _pemilik_tunggal(m):
    a, b = m.split()
    return "\n".join([f"+{a}", f"+{b}", f"{b} bersuara", "Akhir blok", f"-{b}", f"{a} bersuara", "Akhir main", f"-{a}"])


def _ke_teks(m):
    keluar = []
    for jenis, nilai in (b.split() for b in _baris(m)[1:]):
        if jenis == "bool":
            keluar.append("ya" if nilai == "1" else "tidak")
        elif jenis == "kar":
            keluar.append("'" + nilai + "'")
        elif jenis == "kata":
            keluar.append('"' + nilai + '"')
        else:
            keluar.append(nilai)
    return "\n".join(keluar)


def _terbesar(m):
    jenis, a, b = m.split()
    if jenis == "int":
        return f"Terbesar: {max(int(a), int(b))}"
    return f"Terbesar: {max(a, b)}"


def _antrean(m):
    kap = int(_baris(m)[0].split()[1])
    isi, keluar = [], []
    for p in _perintah(m, 1):
        if p[0] == "masuk":
            if len(isi) == kap:
                keluar.append("Penuh")
            else:
                isi.append(p[1])
                keluar.append(f"Masuk: {p[1]}")
        elif isi:
            keluar.append(f"Keluar: {isi.pop(0)}")
        else:
            keluar.append("Kosong")
    return "\n".join(keluar + [f"Sisa: {len(isi)}"])


def _frekuensi(m):
    banyak = {}
    for kata in m.split()[1:]:
        banyak[kata] = banyak.get(kata, 0) + 1
    return "\n".join(f"{k}: {banyak[k]}" for k in sorted(banyak))


def _peringkat(m):
    data = [(b.split()[0], int(b.split()[1])) for b in _baris(m)[1:]]
    data.sort(key=lambda d: (-d[1], d[0]))
    return "\n".join(f"{k + 1}. {nama} {nilai}" for k, (nama, nilai) in enumerate(data))


def _loket(m):
    antre, keluar = [], []
    for p in _perintah(m):
        if p[0] == "datang":
            antre.append(p[1])
        elif p[0] == "layani":
            keluar.append(f"Melayani {antre.pop(0)}" if antre else "Antrean kosong")
        else:
            keluar.append(f"Menunggu: {len(antre)}")
    return "\n".join(keluar + [f"Sisa: {len(antre)}"])


def _pindah(m):
    b = _baris(m)
    kiri, kanan = b[0].split()
    keluar = [f"+{kiri}", f"+{kanan}"]
    for p in b[2:2 + int(b[1])]:
        # Tujuan kehilangan isinya (bila ada), lalu menerima isi sumber; sumber menjadi kosong.
        if p == "ke-kanan":
            if kanan is not None:
                keluar.append(f"-{kanan}")
            kiri, kanan = None, kiri
        else:
            if kiri is not None:
                keluar.append(f"-{kiri}")
            kiri, kanan = kanan, None
        keluar.append(f"kiri: {kiri or 'kosong'}, kanan: {kanan or 'kosong'}")
    keluar.append("Selesai")
    for sisa in (kanan, kiri):
        if sisa is not None:
            keluar.append(f"-{sisa}")
    return "\n".join(keluar)


def _hitung_pemilik(m):
    b = _baris(m)
    judul = b[0].split()[0]
    salinan = 0
    keluar = [f"+{judul}"]
    for p in b[1:]:
        if p == "salin":
            salinan += 1
        elif salinan == 0:
            keluar.append("Tidak ada salinan")
        else:
            salinan -= 1
        keluar.append(f"Pemilik: {salinan + 1}")
    if salinan == 0:
        keluar.append(f"-{judul}")
    keluar += ["Asli dilepas", f"Sisa pemilik: {salinan}"]
    if salinan > 0:
        keluar.append(f"-{judul}")
    return "\n".join(keluar + ["Tamat"])


def _larik(m):
    k = m.split()
    jenis, n, nilai = k[0], int(k[1]), k[2:]
    if jenis == "bool":
        return "".join(nilai) + f"\nUkuran: {n}\nBenar: {nilai.count('1')}"
    return " ".join(nilai) + f"\nUkuran: {n}"


def _kotak(m):
    b = _baris(m)
    jenis, awal = b[0].split()
    x = _nilai(jenis, awal)
    keluar = []
    for p in b[2:]:
        if p == "pointer":
            x = x + x
            keluar.append(f"pointer: {x}, x = {x}")
        else:
            keluar.append(f"salinan: {x + x}, x = {x}")
    return "\n".join(keluar)


def _daftar_berantai(m):
    isi, keluar = [], []

    def cetak():
        keluar.append("[" + " -> ".join(isi) + "]")

    for p in _perintah(m, 1):
        if p[0] == "depan":
            isi.insert(0, p[1])
        elif p[0] == "belakang":
            isi.append(p[1])
        elif p[0] == "hapus":
            if isi:
                del isi[0]
            else:
                keluar.append("Kosong")
        else:
            cetak()
    cetak()
    return "\n".join(keluar + [f"Ukuran: {len(isi)}"])


def _jendela(m):
    k = [int(x) for x in m.split()]
    lebar, data = k[0], k[2:]
    keluar = []
    for j in range(len(data)):
        potong = data[max(0, j + 1 - lebar):j + 1]
        keluar.append("[" + " ".join(str(x) for x in potong) + f"] jumlah {sum(potong)}")
    return "\n".join(keluar)


def _katalog(m):
    k = [int(x) for x in m.split()]
    n = k[0]
    katalog = sorted(set(k[1:1 + n]))
    keluar = ["Katalog: " + " ".join(str(x) for x in katalog)]
    for x in k[2 + n:]:
        kecil = sum(1 for y in katalog if y < x)
        if x in katalog:
            keluar.append(f"{x}: ada, urutan {kecil + 1}")
        else:
            keluar.append(f"{x}: tidak ada, {kecil} lebih kecil")
    return "\n".join(keluar)


def _bentuk(m):
    data = []
    for kata in (b.split() for b in _baris(m)[1:]):
        v = [int(x) for x in kata[1:]]
        if kata[0] == "persegi":
            data.append(("persegi", v[0] * v[0]))
        elif kata[0] == "panjang":
            data.append(("persegi panjang", v[0] * v[1]))
        else:
            data.append(("segitiga", v[0] * v[1] // 2))
    keluar = [f"{nama}: {luas}" for nama, luas in data]
    keluar.append(f"Total: {sum(luas for _, luas in data)}")
    terluas = max(luas for _, luas in data)
    juara = [k for k, d in enumerate(data) if d[1] == terluas][0]
    for k in range(len(data) - 1, -1, -1):
        if k != juara:
            keluar.append(f"-{data[k][0]} {data[k][1]}")
    keluar.append(f"Juara: {data[juara][0]} {data[juara][1]}")
    keluar.append(f"-{data[juara][0]} {data[juara][1]}")
    return "\n".join(keluar)


def _pasangan(m):
    keluar = []
    for ta, a, tb, b in (x.split() for x in _baris(m)[1:]):
        if ta == "int" and tb == "int":
            keluar.append(f"bilangan: {a} {b}, jumlah {int(a) + int(b)}")
        elif ta == tb:
            keluar.append(f"sejenis: {a} {b}, terbesar {max(a, b)}")
        else:
            keluar.append(f"campuran: {a} | {b}")
    return "\n".join(keluar)


def _daftar_terurut(m):
    jenis = _baris(m)[0]
    isi, keluar = [], []

    def cetak():
        keluar.append("[" + ", ".join(str(x) for x in isi) + "]")

    for p in _perintah(m, 1):
        if p[0] == "cetak":
            cetak()
            continue
        x = _nilai(jenis, p[1])
        if p[0] == "sisip":
            isi.append(x)
            isi.sort()
        elif p[0] == "hapus":
            if x in isi:
                isi.remove(x)
                keluar.append(f"Dihapus: {x}")
            else:
                keluar.append(f"Tidak ada: {x}")
        else:
            keluar.append(f"Ada: {x}" if x in isi else f"Tidak ada: {x}")
    cetak()
    return "\n".join(keluar + [f"Ukuran: {len(isi)}"])


def _dua_tipe(m):
    b = _baris(m)
    # Kurung: buang pasangan bersebelahan sampai tidak ada lagi; seimbang bila habis.
    kurung = b[0]
    while True:
        baru = kurung.replace("()", "").replace("[]", "").replace("{}", "")
        if baru == kurung:
            break
        kurung = baru
    keluar = ["Kurung: seimbang" if kurung == "" else "Kurung: tidak seimbang"]
    nilai = []
    for t in b[2].split():
        if t in "+-*":
            kanan = nilai.pop()
            kiri = nilai.pop()
            nilai.append({"+": kiri + kanan, "-": kiri - kanan, "*": kiri * kanan}[t])
        else:
            nilai.append(int(t))
    return "\n".join(keluar + [f"Hasil: {nilai[-1]}"])


def _objek_fungsi(m):
    k = [int(x) for x in m.split()]
    data, batas = k[1:1 + k[0]], k[1 + k[0]]
    lebih = [(p + 1, x) for p, x in enumerate(data) if x > batas]
    keluar = [f"Lebih dari {batas}: {len(lebih)}"]
    keluar.append(f"Pertama: {lebih[0][1]} di posisi {lebih[0][0]}" if lebih else "Pertama: tidak ada")
    keluar.append(f"Jumlah: {sum(data)}")
    keluar.append(f"Genap: {sum(1 for x in data if x % 2 == 0)}")
    keluar.append("Menurun: " + " ".join(str(x) for x in sorted(data, reverse=True)))
    return "\n".join(keluar)


def _per_mahasiswa(m):
    nilai = {}
    for nama, x in (b.split() for b in _baris(m)[1:]):
        nilai.setdefault(nama, []).append(int(x))
    keluar = [f"{nama}: {len(nilai[nama])} nilai, total {sum(nilai[nama])}, tertinggi {max(nilai[nama])}" for nama in sorted(nilai)]
    terbaik = sorted(nilai, key=lambda nama: (-sum(nilai[nama]), nama))[0]
    return "\n".join(keluar + [f"Terbaik: {terbaik}"])


def _pemantau(m):
    pemilik = {}
    keluar = []
    for perintah, nama in _perintah(m):
        if perintah == "buat":
            pemilik[nama] = 1
            keluar.append(f"+{nama}")
        elif perintah == "pinjam":
            if pemilik[nama] == 0:
                keluar.append(f"{nama} sudah tidak ada")
            else:
                pemilik[nama] += 1
                keluar.append(f"{nama} dipinjam, pemilik {pemilik[nama]}")
        elif perintah == "kembali":
            if pemilik[nama] == 0:
                keluar.append(f"{nama} sudah tidak ada")
            else:
                pemilik[nama] -= 1
                if pemilik[nama] == 0:
                    keluar.append(f"-{nama}")
                keluar.append(f"{nama} dikembalikan, pemilik {pemilik[nama]}")
        elif pemilik[nama] == 0:
            keluar.append(f"{nama}: hilang")
        else:
            keluar.append(f"{nama}: hidup, pemilik {pemilik[nama]}")
    hidup = sorted(nama for nama in pemilik if pemilik[nama] > 0)
    return "\n".join(keluar + [f"Masih hidup: {len(hidup)}"] + [f"-{nama}" for nama in hidup])


def _beriterator(m):
    b = _baris(m)
    angka = [int(x) for x in b[1].split()]
    kata = b[3].split()
    k = int(b[4])
    x, w = b[5].split()
    keluar = ["Bilangan: " + " ".join(str(a) for a in angka), "Kata: " + " ".join(kata)]
    keluar.append(f"Bilangan > {k}: {sum(1 for a in angka if a > k)}")
    keluar.append(f"Kata lebih panjang dari {k}: {sum(1 for s in kata if len(s) > k)}")
    for isi, dicari in ((angka, int(x)), (kata, w)):
        if dicari not in isi:
            keluar.append(f"Cari {dicari}: tidak ada")
        elif isi.index(dicari) == len(isi) - 1:
            keluar.append(f"Cari {dicari}: ada, di ujung")
        else:
            keluar.append(f"Cari {dicari}: ada, sesudahnya {isi[isi.index(dicari) + 1]}")
    return "\n".join(keluar)


def _pendaftaran(m):
    kap = int(_baris(m)[0])
    peserta = {}
    keluar = []
    for p in _perintah(m, 1):
        if p[0] == "ambil":
            isi = peserta.setdefault(p[2], set())
            if p[1] in isi:
                keluar.append(f"{p[1]} sudah di {p[2]}")
            elif len(isi) == kap:
                keluar.append(f"{p[2]} penuh")
            else:
                isi.add(p[1])
                keluar.append(f"{p[1]} masuk {p[2]}")
        elif p[0] == "lepas":
            isi = peserta.setdefault(p[2], set())
            if p[1] in isi:
                isi.remove(p[1])
                keluar.append(f"{p[1]} keluar {p[2]}")
            else:
                keluar.append(f"{p[1]} tidak di {p[2]}")
        elif p[0] == "peserta":
            isi = sorted(peserta.get(p[1], set()))
            keluar.append(f"{p[1]}: " + (" ".join(isi) if isi else "kosong"))
        else:
            keduanya = sorted(peserta.get(p[1], set()) & peserta.get(p[2], set()))
            keluar.append("Bersama: " + (" ".join(keduanya) if keduanya else "tidak ada"))
    keluar.append("Rekap:")
    for mk in sorted((mk for mk in peserta if peserta[mk]), key=lambda mk: (-len(peserta[mk]), mk)):
        keluar.append(f"{mk} {len(peserta[mk])}")
    return "\n".join(keluar)


def _klasemen(m):
    tim = {}
    for a, ga, b, gb in (x.split() for x in _baris(m)[1:]):
        for nama, masuk, kemasukan in ((a, int(ga), int(gb)), (b, int(gb), int(ga))):
            t = tim.setdefault(nama, {"laga": 0, "poin": 0, "gol": 0, "bobol": 0})
            t["laga"] += 1
            t["gol"] += masuk
            t["bobol"] += kemasukan
            t["poin"] += 3 if masuk > kemasukan else (1 if masuk == kemasukan else 0)
    urut = sorted(tim, key=lambda n: (-tim[n]["poin"], -(tim[n]["gol"] - tim[n]["bobol"]), -tim[n]["gol"], n))
    return "\n".join(f"{k + 1}. {n} main {tim[n]['laga']} poin {tim[n]['poin']} selisih {tim[n]['gol'] - tim[n]['bobol']} gol {tim[n]['gol']}"
                     for k, n in enumerate(urut))


def _rantai(m):
    isi, keluar = [], []
    for p in _perintah(m):
        if p[0] == "depan":
            isi.insert(0, p[1])
        elif p[0] == "belakang":
            isi.append(p[1])
        elif p[0] == "hapus":
            if isi:
                keluar.append(f"-{isi.pop(0)}")
            else:
                keluar.append("Kosong")
        elif p[0] == "potong":
            k = int(p[1])
            keluar += [f"-{x}" for x in isi[k:]]
            del isi[k:]
        else:
            keluar.append("[" + " ".join(isi) + "]")
    return "\n".join(keluar + ["Selesai"] + [f"-{x}" for x in isi])


JAWAB = {
    "tampil-khusus-bool": _tampil,
    "tumpukan-generik": _terbalik,
    "balik-dengan-stack": _stack,
    "urut-naik-turun": _urut,
    "himpunan-unik": _unik,
    "cari-posisi": _posisi,
    "statistik-nilai": _statistik,
    "pemilik-tunggal": _pemilik_tunggal,
    "ubah-ke-teks": _ke_teks,
    "terbesar-cstring": _terbesar,
    "antrean-melingkar": _antrean,
    "frekuensi-kata": _frekuensi,
    "peringkat-nilai": _peringkat,
    "antrean-loket": _loket,
    "pindah-kepemilikan": _pindah,
    "hitung-pemilik": _hitung_pemilik,
    "larik-bool": _larik,
    "kotak-pointer": _kotak,
    "daftar-berantai-generik": _daftar_berantai,
    "jendela-geser": _jendela,
    "katalog-buku": _katalog,
    "bentuk-pintar": _bentuk,
    "pasangan-khusus": _pasangan,
    "daftar-terurut": _daftar_terurut,
    "tumpukan-dua-tipe": _dua_tipe,
    "objek-fungsi": _objek_fungsi,
    "nilai-per-mahasiswa": _per_mahasiswa,
    "pemantau-lemah": _pemantau,
    "daftar-beriterator": _beriterator,
    "pendaftaran-kuliah": _pendaftaran,
    "klasemen-liga": _klasemen,
    "rantai-unik": _rantai,
}

CONTOH = [
    ("tampil-khusus-bool", "int 42\n", "Nilai: 42"), ("tampil-khusus-bool", "bool 1\n", "Nilai: benar"),
    ("tampil-khusus-bool", "bool 0\n", "Nilai: salah"), ("tampil-khusus-bool", "kata api\n", "Nilai: api"),
    ("tumpukan-generik", "int 3\n5 8 2\n", "2 8 5"), ("tumpukan-generik", "kata 2\napi air\n", "air api"),
    ("balik-dengan-stack", "4 7 1 0\n", "Banyak: 3\n1 7 4"), ("balik-dengan-stack", "0\n", "Banyak: 0"),
    ("urut-naik-turun", "5\n3 1 4 1 5\n", "Naik: 1 1 3 4 5\nTurun: 5 4 3 1 1"),
    ("himpunan-unik", "6\n4 2 4 9 2 4\n", "Berbeda: 3\n2 4 9"),
    ("cari-posisi", "5\n7 3 9 3 1\n3\n", "Posisi: 2"), ("cari-posisi", "5\n7 3 9 3 1\n8\n", "Tidak ditemukan"),
    ("statistik-nilai", "4\n70 85 60 85\n", "Jumlah: 300\nTertinggi: 85\nTerendah: 60"),
    ("pemilik-tunggal", "Oyen Rex\n", "+Oyen\n+Rex\nRex bersuara\nAkhir blok\n-Rex\nOyen bersuara\nAkhir main\n-Oyen"),
    ("ubah-ke-teks", "4\nint 5\nbool 0\nkar k\nkata api\n", "5\ntidak\n'k'\n\"api\""),
    ("terbesar-cstring", "int 3 9\n", "Terbesar: 9"), ("terbesar-cstring", "kar k c\n", "Terbesar: k"),
    ("terbesar-cstring", "teks buku bukit\n", "Terbesar: buku"),
    ("antrean-melingkar", "int 2\nmasuk 5\nmasuk 8\nmasuk 9\nkeluar\nmasuk 9\nkeluar\nselesai\n", "Masuk: 5\nMasuk: 8\nPenuh\nKeluar: 5\nMasuk: 9\nKeluar: 8\nSisa: 1"),
    ("frekuensi-kata", "5\napi air api tanah api\n", "air: 1\napi: 3\ntanah: 1"),
    ("peringkat-nilai", "3\nBudi 80\nAndi 90\nCitra 80\n", "1. Andi 90\n2. Budi 80\n3. Citra 80"),
    ("antrean-loket", "datang Budi\ndatang Citra\nlayani\njumlah\nlayani\nlayani\nselesai\n", "Melayani Budi\nMenunggu: 1\nMelayani Citra\nAntrean kosong\nSisa: 0"),
    ("pindah-kepemilikan", "Alfa Bravo\n3\nke-kanan\nke-kanan\nke-kiri\n", "+Alfa\n+Bravo\n-Bravo\nkiri: kosong, kanan: Alfa\n-Alfa\nkiri: kosong, kanan: kosong\nkiri: kosong, kanan: kosong\nSelesai"),
    ("hitung-pemilik", "Laporan 3\nsalin\nsalin\nlepas\n", "+Laporan\nPemilik: 2\nPemilik: 3\nPemilik: 2\nAsli dilepas\nSisa pemilik: 1\n-Laporan\nTamat"),
    ("hitung-pemilik", "Jurnal 1\nlepas\n", "+Jurnal\nTidak ada salinan\nPemilik: 1\n-Jurnal\nAsli dilepas\nSisa pemilik: 0\nTamat"),
    ("larik-bool", "bool 6\n1 0 1 1 0 0\n", "101100\nUkuran: 6\nBenar: 3"), ("larik-bool", "int 4\n7 -2 7 10\n", "7 -2 7 10\nUkuran: 4"),
    ("kotak-pointer", "int 5\n3\nsalinan\npointer\nsalinan\n", "salinan: 10, x = 5\npointer: 10, x = 10\nsalinan: 20, x = 10"),
    ("kotak-pointer", "kata ab\n1\npointer\n", "pointer: abab, x = abab"),
    ("daftar-berantai-generik", "int\nbelakang 5\ndepan 3\nbelakang 8\ncetak\nhapus\nselesai\n", "[3 -> 5 -> 8]\n[5 -> 8]\nUkuran: 2"),
    ("jendela-geser", "3 5\n4 1 7 2 5\n", "[4] jumlah 4\n[4 1] jumlah 5\n[4 1 7] jumlah 12\n[1 7 2] jumlah 10\n[7 2 5] jumlah 14"),
    ("katalog-buku", "6\n8 3 8 12 3 5\n3\n5 9 1\n", "Katalog: 3 5 8 12\n5: ada, urutan 2\n9: tidak ada, 3 lebih kecil\n1: tidak ada, 0 lebih kecil"),
    ("bentuk-pintar", "3\npersegi 4\npanjang 2 5\nsegitiga 6 3\n", "persegi: 16\npersegi panjang: 10\nsegitiga: 9\nTotal: 35\n-segitiga 9\n-persegi panjang 10\nJuara: persegi 16\n-persegi 16"),
    ("pasangan-khusus", "4\nint 3 int 9\nkata api kata air\nint 3 kata api\nkar b kar k\n", "bilangan: 3 9, jumlah 12\nsejenis: api air, terbesar api\ncampuran: 3 | api\nsejenis: b k, terbesar k"),
    ("daftar-terurut", "int\nsisip 7\nsisip 2\nsisip 7\nsisip 5\ncetak\nhapus 7\nhapus 4\ncari 2\nselesai\n", "[2, 5, 7, 7]\nDihapus: 7\nTidak ada: 4\nAda: 2\n[2, 5, 7]\nUkuran: 3"),
    ("tumpukan-dua-tipe", "([]{})\n5\n3 4 + 2 *\n", "Kurung: seimbang\nHasil: 14"), ("tumpukan-dua-tipe", "(]\n3\n2 9 -\n", "Kurung: tidak seimbang\nHasil: -7"),
    ("objek-fungsi", "5\n12 30 7 45 30\n25\n", "Lebih dari 25: 3\nPertama: 30 di posisi 2\nJumlah: 124\nGenap: 3\nMenurun: 45 30 30 12 7"),
    ("nilai-per-mahasiswa", "5\nBudi 80\nAndi 90\nBudi 70\nCitra 85\nAndi 60\n", "Andi: 2 nilai, total 150, tertinggi 90\nBudi: 2 nilai, total 150, tertinggi 80\nCitra: 1 nilai, total 85, tertinggi 85\nTerbaik: Andi"),
    ("pemantau-lemah", "buat log\npinjam log\nkembali log\nbuat peta\nkembali log\ncek log\npinjam log\nselesai\n", "+log\nlog dipinjam, pemilik 2\nlog dikembalikan, pemilik 1\n+peta\n-log\nlog dikembalikan, pemilik 0\nlog: hilang\nlog sudah tidak ada\nMasih hidup: 1\n-peta"),
    ("daftar-beriterator", "4\n4 9 2 7\n3\napi angin laut\n3\n9 laut\n", "Bilangan: 4 9 2 7\nKata: api angin laut\nBilangan > 3: 3\nKata lebih panjang dari 3: 2\nCari 9: ada, sesudahnya 2\nCari laut: ada, di ujung"),
    ("pendaftaran-kuliah", "2\nambil Budi PBO\nambil Andi PBO\nambil Citra PBO\nambil Budi SDA\nambil Budi PBO\nbersama PBO SDA\nlepas Andi SDA\npeserta PBO\npeserta BD\nselesai\n", "Budi masuk PBO\nAndi masuk PBO\nPBO penuh\nBudi masuk SDA\nBudi sudah di PBO\nBersama: Budi\nAndi tidak di SDA\nPBO: Andi Budi\nBD: kosong\nRekap:\nPBO 2\nSDA 1"),
    ("klasemen-liga", "3\nGaruda 2 Elang 1\nElang 3 Macan 3\nMacan 0 Garuda 0\n", "1. Garuda main 2 poin 4 selisih 1 gol 2\n2. Macan main 2 poin 2 selisih 0 gol 3\n3. Elang main 2 poin 1 selisih -1 gol 4"),
    ("rantai-unik", "belakang 5\nbelakang 8\ndepan 3\nbelakang 9\ncetak\nhapus\npotong 1\ndepan 7\nselesai\n", "[3 5 8 9]\n-3\n-8\n-9\nSelesai\n-7\n-5"),
]
