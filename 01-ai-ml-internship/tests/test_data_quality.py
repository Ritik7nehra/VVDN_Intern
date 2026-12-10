import numpy as np
import pandas as pd
import pytest

from ccpp_ml import DATA_PATH
from ccpp_ml.data_quality import check_dataframe, drift_report, population_stability_index


@pytest.fixture(scope="module")
def df():
    return pd.read_csv(DATA_PATH)


def test_real_data_passes_gate(df):
    rep = check_dataframe(df)
    assert rep.passed and rep.n_rows == 9568


def test_real_data_findings_are_documented(df):
    checks = {i["check"] for i in check_dataframe(df).issues}
    assert {"duplicates", "physical_bound"} <= checks  # known: 41 duplicate rows, 55 RH readings above 100%


def test_missing_values_fail(df):
    bad = df.copy(); bad.loc[0, "AT"] = np.nan
    rep = check_dataframe(bad)
    assert not rep.passed and any(i["check"] == "missing" for i in rep.issues)


def test_out_of_range_fails(df):
    bad = df.copy(); bad.loc[0, "AP"] = 500
    assert not check_dataframe(bad).passed


def test_missing_column_fails(df):
    assert not check_dataframe(df.drop(columns=["RH"])).passed


def test_psi_zero_for_identical_and_large_for_shift(df):
    assert population_stability_index(df["AT"], df["AT"]) < 1e-6
    assert population_stability_index(df["AT"], df["AT"] + 6) > 0.25


def test_drift_report_flags_only_shifted_feature(df):
    shifted = df.copy(); shifted["AT"] += 6
    r = drift_report(df, shifted).set_index("feature")
    assert r.loc["AT", "status"] == "major" and (r.drop("AT")["status"] == "stable").all()
