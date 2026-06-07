"""
main.py
Program utama Sistem Simulasi E-Voting
Pemilihan Ketua Organisasi Mahasiswa

Cara menjalankan:
    python main.py

Struktur menu:
    [1] Daftar Pemilih
    [2] Tambah Pemilih
    [3] Daftar Calon
    [4] Tambah Calon
    [5] Lakukan Voting
    [6] Hasil Sementara
    [7] Statistik Pemilu
    [8] Export Laporan
    [0] Keluar
"""

# ── Import modul terpisah ──────────────────────────────────────────────────────
from modul.utils      import header, garis, pesan_error
from modul.pemilih    import tampilkan_daftar_pemilih, tambah_pemilih
from modul.calon      import tampilkan_daftar_calon, tambah_calon
from modul.voting     import lakukan_voting
from modul.statistik  import (
    tampilkan_hasil_sementara,
    tampilkan_statistik_pemilu,
    export_laporan
)


# ─── Fungsi Menu ───────────────────────────────────────────────────────────────

def tampilkan_menu() -> None:
    """Menampilkan menu utama sistem e-voting."""
    print()
    garis("=")
    print("   SISTEM E-VOTING — PEMILIHAN KETUA ORGANISASI")
    print("              Universitas Nusa Putra")
    garis("=")
    print("  [1]  Lihat Daftar Pemilih")
    print("  [2]  Tambah Pemilih Baru")
    garis("-")
    print("  [3]  Lihat Profil Calon Ketua")
    print("  [4]  Tambah Calon Baru")
    garis("-")
    print("  [5]  Lakukan Voting")
    garis("-")
    print("  [6]  Hasil Sementara Voting")
    print("  [7]  Statistik Pemilu Lengkap")
    print("  [8]  Export Laporan ke File")
    garis("-")
    print("  [0]  Keluar")
    garis("=")


def main() -> None:
    """Loop utama program."""
    # Mapping pilihan menu ke fungsi yang dipanggil
    menu_aksi: dict = {
        "1": tampilkan_daftar_pemilih,
        "2": tambah_pemilih,
        "3": tampilkan_daftar_calon,
        "4": tambah_calon,
        "5": lakukan_voting,
        "6": tampilkan_hasil_sementara,
        "7": tampilkan_statistik_pemilu,
        "8": export_laporan,
    }

    while True:
        tampilkan_menu()
        pilihan: str = input("  Masukkan pilihan [0-8] : ").strip()

        if pilihan == "0":
            print("\n  Terima kasih telah menggunakan sistem e-voting.")
            print("  Sampai jumpa!\n")
            break
        elif pilihan in menu_aksi:
            menu_aksi[pilihan]()   # panggil fungsi sesuai pilihan
        else:
            pesan_error("Pilihan tidak valid. Masukkan angka 0-8.")


# ─── Entry Point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
