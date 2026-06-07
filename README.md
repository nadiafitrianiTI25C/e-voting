# Sistem Simulasi E-Voting
## Pemilihan Ketua Organisasi Mahasiswa — Universitas Nusa Putra

**Nama**   : Nadia Fitriani  
**Kelas**  : TI25C  
**Matkul** : Pemrograman Python  

---

## Cara Menjalankan

```bash
# 1. Masuk ke folder proyek
cd e_voting

# 2. Jalankan program
python main.py
```

## Struktur Folder

```
e_voting/
├── main.py          # Program utama & menu
├── README.md        # Dokumentasi ini
├── data/
│   ├── pemilih.json # Database pemilih
│   └── calon.json   # Database calon ketua
└── modul/
    ├── __init__.py  # Package marker
    ├── utils.py     # Fungsi utilitas & path file
    ├── pemilih.py   # Manajemen data pemilih
    ├── calon.py     # Manajemen data calon
    ├── voting.py    # Proses voting
    └── statistik.py # Analisis hasil & laporan
```

## Fitur

1. Daftar & tambah pemilih (validasi ID unik)
2. Daftar & tambah calon ketua
3. Proses voting (1 pemilih = 1 suara)
4. Hasil sementara + bar chart ASCII
5. Statistik lengkap + persentase partisipasi
6. Export laporan ke laporan.txt

## Git Commands

```bash
git init
git add .
git commit -m "Initial commit: struktur proyek e-voting"
git add modul/pemilih.py
git commit -m "feat: tambah modul pemilih"
git add modul/voting.py
git commit -m "feat: implementasi proses voting"
```
