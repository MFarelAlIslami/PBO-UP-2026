# P07 - Pemrograman Berorientasi Objek

**Nama:** MHD FAREL AL ISLAMI
**NIM:** 2555201024
**Praktikum:** Pemrograman Berorientasi Objek - Pertemuan 7

## Deskripsi

Proyek ini merupakan pengerjaan praktikum P07 yang menerapkan konsep pemrograman berorientasi objek pada sistem penyewaan alat pertanian dan pengelolaan penghasilan pegawai.

## Materi dan Fitur

1. **Polimorfisme:** Mengolah berbagai jenis alat tani melalui kelas `DaftarHarga`.
2. **Duck Typing:** Memahami penggunaan objek berdasarkan perilaku atau metode yang dimilikinya.
3. **Pattern Matching:** Memproses perintah pengguna menggunakan `match-case` pada `PerintahKonsol`.
4. **Single Dispatch:** Memformat nilai berdasarkan tipe data menggunakan `functools.singledispatch`.
5. **Polimorfisme Pegawai:** Mengolah penghasilan berbagai jenis pegawai melalui kelas `PenyusunLaporan`.
6. **Pengujian:** Menggunakan pytest untuk memeriksa fungsi dan perilaku program.

## Struktur Proyek

```text
.
├── src/
│   ├── model/
│   ├── ui/
│   ├── format_nilai.py
│   └── main.py
├── tests/
├── pyproject.toml
├── periksa_pbo.py
├── README.md
├── AI_USAGE.md
└── REFLEKSI.md
```

## Cara Menjalankan

Jalankan perintah berikut dari folder proyek:

```powershell
python -m src.main
```

## Pemeriksaan Kualitas

```powershell
python -m pytest
python -m mypy
ruff check src tests
python periksa_pbo.py src --profil p07
```

## Hasil Pengujian

Pada pemeriksaan terakhir, sebanyak 126 pengujian berhasil dijalankan. Pemeriksaan mypy juga berhasil tanpa masalah pada 33 berkas sumber, dan pemeriksa disiplin PBO profil P07 menyatakan LOLOS.
