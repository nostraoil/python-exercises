PSI_PER_FT_PER_PPG = 0.052


def hydrostatic_pressure_psi(tvd_ft: float, mud_weight_ppg: float) -> float:
    """Return hydrostatic pressure in psi for a uniform mud column.

    Use true vertical depth in feet from the fluid surface to the
    point of interest, not measured depth along the wellbore.
    """
    return PSI_PER_FT_PER_PPG * tvd_ft * mud_weight_ppg
