"""
voting.py
Modul proses e-voting:
  - Validasi ID pemilih dan ID calon
  - Cek pemilih belum pernah memilih
  - Catat suara dan update status pemilih
"""

from modul.utils      import header, garis, pesan_sukses, pesan_error, tekan_enter
from modul.pemilih    import cari_pemilih, tandai_sudah_memilih
from modul.calon      import get_semua_calon, cari_calon, tambah_suara


def lakukan_voting() -> None:
    """
    Alur lengkap proses voting:
      1. Input & validasi ID pemilih
      2. Cek pemilih belum memilih
      3. Tampilkan daftar calon
      4. Input & validasi ID calon pilihan
      5. Konfirmasi pilihan
      6. Simpan suara dan update status
    """
    header("Proses E-Voting")

    # ── Langkah 1: Input ID Pemilih ──────────────────────────────
    id_pemilih = input("  Masukkan ID Pemilih Anda : ").strip().upper()

    if not id_pemilih:
        pesan_error("ID Pemilih tidak boleh kosong.")
        tekan_enter()
        return

    # ── Langkah 2: Validasi pemilih ada di database ───────────────
    pemilih = cari_pemilih(id_pemilih)

    if pemilih is None:
        pesan_error(f"ID Pemilih '{id_pemilih}' tidak terdaftar dalam sistem.")
        tekan_enter()
        return

    # ── Langkah 3: Cek sudah pernah memilih ──────────────────────
    if pemilih["sudah_memilih"]:    # nilai bool: True = sudah
        pesan_error(
            f"Pemilih '{pemilih['nama']}' sudah menggunakan hak suara.\n"
            "  Setiap pemilih hanya boleh memilih SATU KALI."
        )
        tekan_enter()
        return

    print(f"\n  Selamat datang, {pemilih['nama']} ({pemilih['jurusan']})")
    garis("-")

    # ── Langkah 4: Tampilkan daftar calon ────────────────────────
    calon_list = get_semua_calon()

    if not calon_list:
        pesan_error("Belum ada data calon. Hubungi panitia.")
        tekan_enter()
        return

    print("\n  === DAFTAR CALON KETUA ===\n")
    for c in calon_list:
        print(f"  ID    : {c['id']}")
        print(f"  Nama  : {c['nama']}  |  {c['jurusan']}")
        print(f"  Visi  : {c['visi']}")
        print(f"  Misi  : {c['misi']}")
        garis("-")

    # ── Langkah 5: Input ID Calon Pilihan ────────────────────────
    id_calon = input("  Masukkan ID Calon pilihan Anda : ").strip().upper()

    if not id_calon:
        pesan_error("ID Calon tidak boleh kosong. Voting dibatalkan.")
        tekan_enter()
        return

    # ── Langkah 6: Validasi calon ada di database ────────────────
    calon = cari_calon(id_calon)

    if calon is None:
        pesan_error(f"ID Calon '{id_calon}' tidak valid. Voting dibatalkan.")
        tekan_enter()
        return

    # ── Langkah 7: Konfirmasi pilihan ────────────────────────────
    print(f"\n  Anda akan memilih  : {calon['nama']} ({calon['id']})")
    konfirmasi = input("  Konfirmasi pilihan? (y/n) : ").strip().lower()

    if konfirmasi != "y":
        print("\n  Voting dibatalkan.")
        tekan_enter()
        return

    # ── Langkah 8: Simpan suara ───────────────────────────────────
    tambah_suara(id_calon)            # update jumlah_suara calon
    tandai_sudah_memilih(id_pemilih)  # update sudah_memilih pemilih

    pesan_sukses(
        f"Suara Anda untuk '{calon['nama']}' berhasil dicatat!\n"
        "  Terima kasih telah berpartisipasi dalam e-voting."
    )
    tekan_enter()
