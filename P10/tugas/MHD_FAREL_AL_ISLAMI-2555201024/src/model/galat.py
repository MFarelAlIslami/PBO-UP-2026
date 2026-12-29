"""Hierarki eksepsi domain SIPALA dan Kios untuk P10."""


class SipalaError(Exception):
    """Kelas dasar seluruh galat aplikasi SIPALA."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Data masukan SIPALA tidak sesuai format atau batas."""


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


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Masukan valid, tetapi melanggar aturan usaha SIPALA."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama sudah tercatat dalam transaksi."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah pada status saat ini."""


# Hierarki galat Kios berdiri sendiri dan tidak mewarisi SipalaError.

class KiosError(Exception):
    """Kelas dasar seluruh galat aplikasi Kios."""


class KiosDataTidakValid(KiosError, ValueError):  # noqa: N818
    """Data produk Kios tidak valid."""


class KodeProdukTidakValid(KiosDataTidakValid):
    """Kode produk kosong atau tidak sah."""


class NamaProdukTidakValid(KiosDataTidakValid):
    """Nama produk kosong atau tidak sah."""


class HargaModalTidakValid(KiosDataTidakValid):
    """Harga modal tidak sah."""


class HargaJualTidakValid(KiosDataTidakValid):
    """Harga jual tidak memenuhi ketentuan."""


class StokTidakValid(KiosDataTidakValid):
    """Jumlah stok tidak sah."""


class BarisProdukRusak(KiosDataTidakValid):
    """Baris teks produk tidak dapat dibaca."""


class AturanKiosDilanggar(KiosError):  # noqa: N818
    """Masukan valid, tetapi melanggar aturan usaha Kios."""


class StokTidakCukup(AturanKiosDilanggar):
    """Stok tidak mencukupi untuk penjualan."""


class TransaksiKiosTerkunci(AturanKiosDilanggar):
    """Transaksi Kios tidak dapat diubah."""
