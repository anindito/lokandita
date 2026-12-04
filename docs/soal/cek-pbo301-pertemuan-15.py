"""Perhitungan terpisah untuk PBO301 pertemuan 15, dipakai oleh periksa.py.

Pertemuan 15 adalah salinan soal pertemuan 7 dan 9–14, jadi JAWAB dan CONTOH
tiap soal diambil dari berkas cek pertemuan asalnya, menurut daftar PILIH di
buat-pbo301-pertemuan-15.py. Tidak ada perhitungan baru di sini.
"""
import ast
import importlib.util
from pathlib import Path

_SINI = Path(__file__).parent


def _pilih():
    """Daftar PILIH dibaca dari berkas buat tanpa menjalankannya."""
    pohon = ast.parse((_SINI / "buat-pbo301-pertemuan-15.py").read_text(encoding="utf-8"))
    for simpul in pohon.body:
        if isinstance(simpul, ast.Assign) and simpul.targets[0].id == "PILIH":
            return [ps for daftar in ast.literal_eval(simpul.value).values() for ps in daftar]
    raise RuntimeError("PILIH tidak ditemukan")


def _cek(n):
    spek = importlib.util.spec_from_file_location(f"cek_asal_{n}", _SINI / f"cek-pbo301-pertemuan-{n}.py")
    modul = importlib.util.module_from_spec(spek)
    spek.loader.exec_module(modul)
    return modul


JAWAB = {}
CONTOH = []
_modul = {}
for _n, _slug in _pilih():
    if _n not in _modul:
        _modul[_n] = _cek(_n)
    JAWAB[_slug] = _modul[_n].JAWAB[_slug]
    CONTOH += [c for c in _modul[_n].CONTOH if c[0] == _slug]
