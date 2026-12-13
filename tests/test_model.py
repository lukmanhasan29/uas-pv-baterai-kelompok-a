from src.model import daya_pv

def test_daya_pv():
    """Iradiasi 1000 W/m2 pada 10 kWp dengan PR 0,8 menghasilkan 8 kW."""
    assert abs(daya_pv(1000, 10) - 8.0) < 1e-9
