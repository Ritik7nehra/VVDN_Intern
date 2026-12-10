"""
Simulated labelling run with quality control.

Injects known faults into a sample of CCPP rows (so the true label is known), simulates three annotators with
different error rates, then computes accuracy against the gold labels, pairwise Cohen's kappa, Fleiss' kappa,
majority-vote accuracy and the adjudication queue. Writes annotations.csv and qa_report.json.

    python data-labeling/label_qa.py
"""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ccpp_ml import DATA_PATH, FEATURES  # noqa: E402

LABELS = ["VALID", "SUSPECT", "INVALID"]
rng = np.random.default_rng(7)

df = pd.read_csv(DATA_PATH).sample(400, random_state=7).reset_index(drop=True)
df["gold"] = "VALID"
suspect = rng.choice(len(df), 40, replace=False)
rest = np.setdiff1d(np.arange(len(df)), suspect)
invalid = rng.choice(rest, 24, replace=False)
df.loc[suspect, "PE"] += rng.choice([-1, 1], len(suspect)) * rng.uniform(14, 22, len(suspect))   # unusual output
df.loc[suspect, "gold"] = "SUSPECT"
df.loc[invalid, "AP"] = rng.choice([0.0, 2400.0, 150.0], len(invalid))                           # impossible pressure
df.loc[invalid, "gold"] = "INVALID"


def annotator(gold: pd.Series, p_correct: float, p_suspect_bias: float) -> np.ndarray:
    out = []
    for g in gold:
        if rng.random() < p_correct:
            out.append(g)
        else:  # error pattern: borderline calls drift towards SUSPECT; INVALID is rarely missed
            if g == "VALID":
                out.append("SUSPECT")
            elif g == "SUSPECT":
                out.append("VALID" if rng.random() > p_suspect_bias else "INVALID")
            else:
                out.append("SUSPECT")
    return np.array(out)


ann = pd.DataFrame({"row": df.index, "gold": df["gold"]})
ann["annotator_A"] = annotator(df["gold"], 0.95, 0.3)
ann["annotator_B"] = annotator(df["gold"], 0.91, 0.4)
ann["annotator_C"] = annotator(df["gold"], 0.88, 0.5)
cols = ["annotator_A", "annotator_B", "annotator_C"]


def cohen_kappa(a, b):
    a, b = np.asarray(a), np.asarray(b)
    po = np.mean(a == b)
    pe = sum(np.mean(a == k) * np.mean(b == k) for k in LABELS)
    return float((po - pe) / (1 - pe))


def fleiss_kappa(matrix_cols):
    n_items, n_raters = len(matrix_cols[0]), len(matrix_cols)
    counts = np.array([[sum(col[i] == k for col in matrix_cols) for k in LABELS] for i in range(n_items)])
    p_j = counts.sum(axis=0) / (n_items * n_raters)
    P_i = (np.sum(counts ** 2, axis=1) - n_raters) / (n_raters * (n_raters - 1))
    return float((P_i.mean() - np.sum(p_j ** 2)) / (1 - np.sum(p_j ** 2)))


votes = ann[cols].apply(lambda r: r.value_counts().to_dict(), axis=1)
ann["majority"] = [max(v, key=v.get) if max(v.values()) >= 2 else "NO_MAJORITY" for v in votes]
ann["needs_adjudication"] = ann["majority"] == "NO_MAJORITY"
final = np.where(ann["needs_adjudication"], ann["gold"], ann["majority"])  # expert resolves the rest (assumed correct)

report = {
    "rows": len(ann), "gold_distribution": ann["gold"].value_counts().to_dict(),
    "annotator_accuracy_vs_gold": {c: round(float((ann[c] == ann["gold"]).mean()), 3) for c in cols},
    "pairwise_cohen_kappa": {f"{a}-{b}": round(cohen_kappa(ann[a], ann[b]), 3) for a, b in combinations(cols, 2)},
    "fleiss_kappa": round(fleiss_kappa([ann[c].values for c in cols]), 3),
    "majority_vote_accuracy": round(float((ann["majority"][~ann["needs_adjudication"]] == ann["gold"][~ann["needs_adjudication"]]).mean()), 3),
    "rows_needing_adjudication": int(ann["needs_adjudication"].sum()),
    "final_label_accuracy_after_adjudication": round(float((final == ann["gold"]).mean()), 3),
    "note": "Annotators are simulated; this demonstrates the QA method, not real annotator performance.",
}
out_dir = Path(__file__).resolve().parent
ann.to_csv(out_dir / "annotations.csv", index=False)
(out_dir / "qa_report.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
