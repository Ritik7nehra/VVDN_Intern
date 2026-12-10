"""
FastAPI model-serving app for the CCPP power-output model.

    uvicorn serving.app:app --reload        (run from 01-ai-ml-internship/src with PYTHONPATH=. or in Docker)

Endpoints: GET /health · GET /metadata · POST /predict · POST /predict/batch
Inputs are validated against plausible sensor ranges (HTTP 422 on violation). Inputs inside the plausible range but
outside the ranges seen in training are served with `out_of_training_range: true` so callers can distrust them.
"""
from __future__ import annotations

import os
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL_PATH = Path(os.environ.get("CCPP_MODEL_PATH", Path(__file__).resolve().parents[1] / "models" / "ccpp_champion.joblib"))
FEATURES = ["AT", "V", "AP", "RH"]

app = FastAPI(title="CCPP power-output model", version="1.0.0")
_artifact: dict | None = None


def get_artifact() -> dict:
    global _artifact
    if _artifact is None:
        if not MODEL_PATH.exists():
            raise HTTPException(status_code=503, detail=f"model file not found at {MODEL_PATH}; run `python -m ccpp_ml.train`")
        _artifact = joblib.load(MODEL_PATH)
    return _artifact


class Reading(BaseModel):
    AT: float = Field(..., ge=-10, le=45, description="Ambient temperature, deg C")
    V: float = Field(..., ge=20, le=90, description="Exhaust vacuum, cm Hg")
    AP: float = Field(..., ge=980, le=1050, description="Ambient pressure, millibar")
    RH: float = Field(..., ge=10, le=105, description="Relative humidity, %")


class Prediction(BaseModel):
    predicted_PE_MW: float
    out_of_training_range: bool
    model: str


class BatchRequest(BaseModel):
    readings: list[Reading] = Field(..., min_length=1, max_length=1000)


def _predict(readings: list[Reading]) -> list[Prediction]:
    art = get_artifact()
    X = pd.DataFrame([r.model_dump() for r in readings])[FEATURES]
    preds = art["model"].predict(X)
    out = []
    for (_, row), p in zip(X.iterrows(), preds):
        ood = any(not (art["train_ranges"][c][0] <= row[c] <= art["train_ranges"][c][1]) for c in FEATURES)
        out.append(Prediction(predicted_PE_MW=round(float(p), 2), out_of_training_range=ood, model=art["name"]))
    return out


@app.get("/health")
def health() -> dict:
    get_artifact()
    return {"status": "ok"}


@app.get("/metadata")
def metadata() -> dict:
    art = get_artifact()
    return {"model": art["name"], "version": art["version"], "features": art["features"],
            "test_metrics": {k: round(v, 4) for k, v in art["metrics"].items()}, "train_ranges": art["train_ranges"]}


@app.post("/predict", response_model=Prediction)
def predict(reading: Reading) -> Prediction:
    return _predict([reading])[0]


@app.post("/predict/batch", response_model=list[Prediction])
def predict_batch(req: BatchRequest) -> list[Prediction]:
    return _predict(req.readings)
