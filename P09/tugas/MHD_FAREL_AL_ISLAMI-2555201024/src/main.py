"""Program utama demonstrasi fitur PBO P09."""

from src.format_nilai import format_nilai
from src.model.daftar_harga import DaftarHarga
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural
from src.model.penyusun_laporan import PenyusunLaporan
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewaan import Sewaan
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


def buat_daftar_alat() -> list[Sewaan]:
    """Membuat daftar objek yang memenuhi kontrak Sewaan."""
    daftar: list[Sewaan] = [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air Honda", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200_000, 900),
    ]
    return daftar


def buat_daftar_pegawai() -> list[Pegawai]:
    """Membuat daftar pegawai."""
    return [
        Pegawai("PG-001", "Pegawai Umum", 100_000),
        PegawaiLapangan("PG-002", "Pegawai Lapangan", 100_000, 25_000),
        PegawaiPenyuluh("PG-003", "Pegawai Penyuluh", 100_000, 3, 50_000),
        PegawaiStruktural("PG-004", "Pegawai Struktural", 100_000, 20),
    ]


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
    print(f"Alat termurah: {nama} — {format_nilai(biaya)}")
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
    print(f"Penghasilan tertinggi: {nama} — {format_nilai(penghasilan)}")

    nama, penghasilan = laporan.terendah(22)
    print(f"Penghasilan terendah: {nama} — {format_nilai(penghasilan)}")

    print(
        "Total penghasilan: "
        f"{format_nilai(laporan.total_penghasilan(22))}"
    )


def main() -> None:
    """Menjalankan seluruh demonstrasi P09."""
    demonstrasi_alat_tani()
    demonstrasi_daftar_harga()
    demonstrasi_perintah_konsol()
    demonstrasi_format_nilai()
    demonstrasi_pegawai()
    demonstrasi_laporan_pegawai()


if __name__ == "__main__":
    main()
