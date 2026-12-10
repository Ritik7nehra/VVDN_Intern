"""
Generate the SYNTHETIC dataset behind the Power BI sample (Project Meridian).
All values are random with a fixed seed; nothing is real.

    python tools/generate_synthetic_data.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
from case_data import DEPARTMENTS, DOCTYPES

OUT = Path(__file__).resolve().parents[1] / "04-power-bi" / "data"
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(42)

START, END = pd.Timestamp("2026-01-01"), pd.Timestamp("2026-11-30")
dates = pd.date_range(START, END, freq="D")

# ---- Dimensions
dim_date = pd.DataFrame({"Date": dates})
dim_date["Year"] = dim_date.Date.dt.year
dim_date["MonthNum"] = dim_date.Date.dt.month
dim_date["Month"] = dim_date.Date.dt.strftime("%b")
dim_date["YearMonth"] = dim_date.Date.dt.strftime("%Y-%m")
dim_date["IsBusinessDay"] = (dim_date.Date.dt.weekday < 5).astype(int)
dim_date.to_csv(OUT / "DimDate.csv", index=False)

dim_dept = pd.DataFrame({"DeptID": range(1, len(DEPARTMENTS) + 1), "Department": DEPARTMENTS})
dim_dept.to_csv(OUT / "DimDepartment.csv", index=False)

dim_doc = pd.DataFrame(DOCTYPES, columns=["DocTypeCode", "DocTypeName", "Restricted", "RetentionClass", "TargetQueue", "Priority"])
dim_doc["Restricted"] = dim_doc["Restricted"].map({True: "Y", False: "N"})
dim_doc["Priority"] = dim_doc["Priority"].map({True: "Y", False: "N"})
dim_doc.to_csv(OUT / "DimDocType.csv", index=False)

# Progress factor: 0 at start of year (manual-ish), 1 by autumn (new process settled) so the sample tells a story.
def progress(d):
    delta = pd.Series(pd.to_datetime(d)) - START
    return np.clip(delta.dt.days.values / 240, 0, 1)

# ---- Requisitions
n_req = 320
created = START + pd.to_timedelta(rng.integers(0, (END - START).days - 20, n_req), unit="D")
prog = progress(created)
budget = rng.choice([32000, 45000, 60000, 85000, 120000, 160000, 210000], n_req, p=[.18, .22, .2, .15, .12, .08, .05])
levels = np.where(budget <= 50000, 2, np.where(budget <= 150000, 3, 4))
base_days = levels * rng.gamma(2.2, 1.35, n_req)
days = np.maximum(1, np.round(base_days * (1.5 - 0.55 * prog) + rng.normal(0, 0.6, n_req))).astype(int)
status = rng.choice(["Approved", "Rejected", "Returned", "Pending"], n_req, p=[.8, .06, .06, .08])
approved = created + pd.to_timedelta(days, unit="D")
approved = pd.Series(approved).where(pd.Series(status == "Approved"), pd.NaT)
approved = approved.where(approved <= END, pd.NaT)
status = np.where(approved.isna() & (status == "Approved"), "Pending", status)
fact_req = pd.DataFrame({
    "RequisitionID": [f"REQ-{2600 + i}" for i in range(n_req)],
    "DeptID": rng.integers(1, len(DEPARTMENTS) + 1, n_req),
    "CreatedDate": created.normalize(),
    "ApprovedDate": pd.to_datetime(approved).dt.normalize(),
    "Status": status,
    "BudgetAmount": budget,
    "ApprovalLevels": levels,
})
fact_req.sort_values("CreatedDate").to_csv(OUT / "FactRequisition.csv", index=False)

# ---- Documents
n_doc = 4200
recv = START + pd.to_timedelta(rng.integers(0, (END - START).days, n_doc), unit="D")
recv = pd.Series(recv).dt.normalize()
prog_d = progress(recv)
codes = rng.choice(dim_doc.DocTypeCode, n_doc, p=[.05, .08, .05, .12, .12, .13, .04, .06, .12, .1, .06, .07])
channel = rng.choice(["Scanner", "Email", "Web upload"], n_doc, p=[.62, .25, .13])
low_dpi = rng.random(n_doc) < np.where(channel == "Scanner", 0.07, 0.12) * (1.3 - 0.9 * prog_d)
dpi = np.where(low_dpi, rng.choice([150, 200], n_doc), rng.choice([300, 400, 600], n_doc, p=[.5, .3, .2]))
# Quality improves with scanner-settings guidance and training
quality = np.clip(rng.normal(81 + 7 * prog_d, 8), 20, 100).round(0)
size_mb = np.round(rng.gamma(2.0, 1.4, n_doc), 2)

reason = np.array([""] * n_doc, dtype=object)
low_q = (dpi < 300) | (quality < 70)
reason[low_q] = "LOW_QUALITY"
r = rng.random(n_doc)
reason[(reason == "") & (r < 0.03 * (1.2 - 0.6 * prog_d))] = "MISSING_METADATA"
r = rng.random(n_doc)
reason[(reason == "") & (r < 0.02)] = "UNKNOWN_EMPLOYEE"
r = rng.random(n_doc)
reason[(reason == "") & (r < 0.018)] = "POSSIBLE_DUPLICATE"
r = rng.random(n_doc)
reason[(reason == "") & (r < 0.006)] = "FILE_TOO_LARGE"
exception = reason != ""

queue = dim_doc.set_index("DocTypeCode").loc[codes, "TargetQueue"].values
priority = dim_doc.set_index("DocTypeCode").loc[codes, "Priority"].values
route_hours = np.where(priority == "Y", rng.gamma(2, 3.5, n_doc), rng.gamma(2.2, 8, n_doc)) * (1.3 - 0.5 * prog_d)
route_hours = np.round(route_hours, 1)
routed = pd.Series(recv) + pd.to_timedelta(route_hours, unit="h")
routed = routed.where(~exception, pd.NaT)
resub = exception & ((rng.random(n_doc) < 0.88) | (recv < END - pd.Timedelta(days=14)).values)
rework_days = np.maximum(1, np.round(rng.gamma(2, 1.2, n_doc)))
resolved = pd.Series(recv) + pd.to_timedelta(rework_days, unit="D")
resolved = resolved.where(resub, pd.NaT)
# Open (unprocessed) items near the end of the window drive the ageing view
open_flag = (pd.Series(recv) > END - pd.Timedelta(days=9)).values & (rng.random(n_doc) < 0.55) & (~exception)
routed = routed.where(~open_flag, pd.NaT)
doc_status = np.where(exception & ~resub, "Quarantined",
              np.where(exception & resub, "Reworked",
              np.where(open_flag, "Open", "Routed")))

fact_doc = pd.DataFrame({
    "DocumentID": [f"DOC-{100000 + i}" for i in range(n_doc)],
    "ReceivedDate": recv,
    "DocTypeCode": codes,
    "Channel": channel,
    "DPI": dpi,
    "QualityScore": quality.astype(int),
    "FileSizeMB": size_mb,
    "ExceptionReason": reason,
    "RoutedDateTime": routed.dt.round("min"),
    "ResolvedDate": resolved.dt.normalize(),
    "Queue": queue,
    "Status": doc_status,
})
fact_doc.sort_values("ReceivedDate").to_csv(OUT / "FactDocument.csv", index=False)
print("requisitions:", len(fact_req), "documents:", len(fact_doc))
