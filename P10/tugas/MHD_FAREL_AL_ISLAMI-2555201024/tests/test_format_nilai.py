"""Pengujian pemformat nilai."""

from src.format_nilai import format_nilai


def test_format_integer_menjadi_rupiah() -> None:
    assert format_nilai(150_000) == "Rp150.000"


def test_format_integer_nol() -> None:
    assert format_nilai(0) == "Rp0"


def test_format_float_menjadi_persentase() -> None:
    assert format_nilai(0.25) == "25.0%"


def test_format_float_seratus_persen() -> None:
    assert format_nilai(1.0) == "100.0%"


def test_format_string() -> None:
    assert format_nilai("UPJA") == "UPJA"


def test_format_list_integer() -> None:
    assert format_nilai([10_000, 20_000]) == "[Rp10.000, Rp20.000]"


def test_format_list_beragam_tipe() -> None:
    assert format_nilai([10_000, 0.5, "UPJA"]) == "[Rp10.000, 50.0%, UPJA]"


def test_format_list_kosong() -> None:
    assert format_nilai([]) == "[]"


def test_format_list_bersarang() -> None:
    assert format_nilai([[10_000], [0.5]]) == "[[Rp10.000], [50.0%]]"


def test_format_boolean() -> None:
    assert format_nilai(True) == "True"


def test_format_integer_negatif() -> None:
    assert format_nilai(-5_000) == "Rp-5.000"


def test_format_float_nol() -> None:
    assert format_nilai(0.0) == "0.0%"
