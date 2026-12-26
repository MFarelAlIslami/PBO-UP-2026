"""Pengujian untuk kelas abstrak AlatTani dan Alamat."""

import dataclasses

import pytest
from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.galat import TarifTidakValid
from src.model.traktor import Traktor


def buat_traktor(
    kode: str = "TR-01",
    nama: str = "Traktor",
    tarif: int = 150_000,
    tenaga_kuda: int = 10,
) -> Traktor:
    return Traktor(kode, nama, tarif, tenaga_kuda)


def test_alat_tani_merupakan_kelas_abstrak() -> None:
    with pytest.raises(TypeError):
        AlatTani("TR-01", "Traktor", 150_000)  # type: ignore[abstract]


def test_biaya_sewa_tiga_hari() -> None:
    alat = buat_traktor()
    assert alat.biaya_sewa(3) == 750_000


def test_dua_objek_punya_data_sendiri() -> None:
    a = buat_traktor("TR-01", "Traktor", 150_000)
    b = buat_traktor("TR-02", "Traktor Besar", 200_000)
    assert a.biaya_sewa(1) != b.biaya_sewa(1)


def test_keterangan_alat() -> None:
    alat = buat_traktor()
    assert "TR-01" in alat.keterangan()
    assert "Traktor" in alat.keterangan()


def test_biaya_sewa_nol_hari_ditolak() -> None:
    alat = buat_traktor()
    with pytest.raises(ValueError):
        alat.biaya_sewa(0)


def test_biaya_sewa_hari_negatif_ditolak() -> None:
    alat = buat_traktor()
    with pytest.raises(ValueError):
        alat.biaya_sewa(-1)


def test_tarif_minus_ditolak_sejak_konstruktor() -> None:
    with pytest.raises(ValueError):
        buat_traktor(tarif=-5_000)


def test_tarif_minus_ditolak_lewat_setter() -> None:
    alat = buat_traktor()
    with pytest.raises(ValueError):
        alat.tarif_harian = -5_000
    assert alat.tarif_harian == 150_000


def test_kode_tidak_punya_setter() -> None:
    alat = buat_traktor()
    with pytest.raises(AttributeError):
        alat.kode = "TR-99"  # type: ignore[misc]


def test_alamat_tidak_dapat_diubah() -> None:
    alamat = Alamat("Pulau Jambu", "Kuok", "Kuok")
    with pytest.raises(dataclasses.FrozenInstanceError):
        alamat.desa = "Salo"  # type: ignore[misc]


def test_konstanta_tarif_alat() -> None:
    assert AlatTani.TARIF_MINIMUM == 10_000
    assert AlatTani.TARIF_MAKSIMUM == 5_000_000
    assert AlatTani.PERSEN_DENDA_HARIAN == 10


def test_tarif_wajar_menerima_batas_minimum() -> None:
    assert AlatTani.tarif_wajar(10_000) is True


def test_tarif_wajar_menerima_batas_maksimum() -> None:
    assert AlatTani.tarif_wajar(5_000_000) is True


def test_tarif_wajar_menolak_tarif_di_bawah_minimum() -> None:
    assert AlatTani.tarif_wajar(5_000) is False


def test_tarif_wajar_menolak_tarif_di_atas_maksimum() -> None:
    assert AlatTani.tarif_wajar(6_000_000) is False


def test_format_rupiah() -> None:
    assert AlatTani.format_rupiah(150_000) == "Rp150.000"


def test_jumlah_terdaftar_bertambah_satu() -> None:
    sebelum = AlatTani.jumlah_terdaftar()
    buat_traktor("TR-99", "Traktor Uji")
    sesudah = AlatTani.jumlah_terdaftar()

    assert sesudah == sebelum + 1


def test_dari_baris_csv() -> None:
    alat = Traktor.dari_baris_csv("TR-02;Traktor Honda;150000;10")

    assert alat.kode == "TR-02"
    assert alat.nama == "Traktor Honda"
    assert alat.tarif_harian == 150_000


def test_dari_baris_csv_menolak_kolom_tidak_lengkap() -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv("TR-02;Traktor Honda;150000")


def test_dari_baris_csv_menolak_tarif_bukan_angka() -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv("TR-02;Traktor Honda;mahal;10")


def test_dari_baris_csv_menolak_tarif_di_bawah_minimum() -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv("TR-02;Traktor Honda;5000;10")


def test_denda_keterlambatan_tiga_hari() -> None:
    alat = buat_traktor()
    assert alat.denda_keterlambatan(3) == 45_000


def test_denda_keterlambatan_nol_hari() -> None:
    alat = buat_traktor()
    assert alat.denda_keterlambatan(0) == 0


def test_denda_keterlambatan_menolak_hari_negatif() -> None:
    alat = buat_traktor()
    with pytest.raises(ValueError):
        alat.denda_keterlambatan(-1)


def test_traktor_memiliki_syarat_pemakaian() -> None:
    alat = buat_traktor()
    assert alat.syarat_pemakaian() == "Wajib didampingi operator"


def test_biaya_tambahan_operator() -> None:
    alat = buat_traktor()
    assert alat.biaya_tambahan(3) == 300_000

def test_baca_rupiah_tanpa_awalan() -> None:
    assert AlatTani.baca_rupiah("150.000") == 150_000


def test_baca_rupiah_dengan_awalan_rupiah() -> None:
    assert AlatTani.baca_rupiah("Rp1.250.000") == 1_250_000


def test_baca_rupiah_menolak_teks_dan_menyimpan_penyebab() -> None:
    with pytest.raises(TarifTidakValid) as hasil:
        AlatTani.baca_rupiah("seratus ribu")

    assert isinstance(hasil.value.__cause__, ValueError)
