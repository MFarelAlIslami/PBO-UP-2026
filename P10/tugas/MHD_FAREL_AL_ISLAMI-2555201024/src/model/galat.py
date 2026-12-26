"""Hierarki eksepsi domain SIPALA dan Kios untuk P10."""


class SipalaError(Exception):
    """Kelas dasar seluruh galat aplikasi."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Data masukan tidak sesuai format atau batas yang ditentukan."""


# Cabang data tidak valid untuk SIPALA.

class TarifTidakValid(DataTidakValid):
    """Tarif sewa tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK penyewa tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari sewa tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan alat tidak valid."""


# Cabang data tidak valid untuk Kios.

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
    """Masukan valid, tetapi melanggar aturan usaha."""


# Cabang aturan usaha SIPALA.

class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah tercatat dalam transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah pada status saat ini."""


# Cabang aturan usaha Kios.

class StokTidakCukup(AturanUsahaDilanggar):
    """Stok tidak mencukupi untuk penjualan."""


class TransaksiKiosTerkunci(AturanUsahaDilanggar):
    """Transaksi kios tidak dapat diubah."""
