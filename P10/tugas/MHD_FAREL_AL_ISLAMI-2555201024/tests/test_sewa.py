"""Pengujian untuk kelas Sewa."""

import pytest
from src.model.alamat import Alamat
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    TransaksiTerkunci,
)
from src.model.gerobak_dorong import GerobakDorong
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


@pytest.fixture
def penyewa() -> Penyewa:
    alamat = Alamat("Pulau Jambu", "Kuok", "Kuok")
    return Penyewa("1406012509900001", "Budi Santoso", alamat, "0812-3456-7890")


def buat_traktor(kode: str = "TR-01", nama: str = "Traktor") -> Traktor:
    return Traktor(kode, nama, 150_000, 10)


def test_sewa_menyimpan_nomor_dan_penyewa(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)

    assert sewa.nomor == "SW-001"
    assert sewa.penyewa is penyewa
    assert sewa.status is StatusSewa.DIPESAN


def test_nomor_kosong_ditolak(penyewa: Penyewa) -> None:
    with pytest.raises(ValueError):
        Sewa(" ", penyewa)


def test_tambah_alat_membuat_baris_sewa(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)
    alat = buat_traktor()

    sewa.tambah_alat(alat, 3)

    assert len(sewa.baris) == 1
    assert sewa.baris[0].alat is alat


def test_baris_tidak_dapat_diubah_langsung(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)

    assert isinstance(sewa.baris, tuple)


def test_total_beberapa_alat(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(buat_traktor(), 3)
    sewa.tambah_alat(
        GerobakDorong("GD-01", "Gerobak Dorong", 75_000),
        5,
    )

    assert sewa.total() == 1_125_000


def test_alat_duplikat_ditolak(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(buat_traktor(), 3)

    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(buat_traktor(), 2)


def test_batas_maksimal_sepuluh_alat(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)

    for nomor in range(10):
        sewa.tambah_alat(
            GerobakDorong(
                f"GD-{nomor:02}",
                f"Gerobak {nomor}",
                50_000,
            ),
            1,
        )

    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(
            GerobakDorong("GD-10", "Gerobak 10", 50_000),
            1,
        )


def test_nota_memuat_identitas_status_dan_total(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(buat_traktor(), 3)

    nota = sewa.nota()

    assert "NOTA SEWA SW-001" in nota
    assert "Budi Santoso" in nota
    assert "Traktor" in nota
    assert "Dipesan" in nota
    assert "750.000" in nota


@pytest.mark.parametrize(
    "status",
    [StatusSewa.DIPESAN, StatusSewa.BERJALAN],
)
def test_status_yang_masih_boleh_diubah(
    penyewa: Penyewa,
    status: StatusSewa,
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.status = status

    sewa.tambah_alat(buat_traktor(), 1)

    assert len(sewa.baris) == 1


@pytest.mark.parametrize(
    "status",
    [StatusSewa.SELESAI, StatusSewa.BATAL],
)
def test_status_tertutup_menolak_penambahan_alat(
    penyewa: Penyewa,
    status: StatusSewa,
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.status = status

    with pytest.raises(TransaksiTerkunci, match="tidak dapat diubah"):
        sewa.tambah_alat(buat_traktor(), 1)

    assert len(sewa.baris) == 0


def test_nota_menampilkan_status_selesai(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.status = StatusSewa.SELESAI

    assert "Status: Selesai" in sewa.nota()



def test_transaksi_mengembalikan_baris_jika_gagal(
    penyewa: Penyewa,
) -> None:
    sewa = Sewa("SW-001", penyewa)
    alat_awal = buat_traktor("TR-01")

    sewa.tambah_alat(alat_awal, 2)

    with pytest.raises(AlatSudahAdaDalamSewa), sewa.transaksi():
        sewa.tambah_alat(
            GerobakDorong("GD-01", "Gerobak", 50_000),
            2,
        )
        sewa.tambah_alat(buat_traktor("TR-01"), 1)

    assert len(sewa.baris) == 1
    assert sewa.baris[0].kode_alat == "TR-01"


def test_transaksi_mempertahankan_perubahan_jika_berhasil(
    penyewa: Penyewa,
) -> None:
    sewa = Sewa("SW-001", penyewa)

    with sewa.transaksi():
        sewa.tambah_alat(buat_traktor("TR-01"), 2)
        sewa.tambah_alat(
            GerobakDorong("GD-01", "Gerobak", 50_000),
            2,
        )

    assert len(sewa.baris) == 2
