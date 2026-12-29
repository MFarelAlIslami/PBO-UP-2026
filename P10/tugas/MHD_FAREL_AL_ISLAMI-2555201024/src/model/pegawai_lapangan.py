"""Model pegawai lapangan."""

from src.model.galat import DataTidakValid
from src.model.pegawai import Pegawai


class PegawaiLapangan(Pegawai):
    """Pegawai yang bertugas langsung di lapangan."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
        transport_harian: int,
    ) -> None:
        super().__init__(nip, nama, gaji_pokok)

        if transport_harian < 0:
            raise DataTidakValid("transport harian tidak boleh negatif")

        self._transport_harian = transport_harian

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Gaji pokok ditambah uang transport harian."""
        penghasilan = super().hitung_penghasilan(jumlah_hari)
        return penghasilan + (self._transport_harian * jumlah_hari)
