"""
utils.py
Modul utilitas: fungsi-fungsi pembantu umum yang dipakai modul lain.
"""

import json
import os


# ─── Path file data ────────────────────────────────────────────────────────────
BASE_DIR       = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PEMILIH   = os.path.join(BASE_DIR, "data", "pemilih.json")
FILE_CALON     = os.path.join(BASE_DIR, "data", "calon.json")


# ─── Baca & Simpan JSON ────────────────────────────────────────────────────────

def baca_json(filepath: str) -> list:
    """
    Membaca file JSON dan mengembalikan list of dictionaries.
    Jika file tidak ditemukan, kembalikan list kosong.

    Parameter:
        filepath (str): path lengkap ke file JSON

    Return:
        list: isi file JSON
    """
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def simpan_json(filepath: str, data: list) -> None:
    """
    Menyimpan list of dictionaries ke file JSON dengan format rapi.

    Parameter:
        filepath (str): path lengkap ke file JSON
        data     (list): data yang akan disimpan
    """
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# ─── Tampilan Terminal ─────────────────────────────────────────────────────────

def garis(karakter: str = "=", panjang: int = 55) -> None:
    """Cetak garis pemisah di terminal."""
    print(karakter * panjang)


def header(judul: str) -> None:
    """Cetak header dengan garis atas-bawah."""
    garis()
    print(f"  {judul.upper()}")
    garis()


def pesan_sukses(teks: str) -> None:
    print(f"\n  [OK]  {teks}\n")


def pesan_error(teks: str) -> None:
    print(f"\n  [!!]  {teks}\n")


def tekan_enter() -> None:
    """Tunggu pengguna menekan Enter sebelum lanjut."""
    input("\n  Tekan Enter untuk melanjutkan...")
