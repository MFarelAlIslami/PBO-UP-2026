"""Pengujian hierarki AlatTani sesuai panduan P06."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_traktor_mewarisi_alat_tani() -> None:
    traktor = Traktor("TR-01", "Traktor Roda Dua Kubota", 150_000, 8)

    assert isinstance(traktor, AlatTani)
    assert traktor.biaya_sewa(1) == 250_000
    assert traktor.biaya_sewa(3) == 750_000
    assert "8 HP" in traktor.keterangan()


def test_traktor_menolak_tenaga_kuda_nol() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-01", "Traktor", 150_000, 0)


def test_pompa_air_mewarisi_alat_tani() -> None:
    pompa = PompaAir("PA-01", "Pompa Air 3 Inci", 75_000, 600)

    assert isinstance(pompa, AlatTani)
    assert pompa.konsumsi_solar_harian() == 18
    assert pompa.biaya_sewa(1) == 201_000
    assert pompa.biaya_sewa(3) == 603_000


def test_pompa_air_menolak_debit_nol() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-01", "Pompa Air", 75_000, 0)


def test_perontok_mewarisi_alat_tani() -> None:
    perontok = Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900)

    assert isinstance(perontok, AlatTani)
    assert perontok.hari_ditagih(1) == 2
    assert perontok.hari_ditagih(3) == 3
    assert perontok.biaya_sewa(1) == 400_000
    assert perontok.biaya_sewa(3) == 600_000


def test_perontok_menolak_kapasitas_nol() -> None:
    with pytest.raises(ValueError):
        Perontok("PR-01", "Mesin Perontok", 200_000, 0)


def test_repr_menggunakan_nama_kelas_turunan() -> None:
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)
    pompa = PompaAir("PA-01", "Pompa", 75_000, 600)
    perontok = Perontok("PR-01", "Perontok", 200_000, 900)

    assert repr(traktor).startswith("Traktor(")
    assert repr(pompa).startswith("PompaAir(")
    assert repr(perontok).startswith("Perontok(")


def test_objek_alat_tani_dapat_digunakan_sebagai_kunci_dict() -> None:
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)
    alat = {traktor: "tersedia"}

    assert alat[traktor] == "tersedia"
