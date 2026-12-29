"""Model pegawai penyuluh."""

from src.model.galat import DataTidakValid
from src.model.pegawai import Pegawai


class PegawaiPenyuluh(Pegawai):
    """Pegawai yang bertugas memberikan penyuluhan."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
        jumlah_kelompok_binaan: int,
        insentif_per_kelompok: int,
    ) -> None:
        super().__init__(nip, nama, gaji_pokok)

        if jumlah_kelompok_binaan <= 0:
            raise DataTidakValid("jumlah kelompok binaan harus lebih dari nol")
        if insentif_per_kelompok < 0:
            raise DataTidakValid("insentif tidak boleh negatif")

        self._jumlah_kelompok_binaan = jumlah_kelompok_binaan
        self._insentif_per_kelompok = insentif_per_kelompok

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Gaji pokok ditambah insentif kelompok binaan."""
        penghasilan = super().hitung_penghasilan(jumlah_hari)
        insentif = (
            self._jumlah_kelompok_binaan * self._insentif_per_kelompok
        )
        return penghasilan + insentif
