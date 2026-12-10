"""
Is the tuned champion really better than the internship model, and how much data would an online test need?

Offline: paired comparison of absolute errors on the same held-out rows (paired bootstrap CI + Wilcoxon signed-rank).
Online planning: sample size for a paired test of MAE improvement, from the observed variance of per-row error differences.

    python experiments/significance_and_power.py     (writes experiments/significance_and_power.json)
"""
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ccpp_ml import DATA_PATH, FEATURES, TARGET  # noqa: E402

df = pd.read_csv(DATA_PATH)
Xtr, Xte, ytr, yte = train_test_split(df[FEATURES], df[TARGET], test_size=0.2, random_state=0)

report_model = RandomForestRegressor(n_estimators=10, random_state=0).fit(Xtr, ytr)      # internship model
champion = joblib.load(ROOT / "models" / "ccpp_champion.joblib")["model"]                 # tuned gradient boosting
err_a = np.abs(report_model.predict(Xte) - yte.values)
err_b = np.abs(champion.predict(Xte) - yte.values)
d = err_a - err_b                                                                          # positive = champion better

rng = np.random.default_rng(0)
boot = np.array([d[rng.integers(0, len(d), len(d))].mean() for _ in range(5000)])
w = stats.wilcoxon(err_a, err_b)

alpha, power = 0.05, 0.80
z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power)
sd = d.std(ddof=1)

def n_needed(delta):
    return int(np.ceil((z * sd / delta) ** 2))

out = {
    "n_test_rows": int(len(d)),
    "mae_internship_rf10": round(float(err_a.mean()), 4),
    "mae_champion": round(float(err_b.mean()), 4),
    "mean_paired_mae_improvement_mw": round(float(d.mean()), 4),
    "bootstrap_95ci_mw": [round(float(np.percentile(boot, 2.5)), 4), round(float(np.percentile(boot, 97.5)), 4)],
    "wilcoxon_p_value": float(w.pvalue),
    "sd_of_paired_differences_mw": round(float(sd), 4),
    "planning": {
        "alpha": alpha, "power": power,
        "rows_needed_to_detect_improvement_mw": {str(x): n_needed(x) for x in (0.05, 0.1, 0.2, 0.5)},
        "minimum_detectable_improvement_with_1000_rows_mw": round(float(z * sd / np.sqrt(1000)), 4),
        "minimum_detectable_improvement_with_n_test_rows_mw": round(float(z * sd / np.sqrt(len(d))), 4),
    },
}
Path(ROOT / "experiments" / "significance_and_power.json").write_text(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
