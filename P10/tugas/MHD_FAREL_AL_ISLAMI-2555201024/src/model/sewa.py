"""Model domain: transaksi penyewaan."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa


class Sewa:
    """Transaksi sewa yang memiliki beberapa baris rincian."""

    BATAS_ALAT_PER_SEWA: int = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
            raise DataTidakValid("nomor sewa tidak boleh kosong")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []
        self._status = StatusSewa.DIPESAN

    @property
    def nomor(self) -> str:
        return self._nomor

    @property
    def penyewa(self) -> Penyewa:
        return self._penyewa

    @property
    def status(self) -> StatusSewa:
        """Mengembalikan status transaksi."""
        return self._status

    @status.setter
    def status(self, status: StatusSewa) -> None:
        """Mengubah status transaksi."""
        if not isinstance(status, StatusSewa):
            raise TypeError("status harus berupa StatusSewa")
        self._status = status

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Mengembalikan rincian sebagai tuple."""
        return tuple(self._baris)

    def tambah_alat(self, alat: Sewaan, jumlah_hari: int) -> None:
        """Menambahkan objek sewaan jika transaksi masih dapat diubah."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                f"transaksi berstatus {self._status.value} tidak dapat diubah"
            )

        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise BatasAlatTerlampaui(
                "jumlah alat dalam satu sewa sudah mencapai batas"
            )

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise AlatSudahAdaDalamSewa(
                    f"alat {alat.kode} sudah ditambahkan"
                )

        self._baris.append(BarisSewa(alat, jumlah_hari))

    @contextmanager
    def transaksi(self) -> Iterator[None]:
        """Menyimpan keadaan transaksi dan memulihkannya jika gagal."""
        snapshot_baris = self._baris.copy()
        snapshot_status = self._status

        try:
            yield
        except Exception:
            self._baris = snapshot_baris
            self._status = snapshot_status
            raise

    def total(self) -> int:
        """Menghitung total seluruh rincian sewa."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Menyusun nota transaksi penyewaan."""
        garis = "-" * 68
        rincian = "\n".join(
            baris.baris_nota() for baris in self._baris
        )

        return (
            f"NOTA SEWA {self._nomor}\n"
            f"Penyewa: {self._penyewa.identitas()}\n"
            f"Status: {self._status.value}\n"
            f"{garis}\n"
            f"{rincian}\n"
            f"{garis}\n"
            f"TOTAL: {AlatTani.format_rupiah(self.total())}"
        )
