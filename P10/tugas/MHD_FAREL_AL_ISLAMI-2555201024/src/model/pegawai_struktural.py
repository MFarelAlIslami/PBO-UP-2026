"""Model pegawai struktural."""

from src.model.galat import DataTidakValid
from src.model.pegawai import Pegawai


class PegawaiStruktural(Pegawai):
    """Pegawai dengan batas maksimum hari kerja yang dibayar."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
        maksimum_hari_dibayar: int,
    ) -> None:
        super().__init__(nip, nama, gaji_pokok)

        if maksimum_hari_dibayar <= 0:
            raise DataTidakValid("maksimum hari dibayar harus lebih dari nol")

        self._maksimum_hari_dibayar = maksimum_hari_dibayar

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung penghasilan dengan batas maksimum hari dibayar."""
        hari_dibayar = min(jumlah_hari, self._maksimum_hari_dibayar)
        return super().hitung_penghasilan(hari_dibayar)
