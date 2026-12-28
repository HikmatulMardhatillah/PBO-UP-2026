"""Pengujian untuk subclass alat tani."""

import pytest
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor


def test_biaya_sewa_traktor() -> None:
    traktor = Traktor("T01", "Traktor", 150_000, 10)
    assert traktor.biaya_sewa(1) == 250_000
    assert traktor.biaya_sewa(3) == 750_000


def test_tenaga_kuda_invalid() -> None:
    with pytest.raises(ValueError):
        Traktor("T02", "Traktor", 150_000, 0)


def test_csv_traktor() -> None:
    assert Traktor.dari_baris_csv("T01;Traktor;150000;10").biaya_sewa(1) == 250_000


def test_csv_traktor_invalid() -> None:
    with pytest.raises(ValueError):
        Traktor.dari_baris_csv("T01;Traktor;abc;10")


def test_biaya_sewa_pompa_air() -> None:
    pompa = PompaAir("P01", "Pompa Air", 75_000, 600)
    assert pompa.konsumsi_solar_harian() == 18
    assert pompa.biaya_sewa(1) == 201_000
    assert pompa.biaya_sewa(3) == 603_000


def test_debit_invalid() -> None:
    with pytest.raises(ValueError):
        PompaAir("P02", "Pompa Air", 75_000, 0)


def test_csv_pompa_air() -> None:
    assert PompaAir.dari_baris_csv("P01;Pompa Air;75000;600").konsumsi_solar_harian() == 18


def test_csv_pompa_air_invalid() -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv("P01;Pompa Air;75000")


def test_biaya_sewa_perontok() -> None:
    perontok = Perontok("R01", "Perontok", 200_000, 900)
    assert perontok.hari_ditagih(1) == 2
    assert perontok.hari_ditagih(3) == 3
    assert perontok.biaya_sewa(1) == 400_000
    assert perontok.biaya_sewa(2) == 400_000
    assert perontok.biaya_sewa(3) == 600_000


def test_kapasitas_perontok_invalid() -> None:
    with pytest.raises(ValueError):
        Perontok("R02", "Perontok", 200_000, 0)


def test_csv_perontok() -> None:
    assert Perontok.dari_baris_csv("R01;Perontok;200000;900").hari_ditagih(1) == 2


def test_csv_perontok_invalid() -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv("R01;Perontok;200000;abc")
