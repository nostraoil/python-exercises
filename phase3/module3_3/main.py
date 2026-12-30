import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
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
def read_hydrostatic(well_name: str, mud_weight_ppg: float):
    well = read_well(well_name)
    return {
        "well_name": well["well_name"],
        "tvd_ft": well["tvd_ft"],
        "mud_weight_ppg": mud_weight_ppg,
        "hydrostatic_psi": hydrostatic_pressure_psi(well["tvd_ft"], mud_weight_ppg),
    }
