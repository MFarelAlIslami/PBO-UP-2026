"""Model domain: produk pertanian yang dijual oleh Kios UMKM."""

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.model.galat import (
    BarisProdukRusak,
    HargaJualTidakValid,
    HargaModalTidakValid,
    KodeProdukTidakValid,
    NamaProdukTidakValid,
    StokTidakCukup,
    StokTidakValid,
    TransaksiKiosTerkunci,
)


class Kios:
    """Satu produk pertanian yang dijual oleh kios."""

    PERSEN_KEUNTUNGAN_MINIMUM: Final[int] = 10
    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_KOLOM: Final[int] = 5

    _jumlah_produk: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        if not kode.strip():
            raise KodeProdukTidakValid("kode produk tidak boleh kosong")
        if not nama.strip():
            raise NamaProdukTidakValid("nama produk tidak boleh kosong")
        if harga_modal <= 0:
            raise HargaModalTidakValid("harga modal harus lebih dari nol")
        if not self.harga_jual_wajar(harga_modal, harga_jual):
            raise HargaJualTidakValid(
                "harga jual harus memenuhi keuntungan minimum "
                f"{self.PERSEN_KEUNTUNGAN_MINIMUM}%"
            )
        if stok < 0:
            raise StokTidakValid("stok tidak boleh negatif")

        self._kode = kode
        self._nama = nama
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok
        self._transaksi_aktif = False

        Kios._jumlah_produk += 1

    @staticmethod
    def harga_jual_wajar(harga_modal: int, harga_jual: int) -> bool:
        """Memeriksa apakah harga jual memenuhi keuntungan minimum."""
        if harga_modal <= 0:
            return False

        keuntungan_minimum = (
            harga_modal * Kios.PERSEN_KEUNTUNGAN_MINIMUM // 100
        )
        return harga_jual >= harga_modal + keuntungan_minimum

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Membaca tulisan rupiah bergaya Indonesia."""
        bersih = teks.strip().replace("Rp", "").replace(".", "").replace(" ", "")
        try:
            return int(bersih)
        except ValueError as penyebab:
            raise HargaModalTidakValid(
                f"harga tidak dapat dibaca dari '{teks}'"
            ) from penyebab

    @classmethod
    def jumlah_produk(cls) -> int:
        """Mengembalikan jumlah objek produk yang berhasil dibuat."""
        return cls._jumlah_produk

    @classmethod
    def dari_baris_teks(cls, baris: str) -> Kios:
        """Membuat objek produk dari lima kolom teks."""
        bagian = baris.split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM:
            raise BarisProdukRusak("baris harus terdiri dari lima kolom")

        kode, nama, modal, jual, stok = bagian

        try:
            harga_modal = int(modal.strip())
            harga_jual = int(jual.strip())
            jumlah_stok = int(stok.strip())
        except ValueError as penyebab:
            raise BarisProdukRusak(
                "harga modal, harga jual, dan stok harus berupa angka"
            ) from penyebab

        return cls(
            kode.strip(),
            nama.strip(),
            harga_modal,
            harga_jual,
            jumlah_stok,
        )

    def tambah_stok(self, jumlah: int) -> None:
        """Menambahkan stok produk."""
        if jumlah <= 0:
            raise StokTidakValid("jumlah penambahan stok harus lebih dari nol")
        self._stok += jumlah

    def jual(self, jumlah: int) -> None:
        """Mengurangi stok berdasarkan jumlah produk yang terjual."""
        if jumlah <= 0:
            raise StokTidakValid("jumlah penjualan harus lebih dari nol")
        if jumlah > self._stok:
            raise StokTidakCukup(
                f"stok {self._kode} hanya tersedia {self._stok}"
            )
        self._stok -= jumlah

    @contextmanager
    def transaksi(self) -> Iterator[Kios]:
        """Mengembalikan stok ke keadaan semula jika transaksi gagal."""
        if self._transaksi_aktif:
            raise TransaksiKiosTerkunci("transaksi kios sedang berlangsung")

        semula = self._stok
        self._transaksi_aktif = True

        try:
            yield self
        except Exception:
            self._stok = semula
            raise
        finally:
            self._transaksi_aktif = False

    def keterangan(self) -> str:
        """Menghasilkan informasi produk dengan format rata."""
        harga = f"Rp{self._harga_jual:,}".replace(",", ".")
        return (
            f"{self._kode:<8} | "
            f"{self._nama:<20} | "
            f"{self._stok:>5} | "
            f"{harga:>14}"
        )

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def harga_modal(self) -> int:
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        return self._harga_jual

    @property
    def stok(self) -> int:
        return self._stok
