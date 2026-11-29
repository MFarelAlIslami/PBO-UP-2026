"""Pengujian hierarki Pegawai sesuai praktikum P06."""

import pytest
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural


def test_pegawai_menghitung_penghasilan() -> None:
    pegawai = Pegawai("001", "Andi", 100_000)
    assert pegawai.hitung_penghasilan(5) == 500_000


def test_pegawai_menolak_nip_kosong() -> None:
    with pytest.raises(ValueError):
        Pegawai("", "Andi", 100_000)


def test_pegawai_menolak_nama_kosong() -> None:
    with pytest.raises(ValueError):
        Pegawai("001", "", 100_000)


def test_pegawai_menolak_gaji_nol() -> None:
    with pytest.raises(ValueError):
        Pegawai("001", "Andi", 0)


def test_pegawai_menolak_jumlah_hari_nol() -> None:
    pegawai = Pegawai("001", "Andi", 100_000)
    with pytest.raises(ValueError):
        pegawai.hitung_penghasilan(0)


def test_pegawai_lapangan_menambahkan_transport() -> None:
    pegawai = PegawaiLapangan("002", "Budi", 100_000, 25_000)
    assert pegawai.hitung_penghasilan(5) == 625_000


def test_pegawai_lapangan_menolak_transport_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiLapangan("002", "Budi", 100_000, -1)


def test_pegawai_penyuluh_menambahkan_insentif() -> None:
    pegawai = PegawaiPenyuluh("003", "Citra", 100_000, 4, 50_000)
    assert pegawai.hitung_penghasilan(5) == 700_000


def test_pegawai_penyuluh_menolak_kelompok_nol() -> None:
    with pytest.raises(ValueError):
        PegawaiPenyuluh("003", "Citra", 100_000, 0, 50_000)


def test_pegawai_penyuluh_menolak_insentif_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiPenyuluh("003", "Citra", 100_000, 4, -1)


def test_pegawai_struktural_membatasi_hari_dibayar() -> None:
    pegawai = PegawaiStruktural("004", "Dedi", 100_000, 20)
    assert pegawai.hitung_penghasilan(25) == 2_000_000


def test_pegawai_struktural_menghitung_hari_di_bawah_batas() -> None:
    pegawai = PegawaiStruktural("004", "Dedi", 100_000, 20)
    assert pegawai.hitung_penghasilan(10) == 1_000_000


def test_pegawai_struktural_menolak_batas_hari_nol() -> None:
    with pytest.raises(ValueError):
        PegawaiStruktural("004", "Dedi", 100_000, 0)


def test_pegawai_turunan_merupakan_pegawai() -> None:
    pegawai = PegawaiLapangan("002", "Budi", 100_000, 25_000)
    assert isinstance(pegawai, Pegawai)


def test_pegawai_str_menampilkan_identitas() -> None:
    pegawai = Pegawai("001", "Andi", 100_000)
    assert str(pegawai) == "001 - Andi"


def test_pegawai_repr_menggunakan_nama_kelas_turunan() -> None:
    pegawai = PegawaiLapangan("002", "Budi", 100_000, 25_000)
    assert repr(pegawai).startswith("PegawaiLapangan(")


def test_pegawai_sama_berdasarkan_nip() -> None:
    pertama = Pegawai("001", "Andi", 100_000)
    kedua = Pegawai("001", "Budi", 200_000)
    assert pertama == kedua


def test_pegawai_dapat_digunakan_sebagai_kunci_dict() -> None:
    pegawai = Pegawai("001", "Andi", 100_000)
    data = {pegawai: "aktif"}
    assert data[pegawai] == "aktif"
