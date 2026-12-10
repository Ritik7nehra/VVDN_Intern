# 04 · Power BI: Reports, Dashboards and Data Visualisation

> **Synthetic sample.** All data is randomly generated (fixed seed) for the fictional *Project Meridian*. It demonstrates design, modelling and measure-writing skill; it is not real operational data. The images are a **Python rendering of the report design**, not a Power BI screenshot, and no `.pbix` file is included.

## What this package contains
| Item | Path | Purpose |
|---|---|---|
| Report design | [Executive overview](dashboard/page1-executive-overview.png) · [Operations view](dashboard/page2-operations.png) | Two-page report answering the questions leaders and queue owners ask |
| Data model | [`model/data-model.md`](model/data-model.md) | Star schema, relationships, RLS design |
| Measures | [`dax/measures.dax`](dax/measures.dax) | 17 DAX measures + calculated-column definitions for the 7 KPIs |
| Data prep | [`powerquery/load-and-shape.m`](powerquery/load-and-shape.m) | Power Query (M) load, typing and quality rules |
| Data | [`data/`](data) | Synthetic CSVs: 4,200 documents, 320 requisitions, 3 dimensions |
| Reproducibility | [`../tools/generate_synthetic_data.py`](../tools/generate_synthetic_data.py), [`../tools/build_dashboard_preview.py`](../tools/build_dashboard_preview.py) | Regenerate data and previews |

## Page 1: Executive overview
![Executive overview](dashboard/page1-executive-overview.png)

## Page 2: Operations view
![Operations view](dashboard/page2-operations.png)

## KPI definitions and sample values
Values are computed in pandas from the synthetic data using the same definitions as the DAX; they are saved in [`dashboard/kpi-values.csv`](dashboard/kpi-values.csv).

| KPI | Definition | Sample value |
|---|---|---|
| KPI-01 Approval cycle time | Average days from submission to final approval (approved requisitions) | 9.05 days |
| KPI-02 First-pass yield | Documents with no exception / documents received | 86.1% |
| KPI-03 Open items > 2 days | Open + quarantined items older than 2 days at data date | 38 |
| KPI-04 Rework rate | Reworked documents / documents received | 13.8% |
| KPI-05 SLA compliance | Routed within SLA (24 h priority, 48 h standard) / routed | 97.4% |
| KPI-06 Time to route | Average hours from receipt to routing | 16.2 h |
| KPI-07 Scan quality pass rate | Scanner documents ≥ 300 DPI and quality ≥ 70 / scanner documents | 92.9% |

## Design choices (why the report looks like this)
- **One question per visual.** Each chart answers a single question a named user asks (e.g. *which exception reason should we fix first?* → Pareto).
- **Cards on top, trend below, detail last**, so a leader gets the answer in five seconds and an analyst can keep going.
- **Targets drawn on the chart** (90% first-pass-yield line) so status needs no interpretation.
- **Colour has meaning**: teal = on track, amber = watch, red = act; never decorative.
- **No personal data.** The model carries counts, reason codes and queue names only (BR-05); production adds row-level security by department (see data model).

## Using it in Power BI Desktop
1. Set a `DataFolder` parameter, then paste the queries from `powerquery/load-and-shape.m`.
2. Create the relationships in `model/data-model.md`.
3. Add the calculated columns and measures from `dax/measures.dax`.
4. Rebuild the visuals using the page layouts above. Use *Data As Of* (not `TODAY()`) for ageing so the sample is reproducible.

> **Status:** the DAX and M code have not been loaded into Power BI Desktop in this repository's build environment; KPI definitions were cross-checked by recomputing them in pandas. Validate measures against the sample values above when you first import.
