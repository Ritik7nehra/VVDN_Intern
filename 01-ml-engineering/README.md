# 01 · Workstream A: Machine Learning and Data — VVDN Technologies

**Role:** Machine Learning and Deep Learning Intern · **Period:** 01 Nov 2023 – 31 Dec 2023
**Project:** *Analysis on Efficient Energy Integration* — predicting electrical output of a Combined Cycle Power Plant (CCPP)

This folder is the machine-learning workstream of one internship. The business-analysis, reporting and delivery workstream of the same internship is in [`02-business-analysis`](../02-business-analysis/README.md) and folders 03–07; the [root README](../README.md) shows both together.

> Official documents: [internship letter](certificates/VVDN_Internship_Letter_Ritik.pdf) · [full internship report (PDF)](reports/Internship_report.pdf)

## What I did during the internship
- **Gathered requirements from stakeholders** and **worked with global teams** on energy projects, turning business questions into modelling tasks.
- **Labelled data to create ground-truth datasets** for energy projects.
- **Preprocessed and analysed** a 9,568-record plant dataset (distributions, box and violin plots, correlations) to check quality and prepare it for modelling.
- **Developed and tuned five regression models**, namely multiple linear, polynomial, support vector, decision tree and random forest, to predict plant output from temperature, pressure, humidity and exhaust vacuum, using Python and scikit-learn.
- **Evaluated with R²: the random forest was best at 96.16%**, and documented the method and findings in a formal report.

---

## Beyond the internship: ML-engineering extensions
The internship covered modelling. To show the rest of the ML lifecycle I extended this same project **after** the internship, using agentic coding tools (Claude Code) to build, test and verify each piece. These extensions are portfolio work, not internship deliverables. Status is stated plainly so nothing is overclaimed.

| Role requirement | Evidence in this folder | Status |
|---|---|---|
| Develop and optimise ML models | [`train.py`](src/ccpp_ml/train.py): 7 model families, randomised search with 5-fold CV, champion chosen on CV (not on test). Tuned gradient boosting reaches **96.97% R²**, MAE 2.19 MW | Run, results below |
| Preprocess data and ensure quality | [`data_quality.py`](src/ccpp_ml/data_quality.py): schema, range, duplicate, outlier and drift (PSI/KS) checks as a pipeline gate | Run and tested; found 41 duplicate rows and 55 RH readings above 100% |
| Run experiments and ML tests | Run log with data hash and git commit ([`experiments/`](experiments)); paired bootstrap significance; **16 pytest tests** | Run; tests pass |
| Model deployment with senior engineers | [`serving/`](serving): FastAPI with input validation, out-of-range flag, health/metadata endpoints; non-root [Dockerfile](serving/Dockerfile) | API tested; **Docker image not built** here (no daemon), build-layout verified in a scratch folder |
| ML frameworks (scikit-learn, PyTorch/TensorFlow) | scikit-learn throughout; [`neural/torch_mlp.py`](neural/torch_mlp.py) | scikit-learn run; **PyTorch script written but not executed** (could not be installed); TensorFlow not used |
| SQL and large-scale data tools | [`sql/`](sql): window functions, CTEs, QA and model-monitoring queries on SQLite with BigQuery equivalents noted | Run on SQLite; **BigQuery and Spark not used** |
| LLM and agentic systems exposure | [`llm-eval/`](llm-eval): retrieval pipeline, grounded-prompt design, evaluation harness with recall@k, MRR, groundedness | Run on an extractive baseline; **no LLM calls, no fine-tuning** |
| Experiment design, A/B testing, offline vs online | [`docs/experiment-design-and-ab-testing.md`](docs/experiment-design-and-ab-testing.md): shadow/switchback design, power analysis from real error variance | Analysis run; **no live A/B test performed** |
| Ground-truth labelling | [`data-labeling/`](data-labeling): guidelines, 3-annotator QA with Cohen's and Fleiss' kappa, adjudication | Method demonstrated with **simulated annotators** |
| Responsible documentation | [Model card](docs/model-card.md) with limitations and monitoring plan | Written from verified numbers |
| Recommenders, NLP or sequential/behavioural models | Not in this repo | **Not covered** |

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

**Quality gate findings:** passes with two documented warnings: 41 exactly duplicated rows, and 55 humidity readings slightly above 100% (max 100.16%, consistent with hygrometer tolerance). Both were kept and flagged. See [`sql/example_output.md`](sql/example_output.md).

## Results

### 1. Internship protocol (re-run and verified)
Same as the report: 80/20 train/test split, `random_state=0`, plus 5-fold cross-validation, MAE and RMSE so the ranking does not rest on a single split. Produced by [`src/run_models.py`](src/run_models.py).

| Rank | Model | Test R² | MAE (MW) | RMSE (MW) | 5-fold CV R² |
|---|---|---|---|---|---|
| 1 | Random Forest (100 trees) *— extension* | **96.50%** | 2.35 | 3.20 | 96.12% ± 0.31 |
| 2 | **Random Forest (10 trees) — report model** | **96.14%** | 2.45 | 3.36 | 95.72% ± 0.26 |
| 3 | Polynomial regression (degree 4) | 94.43% | 3.19 | 4.04 | 93.98% ± 0.35 |
| 4 | Support Vector Regression (RBF) | 94.30% | 3.14 | 4.08 | 94.01% ± 0.29 |
| 5 | Multiple Linear Regression | 93.25% | 3.57 | 4.44 | 92.86% ± 0.30 |
| 6 | Decision Tree | 92.10% | 3.16 | 4.81 | 92.66% ± 0.32 |

![Model comparison](figures/03_model_comparison.png)

- Random forest wins on every metric: it captures the non-linear interaction between ambient conditions and output that linear models miss.
- The internship report states 96.16% for the 10-tree forest. Re-running on current scikit-learn gives 96.14%, a 0.02-point difference consistent with library-version changes in tree-building; the conclusion is unchanged.

### 2. Tuned models and leakage-safe selection (extension)
Preprocessing sits inside scikit-learn Pipelines; hyper-parameters are tuned on the **training split only** (20 random configurations × 5-fold CV); the **champion is chosen by CV score**, then scored once on the untouched test set. Produced by [`src/ccpp_ml/train.py`](src/ccpp_ml/train.py); every run is logged in [`experiments/runs.jsonl`](experiments/runs.jsonl).

| Model | Test R² | MAE (MW) | RMSE (MW) | CV R² (train split) |
|---|---|---|---|---|
| **Gradient boosting (tuned), champion** | **96.97%** | 2.19 | 2.98 | 96.43% |
| Random forest (tuned) | 96.74% | 2.27 | 3.09 | 96.15% |
| Gradient boosting (default) | 96.51% | 2.41 | 3.20 | 95.89% |
| Random forest (100 trees, default) | 96.50% | 2.35 | 3.20 | 95.84% |
| SVR (tuned) | 95.17% | 2.73 | 3.76 | 94.73% |
| Polynomial (degree 4) | 94.56% | 3.14 | 3.99 | 94.06% |
| MLP (scikit-learn) | 94.42% | 3.16 | 4.04 | 93.68% |
| SVR (default) | 94.30% | 3.14 | 4.08 | 93.83% |
| Multiple linear | 93.25% | 3.57 | 4.44 | 92.75% |
| Decision tree | 92.10% | 3.16 | 4.81 | 92.46% |

![Tuned comparison](figures/06_tuned_comparison.png)

**Is the improvement real?** On the same 1,914 held-out rows, the champion cuts mean absolute error versus the internship model by **0.26 MW (95% bootstrap CI 0.19–0.33, Wilcoxon p ≈ 3×10⁻⁹)** ([details](experiments/significance_and_power.json)). Ambient temperature dominates the predictions (permutation importance 1.36 vs 0.12 for exhaust vacuum) and errors are similar across temperature bands.

![Residual diagnostics](figures/07_residual_diagnostics.png)

Caveats: single plant, no time ordering in the file (so no drift or seasonality test), and heavy-tailed residuals (a few errors up to about 27 MW). See the [model card](docs/model-card.md).

## Reproduce
```bash
pip install -r requirements.txt
python src/run_models.py                      # internship-protocol comparison -> results/, figures/
cd src && python -m ccpp_ml.train && python -m ccpp_ml.report && cd ..   # tuned run (~4 min on 2 cores) + figures
python experiments/significance_and_power.py  # paired significance and sample-size planning
python sql/run_sql.py                         # SQL analyses
python data-labeling/label_qa.py              # labelling QA demo (simulated annotators)
python llm-eval/rag_eval.py                   # retrieval/LLM-eval harness
python -m pytest tests -q                     # 16 tests
```

## Folder map
| Path | Purpose |
|---|---|
| [`src/ccpp_ml/`](src/ccpp_ml) | Package: data quality, pipelines, tracking, training, reporting |
| [`src/run_models.py`](src/run_models.py) | Original-protocol comparison |
| [`src/combined_cycle_power_plant_random_forest_reg.py`](src/combined_cycle_power_plant_random_forest_reg.py) | Original exploratory script from the internship |
| [`tests/`](tests) | Unit and API tests |
| [`serving/`](serving) | FastAPI service and Dockerfile |
| [`sql/`](sql) · [`experiments/`](experiments) · [`docs/`](docs) | Analytics SQL · run logs and statistics · model card and experiment design |
| [`data-labeling/`](data-labeling) · [`llm-eval/`](llm-eval) · [`neural/`](neural) | Labelling QA · retrieval/LLM evaluation · PyTorch baseline |

## Notes and credits
- Dataset: Tüfekci, P. (2014), *Prediction of full load electrical power output of a base load operated combined cycle power plant using machine learning methods*, Int. J. Electrical Power & Energy Systems 60, 126–140 (UCI Machine Learning Repository).
- The original exploratory script was adapted from a public Colab notebook (see its header).
- Known quirk in the original script: its plotting loop lists `AP` twice and omits `RH`; `run_models.py` covers all four features.
- Trained model files are not committed (`models/*.joblib`); `train.py` regenerates them.
