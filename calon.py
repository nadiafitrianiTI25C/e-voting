"""
calon.py
Modul untuk mengelola data calon ketua organisasi:
  - Tampilkan profil calon beserta visi misi
  - Tambah calon baru
  - Cari calon berdasarkan ID
  - Update jumlah suara
"""

from modul.utils import (
    baca_json, simpan_json,
    FILE_CALON,
    header, garis, pesan_sukses, pesan_error, tekan_enter
)


# ─── Fungsi Utama ──────────────────────────────────────────────────────────────

def get_semua_calon() -> list:
    """
    Membaca dan mengembalikan seluruh data calon dari file JSON.

    Return:
        list of dict: daftar calon ketua
    """
    return baca_json(FILE_CALON)


def cari_calon(id_calon: str) -> dict | None:
    """
    Mencari calon berdasarkan ID.

    Parameter:
        id_calon (str): ID calon, contoh "CL001"

    Return:
        dict | None
    """
    calon_list = get_semua_calon()
    for calon in calon_list:
        if calon["id"].upper() == id_calon.upper():
            return calon
    return None


def tambah_suara(id_calon: str) -> bool:
    """
    Menambah jumlah_suara calon sebanyak 1 setelah menerima suara.

    Parameter:
        id_calon (str): ID calon yang dipilih

    Return:
        bool: True jika berhasil
    """
    calon_list = get_semua_calon()
    ditemukan = False

    for calon in calon_list:
        if calon["id"].upper() == id_calon.upper():
            calon["jumlah_suara"] += 1    # int += int
            ditemukan = True
            break

    if ditemukan:
        simpan_json(FILE_CALON, calon_list)

    return ditemukan


# ─── Menu Interaktif ───────────────────────────────────────────────────────────

def tampilkan_daftar_calon() -> None:
    """Menampilkan daftar ringkas semua calon."""
    header("Daftar Calon Ketua Organisasi")
    calon_list = get_semua_calon()

    if not calon_list:
        pesan_error("Belum ada data calon.")
        return

    for i, c in enumerate(calon_list, start=1):
        print(f"  [{i}] ID : {c['id']}")
        print(f"      Nama    : {c['nama']}  ({c['jurusan']})")
        print(f"      Visi    : {c['visi']}")
        print(f"      Misi    : {c['misi']}")
        print(f"      Suara   : {c['jumlah_suara']}")
        garis("-")

    tekan_enter()


def tambah_calon() -> None:
    """Formulir interaktif untuk mendaftarkan calon baru."""
    header("Tambah Calon Ketua Baru")
    calon_list = get_semua_calon()

    # Buat ID otomatis: CL004, CL005, dst
    nomor_urut = len(calon_list) + 1
    id_baru    = f"CL{nomor_urut:03d}"

    # Cek jika ID sudah ada (kemungkinan kecil tapi diantisipasi)
    while cari_calon(id_baru) is not None:
        nomor_urut += 1
        id_baru = f"CL{nomor_urut:03d}"

    print(f"  ID Calon otomatis: {id_baru}\n")

    nama    = input("  Nama Lengkap Calon : ").strip()
    jurusan = input("  Jurusan            : ").strip()
    visi    = input("  Visi               : ").strip()
    misi    = input("  Misi               : ").strip()

    if not nama or not jurusan or not visi or not misi:
        pesan_error("Semua field wajib diisi. Calon tidak ditambahkan.")
        tekan_enter()
        return

    # Struktur data sesuai spesifikasi soal
    calon_baru: dict = {
        "id"           : id_baru,
        "nama"         : nama,
        "jurusan"      : jurusan,
        "visi"         : visi,
        "misi"         : misi,
        "jumlah_suara" : 0          # tipe data: int, default 0
    }

    calon_list.append(calon_baru)
    simpan_json(FILE_CALON, calon_list)
    pesan_sukses(f"Calon '{nama}' berhasil didaftarkan dengan ID {id_baru}!")
    tekan_enter()
