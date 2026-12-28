"""Hierarki pegawai untuk instansi di Kabupaten Kampar."""


class Pegawai:
    """Kelas induk yang menyimpan identitas dan gaji pokok pegawai."""

    def __init__(self, nip: str, nama: str, gaji_pokok: int) -> None:
        if not nip.strip():
            raise ValueError("NIP tidak boleh kosong")
        if not nama.strip():
            raise ValueError("nama tidak boleh kosong")
        if gaji_pokok < 0:
            raise ValueError("gaji pokok tidak boleh negatif")
        self._nip = nip.strip()
        self._nama = nama.strip()
        self._gaji_pokok = gaji_pokok

    @property
    def nip(self) -> str:
        return self._nip

    @property
    def nama(self) -> str:
        return self._nama

    def hitung_penghasilan(self, jumlah_periode: int) -> int:
        """Menghitung gaji pokok berdasarkan jumlah periode."""
        if jumlah_periode <= 0:
            raise ValueError("jumlah periode harus lebih dari nol")
        return self._gaji_pokok * jumlah_periode

    def __str__(self) -> str:
        return f"{self._nip} - {self._nama}"

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"nip={self._nip!r}, nama={self._nama!r}, "
            f"gaji_pokok={self._gaji_pokok!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Pegawai):
            return NotImplemented
        return self._nip == other._nip

    def __hash__(self) -> int:
        return hash(self._nip)


class PegawaiTetap(Pegawai):
    """Pegawai tetap yang memperoleh tunjangan bulanan."""

    def __init__(
        self, nip: str, nama: str, gaji_pokok: int, tunjangan: int
    ) -> None:
        super().__init__(nip, nama, gaji_pokok)
        if tunjangan < 0:
            raise ValueError("tunjangan tidak boleh negatif")
        self._tunjangan = tunjangan

    def hitung_penghasilan(self, jumlah_periode: int) -> int:
        """Gaji pokok ditambah tunjangan untuk setiap periode."""
        return super().hitung_penghasilan(jumlah_periode) + self._tunjangan * jumlah_periode


class PegawaiHarian(Pegawai):
    """Pegawai harian yang dibayar berdasarkan jumlah hari kerja."""

    def __init__(
        self, nip: str, nama: str, upah_per_hari: int
    ) -> None:
        super().__init__(nip, nama, 0)
        if upah_per_hari <= 0:
            raise ValueError("upah per hari harus lebih dari nol")
        self._upah_per_hari = upah_per_hari

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Menghitung penghasilan dari upah dan hari kerja."""
        if jumlah_hari <= 0:
            raise ValueError("jumlah hari harus lebih dari nol")
        return self._upah_per_hari * jumlah_hari


class PegawaiKontrak(Pegawai):
    """Pegawai kontrak yang dibayar berdasarkan periode 30 hari."""

    HARI_PER_PERIODE = 30

    def __init__(
        self, nip: str, nama: str, gaji_per_periode: int
    ) -> None:
        super().__init__(nip, nama, gaji_per_periode)

    def hitung_penghasilan(self, jumlah_hari: int) -> int:
        """Mengubah jumlah hari menjadi periode 30 hari sebelum menghitung gaji."""
        if jumlah_hari <= 0:
            raise ValueError("jumlah hari harus lebih dari nol")
        jumlah_periode = (
            jumlah_hari + self.HARI_PER_PERIODE - 1
        ) // self.HARI_PER_PERIODE
        return super().hitung_penghasilan(jumlah_periode)
