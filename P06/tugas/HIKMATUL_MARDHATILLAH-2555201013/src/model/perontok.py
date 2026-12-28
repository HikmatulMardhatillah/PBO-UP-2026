"""Model mesin perontok sebagai alat tani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Perontok(AlatTani):
    """Merepresentasikan mesin perontok dengan batas minimum masa sewa."""
    JUMLAH_KOLOM_CSV = 4
    """Mesin perontok padi dengan masa sewa minimum dua hari."""

    MINIMUM_HARI_SEWA: Final[int] = 2

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, kapasitas: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if kapasitas <= 0:
            raise ValueError("kapasitas harus lebih dari nol")
        self._kapasitas = kapasitas

    def hari_ditagih(self, jumlah_hari: int) -> int:
        return max(jumlah_hari, self.MINIMUM_HARI_SEWA)

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Perontok:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)
        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError("baris perontok harus berisi 4 bagian")
        kode, nama, tarif, kapasitas = bagian
        try:
            return cls(kode.strip(), nama.strip(), int(tarif), int(kapasitas))
        except ValueError as exc:
            raise ValueError("tarif dan kapasitas harus berupa angka dan valid") from exc

    def biaya_sewa(self, jumlah_hari: int) -> int:
        return super().biaya_sewa(self.hari_ditagih(jumlah_hari))
