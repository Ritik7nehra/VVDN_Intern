"""Figures for the champion model: tuned comparison, residual diagnostics and permutation importance."""
import sys
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.model_selection import train_test_split

from . import DATA_PATH, FEATURES, MODEL_DIR, ROOT, TARGET

INK, TEAL, AMBER, GREY = "#0B2545", "#13A89E", "#F2A541", "#8D99AE"
FIG = ROOT / "figures"


def main():
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False})
    df = pd.read_csv(DATA_PATH)
    Xtr, Xte, ytr, yte = train_test_split(df[FEATURES], df[TARGET], test_size=0.2, random_state=0)
    art = joblib.load(MODEL_DIR / "ccpp_champion.joblib")
    model = art["model"]
    pred = model.predict(Xte)
    resid = pred - yte.values

    res = pd.read_csv(ROOT / "experiments" / "model_comparison_tuned.csv").sort_values("r2")
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    colors = [AMBER if s == "tuned" else TEAL for s in res.stage]
    ax.barh(res.model, res.r2 * 100, color=colors)
    for i, v in enumerate(res.r2 * 100):
        ax.text(v + 0.05, i, f"{v:.2f}%", va="center", fontsize=8)
    ax.set_xlim(91, 98); ax.set_xlabel("Test R² (%)")
    ax.set_title("Baselines vs tuned models (tuned in amber)", loc="left", fontweight="bold", color=INK)
    fig.tight_layout(); fig.savefig(FIG / "06_tuned_comparison.png", dpi=160); plt.close(fig)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))
    axes[0].scatter(yte, pred, s=6, alpha=.45, color=INK)
    lim = [yte.min() - 2, yte.max() + 2]; axes[0].plot(lim, lim, color=AMBER)
    axes[0].set_xlabel("Actual PE (MW)"); axes[0].set_ylabel("Predicted PE (MW)"); axes[0].set_title("Actual vs predicted", loc="left", fontweight="bold")
    axes[1].scatter(Xte["AT"], resid, s=6, alpha=.45, color=TEAL); axes[1].axhline(0, color=AMBER)
    axes[1].set_xlabel("Ambient temperature (°C)"); axes[1].set_ylabel("Residual (MW)"); axes[1].set_title("Residuals vs temperature", loc="left", fontweight="bold")
    axes[2].hist(resid, bins=40, color=INK); axes[2].set_xlabel("Residual (MW)")
    axes[2].set_title(f"Residual distribution (sd {resid.std():.2f} MW)", loc="left", fontweight="bold")
    fig.tight_layout(); fig.savefig(FIG / "07_residual_diagnostics.png", dpi=160); plt.close(fig)

    pi = permutation_importance(model, Xte, yte, n_repeats=10, random_state=0, scoring="r2", n_jobs=2)
    imp = pd.Series(pi.importances_mean, index=FEATURES).sort_values()
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.barh(imp.index, imp.values, xerr=pd.Series(pi.importances_std, index=FEATURES)[imp.index].values, color=TEAL)
    ax.set_xlabel("Drop in R² when shuffled"); ax.set_title("Permutation importance (champion)", loc="left", fontweight="bold", color=INK)
    fig.tight_layout(); fig.savefig(FIG / "08_permutation_importance.png", dpi=160); plt.close(fig)
    print(imp.round(4).to_dict(), "resid_sd", round(float(resid.std()), 3), "bias", round(float(resid.mean()), 3))


if __name__ == "__main__":
    main()
