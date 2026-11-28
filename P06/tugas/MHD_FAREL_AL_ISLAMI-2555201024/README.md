# Praktikum P06 – Pemrograman Berorientasi Objek

**Nama:** MHD FAREL AL ISLAMI  
**NIM:** 2555201024  
**Mata Kuliah:** Pemrograman Berorientasi Objek  
**Praktikum:** P06 – Pewarisan dan Polimorfisme

## Deskripsi

Proyek ini merupakan hasil pengerjaan Praktikum P06 yang menerapkan konsep pemrograman berorientasi objek menggunakan Python.

Materi utama yang diterapkan meliputi:
- Pewarisan (*inheritance*).
- Penggunaan konstruktor kelas induk dengan `super()`.
- Penulisan ulang metode (*method overriding*).
- Polimorfisme.
- Metode khusus (*special methods*).
- Validasi data dan pengolahan CSV.
- Pengujian unit menggunakan `pytest`.

## Struktur Program

### 1. Hierarki Alat Tani

Kelas induk:
- `AlatTani`

Kelas turunan:
- `Traktor`
- `PompaAir`
- `Perontok`

Setiap kelas turunan memiliki karakteristik dan perhitungan biaya sewa masing-masing.

### 2. Hierarki Pegawai

Kelas induk:
- `Pegawai`

Kelas turunan:
- `PegawaiLapangan`
- `PegawaiPenyuluh`
- `PegawaiStruktural`

Setiap kelas turunan memiliki aturan perhitungan penghasilan yang berbeda sesuai karakteristik pegawai.

## Teknologi

- Python 3
- pytest
- Ruff
- Mypy

## Cara Menjalankan

Jalankan pengujian seluruh program:

```powershell
python -m pytest -v
```

Periksa kualitas kode menggunakan Ruff:

```powershell
python -m ruff check src tests
```

Periksa tipe data menggunakan Mypy:

```powershell
python -m mypy src
```

Jalankan pemeriksa disiplin PBO dari folder tugas:

```powershell
python ..\..\materi\periksa_pbo.py src --profil p06
```

## Hasil Pengujian

Hasil pemeriksaan terakhir:

| Pemeriksaan | Hasil |
|---|---|
| Ruff | All checks passed |
| Mypy | No issues found |
| Pytest | 99 passed |
| Pemeriksa PBO | LOLOS |
| Jumlah berkas sumber | 17 |
| Jumlah kelas terdeteksi | 15 |

## Kesimpulan

Praktikum P06 menerapkan konsep pewarisan dan polimorfisme melalui dua hierarki kelas, yaitu hierarki alat tani dan hierarki pegawai.

Seluruh pengujian dan pemeriksaan kode yang dijalankan berhasil dilalui.

---

**MHD FAREL AL ISLAMI – 2555201024**