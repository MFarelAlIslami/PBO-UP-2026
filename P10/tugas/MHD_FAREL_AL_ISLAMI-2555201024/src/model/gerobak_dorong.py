"""Model gerobak dorong yang memenuhi kontrak Sewaan."""

from src.model.galat import DataTidakValid, HariTidakValid, TarifTidakValid


class GerobakDorong:
    """Gerobak dorong sederhana yang dapat disewakan."""

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
    ) -> None:
        if not kode.strip():
            raise DataTidakValid("kode tidak boleh kosong")
        if not nama.strip():
            raise DataTidakValid("nama tidak boleh kosong")
        if tarif_harian <= 0:
            raise TarifTidakValid("tarif harian harus lebih dari nol")

        self._kode = kode
        self._nama = nama
        self._tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        """Kode gerobak."""
        return self._kode

    @property
    def nama(self) -> str:
        """Nama gerobak."""
        return self._nama

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa berdasarkan jumlah hari."""
        if jumlah_hari <= 0:
            raise HariTidakValid("jumlah hari harus lebih dari nol")

        return self._tarif_harian * jumlah_hari

    def keterangan(self) -> str:
        """Informasi gerobak dorong."""
        return (
            f"{self._kode} - {self._nama} · "
            f"Rp{self._tarif_harian:,}/hari"
        )
