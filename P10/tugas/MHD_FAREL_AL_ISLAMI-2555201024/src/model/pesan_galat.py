"""Penerjemah eksepsi menjadi pesan untuk pemilik kios."""

from typing import NoReturn

from src.model.galat import (
    AturanKiosDilanggar,
    BarisProdukRusak,
    HargaJualTidakValid,
    HargaModalTidakValid,
    KiosDataTidakValid,
    KiosError,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    StokTidakCukup,
    StokTidakValid,
    TransaksiKiosTerkunci,
)


def _lempar_galat(galat: Exception) -> NoReturn:
    """Melempar kembali eksepsi untuk proses penerjemahan."""
    raise galat


def pesan_untuk_pemilik(galat: Exception) -> str:  # noqa: PLR0911, PLR0912
    """Mengubah eksepsi Kios menjadi pesan yang mudah dipahami."""
    try:
        _lempar_galat(galat)
    except KodeProdukTidakValid:
        return "Kode produk wajib diisi. Periksa kembali kode produk."
    except NamaProdukTidakValid:
        return "Nama produk wajib diisi. Periksa kembali nama produk."
    except HargaJualTidakValid:
        return "Harga jual terlalu rendah. Periksa keuntungan minimum."
    except HargaModalTidakValid:
        return "Harga modal tidak valid. Masukkan nominal rupiah yang benar."
    except StokTidakValid:
        return "Jumlah stok tidak valid. Periksa kembali jumlah stok."
    except BarisProdukRusak:
        return "Format data produk rusak. Periksa kembali seluruh kolom."
    except StokTidakCukup:
        return "Stok tidak mencukupi untuk melakukan penjualan."
    except TransaksiKiosTerkunci:
        return "Transaksi kios sedang berlangsung dan tidak dapat dibuka lagi."
    except KiosDataTidakValid:
        return "Data produk tidak valid. Silakan periksa kembali."
    except AturanKiosDilanggar:
        return "Operasi tidak diizinkan oleh aturan usaha kios."
    except KiosError:
        return "Terjadi kesalahan dalam pengelolaan kios."
    except Exception:
        return "Terjadi kesalahan yang tidak dikenali."
