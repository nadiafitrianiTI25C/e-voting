"""
pemilih.py
Modul untuk mengelola data pemilih:
  - Tampilkan daftar pemilih
  - Tambah pemilih baru
  - Cari pemilih berdasarkan ID
  - Validasi ID unik
"""

from modul.utils import (
    baca_json, simpan_json,
    FILE_PEMILIH,
    header, garis, pesan_sukses, pesan_error, tekan_enter
)


# ─── Fungsi Utama ──────────────────────────────────────────────────────────────

def get_semua_pemilih() -> list:
    """
    Membaca dan mengembalikan seluruh data pemilih dari file JSON.

    Return:
        list of dict: daftar pemilih
    """
    return baca_json(FILE_PEMILIH)


def cari_pemilih(id_pemilih: str) -> dict | None:
    """
    Mencari satu pemilih berdasarkan ID (case-insensitive).

    Parameter:
        id_pemilih (str): ID yang dicari, contoh "PM001"

    Return:
        dict  : data pemilih jika ditemukan
        None  : jika tidak ditemukan
    """
    pemilih_list = get_semua_pemilih()
    for pemilih in pemilih_list:
        if pemilih["id"].upper() == id_pemilih.upper():
            return pemilih
    return None


def id_sudah_ada(id_baru: str) -> bool:
    """
    Mengecek apakah ID sudah terdaftar (untuk validasi duplikasi).

    Parameter:
        id_baru (str): ID yang ingin dicek

    Return:
        bool: True jika ID sudah ada
    """
    return cari_pemilih(id_baru) is not None


def tandai_sudah_memilih(id_pemilih: str) -> bool:
    """
    Mengubah status sudah_memilih menjadi True setelah voting.

    Parameter:
        id_pemilih (str): ID pemilih yang telah voting

    Return:
        bool: True jika berhasil diupdate
    """
    pemilih_list = get_semua_pemilih()
    ditemukan = False

    for pemilih in pemilih_list:
        if pemilih["id"].upper() == id_pemilih.upper():
            pemilih["sudah_memilih"] = True
            ditemukan = True
            break

    if ditemukan:
        simpan_json(FILE_PEMILIH, pemilih_list)

    return ditemukan


# ─── Menu Interaktif ───────────────────────────────────────────────────────────

def tampilkan_daftar_pemilih() -> None:
    """Menampilkan tabel semua pemilih beserta statusnya."""
    header("Daftar Pemilih Terdaftar")
    pemilih_list = get_semua_pemilih()

    if not pemilih_list:
        pesan_error("Belum ada data pemilih.")
        return

    # Header tabel
    print(f"  {'No':<4} {'ID':<8} {'Nama':<22} {'Jurusan':<6} {'Status'}")
    garis("-")
    for i, p in enumerate(pemilih_list, start=1):
        status = "Sudah Memilih" if p["sudah_memilih"] else "Belum Memilih"
        print(f"  {i:<4} {p['id']:<8} {p['nama']:<22} {p['jurusan']:<6} {status}")

    garis("-")
    total   = len(pemilih_list)
    sudah   = sum(1 for p in pemilih_list if p["sudah_memilih"])
    belum   = total - sudah
    print(f"  Total: {total} pemilih  |  Sudah: {sudah}  |  Belum: {belum}")
    garis()
    tekan_enter()


def tambah_pemilih() -> None:
    """Formulir interaktif untuk menambah pemilih baru."""
    header("Tambah Pemilih Baru")
    pemilih_list = get_semua_pemilih()

    # Input ID
    while True:
        id_baru = input("  Masukkan ID Pemilih (contoh PM009) : ").strip().upper()
        if not id_baru:
            pesan_error("ID tidak boleh kosong.")
            continue
        if id_sudah_ada(id_baru):
            pesan_error(f"ID '{id_baru}' sudah terdaftar. Gunakan ID lain.")
            continue
        break

    nama    = input("  Masukkan Nama Lengkap               : ").strip()
    jurusan = input("  Masukkan Jurusan (TI/SI/MI)         : ").strip().upper()

    # Validasi nama & jurusan tidak kosong
    if not nama or not jurusan:
        pesan_error("Nama dan jurusan tidak boleh kosong. Pemilih tidak ditambahkan.")
        tekan_enter()
        return

    # Buat data pemilih baru sesuai struktur yang diminta
    pemilih_baru: dict = {
        "id"            : id_baru,
        "nama"          : nama,
        "jurusan"       : jurusan,
        "sudah_memilih" : False          # tipe data: bool
    }

    pemilih_list.append(pemilih_baru)
    simpan_json(FILE_PEMILIH, pemilih_list)
    pesan_sukses(f"Pemilih '{nama}' dengan ID {id_baru} berhasil ditambahkan!")
    tekan_enter()
