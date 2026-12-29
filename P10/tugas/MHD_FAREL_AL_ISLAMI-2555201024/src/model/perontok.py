"""Model mesin perontok sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani
from src.model.galat import BarisPendataanRusak, DataTidakValid


class Perontok(AlatTani):
    """Mesin perontok padi dengan minimum sewa dua hari."""

    MINIMUM_HARI_SEWA: Final[int] = 2
    JUMLAH_KOLOM_CSV_TURUNAN: Final[int] = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        kapasitas_per_jam: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if kapasitas_per_jam <= 0:
            raise DataTidakValid("kapasitas harus lebih dari nol")

        self._kapasitas_per_jam = kapasitas_per_jam

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        """Membuat objek perontok dari empat kolom data."""
        bagian = [kolom.strip() for kolom in baris.split(";")]

        if len(bagian) != cls.JUMLAH_KOLOM_CSV_TURUNAN:
            raise BarisPendataanRusak("baris perontok harus terdiri dari empat kolom")

        kode, nama, tarif, kapasitas = bagian

        if not tarif.isdigit() or not kapasitas.isdigit():
            raise BarisPendataanRusak("tarif dan kapasitas harus berupa angka")

        return cls(kode, nama, int(tarif), int(kapasitas))

    def hari_ditagih(self, jumlah_hari: int) -> int:
        """Menagih sekurang-kurangnya dua hari."""
        hari = super().hari_ditagih(jumlah_hari)
        return max(hari, self.MINIMUM_HARI_SEWA)

    def biaya_tambahan(self, _jumlah_hari: int) -> int:
        """Perontok tidak memiliki biaya tambahan."""
        return 0

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan mesin perontok."""
        return "Gunakan di area datar dan kering"

    def keterangan(self) -> str:
        """Informasi mesin perontok beserta kapasitasnya."""
        return (
            f"{super().keterangan()} · "
            f"{self._kapasitas_per_jam} kg/jam · "
            f"minimum 2 hari"
        )
