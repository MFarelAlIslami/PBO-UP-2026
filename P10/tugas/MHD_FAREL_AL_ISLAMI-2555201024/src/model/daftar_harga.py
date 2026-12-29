"""Mengelola perhitungan harga sewa berbagai objek."""

from src.model.galat import DataTidakValid
from src.model.sewaan import Sewaan


class DaftarHarga:
    """Menghitung biaya sewa objek yang memenuhi kontrak Sewaan."""

    def __init__(self, daftar_alat: list[Sewaan]) -> None:
        if not daftar_alat:
            raise DataTidakValid("daftar alat tidak boleh kosong")

        self._daftar_alat = list(daftar_alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa setiap objek."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._daftar_alat
        ]

    def termurah(self, jumlah_hari: int) -> tuple[str, int]:
        """Menentukan objek dengan biaya sewa paling murah."""
        return min(
            self.biaya_semua(jumlah_hari),
            key=lambda data: data[1],
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya sewa seluruh objek."""
        return sum(
            biaya for _, biaya in self.biaya_semua(jumlah_hari)
        )
