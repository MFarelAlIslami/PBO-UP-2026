"""Model domain: satu baris rincian objek dalam transaksi sewa."""

from src.model.alat_tani import AlatTani
from src.model.galat import HariTidakValid
from src.model.sewaan import Sewaan


class BarisSewa:
    """Menyimpan objek dan biaya pada saat transaksi dibuat."""

    def __init__(self, alat: Sewaan, jumlah_hari: int) -> None:
        if jumlah_hari <= 0:
            raise HariTidakValid("jumlah hari sewa harus lebih dari nol")

        self._alat = alat
        self._jumlah_hari = jumlah_hari
        self._kode_alat = alat.kode
        self._nama_alat = alat.nama
        self._biaya_saat_sewa = alat.biaya_sewa(jumlah_hari)

    @property
    def alat(self) -> Sewaan:
        return self._alat

    @property
    def jumlah_hari(self) -> int:
        return self._jumlah_hari

    @property
    def kode_alat(self) -> str:
        return self._kode_alat

    @property
    def nama_alat(self) -> str:
        return self._nama_alat

    @property
    def biaya_saat_sewa(self) -> int:
        return self._biaya_saat_sewa

    def subtotal(self) -> int:
        """Mengembalikan biaya yang disimpan saat transaksi dibuat."""
        return self._biaya_saat_sewa

    def baris_nota(self) -> str:
        """Menghasilkan rincian biaya objek sewaan."""
        subtotal = AlatTani.format_rupiah(self.subtotal())
        return (
            f"{self._nama_alat} ({self._kode_alat}) | "
            f"{self._jumlah_hari} hari = {subtotal}"
        )
