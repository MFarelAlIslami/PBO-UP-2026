"""Pengujian DaftarHarga dengan kontrak Sewaan."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.gerobak_dorong import GerobakDorong
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor


@pytest.fixture
def daftar_alat() -> list[Sewaan]:
    """Menyediakan kumpulan objek yang memenuhi kontrak Sewaan."""
    return [
        Traktor("TR-01", "Traktor", 150_000, 10),
        PompaAir("PA-01", "Pompa Air", 180_000, 100),
        Perontok("PR-01", "Perontok", 200_000, 10),
    ]


def test_menolak_daftar_alat_kosong() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_menghitung_biaya_semua_alat(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.biaya_semua(3) == [
        ("Traktor", 750_000),
        ("Pompa Air", 603_000),
        ("Perontok", 600_000),
    ]


def test_menentukan_alat_termurah(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.termurah(3) == ("Perontok", 600_000)


def test_menghitung_total_semua_alat(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.total_bila_semua_disewa(3) == 1_953_000


def test_menyalin_daftar_alat(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)

    daftar_alat.clear()

    assert len(daftar.biaya_semua(1)) == 3


def test_mendukung_objek_yang_memenuhi_protocol() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak Dorong", 50_000)
    daftar = DaftarHarga([gerobak])

    assert daftar.biaya_semua(2) == [
        ("Gerobak Dorong", 100_000),
    ]


def test_gerobak_bukan_alat_tani_tetapi_sewaan() -> None:
    gerobak = GerobakDorong("GD-02", "Gerobak Kebun", 50_000)

    assert not isinstance(gerobak, AlatTani)
    assert isinstance(gerobak, Sewaan)
