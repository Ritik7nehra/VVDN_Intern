import pandas as pd
from sklearn.model_selection import train_test_split

from ccpp_ml import DATA_PATH, FEATURES, TARGET
from ccpp_ml.pipeline import SEED, baseline_models
from ccpp_ml.tracking import file_sha256, log_run


def _split():
    df = pd.read_csv(DATA_PATH)
    return train_test_split(df[FEATURES], df[TARGET], test_size=0.2, random_state=SEED)


def test_split_is_reproducible():
    a, b = _split(), _split()
    assert a[0].index.equals(b[0].index)


def test_linear_baseline_reaches_expected_r2():
    Xtr, Xte, ytr, yte = _split()
    m = baseline_models()["Multiple Linear"].fit(Xtr, ytr)
    assert abs(m.score(Xte, yte) - 0.9325) < 0.002  # matches the verified table in the README


def test_random_forest_beats_linear():
    Xtr, Xte, ytr, yte = _split()
    ms = baseline_models(); ms["Random Forest"].set_params(m__n_estimators=30)
    assert ms["Random Forest"].fit(Xtr, ytr).score(Xte, yte) > ms["Multiple Linear"].fit(Xtr, ytr).score(Xte, yte) + 0.02


def test_tracker_writes_json_line(tmp_path):
    import json
    log = tmp_path / "runs.jsonl"
    rec = log_run(log, "t", {"a": 1}, {"r2": 0.9}, DATA_PATH, tmp_path)
    assert json.loads(log.read_text().strip())["run_id"] == rec["run_id"]
    assert rec["data_sha256"] == file_sha256(DATA_PATH)[:16]
