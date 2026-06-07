"""
statistik.py
Modul analisis dan statistik pemilu:
  - Total pemilih & partisipasi
  - Hasil sementara per calon + bar chart ASCII
  - Pemenang (calon suara terbanyak)
  - Export laporan ke file .txt
"""

from modul.utils   import header, garis, pesan_error, tekan_enter, BASE_DIR
from modul.pemilih import get_semua_pemilih
from modul.calon   import get_semua_calon

import os


# ─── Fungsi Kalkulasi ──────────────────────────────────────────────────────────

def hitung_statistik() -> dict:
    """
    Menghitung semua statistik pemilu.

    Return:
        dict berisi:
          - total_pemilih    (int)
          - sudah_memilih    (int)
          - belum_memilih    (int)
          - persentase       (float)
          - total_suara      (int)
          - calon_list       (list of dict, diurutkan suara terbanyak)
          - pemenang         (dict | None)
    """
    pemilih_list : list = get_semua_pemilih()
    calon_list   : list = get_semua_calon()

    total_pemilih : int   = len(pemilih_list)
    sudah_memilih : int   = sum(1 for p in pemilih_list if p["sudah_memilih"])
    belum_memilih : int   = total_pemilih - sudah_memilih
    total_suara   : int   = sum(c["jumlah_suara"] for c in calon_list)

    # Hitung persentase partisipasi (hindari pembagian nol)
    persentase : float = (sudah_memilih / total_pemilih * 100) if total_pemilih > 0 else 0.0

    # Urutkan calon berdasarkan suara terbanyak (descending)
    calon_sorted : list = sorted(calon_list, key=lambda c: c["jumlah_suara"], reverse=True)

    # Pemenang: calon dengan suara terbanyak (jika ada suara masuk)
    pemenang : dict | None = calon_sorted[0] if calon_sorted and total_suara > 0 else None

    return {
        "total_pemilih" : total_pemilih,
        "sudah_memilih" : sudah_memilih,
        "belum_memilih" : belum_memilih,
        "persentase"    : persentase,
        "total_suara"   : total_suara,
        "calon_list"    : calon_sorted,
        "pemenang"      : pemenang,
    }


def buat_bar_ascii(jumlah: int, total: int, lebar: int = 25) -> str:
    """
    Membuat bar chart ASCII proporsional.

    Parameter:
        jumlah (int)  : suara calon
        total  (int)  : total suara keseluruhan
        lebar  (int)  : lebar maksimum bar

    Return:
        str: bar ascii + persentase, contoh  [########     ] 62.5%
    """
    if total == 0:
        return f"  [{'─' * lebar}]  0.0%"

    persen : float = jumlah / total * 100
    penuh  : int   = int(persen / 100 * lebar)
    kosong : int   = lebar - penuh
    bar    : str   = "#" * penuh + " " * kosong
    return f"  [{bar}]  {persen:.1f}%"


# ─── Tampilan Interaktif ───────────────────────────────────────────────────────

def tampilkan_hasil_sementara() -> None:
    """Menampilkan hasil voting sementara semua calon."""
    header("Hasil Sementara E-Voting")
    stat = hitung_statistik()

    if not stat["calon_list"]:
        pesan_error("Belum ada data calon.")
        tekan_enter()
        return

    print(f"  Total suara masuk : {stat['total_suara']}\n")
    garis("-")

    for c in stat["calon_list"]:
        bar = buat_bar_ascii(c["jumlah_suara"], stat["total_suara"])
        print(f"  {c['id']}  {c['nama']}")
        print(f"  Suara   : {c['jumlah_suara']} suara")
        print(f"  {bar}")
        garis("-")

    tekan_enter()


def tampilkan_statistik_pemilu() -> None:
    """Menampilkan statistik lengkap partisipasi dan pemenang sementara."""
    header("Statistik Pemilu")
    stat = hitung_statistik()

    # ── Partisipasi ────────────────────────────────────────────────
    print("  PARTISIPASI PEMILIH")
    garis("-")
    print(f"  Total Pemilih Terdaftar : {stat['total_pemilih']} orang")
    print(f"  Sudah Memilih           : {stat['sudah_memilih']} orang")
    print(f"  Belum Memilih           : {stat['belum_memilih']} orang")
    print(f"  Persentase Partisipasi  : {stat['persentase']:.2f}%")

    # Bar partisipasi
    bar_part = buat_bar_ascii(stat["sudah_memilih"], stat["total_pemilih"])
    print(f"  {bar_part}")
    garis("-")

    # ── Calon ──────────────────────────────────────────────────────
    print("\n  PEROLEHAN SUARA PER CALON")
    garis("-")
    for i, c in enumerate(stat["calon_list"], start=1):
        bar = buat_bar_ascii(c["jumlah_suara"], stat["total_suara"])
        persen = (c["jumlah_suara"] / stat["total_suara"] * 100) if stat["total_suara"] > 0 else 0.0
        print(f"  #{i}  {c['nama']} ({c['id']})")
        print(f"       Suara : {c['jumlah_suara']}  ({persen:.1f}%)")
        print(f"      {bar}")
        garis("-")

    # ── Pemenang Sementara ────────────────────────────────────────
    if stat["pemenang"]:
        print(f"\n  >> UNGGUL SEMENTARA: {stat['pemenang']['nama']} "
              f"dengan {stat['pemenang']['jumlah_suara']} suara <<\n")
    else:
        print("\n  Belum ada suara yang masuk.\n")

    tekan_enter()


def export_laporan() -> None:
    """Menyimpan laporan statistik ke file laporan.txt."""
    header("Export Laporan")
    stat = hitung_statistik()

    baris : list = [
        "=" * 55,
        "  LAPORAN HASIL E-VOTING",
        "  Sistem Simulasi Pemilihan Ketua Organisasi Mahasiswa",
        "=" * 55,
        "",
        f"  Total Pemilih     : {stat['total_pemilih']}",
        f"  Sudah Memilih     : {stat['sudah_memilih']}",
        f"  Belum Memilih     : {stat['belum_memilih']}",
        f"  Partisipasi       : {stat['persentase']:.2f}%",
        f"  Total Suara Masuk : {stat['total_suara']}",
        "",
        "-" * 55,
        "  PEROLEHAN SUARA",
        "-" * 55,
    ]

    for c in stat["calon_list"]:
        persen = (c["jumlah_suara"] / stat["total_suara"] * 100) if stat["total_suara"] > 0 else 0.0
        baris.append(f"  {c['id']}  {c['nama']}")
        baris.append(f"       Suara : {c['jumlah_suara']}  ({persen:.1f}%)")
        baris.append("")

    if stat["pemenang"]:
        baris += [
            "-" * 55,
            f"  PEMENANG SEMENTARA: {stat['pemenang']['nama']}",
            f"  ({stat['pemenang']['jumlah_suara']} suara)",
            "-" * 55,
        ]

    path_laporan : str = os.path.join(BASE_DIR, "laporan.txt")
    with open(path_laporan, "w", encoding="utf-8") as f:
        f.write("\n".join(baris))

    print(f"\n  Laporan berhasil disimpan di: {path_laporan}\n")
    tekan_enter()
