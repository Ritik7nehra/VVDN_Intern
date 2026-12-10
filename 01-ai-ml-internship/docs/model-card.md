# Model Card: CCPP Power-Output Regressor

## Model details
- **Task:** predict net hourly electrical output (PE, MW) of a combined cycle power plant from four ambient and vacuum readings.
- **Champion:** histogram gradient boosting regressor (scikit-learn), tuned with randomised search; selected on 5-fold cross-validation over the training split.
- **Baseline from the internship:** random forest with 10 trees (R² 96.14% on re-run; 96.16% in the report).
- **Version:** 1.0.0. Training code: `src/ccpp_ml/train.py`. Every run is logged in `experiments/runs.jsonl` with data hash and code version.

## Intended use
Planning support for operators: estimate expected output under forecast ambient conditions and flag readings that deviate strongly from expectation. It is a decision aid, not a control system, and it should not be used for safety-critical actions.

## Out-of-scope use
Plants with different equipment, partial-load operation, or ambient conditions outside the training ranges. The API marks inputs outside the training range with `out_of_training_range`.

## Data
9,568 hourly full-load records (AT, V, AP, RH, PE). Data quality gate passes; two documented findings: 41 exactly duplicated rows and 55 humidity readings slightly above 100% (hygrometer tolerance), kept and flagged. Split: 80% train / 20% test, seed 0.

## Performance (held-out test set, 1,914 rows)
| Model | R² | MAE (MW) | RMSE (MW) | 5-fold CV R² |
|---|---|---|---|---|
| Gradient boosting (tuned), champion | 96.97% | 2.19 | 2.98 | 96.43% |
| Random forest (tuned) | 96.74% | 2.27 | 3.09 | 96.15% |
| Random forest, 100 trees | 96.50% | 2.35 | 3.20 | 95.84% |
| Random forest, 10 trees (internship) | 96.14% | 2.45 | 3.36 | n/a |
| Multiple linear regression | 93.25% | 3.57 | 4.44 | 92.75% |

The champion improves MAE over the internship model by 0.26 MW (95% bootstrap CI 0.19 to 0.33 MW, Wilcoxon p < 1e-8 on paired errors).

## Where the model is weaker
Mean absolute error is similar across temperature bands (2.0 to 2.4 MW) and bias is near zero. The largest individual errors (up to about 27 MW) occur on isolated readings that look normal on all four inputs, suggesting unobserved factors such as unit maintenance or sensor error. See `sql/example_output.md`.

## Drivers
Ambient temperature dominates. Permutation importance: AT 1.36, V 0.12, AP 0.02, RH 0.02 (drop in R² when shuffled). Temperature has a correlation of -0.95 with output.

## Limitations and risks
- Single plant and a limited time window; performance elsewhere is unknown.
- No time ordering in the file, so temporal drift and seasonality could not be evaluated.
- Residuals have heavier tails than a normal distribution (excess kurtosis 6.3); do not use the RMSE as a hard error bound.

## Monitoring plan
Track population stability (PSI) and KS statistics on the four inputs against the training data (`ccpp_ml.data_quality.drift_report`); alert at PSI above 0.1 and retrain review above 0.25. Track rolling MAE once actual output is observed.

## Ethical and operational notes
No personal data. Predictions should be reviewed by a plant engineer before operational use.
