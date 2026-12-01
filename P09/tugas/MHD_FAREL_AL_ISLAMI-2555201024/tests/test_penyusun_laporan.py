"""Pengujian PenyusunLaporan."""

import pytest
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural
from src.model.penyusun_laporan import PenyusunLaporan


@pytest.fixture
def daftar_pegawai() -> list[Pegawai]:
    """Menyediakan beberapa jenis pegawai."""
    return [
        Pegawai("001", "Andi", 100_000),
        PegawaiLapangan("002", "Budi", 100_000, 25_000),
        PegawaiPenyuluh("003", "Citra", 100_000, 4, 50_000),
        PegawaiStruktural("004", "Dedi", 100_000, 20),
    ]


def test_menolak_daftar_pegawai_kosong() -> None:
    with pytest.raises(ValueError):
        PenyusunLaporan([])


def test_membuat_rekap_penghasilan(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)

    assert laporan.rekap_penghasilan(5) == [
        ("001 - Andi", 500_000),
        ("002 - Budi", 625_000),
        ("003 - Citra", 700_000),
        ("004 - Dedi", 500_000),
    ]


def test_menentukan_penghasilan_tertinggi(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)

    assert laporan.tertinggi(5) == ("003 - Citra", 700_000)


def test_menentukan_penghasilan_terendah(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)

    assert laporan.terendah(5) == ("001 - Andi", 500_000)


def test_menghitung_total_penghasilan(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)

    assert laporan.total_penghasilan(5) == 2_325_000


def test_menggunakan_kelas_pegawai_baru() -> None:
    class PegawaiKontrak(Pegawai):
        """Jenis pegawai baru untuk membuktikan polimorfisme."""

        def hitung_penghasilan(self, jumlah_hari: int) -> int:
            return super().hitung_penghasilan(jumlah_hari) + 75_000

    pegawai_baru = PegawaiKontrak("005", "Eka", 100_000)
    laporan = PenyusunLaporan([pegawai_baru])

    assert laporan.rekap_penghasilan(5) == [
        ("005 - Eka", 575_000),
    ]


def test_menyalin_daftar_pegawai(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)

    daftar_pegawai.clear()

    assert len(laporan.rekap_penghasilan(5)) == 4


def test_menghasilkan_total_penghasilan_berdasarkan_hari(
    daftar_pegawai: list[Pegawai],
) -> None:
    laporan = PenyusunLaporan(daftar_pegawai)

    assert laporan.total_penghasilan(10) == 4_450_000
