#!/usr/bin/env python3
"""Menyusun docs/soal/ddp101-pertemuan-15.json.

DDP101 pertemuan 15 — kompilasi ulangan menjelang UAS (keputusan pemilik
2026-12-04): 32 soal yang DISALIN dari pertemuan 9–14, tanpa soal baru. Satu
soal hanya bisa terpasang di satu pertemuan, jadi salinannya menjadi soal
tersendiri di pertemuan 15 (slug sama; slug unik per pertemuan). Karena versi
soalnya lain, data tiap mahasiswa berbeda dari yang ia kerjakan di pertemuan
asalnya.

Yang disalin apa adanya: generator, solusi referensi, tingkat, mode banding,
batas waktu, konsep yang disyaratkan (bila ada), dan ketiga teks. Yang
ditambahkan: satu baris di awal pernyataan yang menyebut pertemuan asal.

Pembagian (8 / 8 / 6 / 6 / 4): pertemuan 9, 10, 13, 14 masing-masing lima soal,
11 dan 12 masing-masing enam. Berkas JSON pertemuan asal harus sudah ada.

    python3 docs/soal/buat-ddp101-pertemuan-15.py
"""
import json
from pathlib import Path

import bangun

TOPIK = {
    9: ("Array Satu Dimensi", "One-Dimensional Arrays", "المصفوفات أحادية البعد"),
    10: ("Array Multidimensi", "Multidimensional Arrays", "المصفوفات متعددة الأبعاد"),
    11: ("Pointer dan Memori Dinamis", "Pointers and Dynamic Memory", "المؤشرات والذاكرة الديناميكية"),
    12: ("Struct, Union, Typedef", "Struct, Union, Typedef", "struct و union و typedef"),
    13: ("Pengenalan OOP", "Introduction to OOP", "مقدمة في البرمجة الكائنية"),
    14: ("File Handling dan Exception", "File Handling and Exceptions", "التعامل مع الملفات والاستثناءات"),
}

# (pertemuan asal, slug), berurutan menurut tingkat.
PILIH = {
    "mudah_sekali": [(9, "terkecil-dan-posisinya"), (9, "hitung-kemunculan"), (10, "jumlah-tiap-baris"), (10, "diagonal-utama"),
                     (11, "ubah-lewat-pointer"), (12, "data-mahasiswa"), (13, "luas-persegi-panjang"), (14, "jumlah-dari-berkas")],
    "mudah": [(9, "terbesar-kedua"), (10, "transpose"), (11, "saring-genap"), (11, "panjang-teks"),
              (12, "nilai-tertinggi-kelas"), (12, "status-pesanan"), (13, "rekening-sederhana"), (14, "indeks-aman")],
    "mudah_sedang": [(9, "sisip-elemen"), (10, "kali-dua-matriks"), (11, "array-tumbuh"), (12, "urut-harga"),
                     (13, "tangki-bensin"), (14, "lulus-dan-gagal")],
    "sedang": [(9, "gabung-terurut"), (10, "urutan-spiral"), (11, "baris-bergerigi"), (12, "peringkat-kelas"),
               (13, "tumpukan"), (14, "data-rusak")],
    "sulit": [(11, "tumpukan-dinamis"), (12, "inventaris-gudang"), (13, "kalkulator-pecahan"), (14, "buku-kas")],
}

SUMBER = {}


def asal(n: int) -> dict:
    if n not in SUMBER:
        data = json.loads(Path(__file__).with_name(f"ddp101-pertemuan-{n}.json").read_text(encoding="utf-8"))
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

bangun.tulis(__file__, "DDP101", 15, "cpp", {"mudah_sekali": 8, "mudah": 8, "mudah_sedang": 6, "sedang": 6, "sulit": 4})
