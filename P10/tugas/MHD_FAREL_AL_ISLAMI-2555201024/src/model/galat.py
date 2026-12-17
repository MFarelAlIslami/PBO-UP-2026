"""Hierarki eksepsi untuk pengelolaan produk Kios."""


class SipalaError(Exception):
    """Induk seluruh kegagalan aturan usaha."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Masukan tidak memenuhi bentuk yang sah."""


class KodeProdukTidakValid(DataTidakValid):
    """Kode produk kosong atau tidak sah."""


class NamaProdukTidakValid(DataTidakValid):
    """Nama produk kosong atau tidak sah."""


class HargaModalTidakValid(DataTidakValid):
    """Harga modal tidak sah."""


class HargaJualTidakValid(DataTidakValid):
    """Harga jual tidak memenuhi ketentuan."""


class StokTidakValid(DataTidakValid):
    """Jumlah stok tidak sah."""


class BarisProdukRusak(DataTidakValid):
    """Baris teks produk tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Masukan benar, tetapi melanggar aturan usaha."""


class StokTidakCukup(AturanUsahaDilanggar):
    """Stok tidak mencukupi untuk penjualan."""


class TransaksiKiosTerkunci(AturanUsahaDilanggar):
    """Transaksi kios tidak dapat diubah."""
