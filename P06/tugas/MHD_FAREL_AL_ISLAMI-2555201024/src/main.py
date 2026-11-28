"""Program utama demonstrasi pewarisan dan polimorfisme P06."""

from src.model.alat_tani import AlatTani
from src.model.pegawai import Pegawai
from src.model.pegawai_lapangan import PegawaiLapangan
from src.model.pegawai_penyuluh import PegawaiPenyuluh
from src.model.pegawai_struktural import PegawaiStruktural
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def demonstrasi_alat_tani() -> None:
    """Mendemonstrasikan hierarki alat tani."""
    print("=== HIERARKI ALAT TANI ===")

    daftar_alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air Honda", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 100_000, 500),
    ]

    for alat in daftar_alat:
        print(alat.keterangan())
        biaya = alat.biaya_sewa(3)
        print(f"Biaya sewa 3 hari: Rp{biaya:,}".replace(",", "."))


def demonstrasi_pegawai() -> None:
    """Mendemonstrasikan hierarki pegawai."""
    print("\n=== HIERARKI PEGAWAI ===")

    daftar_pegawai: list[Pegawai] = [
        Pegawai("PG-001", "Pegawai Umum", 100_000),
        PegawaiLapangan("PG-002", "Pegawai Lapangan", 100_000, 25_000),
        PegawaiPenyuluh("PG-003", "Pegawai Penyuluh", 100_000, 3, 50_000),
        PegawaiStruktural("PG-004", "Pegawai Struktural", 100_000, 20),
    ]

    for pegawai in daftar_pegawai:
        penghasilan = pegawai.hitung_penghasilan(22)
        print(
            f"{pegawai} | "
            f"Penghasilan: Rp{penghasilan:,}".replace(",", ".")
        )


def main() -> None:
    demonstrasi_alat_tani()
    demonstrasi_pegawai()


if __name__ == "__main__":
    main()
