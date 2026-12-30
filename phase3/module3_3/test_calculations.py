from calculations import hydrostatic_pressure_psi


def test_hydrostatic_pressure_psi():
    assert hydrostatic_pressure_psi(18000.0, 12.5) == 11700.0
