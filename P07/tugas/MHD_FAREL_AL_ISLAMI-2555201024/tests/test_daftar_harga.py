"""Pengujian DaftarHarga."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga


@pytest.fixture
def daftar_alat() -> list[AlatTani]:
    """Menyediakan kumpulan alat tani."""
    return [
        AlatTani("A-01", "Traktor", 150_000),
        AlatTani("A-02", "Pompa Air", 75_000),
        AlatTani("A-03", "Perontok", 100_000),
    ]


def test_menolak_daftar_alat_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_menghitung_biaya_semua_alat(
    daftar_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.biaya_semua(3) == [
        ("Traktor", 450_000),
        ("Pompa Air", 225_000),
        ("Perontok", 300_000),
    ]


def test_menentukan_alat_termurah(
    daftar_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.termurah(3) == ("Pompa Air", 225_000)


def test_menghitung_total_semua_alat(
    daftar_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.total_bila_semua_disewa(3) == 975_000


def test_menyalin_daftar_alat(
    daftar_alat: list[AlatTani],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    daftar_alat.clear()

    assert len(daftar.biaya_semua(1)) == 3


def test_mendukung_subkelas_alat_tani() -> None:
    class AlatKhusus(AlatTani):
        """Subkelas dengan perhitungan biaya sewa khusus."""

        def biaya_sewa(self, jumlah_hari: int) -> int:
            return super().biaya_sewa(jumlah_hari) + 50_000

    alat = AlatKhusus("A-04", "Alat Khusus", 100_000)
    daftar = DaftarHarga([alat])

    assert daftar.biaya_semua(2) == [
        ("Alat Khusus", 250_000),
    ]
