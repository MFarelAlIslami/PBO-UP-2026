"""Pemroses perintah konsol menggunakan match-case."""

from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.sewaan import Sewaan


class PerintahKonsol:
    """Menerjemahkan perintah pengguna menjadi informasi biaya sewa."""

    def __init__(self, daftar_alat: list[Sewaan]) -> None:
        self._daftar_alat = list(daftar_alat)
        self._daftar_harga = DaftarHarga(self._daftar_alat)

    def proses_perintah(self, teks: str) -> str:
        """Memproses perintah berdasarkan pola teks."""
        bagian = teks.split()
        hasil = ""

        match bagian:
            case []:
                hasil = "Perintah kosong. Ketik 'bantuan' untuk melihat panduan."

            case ["bantuan"] | ["?"]:
                hasil = (
                    "DAFTAR PERINTAH:\n"
                    "daftar <hari>       - Menampilkan biaya semua alat\n"
                    "harga <kode> <hari> - Menghitung biaya satu alat\n"
                    "termurah <hari>     - Mencari alat termurah\n"
                    "bantuan             - Menampilkan panduan"
                )

            case ["daftar", hari] if hari.isdigit():
                daftar_biaya = self._daftar_harga.biaya_semua(int(hari))
                hasil = "\n".join(
                    f"{nama}: {AlatTani.format_rupiah(biaya)}"
                    for nama, biaya in daftar_biaya
                )

            case ["harga", kode, hari] if hari.isdigit():
                alat = next(
                    (item for item in self._daftar_alat if item.kode == kode),
                    None,
                )
                if alat is None:
                    hasil = f"Alat dengan kode {kode} tidak ditemukan."
                else:
                    biaya = alat.biaya_sewa(int(hari))
                    hasil = (
                        f"{alat.nama}: {AlatTani.format_rupiah(biaya)}"
                    )

            case ["termurah", hari] if hari.isdigit():
                nama, biaya = self._daftar_harga.termurah(int(hari))
                hasil = (
                    f"Alat termurah: {nama} — "
                    f"{AlatTani.format_rupiah(biaya)}"
                )

            case [perintah_pertama, *_]:
                hasil = (
                    f"Perintah '{perintah_pertama}' tidak dikenal. "
                    "Ketik 'bantuan' untuk melihat panduan."
                )

        return hasil
