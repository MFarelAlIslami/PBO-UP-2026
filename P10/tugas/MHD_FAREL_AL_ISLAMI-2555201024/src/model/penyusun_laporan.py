"""Penyusun laporan penghasilan pegawai secara polimorfik."""

from src.model.galat import DataTidakValid
from src.model.pegawai import Pegawai


class PenyusunLaporan:
    """Mengolah penghasilan berbagai jenis pegawai."""

    def __init__(self, daftar_pegawai: list[Pegawai]) -> None:
        if not daftar_pegawai:
            raise DataTidakValid("daftar pegawai tidak boleh kosong")

        self._daftar_pegawai = list(daftar_pegawai)

    def rekap_penghasilan(
        self,
        jumlah_hari: int,
    ) -> list[tuple[str, int]]:
        """Menghasilkan daftar nama dan penghasilan setiap pegawai."""
        return [
            (str(pegawai), pegawai.hitung_penghasilan(jumlah_hari))
            for pegawai in self._daftar_pegawai
        ]

    def tertinggi(self, jumlah_hari: int) -> tuple[str, int]:
        """Mengembalikan pegawai dengan penghasilan tertinggi."""
        return max(
            self.rekap_penghasilan(jumlah_hari),
            key=lambda data: data[1],
        )

    def terendah(self, jumlah_hari: int) -> tuple[str, int]:
        """Mengembalikan pegawai dengan penghasilan terendah."""
        return min(
            self.rekap_penghasilan(jumlah_hari),
            key=lambda data: data[1],
        )

    def total_penghasilan(self, jumlah_hari: int) -> int:
        """Menjumlahkan penghasilan seluruh pegawai."""
        return sum(
            penghasilan
            for _, penghasilan in self.rekap_penghasilan(jumlah_hari)
        )
