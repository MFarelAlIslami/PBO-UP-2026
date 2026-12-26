"""Program utama demonstrasi fitur PBO P09 dan P10."""

from src.format_nilai import format_nilai
from src.model.alamat import Alamat
from src.model.daftar_harga import DaftarHarga
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    DataTidakValid,
    NikTidakValid,
    SipalaError,
    TarifTidakValid,
    TransaksiTerkunci,
)
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural
from src.model.penyewa import Penyewa
from src.model.penyusun_laporan import PenyusunLaporan
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


def buat_daftar_alat() -> list[Sewaan]:
    """Membuat daftar objek yang memenuhi kontrak Sewaan."""
    return [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air Honda", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900),
    ]


def buat_daftar_pegawai() -> list[Pegawai]:
    """Membuat daftar pegawai."""
    return [
        Pegawai("PG-001", "Pegawai Umum", 100_000),
        PegawaiLapangan("PG-002", "Pegawai Lapangan", 100_000, 25_000),
        PegawaiPenyuluh("PG-003", "Pegawai Penyuluh", 100_000, 3, 50_000),
        PegawaiStruktural("PG-004", "Pegawai Struktural", 100_000, 20),
    ]


def buat_penyewa() -> Penyewa:
    """Membuat data penyewa untuk demonstrasi."""
    return Penyewa(
        "1471000000000001",
        "Budi Santoso",
        Alamat("Suka Maju", "Sukamaju", "Tampan"),
        "081234567890",
    )


def demonstrasi_alat_tani() -> None:
    """Mendemonstrasikan hierarki alat tani."""
    print("=== HIERARKI ALAT TANI ===")

    for alat in buat_daftar_alat():
        print(alat.keterangan())
        biaya = alat.biaya_sewa(3)
        print(f"Biaya sewa 3 hari: {format_nilai(biaya)}")


def demonstrasi_daftar_harga() -> None:
    """Mendemonstrasikan pengelolaan harga secara polimorfik."""
    print("\n=== DAFTAR HARGA POLIMORFIK ===")

    daftar_harga = DaftarHarga(buat_daftar_alat())

    for nama, biaya in daftar_harga.biaya_semua(3):
        print(f"{nama}: {format_nilai(biaya)}")

    nama, biaya = daftar_harga.termurah(3)
    print(f"Alat termurah: {nama} - {format_nilai(biaya)}")
    print(
        "Total jika semua disewa: "
        f"{format_nilai(daftar_harga.total_bila_semua_disewa(3))}"
    )


def demonstrasi_perintah_konsol() -> None:
    """Mendemonstrasikan pemrosesan perintah dengan match-case."""
    print("\n=== PERINTAH KONSOL ===")

    konsol = PerintahKonsol(buat_daftar_alat())

    for perintah in ("daftar 2", "termurah 2", "harga TR-01 2"):
        print(f"\n> {perintah}")
        print(konsol.proses_perintah(perintah))


def demonstrasi_format_nilai() -> None:
    """Mendemonstrasikan singledispatch."""
    print("\n=== SINGLE DISPATCH ===")

    contoh_nilai: list[object] = [
        150_000,
        0.875,
        "PBO P07",
        [100_000, 0.5, "Selesai"],
    ]

    for nilai in contoh_nilai:
        print(f"{nilai!r} -> {format_nilai(nilai)}")


def demonstrasi_pegawai() -> None:
    """Mendemonstrasikan hierarki pegawai."""
    print("\n=== HIERARKI PEGAWAI ===")

    for pegawai in buat_daftar_pegawai():
        penghasilan = pegawai.hitung_penghasilan(22)
        print(
            f"{pegawai} | "
            f"Penghasilan: {format_nilai(penghasilan)}"
        )


def demonstrasi_laporan_pegawai() -> None:
    """Mendemonstrasikan penyusunan laporan penghasilan."""
    print("\n=== LAPORAN PENGHASILAN PEGAWAI ===")

    laporan = PenyusunLaporan(buat_daftar_pegawai())

    for nama, penghasilan in laporan.rekap_penghasilan(22):
        print(f"{nama}: {format_nilai(penghasilan)}")

    nama, penghasilan = laporan.tertinggi(22)
    print(f"Penghasilan tertinggi: {nama} - {format_nilai(penghasilan)}")

    nama, penghasilan = laporan.terendah(22)
    print(f"Penghasilan terendah: {nama} - {format_nilai(penghasilan)}")

    print(
        "Total penghasilan: "
        f"{format_nilai(laporan.total_penghasilan(22))}"
    )


def demonstrasi_hierarki_eksepsi() -> None:
    """Mendemonstrasikan hierarki eksepsi khusus SIPALA."""
    print("\n=== HIERARKI EKSEPSI P10 ===")

    print(
        "DataTidakValid turunan ValueError:",
        issubclass(DataTidakValid, ValueError),
    )
    print(
        "AturanUsahaDilanggar turunan ValueError:",
        issubclass(AturanUsahaDilanggar, ValueError),
    )

    try:
        Traktor("TR-99", "Traktor Uji", 1, 8)
    except TarifTidakValid as error:
        print(f"TarifTidakValid: {error}")
    except DataTidakValid as error:
        print(f"DataTidakValid: {error}")
    except SipalaError as error:
        print(f"SipalaError: {error}")

    try:
        Penyewa(
            "123",
            "Penyewa Uji",
            Alamat("Dusun", "Desa", "Kecamatan"),
        )
    except NikTidakValid as error:
        print(f"NikTidakValid: {error}")
    except DataTidakValid as error:
        print(f"DataTidakValid: {error}")
    except SipalaError as error:
        print(f"SipalaError: {error}")


def demonstrasi_transaksi() -> None:
    """Mendemonstrasikan transaksi berhasil dan mekanisme rollback."""
    print("\n=== TRANSAKSI DAN ROLLBACK P10 ===")

    penyewa = buat_penyewa()
    traktor = Traktor("TR-10", "Traktor Demonstrasi", 150_000, 8)
    pompa = PompaAir("PA-10", "Pompa Demonstrasi", 75_000, 600)

    sewa = Sewa("SW-2026-001", penyewa)

    sewa.tambah_alat(traktor, 2)
    print("Jumlah baris sebelum transaksi:", len(sewa.baris))

    try:
        with sewa.transaksi():
            sewa.tambah_alat(pompa, 2)
            sewa.tambah_alat(traktor, 1)
    except AlatSudahAdaDalamSewa as error:
        print(f"Transaksi gagal: {error}")
        print("Perubahan dibatalkan melalui rollback.")

    print("Jumlah baris setelah rollback:", len(sewa.baris))

    with sewa.transaksi():
        sewa.tambah_alat(pompa, 2)

    print("Jumlah baris setelah transaksi berhasil:", len(sewa.baris))
    print(sewa.nota())


def demonstrasi_transaksi_terkunci() -> None:
    """Mendemonstrasikan penanganan aturan usaha transaksi."""
    print("\n=== PENANGANAN ATURAN USAHA P10 ===")

    sewa = Sewa("SW-2026-002", buat_penyewa())
    sewa.status = StatusSewa.SELESAI

    try:
        sewa.tambah_alat(
            Traktor("TR-20", "Traktor Uji", 150_000, 8),
            2,
        )
    except TransaksiTerkunci as error:
        print(f"TransaksiTerkunci: {error}")
    except AturanUsahaDilanggar as error:
        print(f"AturanUsahaDilanggar: {error}")
    except SipalaError as error:
        print(f"SipalaError: {error}")


def main() -> None:
    """Menjalankan seluruh demonstrasi P09 dan P10."""
    demonstrasi_alat_tani()
    demonstrasi_daftar_harga()
    demonstrasi_perintah_konsol()
    demonstrasi_format_nilai()
    demonstrasi_pegawai()
    demonstrasi_laporan_pegawai()

    demonstrasi_hierarki_eksepsi()
    demonstrasi_transaksi()
    demonstrasi_transaksi_terkunci()


if __name__ == "__main__":
    main()
