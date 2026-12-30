"""Model traktor sebagai alat tani."""

from typing import Final

from src.model.alat_tani import AlatTani


class Traktor(AlatTani):
    """Merepresentasikan traktor yang disewakan beserta biaya operator."""
    JUMLAH_KOLOM_CSV = 4
    """Traktor roda dua yang wajib dioperasikan petugas UPJA."""

    ONGKOS_OPERATOR_HARIAN: Final[int] = 100_000

    def __init__(
        self, kode: str, nama: str, tarif_harian: int, tenaga_kuda: int
    ) -> None:
        super().__init__(kode, nama, tarif_harian)
        if tenaga_kuda <= 0:
            raise ValueError("tenaga kuda harus lebih dari nol")
        self._tenaga_kuda = tenaga_kuda

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Traktor:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)
        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError("baris traktor harus berisi 4 bagian")
        kode, nama, tarif, tenaga_kuda = bagian
        try:
            return cls(kode.strip(), nama.strip(), int(tarif), int(tenaga_kuda))
        except ValueError as exc:
            raise ValueError("tarif dan tenaga kuda harus berupa angka dan valid") from exc

    def biaya_sewa(self, jumlah_hari: int) -> int:
        dasar = super().biaya_sewa(jumlah_hari)
        return dasar + self.ONGKOS_OPERATOR_HARIAN * jumlah_hari
