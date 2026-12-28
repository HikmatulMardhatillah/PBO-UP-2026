"""Pengujian hierarki pegawai."""

import pytest
from src.model.pegawai import (
    Pegawai,
    PegawaiHarian,
    PegawaiKontrak,
    PegawaiTetap,
)


def test_inisialisasi_pegawai() -> None:
    pegawai = Pegawai("198001", "Andi", 3_000_000)
    assert pegawai.nip == "198001"
    assert pegawai.nama == "Andi"


def test_hitung_penghasilan_pegawai() -> None:
    pegawai = Pegawai("198001", "Andi", 3_000_000)
    assert pegawai.hitung_penghasilan(2) == 6_000_000


def test_str_pegawai() -> None:
    pegawai = Pegawai("198001", "Andi", 3_000_000)
    assert str(pegawai) == "198001 - Andi"


def test_repr_pegawai() -> None:
    pegawai = Pegawai("198001", "Andi", 3_000_000)
    assert "Pegawai(" in repr(pegawai)
    assert "198001" in repr(pegawai)


def test_dua_pegawai_dengan_nip_sama_dianggap_sama() -> None:
    pertama = Pegawai("198001", "Andi", 3_000_000)
    kedua = Pegawai("198001", "Budi", 4_000_000)
    assert pertama == kedua


def test_pegawai_dengan_nip_berbeda_tidak_sama() -> None:
    pertama = Pegawai("198001", "Andi", 3_000_000)
    kedua = Pegawai("198002", "Andi", 3_000_000)
    assert pertama != kedua


def test_pegawai_dapat_menjadi_kunci_dict() -> None:
    pegawai = Pegawai("198001", "Andi", 3_000_000)
    data = {pegawai: "Aktif"}
    kunci_lain = Pegawai("198001", "Nama Berbeda", 4_000_000)
    assert data[kunci_lain] == "Aktif"


def test_pegawai_dibandingkan_dengan_bukan_pegawai() -> None:
    pegawai = Pegawai("198001", "Andi", 3_000_000)
    assert pegawai != "198001"


def test_nip_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("", "Andi", 3_000_000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("198001", "", 3_000_000)


def test_gaji_pokok_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Pegawai("198001", "Andi", -1)


def test_tunjangan_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiTetap("198002", "Budi", 3_000_000, -1)


def test_penghasilan_pegawai_tetap() -> None:
    pegawai = PegawaiTetap("198003", "Citra", 3_000_000, 500_000)
    assert pegawai.hitung_penghasilan(2) == 7_000_000


def test_penghasilan_pegawai_harian() -> None:
    pegawai = PegawaiHarian("198004", "Dedi", 150_000)
    assert pegawai.hitung_penghasilan(20) == 3_000_000


def test_upah_harian_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        PegawaiHarian("198005", "Eka", 0)


def test_penghasilan_pegawai_kontrak() -> None:
    pegawai = PegawaiKontrak("198006", "Fani", 4_000_000)
    assert pegawai.hitung_penghasilan(31) == 8_000_000


def test_jumlah_hari_kontrak_nol_ditolak() -> None:
    pegawai = PegawaiKontrak("198007", "Gani", 4_000_000)
    with pytest.raises(ValueError):
        pegawai.hitung_penghasilan(0)
