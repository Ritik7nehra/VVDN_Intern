# Data Labelling Guidelines: Plant Sensor Reading Review

> Illustrative workflow. It shows how ground-truth datasets are specified, labelled and quality-checked. The annotations in this folder are **simulated** (see `label_qa.py`), not real annotator work.

## Purpose
Create a trusted ground-truth set of sensor readings labelled **VALID**, **SUSPECT** or **INVALID**, to train and evaluate a data-quality classifier and to audit the regression model's data.

## Label definitions
| Label | Definition | Examples |
|---|---|---|
| **VALID** | All four inputs plausible and mutually consistent with the output | Typical hourly reading |
| **SUSPECT** | Plausible individually, but the combination or output is unusual; needs engineer review | Output far from expected for the temperature; RH slightly above 100% |
| **INVALID** | At least one value is physically impossible or a clear sensor fault | Negative pressure, temperature spike of +30 °C in one hour, output of 0 MW at full load |

## Decision rules (apply in order)
1. Any value outside the plausible range table in `src/ccpp_ml/data_quality.py` → INVALID.
2. Output more than 3 MW-sigma from the expectation shown in the review tool for that temperature → SUSPECT.
3. Otherwise → VALID. When unsure between SUSPECT and VALID choose SUSPECT and add a comment.

## Process
1. **Pilot:** 50 rows labelled by everyone; discuss disagreements; refine the guidelines.
2. **Main run:** each row labelled by 3 annotators independently.
3. **Quality control:** compute pairwise Cohen's kappa and Fleiss' kappa; target ≥ 0.80 (substantial to almost perfect agreement). Below target → revisit guidelines, retrain annotators.
4. **Adjudication:** rows without a 2/3 majority go to a domain expert, who sets the final label.
5. **Gold set:** include 10% rows with expert labels to measure each annotator's accuracy over time.
6. **Versioning:** labelled datasets are versioned with guideline version and annotator IDs.

## Working with global teams
Guidelines in one source-of-truth document, examples with screenshots, a shared glossary, overlap time for questions, and a decision log for ambiguous cases so rulings are applied consistently across time zones.
