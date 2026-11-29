"""Pengujian pemroses perintah konsol."""

import pytest
from src.model.alat_tani import AlatTani
from src.ui.perintah_konsol import PerintahKonsol


@pytest.fixture
def konsol() -> PerintahKonsol:
    """Menyediakan pemroses perintah dengan dua alat."""
    daftar_alat = [
        AlatTani("A-01", "Traktor", 100_000),
        AlatTani("A-02", "Pompa Air", 50_000),
    ]
    return PerintahKonsol(daftar_alat)


def test_perintah_kosong(konsol: PerintahKonsol) -> None:
    assert "Perintah kosong" in konsol.proses_perintah("")


def test_perintah_bantuan(konsol: PerintahKonsol) -> None:
    hasil = konsol.proses_perintah("bantuan")
    assert "DAFTAR PERINTAH" in hasil


def test_perintah_tanda_tanya(konsol: PerintahKonsol) -> None:
    hasil = konsol.proses_perintah("?")
    assert "DAFTAR PERINTAH" in hasil


def test_perintah_daftar(konsol: PerintahKonsol) -> None:
    hasil = konsol.proses_perintah("daftar 3")
    assert "Traktor: Rp300.000" in hasil
    assert "Pompa Air: Rp150.000" in hasil


def test_perintah_harga(konsol: PerintahKonsol) -> None:
    hasil = konsol.proses_perintah("harga A-01 3")
    assert hasil == "Traktor: Rp300.000"


def test_perintah_harga_kode_tidak_ditemukan(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("harga A-99 3")
    assert "tidak ditemukan" in hasil


def test_perintah_termurah(konsol: PerintahKonsol) -> None:
    hasil = konsol.proses_perintah("termurah 3")
    assert hasil == "Alat termurah: Pompa Air — Rp150.000"


def test_perintah_tidak_dikenal(konsol: PerintahKonsol) -> None:
    hasil = konsol.proses_perintah("hapus")
    assert "tidak dikenal" in hasil


def test_perintah_daftar_dengan_hari_huruf(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("daftar tiga")
    assert "tidak dikenal" in hasil


def test_perintah_harga_dengan_hari_huruf(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("harga A-01 tiga")
    assert "tidak dikenal" in hasil


def test_perintah_termurah_dengan_hari_huruf(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("termurah tiga")
    assert "tidak dikenal" in hasil


def test_perintah_daftar_tanpa_hari(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("daftar")
    assert "tidak dikenal" in hasil


def test_perintah_harga_tanpa_kode(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("harga")
    assert "tidak dikenal" in hasil


def test_perintah_dengan_argumen_berlebih(
    konsol: PerintahKonsol,
) -> None:
    hasil = konsol.proses_perintah("termurah 3 sekarang")
    assert "tidak dikenal" in hasil
