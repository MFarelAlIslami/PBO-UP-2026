"""Pengujian untuk kelas BarisSewa."""

import pytest
from src.model.baris_sewa import BarisSewa
from src.model.traktor import Traktor


def buat_traktor(
    kode: str = "TR-01",
    nama: str = "Traktor",
    tarif: int = 150_000,
) -> Traktor:
    return Traktor(kode, nama, tarif, 10)


def test_baris_sewa_menyimpan_data_alat() -> None:
    alat = buat_traktor()
    baris = BarisSewa(alat, 3)

    assert baris.alat is alat
    assert baris.kode_alat == "TR-01"
    assert baris.nama_alat == "Traktor"
    assert baris.jumlah_hari == 3


def test_subtotal_dihitung_dari_biaya_sewa() -> None:
    alat = buat_traktor("TR-02")
    baris = BarisSewa(alat, 3)

    assert baris.subtotal() == 750_000


def test_biaya_tetap_sesuai_saat_transaksi() -> None:
    alat = buat_traktor("TR-03")
    baris = BarisSewa(alat, 3)

    alat.tarif_harian = 175_000

    assert baris.biaya_saat_sewa == 750_000
    assert baris.subtotal() == 750_000


def test_nama_dan_kode_tetap_sebagai_snapshot() -> None:
    alat = buat_traktor("TR-04")
    baris = BarisSewa(alat, 2)

    alat._nama = "Traktor Baru"
    alat._kode = "TR-99"

    assert baris.nama_alat == "Traktor"
    assert baris.kode_alat == "TR-04"


def test_jumlah_hari_nol_ditolak() -> None:
    alat = buat_traktor("TR-05")

    with pytest.raises(ValueError):
        BarisSewa(alat, 0)


def test_jumlah_hari_negatif_ditolak() -> None:
    alat = buat_traktor("TR-06")

    with pytest.raises(ValueError):
        BarisSewa(alat, -1)


def test_baris_nota_memuat_rincian_sewa() -> None:
    alat = buat_traktor("TR-07")
    baris = BarisSewa(alat, 3)

    nota = baris.baris_nota()

    assert "Traktor" in nota
    assert "TR-07" in nota
    assert "750.000" in nota
