"""
Data-quality checks for CCPP sensor data.

Checks: schema, missing values, duplicates, physically plausible ranges, IQR outliers,
and distribution drift (Population Stability Index + Kolmogorov-Smirnov) between a reference
dataset and a new batch. Returns a structured report so checks can gate a pipeline.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import pandas as pd
from scipy import stats

from . import FEATURES, TARGET

# Plausible physical ranges for this plant's sensors (wider than the observed data, so a
# violation signals a sensor fault or unit error, not ordinary variation).
PLAUSIBLE_RANGES = {
    "AT": (-10.0, 45.0),     # ambient temperature, deg C
    "V": (20.0, 90.0),       # exhaust vacuum, cm Hg
    "AP": (980.0, 1050.0),   # ambient pressure, millibar
    "RH": (10.0, 105.0),     # relative humidity, % (hard limit allows for sensor tolerance)
    "PE": (400.0, 520.0),    # net electrical output, MW
}


@dataclass
class QualityReport:
    n_rows: int
    issues: list = field(default_factory=list)
    stats: dict = field(default_factory=dict)

    @property
    def passed(self) -> bool:
        return not any(i["severity"] == "error" for i in self.issues)

    def add(self, severity: str, check: str, detail: str, count: int = 0) -> None:
        self.issues.append({"severity": severity, "check": check, "detail": detail, "count": int(count)})

    def to_dict(self) -> dict:
        return {"n_rows": self.n_rows, "passed": self.passed, "issues": self.issues, "stats": self.stats}


def check_dataframe(df: pd.DataFrame, require_target: bool = True) -> QualityReport:
    cols = FEATURES + ([TARGET] if require_target else [])
    rep = QualityReport(n_rows=len(df))

    missing_cols = [c for c in cols if c not in df.columns]
    if missing_cols:
        rep.add("error", "schema", f"missing columns: {missing_cols}")
        return rep

    for c in cols:
        if not pd.api.types.is_numeric_dtype(df[c]):
            rep.add("error", "dtype", f"{c} is not numeric ({df[c].dtype})")
    if not rep.passed:
        return rep

    n_missing = int(df[cols].isna().sum().sum())
    if n_missing:
        rep.add("error", "missing", "null values present", n_missing)

    n_dup = int(df.duplicated(subset=cols).sum())
    if n_dup:
        rep.add("warning", "duplicates", "fully duplicated rows (identical sensor readings)", n_dup)

    for c in cols:
        lo, hi = PLAUSIBLE_RANGES[c]
        bad = int(((df[c] < lo) | (df[c] > hi)).sum())
        if bad:
            rep.add("error", "range", f"{c} outside plausible range [{lo}, {hi}]", bad)

    if "RH" in cols:
        n_over = int((df["RH"] > 100.0).sum())
        if n_over:
            rep.add("warning", "physical_bound", "RH above 100% (hygrometer tolerance artifact; kept, flagged)", n_over)

    for c in cols:
        q1, q3 = df[c].quantile([0.25, 0.75])
        iqr = q3 - q1
        n_out = int(((df[c] < q1 - 3 * iqr) | (df[c] > q3 + 3 * iqr)).sum())
        if n_out:
            rep.add("warning", "outliers", f"{c} beyond 3xIQR fences", n_out)

    rep.stats = {c: {"min": float(df[c].min()), "max": float(df[c].max()),
                     "mean": float(df[c].mean()), "std": float(df[c].std())} for c in cols}
    return rep


def population_stability_index(reference: pd.Series, new: pd.Series, bins: int = 10) -> float:
    """PSI with quantile bins from the reference. Rule of thumb: <0.1 stable, 0.1-0.25 moderate, >0.25 major."""
    edges = np.unique(np.quantile(reference, np.linspace(0, 1, bins + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    ref_p = np.histogram(reference, edges)[0] / len(reference)
    new_p = np.histogram(new, edges)[0] / len(new)
    ref_p, new_p = np.clip(ref_p, 1e-6, None), np.clip(new_p, 1e-6, None)
    return float(np.sum((new_p - ref_p) * np.log(new_p / ref_p)))


def drift_report(reference: pd.DataFrame, new: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for c in FEATURES:
        psi = population_stability_index(reference[c], new[c])
        ks = stats.ks_2samp(reference[c], new[c])
        status = "major" if psi > 0.25 else "moderate" if psi > 0.1 else "stable"
        rows.append({"feature": c, "psi": round(psi, 4), "ks_stat": round(float(ks.statistic), 4),
                     "ks_pvalue": float(ks.pvalue), "status": status})
    return pd.DataFrame(rows)
