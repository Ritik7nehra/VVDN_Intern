import joblib
import pandas as pd
import pytest
from fastapi.testclient import TestClient
from sklearn.model_selection import train_test_split

from ccpp_ml import DATA_PATH, FEATURES, TARGET
from ccpp_ml.pipeline import SEED, baseline_models


@pytest.fixture(scope="module")
def client(tmp_path_factory):
    df = pd.read_csv(DATA_PATH)
    Xtr, Xte, ytr, yte = train_test_split(df[FEATURES], df[TARGET], test_size=0.2, random_state=SEED)
    model = baseline_models()["Random Forest"].set_params(m__n_estimators=30).fit(Xtr, ytr)
    path = tmp_path_factory.mktemp("m") / "m.joblib"
    joblib.dump({"model": model, "features": FEATURES, "target": TARGET, "version": "test", "name": "rf-test",
                 "metrics": {"r2": float(model.score(Xte, yte))},
                 "train_ranges": {c: [float(Xtr[c].min()), float(Xtr[c].max())] for c in FEATURES}}, path)
    import serving.app as app_module
    app_module.MODEL_PATH, app_module._artifact = path, None
    return TestClient(app_module.app)


GOOD = {"AT": 14.96, "V": 41.76, "AP": 1024.07, "RH": 73.17}


def test_health_and_metadata(client):
    assert client.get("/health").json() == {"status": "ok"}
    meta = client.get("/metadata").json()
    assert meta["features"] == FEATURES and meta["test_metrics"]["r2"] > 0.9


def test_predict_reasonable_value(client):
    r = client.post("/predict", json=GOOD).json()
    assert 440 < r["predicted_PE_MW"] < 490 and r["out_of_training_range"] is False  # actual value in data: 463.26


def test_batch_predict(client):
    r = client.post("/predict/batch", json={"readings": [GOOD, {**GOOD, "AT": 25.18}]}).json()
    assert len(r) == 2 and r[0]["predicted_PE_MW"] > r[1]["predicted_PE_MW"]  # hotter ambient -> lower output


def test_validation_rejects_implausible_input(client):
    assert client.post("/predict", json={**GOOD, "AT": 200}).status_code == 422
    assert client.post("/predict", json={"AT": 10}).status_code == 422
    assert client.post("/predict/batch", json={"readings": []}).status_code == 422


def test_out_of_training_range_flag(client):
    r = client.post("/predict", json={**GOOD, "AT": -5}).json()  # plausible but below the training minimum (1.81)
    assert r["out_of_training_range"] is True
