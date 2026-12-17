"""Pengujian penerjemah pesan kesalahan."""

from src.model.galat import (
    HargaModalTidakValid,
    KodeProdukTidakValid,
    StokTidakCukup,
)
from src.model.pesan_galat import pesan_untuk_pemilik


def test_pesan_kode_produk_tidak_valid() -> None:
    hasil = pesan_untuk_pemilik(KodeProdukTidakValid("kode kosong"))

    assert "Kode produk wajib diisi" in hasil


def test_pesan_harga_modal_tidak_valid() -> None:
    hasil = pesan_untuk_pemilik(HargaModalTidakValid("harga salah"))

    assert "Harga modal tidak valid" in hasil


def test_pesan_stok_tidak_cukup() -> None:
    hasil = pesan_untuk_pemilik(StokTidakCukup("stok habis"))

    assert "Stok tidak mencukupi" in hasil


def test_pesan_kesalahan_umum() -> None:
    hasil = pesan_untuk_pemilik(RuntimeError("kesalahan"))

    assert "tidak dikenali" in hasil
