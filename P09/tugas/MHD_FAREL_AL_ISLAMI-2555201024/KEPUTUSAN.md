# Keputusan Desain P09

**Nama:** MHD FAREL AL ISLAMI
**NIM:** 2555201024

## 1. Penggunaan Abstract Base Class (ABC)

Saya menggunakan `ABC` pada kelas `AlatTani` karena Traktor, PompaAir, dan Perontok merupakan jenis alat pertanian yang memiliki perilaku dan data dasar yang sama.

Kelas `AlatTani` menyediakan implementasi bersama, seperti validasi lama penyewaan dan perhitungan biaya sewa. Sementara itu, metode `biaya_tambahan()` dan `syarat_pemakaian()` dibuat abstrak agar setiap kelas turunan wajib memberikan implementasinya sendiri.

Dengan demikian, objek `AlatTani` tidak dapat dibuat secara langsung dan setiap alat konkret harus memenuhi kontrak yang ditentukan.

## 2. Penggunaan Protocol

Saya menggunakan `Protocol` pada `Sewaan` karena sistem hanya membutuhkan kontrak berupa atribut `kode`, `nama`, serta metode `biaya_sewa()` dan `keterangan()`.

Saya tidak mewajibkan semua objek sewaan mewarisi kelas yang sama. Contohnya, `GerobakDorong` dapat digunakan oleh `DaftarHarga` dan `Sewa` tanpa harus menjadi turunan `AlatTani`.

Pendekatan ini menerapkan structural typing sehingga kelas dapat memenuhi kontrak berdasarkan anggota yang dimilikinya, bukan berdasarkan hubungan pewarisan.

## 3. Kesimpulan

ABC digunakan ketika diperlukan kelas dasar dengan implementasi bersama dan metode abstrak yang wajib diterapkan kelas turunan. Protocol digunakan ketika diperlukan kontrak perilaku tanpa mewajibkan pewarisan.

Kedua pendekatan tersebut membuat kode lebih terstruktur dan fleksibel.
