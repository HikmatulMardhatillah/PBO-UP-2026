"""Model pompa air sebagai alat tani."""

from typing import Final

from src.model.alat_tani import AlatTani


class PompaAir(AlatTani):
    """Merepresentasikan pompa air dengan perhitungan konsumsi solar."""
    JUMLAH_KOLOM_CSV = 4
    """Pompa air dengan biaya bahan bakar berdasarkan debit."""

    HARGA_SOLAR_PER_LITER: Final[int] = 7_000
    LITER_PER_SERATUS_DEBIT: Final[int] = 3

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, debit: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if debit <= 0:
            raise ValueError("debit harus lebih dari nol")
        self._debit = debit

    def konsumsi_solar_harian(self) -> int:
        return (self._debit * self.LITER_PER_SERATUS_DEBIT) // 100

    @classmethod
    def dari_baris_csv(cls, baris: str) -> PompaAir:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)
        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError("baris pompa air harus berisi 4 bagian")
        kode, nama, tarif, debit = bagian
        try:
            return cls(kode.strip(), nama.strip(), int(tarif), int(debit))
        except ValueError as exc:
            raise ValueError("tarif dan debit harus berupa angka dan valid") from exc

    def biaya_sewa(self, jumlah_hari: int) -> int:
        dasar = super().biaya_sewa(jumlah_hari)
        solar = self.konsumsi_solar_harian() * self.HARGA_SOLAR_PER_LITER
        return dasar + solar * jumlah_hari
