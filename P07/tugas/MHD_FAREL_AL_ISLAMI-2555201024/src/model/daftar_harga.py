"""Mengelola perhitungan harga sewa berbagai alat tani."""

from src.model.alat_tani import AlatTani


class DaftarHarga:
    """Menghitung biaya sewa kumpulan alat tani secara polimorfik."""

    def __init__(self, daftar_alat: list[AlatTani]) -> None:
        if not daftar_alat:
            raise ValueError("daftar alat tidak boleh kosong")

        self._daftar_alat = list(daftar_alat)

    def biaya_semua(self, jumlah_hari: int) -> list[tuple[str, int]]:
        """Menghitung biaya sewa setiap alat."""
        return [
            (alat.nama, alat.biaya_sewa(jumlah_hari))
            for alat in self._daftar_alat
        ]

    def termurah(self, jumlah_hari: int) -> tuple[str, int]:
        """Menentukan alat dengan biaya sewa paling murah."""
        return min(
            self.biaya_semua(jumlah_hari),
            key=lambda data: data[1],
        )

    def total_bila_semua_disewa(self, jumlah_hari: int) -> int:
        """Menghitung total biaya sewa seluruh alat."""
        return sum(
            biaya for _, biaya in self.biaya_semua(jumlah_hari)
        )
