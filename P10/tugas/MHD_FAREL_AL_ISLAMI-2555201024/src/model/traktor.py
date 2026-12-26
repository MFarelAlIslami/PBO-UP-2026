"""Model traktor sebagai turunan AlatTani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Traktor(AlatTani):
    """Traktor roda dua yang wajib menggunakan operator."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000
    JUMLAH_KOLOM_CSV_TURUNAN: Final[int] = 4

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
        tenaga_kuda: int,
    ) -> None:
        super().__init__(kode, nama, tarif_harian)

        if tenaga_kuda <= 0:
            raise ValueError(
                f"tenaga kuda harus lebih dari nol, diterima {tenaga_kuda}"
            )

        self._tenaga_kuda = tenaga_kuda

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Traktor:
        """Membuat objek traktor dari empat kolom data."""
        bagian = [kolom.strip() for kolom in baris.split(";")]

        if len(bagian) != cls.JUMLAH_KOLOM_CSV_TURUNAN:
            raise ValueError("baris traktor harus terdiri dari empat kolom")

        kode, nama, tarif, tenaga_kuda = bagian

        if not tarif.isdigit() or not tenaga_kuda.isdigit():
            raise ValueError("tarif dan tenaga kuda harus berupa angka")

        return cls(kode, nama, int(tarif), int(tenaga_kuda))

    def biaya_tambahan(self, jumlah_hari: int) -> int:
        """Menghitung ongkos operator selama masa sewa."""
        return self.ONGKOS_OPERATOR_HARIAN * jumlah_hari

    def syarat_pemakaian(self) -> str:
        """Mengembalikan syarat penggunaan traktor."""
        return "Wajib didampingi operator"

    def keterangan(self) -> str:
        """Informasi traktor beserta tenaga kudanya."""
        return (
            f"{super().keterangan()} · "
            f"{self._tenaga_kuda} HP · termasuk operator"
        )
