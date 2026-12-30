import json
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query
from calculations import hydrostatic_pressure_psi

app = FastAPI()

DATA_FILE = Path(__file__).parent / "wells.json"


def load_wells():
    with open(DATA_FILE) as f:
        return json.load(f)


@app.get("/health")
def read_health():
    return {"status": "ok"}


@app.get("/wells")
def read_wells():
    return load_wells()


@app.get("/wells/{well_name}")
def read_well(well_name: str):
    for well in load_wells():
        if well["well_name"].lower() == well_name.lower():
            return well
    raise HTTPException(status_code=404, detail=f"Well {well_name} not found")


@app.get("/wells/{well_name}/hydrostatic")
def read_hydrostatic(
    well_name: str,
    mud_weight_ppg: Annotated[float, Query(ge=7.0, le=20.0, allow_inf_nan=False)],
):
    """Calculate hydrostatic pressure in psi using the well's true
    vertical depth (TVD) and fluid density in pounds per gallon (ppg).

    Valid for single-phase liquid columns with uniform density
    between 7 and 20 ppg, inclusive.

    Not suitable for nitrogen-lightened, foamed, or multiphase
    fluid columns.
    """
    well = read_well(well_name)
    return {
        "well_name": well["well_name"],
        "tvd_ft": well["tvd_ft"],
        "mud_weight_ppg": mud_weight_ppg,
        "hydrostatic_psi": hydrostatic_pressure_psi(well["tvd_ft"], mud_weight_ppg),
    }
