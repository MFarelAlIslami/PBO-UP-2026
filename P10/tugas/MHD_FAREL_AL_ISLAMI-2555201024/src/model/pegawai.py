"""Model induk pegawai instansi di Kabupaten Kampar."""

from types import NotImplementedType

from src.model.galat import DataTidakValid


class Pegawai:
    """Pegawai umum dengan identitas dan gaji pokok."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
    ) -> None:
        if not nip.strip():
            raise DataTidakValid("NIP tidak boleh kosong")
        if not nama.strip():
            raise DataTidakValid("nama tidak boleh kosong")
        if gaji_pokok <= 0:
            raise DataTidakValid("gaji pokok harus lebih dari nol")

        self._nip = nip
        self._nama = nama
        self._gaji_pokok = gaji_pokok

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung gaji pokok berdasarkan jumlah hari kerja."""
        if jumlah_hari <= 0:
            raise DataTidakValid("jumlah hari harus lebih dari nol")
        return self._gaji_pokok * jumlah_hari

    def __str__(self) -> str:
        """Informasi singkat pegawai."""
        return f"{self._nip} - {self._nama}"

    def __repr__(self) -> str:
        """Representasi objek untuk pengembang."""
        return (
            f"{type(self).__name__}(nip={self._nip!r}, "
            f"nama={self._nama!r}, "
            f"gaji_pokok={self._gaji_pokok!r})"
        )

    def __eq__(self, lain: object) -> bool | NotImplementedType:
        """Kesamaan pegawai ditentukan berdasarkan NIP."""
        if not isinstance(lain, Pegawai):
            return NotImplemented
        return self._nip == lain._nip

    def __hash__(self) -> int:
        """Hash berdasarkan identitas NIP."""
        return hash(self._nip)
