"""
Train, tune and evaluate models; log every run; save the champion model.

    python -m ccpp_ml.train              # full run: baselines + tuned search (about a minute or two)
    python -m ccpp_ml.train --quick      # baselines only, small forest; for CI / Docker smoke tests

Method: fixed 80/20 split (seed 0, same as the internship report). Hyper-parameter search uses 5-fold CV on the
TRAINING portion only; the test set is touched once per model for the reported score.
"""
from __future__ import annotations

import argparse
import json
import time

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import RandomizedSearchCV, cross_val_score, train_test_split

from . import DATA_PATH, FEATURES, MODEL_DIR, ROOT, TARGET, __version__
from .data_quality import check_dataframe
from .pipeline import SEED, baseline_models, tuned_search_spaces
from .tracking import log_run

EXPERIMENTS = ROOT / "experiments"


def evaluate(model, X_test, y_test) -> dict:
    p = model.predict(X_test)
    return {"r2": r2_score(y_test, p), "mae": mean_absolute_error(y_test, p),
            "rmse": float(np.sqrt(mean_squared_error(y_test, p)))}


def main(quick: bool = False, n_iter: int = 20) -> dict:
    df = pd.read_csv(DATA_PATH)
    report = check_dataframe(df)
    if not report.passed:
        raise SystemExit(f"Data quality gate failed: {report.issues}")

    X, y = df[FEATURES], df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEED)
    log = EXPERIMENTS / "runs.jsonl"
    if log.exists() and not quick:
        log.unlink()  # one clean log per full run keeps results reproducible and reviewable

    rows, fitted, cv_score = [], {}, {}
    models = baseline_models()
    if quick:
        models = {k: models[k] for k in ("Multiple Linear", "Random Forest")}
        models["Random Forest"].set_params(m__n_estimators=30)

    for name, model in models.items():
        t0 = time.time()
        cv = cross_val_score(model, X_train, y_train, cv=5, scoring="r2", n_jobs=2)
        model.fit(X_train, y_train)
        m = evaluate(model, X_test, y_test)
        m.update(cv_r2_mean=cv.mean(), cv_r2_std=cv.std(), fit_seconds=time.time() - t0)
        log_run(log, f"baseline:{name}", {"stage": "baseline", "model": name}, m, DATA_PATH, ROOT)
        rows.append({"model": name, "stage": "baseline", **m}); fitted[(name, "baseline")] = model
        cv_score[(name, "baseline")] = cv.mean()

    best_params = {}
    if not quick:
        for name, (pipe, space) in tuned_search_spaces().items():
            t0 = time.time()
            search = RandomizedSearchCV(pipe, space, n_iter=n_iter, cv=5, scoring="r2", n_jobs=2, random_state=SEED)
            search.fit(X_train, y_train)
            m = evaluate(search.best_estimator_, X_test, y_test)
            m.update(cv_r2_mean=search.best_score_, cv_r2_std=float(search.cv_results_["std_test_score"][search.best_index_]),
                     fit_seconds=time.time() - t0)
            params = {k: (float(v) if isinstance(v, (np.floating,)) else int(v) if isinstance(v, (np.integer,)) else v)
                      for k, v in search.best_params_.items()}
            best_params[name] = params
            log_run(log, f"tuned:{name}", {"stage": "tuned", "model": name, "n_iter": n_iter, **params}, m, DATA_PATH, ROOT)
            rows.append({"model": f"{name} (tuned)", "stage": "tuned", **m}); fitted[(name, "tuned")] = search.best_estimator_
            cv_score[(name, "tuned")] = search.best_score_

    results = pd.DataFrame(rows).sort_values("r2", ascending=False).reset_index(drop=True)
    # Champion is chosen on cross-validation score (training data only), so the test set is not used for selection.
    champion_key = max(cv_score, key=cv_score.get)
    champion = fitted[champion_key]
    champ_metrics = evaluate(champion, X_test, y_test)

    MODEL_DIR.mkdir(exist_ok=True)
    artifact = {"model": champion, "features": FEATURES, "target": TARGET, "version": __version__,
                "name": f"{champion_key[0]} ({champion_key[1]})", "metrics": champ_metrics,
                "train_ranges": {c: [float(X_train[c].min()), float(X_train[c].max())] for c in FEATURES}}
    joblib.dump(artifact, MODEL_DIR / ("ccpp_champion_quick.joblib" if quick else "ccpp_champion.joblib"), compress=3)

    if not quick:
        results.round(4).to_csv(EXPERIMENTS / "model_comparison_tuned.csv", index=False)
        (EXPERIMENTS / "best_params.json").write_text(json.dumps(best_params, indent=2, default=str))
        (EXPERIMENTS / "champion.json").write_text(json.dumps(
            {"name": artifact["name"], "metrics": {k: round(v, 4) for k, v in champ_metrics.items()}}, indent=2))
    print(results.round(4).to_string(index=False))
    print(f"\nChampion: {artifact['name']}  R2={champ_metrics['r2']:.4f}  MAE={champ_metrics['mae']:.3f}  RMSE={champ_metrics['rmse']:.3f}")
    return artifact


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--n-iter", type=int, default=20)
    a = ap.parse_args()
    main(quick=a.quick, n_iter=a.n_iter)
