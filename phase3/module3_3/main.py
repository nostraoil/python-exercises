import json
from pathlib import Path

from fastapi import FastAPI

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
