"""Pengujian kelas DaftarHarga."""

from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga


def test_daftar_harga_menerima_jenis_alat_baru() -> None:
    """DaftarHarga menerima jenis alat baru tanpa mengubah kelasnya."""

    class Pemanen(AlatTani):
        """Jenis alat baru yang dibuat khusus di dalam pengujian."""

        def biaya_sewa(self, jumlah_hari: int) -> int:
            return super().biaya_sewa(jumlah_hari) + 5_000

    alat_baru = Pemanen(
        kode="UJI01",
        nama="Mesin Pemanen",
        tarif_harian=10_000,
    )

    daftar = DaftarHarga([alat_baru])

    assert daftar.jumlah_alat == 1
    assert daftar.biaya_semua(3) == [("Mesin Pemanen", 35_000)]
    assert daftar.total_bila_semua_disewa(3) == 35_000
    assert daftar.harga_satu_alat("UJI01", 3) == (
        "Mesin Pemanen",
        35_000,
    )
