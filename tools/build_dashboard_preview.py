"""
Compute the seven KPIs with pandas (same definitions as dax/measures.dax) and render
a dashboard preview. This is a Python rendering of the Power BI report design, not a .pbix.

    python tools/build_dashboard_preview.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

ROOT = Path(__file__).resolve().parents[1] / "04-power-bi"
D = ROOT / "data"; OUT = ROOT / "dashboard"; OUT.mkdir(exist_ok=True)
INK, TEAL, AMBER, RED, GREY, BG = "#0B2545", "#13A89E", "#F2A541", "#D1495B", "#8D99AE", "#F4F6FA"

doc = pd.read_csv(D / "FactDocument.csv", parse_dates=["ReceivedDate", "RoutedDateTime", "ResolvedDate"])
req = pd.read_csv(D / "FactRequisition.csv", parse_dates=["CreatedDate", "ApprovedDate"])
dept = pd.read_csv(D / "DimDepartment.csv")
dtype = pd.read_csv(D / "DimDocType.csv")
asof = pd.read_csv(D / "DimDate.csv", parse_dates=["Date"]).Date.max()

# ---- calculated columns (mirror the DAX)
req["ApprovalDays"] = (req.ApprovedDate - req.CreatedDate).dt.days
doc = doc.merge(dtype[["DocTypeCode", "Priority"]], on="DocTypeCode")
doc["IsException"] = doc.ExceptionReason.notna().astype(int)
doc["HoursToRoute"] = (doc.RoutedDateTime - doc.ReceivedDate).dt.total_seconds() / 3600
doc["SLAHours"] = np.where(doc.Priority == "Y", 24, 48)
doc["MeetsScanStd"] = ((doc.DPI >= 300) & (doc.QualityScore >= 70)).astype(int)
doc["Month"] = doc.ReceivedDate.dt.to_period("M").astype(str)
req["Month"] = req.CreatedDate.dt.to_period("M").astype(str)

def kpis(d, r):
    routed = d[d.RoutedDateTime.notna()]
    scans = d[d.Channel == "Scanner"]
    openi = d[d.Status.isin(["Open", "Quarantined"])]
    return {
        "KPI-01 Avg approval days": r[r.Status == "Approved"].ApprovalDays.mean(),
        "KPI-02 First-pass yield %": 100 * (1 - d.IsException.mean()),
        "KPI-03 Open items > 2 days": int(((asof - openi.ReceivedDate).dt.days > 2).sum()),
        "KPI-04 Rework rate %": 100 * (d.Status == "Reworked").mean(),
        "KPI-05 SLA compliance %": 100 * (routed.HoursToRoute <= routed.SLAHours).mean(),
        "KPI-06 Avg hours to route": routed.HoursToRoute.mean(),
        "KPI-07 Scan quality pass %": 100 * scans.MeetsScanStd.mean(),
    }

k_all = kpis(doc, req)
pd.Series(k_all, name="value").round(2).to_csv(OUT / "kpi-values.csv", header=True)
print(pd.Series(k_all).round(2).to_string())

plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False, "axes.spines.right": False})

def card(ax, title, value, sub, color=INK):
    ax.set_facecolor("white"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, fc="white", ec="#e1e6ee"))
    ax.add_patch(plt.Rectangle((0, 0), 0.025, 1, transform=ax.transAxes, fc=color, ec="none"))
    ax.text(0.08, 0.78, title, transform=ax.transAxes, fontsize=9, color=GREY, va="center")
    ax.text(0.08, 0.42, value, transform=ax.transAxes, fontsize=21, color=INK, fontweight="bold", va="center")
    ax.text(0.08, 0.13, sub, transform=ax.transAxes, fontsize=8, color=GREY, va="center")

# ============ Page 1: Executive overview ============
fig = plt.figure(figsize=(15, 8.4), facecolor=BG)
gs = GridSpec(3, 4, figure=fig, height_ratios=[0.9, 2.6, 2.6], hspace=0.45, wspace=0.28, left=0.1, right=0.97, top=0.88, bottom=0.07)
fig.text(0.1, 0.945, "HR Hiring & Document Processing: Executive Overview", fontsize=17, fontweight="bold", color=INK)
fig.text(0.1, 0.915, f"Project Meridian · SYNTHETIC SAMPLE DATA · Jan–Nov 2026 · data as of {asof:%d %b %Y}", fontsize=9, color=GREY)

m = doc.groupby("Month")
fpy_m = 100 * (1 - m.IsException.mean())
req_m = req[req.Status == "Approved"].groupby("Month").ApprovalDays.mean()
first, last = fpy_m.iloc[0], fpy_m.iloc[-1]
card(fig.add_subplot(gs[0, 0]), "Avg approval time (days)", f"{k_all['KPI-01 Avg approval days']:.1f}", f"{req_m.iloc[0]:.1f} in Jan → {req_m.iloc[-1]:.1f} in Nov", TEAL)
card(fig.add_subplot(gs[0, 1]), "First-pass yield", f"{k_all['KPI-02 First-pass yield %']:.1f}%", f"{first:.0f}% in Jan → {last:.0f}% in Nov", TEAL)
card(fig.add_subplot(gs[0, 2]), "SLA compliance", f"{k_all['KPI-05 SLA compliance %']:.1f}%", f"avg {k_all['KPI-06 Avg hours to route']:.1f} h to route", AMBER)
card(fig.add_subplot(gs[0, 3]), "Open items > 2 days", f"{k_all['KPI-03 Open items > 2 days']}", "open + quarantined, as of data date", RED)

ax = fig.add_subplot(gs[1, :2]); ax.set_facecolor("white")
ax.plot(fpy_m.index.str[5:], fpy_m.values, color=TEAL, marker="o", lw=2.4)
ax.axhline(90, color=AMBER, ls="--", lw=1.2); ax.text(0, 90.6, "target 90%", color=AMBER, fontsize=8)
ax.set_title("First-pass yield by month (%)", loc="left", fontsize=11, fontweight="bold", color=INK)
ax.set_ylim(70, 100); ax.grid(axis="y", color="#eef1f6")

ax = fig.add_subplot(gs[1, 2:]); ax.set_facecolor("white")
ax.bar(req_m.index.str[5:], req_m.values, color=INK, width=.6)
ax.set_title("Average requisition approval days by month", loc="left", fontsize=11, fontweight="bold", color=INK)
ax.grid(axis="y", color="#eef1f6"); ax.set_axisbelow(True)

ax = fig.add_subplot(gs[2, :2]); ax.set_facecolor("white")
rd = req[req.Status == "Approved"].merge(dept, on="DeptID").groupby("Department").ApprovalDays.mean().sort_values()
rd.index = rd.index.str.replace("Information Technology", "IT").str.replace("Community Services", "Community Svcs")
ax.barh(rd.index, rd.values, color=TEAL)
for i, v in enumerate(rd.values): ax.text(v + .1, i, f"{v:.1f}", va="center", fontsize=8, color=INK)
ax.set_title("Approval days by department", loc="left", fontsize=11, fontweight="bold", color=INK)

ax = fig.add_subplot(gs[2, 2:]); ax.set_facecolor("white")
vol = doc.groupby("Month").size()
ax.fill_between(range(len(vol)), vol.values, color="#cfeeea"); ax.plot(range(len(vol)), vol.values, color=TEAL, lw=2)
ax.set_xticks(range(len(vol))); ax.set_xticklabels(vol.index.str[5:])
ax.set_ylim(0, vol.max() * 1.25)
ax.set_title("Documents received per month", loc="left", fontsize=11, fontweight="bold", color=INK)
ax.grid(axis="y", color="#eef1f6")
fig.savefig(OUT / "page1-executive-overview.png", dpi=130, facecolor=BG); plt.close(fig)

# ============ Page 2: Operations ============
fig = plt.figure(figsize=(15, 8.4), facecolor=BG)
gs = GridSpec(2, 3, figure=fig, hspace=0.42, wspace=0.28, left=0.05, right=0.97, top=0.86, bottom=0.08)
fig.text(0.05, 0.945, "Document Processing: Operations View", fontsize=17, fontweight="bold", color=INK)
fig.text(0.05, 0.915, f"Project Meridian · SYNTHETIC SAMPLE DATA · data as of {asof:%d %b %Y}", fontsize=9, color=GREY)

# Pareto of exception reasons
ax = fig.add_subplot(gs[0, 0]); ax.set_facecolor("white")
ex = doc[doc.IsException == 1].ExceptionReason.value_counts()
cum = 100 * ex.cumsum() / ex.sum()
ax.bar(range(len(ex)), ex.values, color=INK, width=.6)
ax2 = ax.twinx(); ax2.plot(range(len(ex)), cum.values, color=AMBER, marker="o"); ax2.set_ylim(0, 105); ax2.spines["right"].set_visible(True)
ax.set_xticks(range(len(ex))); ax.set_xticklabels([r.replace("_", "\n") for r in ex.index], fontsize=7)
ax.set_title("Exceptions by reason (Pareto)", loc="left", fontsize=11, fontweight="bold", color=INK)

# Ageing of open items by queue
ax = fig.add_subplot(gs[0, 1:]); ax.set_facecolor("white")
op = doc[doc.Status.isin(["Open", "Quarantined"])].copy()
op["Age"] = (asof - op.ReceivedDate).dt.days
op["Band"] = pd.cut(op.Age, [-1, 1, 3, 10_000], labels=["0-1 days", "2-3 days", "4+ days"])
piv = op.pivot_table(index="Queue", columns="Band", values="DocumentID", aggfunc="count", fill_value=0, observed=False)
bottom = np.zeros(len(piv))
for band, col in zip(piv.columns, [TEAL, AMBER, RED]):
    ax.bar(piv.index, piv[band].values, bottom=bottom, label=str(band), color=col, width=.6); bottom += piv[band].values
ax.legend(frameon=False, fontsize=8, ncol=3); ax.set_title("Open items by queue and age band", loc="left", fontsize=11, fontweight="bold", color=INK)
ax.tick_params(axis="x", labelsize=8)

# FPY by channel
ax = fig.add_subplot(gs[1, 0]); ax.set_facecolor("white")
ch = 100 * (1 - doc.groupby("Channel").IsException.mean())
ax.bar(ch.index, ch.values, color=[TEAL, AMBER, INK], width=.55); ax.set_ylim(60, 100)
for i, v in enumerate(ch.values): ax.text(i, v + .6, f"{v:.1f}%", ha="center", fontsize=9, color=INK)
ax.set_title("First-pass yield by channel", loc="left", fontsize=11, fontweight="bold", color=INK)

# Hours to route by queue
ax = fig.add_subplot(gs[1, 1]); ax.set_facecolor("white")
hq = doc.groupby("Queue").HoursToRoute.mean().sort_values()
ax.barh(hq.index, hq.values, color=TEAL)
for i, v in enumerate(hq.values): ax.text(v + .2, i, f"{v:.1f} h", va="center", fontsize=8, color=INK)
ax.set_title("Average hours to route by queue", loc="left", fontsize=11, fontweight="bold", color=INK)

# Scan quality score distribution
ax = fig.add_subplot(gs[1, 2]); ax.set_facecolor("white")
ax.hist(doc[doc.Channel == "Scanner"].QualityScore, bins=np.arange(50, 103, 2), color=TEAL)
ax.axvline(70, color=RED, ls="--"); ax.text(71, ax.get_ylim()[1] * .9, "threshold 70", color=RED, fontsize=8)
ax.set_title("Scan quality score (scanner channel)", loc="left", fontsize=11, fontweight="bold", color=INK)
fig.savefig(OUT / "page2-operations.png", dpi=130, facecolor=BG); plt.close(fig)
print("dashboard preview written")
