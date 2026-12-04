#!/usr/bin/env python3
"""Menyusun docs/soal/pbo301-pertemuan-15.json.

PBO301 pertemuan 15 — kompilasi ulangan menjelang UAS (keputusan pemilik
2026-12-04): 32 soal yang DISALIN dari pertemuan 7 dan 9–14, tanpa soal baru.
Satu soal hanya bisa terpasang di satu pertemuan, jadi salinannya menjadi soal
tersendiri di pertemuan 15 (slug sama; slug unik per pertemuan). Karena versi
soalnya lain, data tiap mahasiswa berbeda dari yang ia kerjakan di pertemuan
asalnya.

Yang disalin apa adanya: generator, solusi referensi, tingkat, mode banding,
batas waktu, konsep yang disyaratkan, dan ketiga teks. Yang ditambahkan: satu
baris di awal pernyataan yang menyebut pertemuan asal.

Pembagian (8 / 8 / 6 / 6 / 4): pertemuan 7 empat soal, 9–12 masing-masing lima,
13 dan 14 masing-masing empat. Berkas JSON pertemuan asal harus sudah ada.

    python3 docs/soal/buat-pbo301-pertemuan-15.py
"""
import json
from pathlib import Path

import bangun

TOPIK = {
    7: ("Polymorphism dan Virtual Functions", "Polymorphism and Virtual Functions", "تعدد الأشكال والدوال الافتراضية"),
    9: ("Abstract Class", "Abstract Classes", "الأصناف المجردة"),
    10: ("Interface", "Interfaces", "الواجهات"),
    11: ("Operator Overloading", "Operator Overloading", "التحميل الزائد للمعاملات"),
    12: ("Templates 1", "Templates 1", "القوالب 1"),
    13: ("Templates 2 — Specialization dan STL", "Templates 2 — Specialisation and the STL", "القوالب 2 — التخصيص ومكتبة STL"),
    14: ("Exception Handling Lanjut", "Advanced Exception Handling", "معالجة الاستثناءات المتقدمة"),
}

# (pertemuan asal, slug), berurutan menurut tingkat.
PILIH = {
    "mudah_sekali": [(7, "luas-lewat-pointer"), (9, "luas-dan-keliling"), (9, "gaji-pegawai"), (10, "terbang-dan-berenang"),
                     (11, "tambah-vektor"), (12, "kotak-sederhana"), (13, "urut-naik-turun"), (14, "galat-stok")],
    "mudah": [(7, "hancur-berurutan"), (9, "tetap-abstrak"), (10, "kasir-pencatat"), (10, "strategi-diskon"),
              (11, "baca-tulis-waktu"), (12, "tumpukan-sederhana"), (13, "frekuensi-kata"), (14, "konstruktor-gagal")],
    "mudah_sedang": [(9, "diskon-berlapis"), (10, "pengamat-suhu"), (11, "hitung-pecahan"), (12, "urutkan-generik"),
                     (13, "bentuk-pintar"), (14, "galat-rekening")],
    "sedang": [(7, "batal-perintah"), (9, "rekening-abstrak"), (10, "validator-sandi"), (11, "matriks-dua-kali-dua"),
               (12, "antrean-generik"), (13, "nilai-per-mahasiswa")],
    "sulit": [(7, "penjadwal-tugas"), (11, "kalkulator-pecahan"), (12, "daftar-terurut"), (14, "bank-paket-transaksi")],
}

SUMBER = {}


def asal(n: int) -> dict:
    if n not in SUMBER:
        data = json.loads(Path(__file__).with_name(f"pbo301-pertemuan-{n}.json").read_text(encoding="utf-8"))
        SUMBER[n] = {p["slug"]: p for p in data["problems"]}
    return SUMBER[n]


for tingkat, daftar in PILIH.items():
    for n, slug in daftar:
        p = json.loads(json.dumps(asal(n)[slug]))  # salinan lepas
        assert p["difficulty"] == tingkat, f"{slug}: tingkat {p['difficulty']}, bukan {tingkat}"
        t_id, t_en, t_ar = TOPIK[n]
        p["translations"]["id"]["statement"] = f"*Ulangan dari pertemuan {n} — {t_id}.*\n\n" + p["translations"]["id"]["statement"]
        p["translations"]["en"]["statement"] = f"*Review of meeting {n} — {t_en}.*\n\n" + p["translations"]["en"]["statement"]
        p["translations"]["ar"]["statement"] = f"*مراجعة للقاء {n} — {t_ar}.*\n\n" + p["translations"]["ar"]["statement"]
        bangun.SOAL.append(p)

bangun.tulis(__file__, "PBO301", 15, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
