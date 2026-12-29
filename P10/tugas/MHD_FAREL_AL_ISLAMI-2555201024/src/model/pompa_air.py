"""Model pompa air sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class PompaAir(AlatTani):
    """Pompa air bermesin dengan biaya solar sesuai debit."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3
    JUMLAH_KOLOM_CSV_TURUNAN: Final[int] = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        debit: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if debit <= 0:
            raise DataTidakValid("debit harus lebih dari nol")

        self._debit = debit

    @classmethod
    def dari_baris_csv(cls, baris: str) -> PompaAir:
        """Membuat objek pompa air dari empat kolom data."""
        bagian = [kolom.strip() for kolom in baris.split(";")]

        if len(bagian) != cls.JUMLAH_KOLOM_CSV_TURUNAN:
            raise BarisPendataanRusak("baris pompa air harus terdiri dari empat kolom")

        kode, nama, tarif, debit = bagian

        if not tarif.isdigit() or not debit.isdigit():
            raise BarisPendataanRusak("tarif dan debit harus berupa angka")

        return cls(kode, nama, int(tarif), int(debit))

    def konsumsi_solar_harian(self) -> int:
        """Perkiraan konsumsi solar dalam liter per hari."""
        return (
            self._debit * self.LITER_PER_SERATUS_DEBIT
        ) // 100

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung biaya solar selama masa sewa."""
        return (
            self.konsumsi_solar_harian()
            * self.HARGA_SOLAR_PER_LITER
            * jumlah_hari
        )

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan pompa air."""
        return "Pastikan sumber air dan bahan bakar tersedia"

    def keterangan(self) -> str:
        """Informasi pompa air beserta debit dan konsumsi solar."""
        return (
            f"{super().keterangan()} · "
            f"{self._debit} L/mnt · "
            f"±{self.konsumsi_solar_harian()} L solar/hari"
        )
