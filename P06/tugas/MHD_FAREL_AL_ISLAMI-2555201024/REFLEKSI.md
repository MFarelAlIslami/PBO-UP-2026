# REFLEKSI PRAKTIKUM P06

**Nama:** MHD FAREL AL ISLAMI  
**NIM:** 2555201024  
**Mata Kuliah:** Pemrograman Berorientasi Objek  
**Praktikum:** P06 – Pewarisan dan Polimorfisme

## 1. Hal yang Dipelajari

Pada Praktikum P06, saya mempelajari penerapan konsep pewarisan (*inheritance*) dan polimorfisme dalam pemrograman berorientasi objek menggunakan Python.

Saya memahami bahwa pewarisan memungkinkan sebuah kelas turunan menggunakan atribut dan metode dari kelas induk. Dengan demikian, kode dapat disusun lebih terstruktur dan mengurangi pengulangan.

Saya juga mempelajari penggunaan `super()` untuk memanggil konstruktor maupun metode dari kelas induk serta penerapan *method overriding* untuk menyesuaikan perilaku kelas turunan.

## 2. Penerapan pada Program

Konsep pewarisan diterapkan pada dua kelompok kelas.

Pertama, hierarki alat tani dengan kelas induk `AlatTani` dan kelas turunan `Traktor`, `PompaAir`, serta `Perontok`. Setiap kelas turunan memiliki karakteristik dan perhitungan biaya sewa yang berbeda.

Kedua, hierarki pegawai dengan kelas induk `Pegawai` dan kelas turunan `PegawaiLapangan`, `PegawaiPenyuluh`, serta `PegawaiStruktural`. Setiap jenis pegawai memiliki aturan perhitungan penghasilan masing-masing.

Selain itu, saya menerapkan metode khusus seperti `__str__`, `__repr__`, `__eq__`, dan `__hash__`, serta mempelajari validasi data dan pengolahan data CSV.

## 3. Kendala yang Dihadapi

Selama pengerjaan praktikum, saya mengalami beberapa kendala, antara lain:

1. Memahami hubungan antara kelas induk dan kelas turunan.
2. Menentukan penggunaan `super()` yang tepat.
3. Memperbaiki kesalahan tipe data berdasarkan hasil pemeriksaan Mypy.
4. Menyesuaikan kode dengan aturan kualitas dari Ruff.
5. Menemukan dan memperbaiki karakter BOM yang menyebabkan pemeriksa PBO gagal membaca beberapa file.

Kendala tersebut diselesaikan dengan memeriksa pesan kesalahan, memahami penyebabnya, dan melakukan pengujian ulang.

## 4. Pengujian Program

Saya melakukan pengujian menggunakan beberapa alat:

- Ruff untuk memeriksa kualitas dan gaya penulisan kode.
- Mypy untuk memeriksa konsistensi tipe data.
- Pytest untuk menguji fungsi dan perilaku kelas.
- Pemeriksa disiplin PBO untuk memastikan penerapan konsep berorientasi objek.

Hasil pengujian terakhir menunjukkan 99 pengujian berhasil dijalankan tanpa kegagalan. Pemeriksaan Ruff, Mypy, dan pemeriksa disiplin PBO juga berhasil dilalui.

## 5. Kesimpulan dan Pembelajaran

Melalui Praktikum P06, saya memperoleh pemahaman yang lebih baik mengenai pewarisan, polimorfisme, dan penggunaan metode kelas induk pada Python.

Saya menyadari bahwa penulisan kode tidak hanya harus menghasilkan keluaran yang benar, tetapi juga perlu memperhatikan struktur program, validasi data, konsistensi tipe, dan pengujian.

Praktikum ini membantu saya memahami cara membangun program yang lebih terorganisasi, mudah dikembangkan, dan lebih mudah dipelihara.

---

**MHD FAREL AL ISLAMI – 2555201024**