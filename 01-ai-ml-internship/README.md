# 01 · AI/ML Internship — VVDN Technologies

**Role:** AI/ML Intern · **Team:** AI/ML · **Period:** 01 Nov 2023 – 31 Dec 2023
**Project:** *Analysis on Efficient Energy Integration* — predicting electrical output of a Combined Cycle Power Plant (CCPP)

> Official documents: [internship letter](certificates/VVDN_Internship_Letter_Ritik.pdf) · [full internship report (PDF)](reports/Internship_report.pdf)

## Problem

Combined cycle plants pair gas and steam turbines to squeeze more energy out of the same fuel. Plant output (PE, MW) depends on ambient conditions, so a reliable predictive model helps operators plan load and spot underperformance. The goal: compare five regression approaches and pick the most reliable one by determination coefficient (R²).

## Data

9,568 hourly records from a CCPP operating at full load ([`data/Data.csv`](data/Data.csv)).

| Column | Meaning | Unit |
|---|---|---|
| `AT` | Ambient temperature | °C |
| `V` | Exhaust vacuum | cm Hg |
| `AP` | Ambient pressure | millibar |
| `RH` | Relative humidity | % |
| `PE` | Net electrical energy output (**target**) | MW |

## Results (re-run and verified)

Same protocol as the report: 80/20 train/test split, `random_state=0`. I added 5-fold cross-validation, MAE and RMSE so the ranking does not rest on a single split.

| Rank | Model | Test R² | MAE (MW) | RMSE (MW) | 5-fold CV R² |
|---|---|---|---|---|---|
| 1 | Random Forest (100 trees) *— extension* | **96.50%** | 2.35 | 3.20 | 96.12% ± 0.31 |
| 2 | **Random Forest (10 trees) — report model** | **96.14%** | 2.45 | 3.36 | 95.72% ± 0.26 |
| 3 | Polynomial regression (degree 4) | 94.43% | 3.19 | 4.04 | 93.98% ± 0.35 |
| 4 | Support Vector Regression (RBF) | 94.30% | 3.14 | 4.08 | 94.01% ± 0.29 |
| 5 | Multiple Linear Regression | 93.25% | 3.57 | 4.44 | 92.86% ± 0.30 |
| 6 | Decision Tree | 92.10% | 3.16 | 4.81 | 92.66% ± 0.32 |

![Model comparison](figures/03_model_comparison.png)

**Reading the results**

- Random forest wins on every metric: it captures the non-linear interaction between ambient conditions and output that linear models miss.
- **Ambient temperature drives ~91% of the forest's feature importance**; exhaust vacuum adds ~6%. Pressure and humidity matter little ([figure](figures/05_feature_importance.png)).
- The internship report states 96.16% for the 10-tree forest. Re-running on current scikit-learn gives 96.14%, a 0.02-point difference consistent with library-version changes in tree-building; the conclusion is unchanged.

| Correlation | Actual vs predicted |
|---|---|
| ![Correlation heatmap](figures/01_correlation_heatmap.png) | ![Actual vs predicted](figures/04_actual_vs_predicted.png) |

## Reproduce

```bash
pip install -r requirements.txt
python src/run_models.py        # writes results/ and figures/
```

| Path | Purpose |
|---|---|
| [`src/run_models.py`](src/run_models.py) | Clean, reproducible comparison of all models (metrics + figures) |
| [`src/combined_cycle_power_plant_random_forest_reg.py`](src/combined_cycle_power_plant_random_forest_reg.py) | Original exploratory script from the internship |
| [`results/`](results) | Metrics as CSV/JSON |
| [`figures/`](figures) | Generated plots |

## Notes and credits

- Dataset: Tüfekci, P. (2014), *Prediction of full load electrical power output of a base load operated combined cycle power plant using machine learning methods*, Int. J. Electrical Power & Energy Systems 60, 126–140 (UCI Machine Learning Repository).
- The original exploratory script was adapted from a public Colab notebook (see its header).
- Known quirk in the original script: its plotting loop lists `AP` twice and omits `RH`; `run_models.py` covers all four features.

## What this internship shows

Supervised-learning workflow end to end (EDA → modelling → evaluation), disciplined model comparison, and communicating a technical result in a formal report. The analytical habits here — define the metric, test the claim, document the gaps — carry directly into the [business-analysis work](../02-business-analysis/README.md).
