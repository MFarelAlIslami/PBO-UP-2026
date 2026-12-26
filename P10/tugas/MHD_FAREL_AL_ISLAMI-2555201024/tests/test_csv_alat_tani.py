"""Pengujian pembacaan CSV alat tani."""

import pytest
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_traktor_dari_baris_csv() -> None:
    alat = Traktor.dari_baris_csv("TR-01;Traktor Kubota;150000;8")
    assert alat.kode == "TR-01"
    assert alat.nama == "Traktor Kubota"
    assert alat.tarif_harian == 150_000
    assert alat.biaya_sewa(1) == 250_000


def test_traktor_csv_menolak_jumlah_kolom_salah() -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv("TR-01;Traktor;150000")


def test_traktor_csv_menolak_angka_tidak_valid() -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv("TR-01;Traktor;abc;8")


def test_pompa_air_dari_baris_csv() -> None:
    alat = PompaAir.dari_baris_csv("PA-01;Pompa Air;75000;600")
    assert alat.kode == "PA-01"
    assert alat.debit == 600 if hasattr(alat, "debit") else alat.konsumsi_solar_harian() == 18
    assert alat.biaya_sewa(1) == 201_000


def test_pompa_air_csv_menolak_jumlah_kolom_salah() -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv("PA-01;Pompa Air;75000")


def test_pompa_air_csv_menolak_angka_tidak_valid() -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv("PA-01;Pompa Air;abc;600")


def test_perontok_dari_baris_csv() -> None:
    alat = Perontok.dari_baris_csv("PR-01;Mesin Perontok;200000;900")
    assert alat.kode == "PR-01"
    assert alat.hari_ditagih(1) == 2
    assert alat.biaya_sewa(1) == 400_000


def test_perontok_csv_menolak_jumlah_kolom_salah() -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv("PR-01;Perontok;200000")


def test_perontok_csv_menolak_angka_tidak_valid() -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv("PR-01;Perontok;200000;abc")
