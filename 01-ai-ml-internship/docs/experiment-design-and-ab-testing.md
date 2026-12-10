# Experiment Design: from Offline Metrics to Online Outcomes

## Offline evidence (done)
| Question | Method | Result |
|---|---|---|
| Does tuning beat the internship model? | Paired comparison of absolute errors on the same 1,914 held-out rows | Mean improvement 0.263 MW, 95% bootstrap CI [0.19, 0.33], Wilcoxon p ≈ 3e-9 |
| Is the ranking stable? | 5-fold CV on the training split, test set used once | Champion also ranks first by CV (96.43%) |
| Is there leakage? | Preprocessing inside scikit-learn Pipelines; tuning on training data only; champion chosen on CV, not on test | See `src/ccpp_ml/train.py` |

Reproduce: `python experiments/significance_and_power.py` (output in `significance_and_power.json`).

## Why offline R² is not the business outcome
R² and MAE say how close predictions are to history. The business outcome is what operators *do* with them: scheduling load, planning maintenance, or flagging under-performance. A model with a lower MAE helps only if (a) the error reduction matters at the decisions' tolerance, and (b) live data resembles the training data. So a rollout needs online checks.

## Proposed online evaluation
A power plant has one unit, so classic user-level A/B randomisation does not apply. Options, in order of preference:

1. **Shadow mode (paired):** run the new model alongside the current one on live readings, no operator impact. When actual output arrives, compare paired absolute errors. Same statistics as the offline test, on fresh data.
2. **Switchback test:** alternate which model's forecast is shown to operators by day or shift (randomised order, balanced across weekdays/weather). Compare a decision-level metric, for example the gap between planned and actual load.
3. **A/A check first:** run the same model in both arms to measure noise and confirm the logging and assignment work.

**Primary metric:** mean absolute forecast error (MW). **Guardrails:** share of predictions flagged out-of-range, latency, and operator overrides. **Decision rule agreed before the test:** ship if the 95% CI of the paired MAE improvement excludes zero and no guardrail degrades.

## Sample size
Per-row paired error differences have standard deviation 1.59 MW (offline). At α = 0.05 and 80% power:

| Improvement to detect | Paired readings needed |
|---|---|
| 0.5 MW | 80 |
| 0.2 MW | 496 |
| 0.1 MW | 1,982 |
| 0.05 MW | 7,925 |

With 1,000 live readings the smallest detectable improvement is about 0.14 MW. With hourly data, 1,000 readings is roughly six weeks, so a shadow test of about two months can confirm an improvement of 0.1 MW. Readings within a day are correlated, so in practice cluster by day and use a day-level analysis (the table is a lower bound).

## Threats to validity
Seasonality (run across seasons or block by week), novelty effects, operators acting on the forecast and changing the outcome (use shadow mode first), and data drift (monitored by PSI).

## How this maps to product experimentation
The same chain applies to ranking and recommendation work: offline metric (NDCG, AUC) → interleaving or A/B on engagement → business outcome. This document shows the reasoning on a dataset I have, not a recommender, which this repo does not contain.
