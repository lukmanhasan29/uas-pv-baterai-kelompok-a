def daya_pv(iradiasi, kwp, pr=0.8):
    """Daya PV (kW) dari iradiasi (W/m2), kapasitas (kWp), dan performance ratio."""
    return kwp * iradiasi / 1000 * pr
