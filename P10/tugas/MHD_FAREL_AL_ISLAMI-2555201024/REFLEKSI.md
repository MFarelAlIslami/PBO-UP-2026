# Refleksi Praktikum P10

## 1. Hal yang Dipelajari
Saya mempelajari cara membuat hierarki exception khusus, membedakan kesalahan data dengan pelanggaran aturan usaha, menggunakan `raise ... from` untuk menyimpan penyebab exception, serta menerapkan context manager untuk menjaga konsistensi transaksi. Saya juga mempelajari cara menerjemahkan exception menjadi pesan yang mudah dipahami pengguna.

## 2. Kesulitan yang Dihadapi
Kesulitan yang saya hadapi adalah menentukan jenis exception yang sesuai untuk setiap kesalahan, memahami hubungan pewarisan antarclass exception, dan menerapkan rollback ketika transaksi gagal tanpa menghilangkan penyebab kesalahan.

## 3. Cara Mengatasi Kesulitan
Saya mempelajari kembali panduan praktikum, memperbaiki implementasi secara bertahap, menambahkan pengujian untuk kesalahan data dan aturan usaha, serta menjalankan pemeriksa PBO, Ruff, mypy, dan pytest untuk memeriksa hasilnya.

## 4. Hasil yang Diperoleh
Saya berhasil menerapkan hierarki exception pada SIPALA dan Kios, validasi data alat, penyewa, dan produk, pembacaan nominal rupiah dengan penyebab exception, penerjemah pesan kesalahan untuk pemilik Kios, serta transaksi yang dapat melakukan rollback ketika terjadi kegagalan.

## 5. Evaluasi
Praktikum ini membantu saya memahami bahwa penanganan kesalahan yang terstruktur dan transaksi yang aman membuat program lebih mudah diuji, dipelihara, dan dikembangkan. Pengujian juga membantu memastikan bahwa setiap jenis kesalahan ditangani sesuai dengan aturan bisnisnya.
