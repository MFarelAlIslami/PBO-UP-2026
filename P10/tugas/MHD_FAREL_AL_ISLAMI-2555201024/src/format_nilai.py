"""Pemformat nilai menggunakan functools.singledispatch."""

from functools import singledispatch


@singledispatch
def format_nilai(nilai: object) -> str:
    """Memformat nilai berdasarkan tipe datanya."""
    return str(nilai)


@format_nilai.register
def _(nilai: bool) -> str:
    """Memformat nilai boolean."""
    return str(nilai)


@format_nilai.register
def _(nilai: int) -> str:
    """Memformat bilangan bulat sebagai Rupiah."""
    return "Rp" + f"{nilai:,}".replace(",", ".")


@format_nilai.register
def _(nilai: float) -> str:
    """Memformat bilangan desimal sebagai persentase."""
    return f"{nilai:.1%}"


@format_nilai.register(list)
def _(nilai: list[object]) -> str:
    """Memformat isi daftar secara rekursif."""
    bagian = (format_nilai(item) for item in nilai)
    return "[" + ", ".join(bagian) + "]"
