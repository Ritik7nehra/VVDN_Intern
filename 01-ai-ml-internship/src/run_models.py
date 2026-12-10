"""
Regression comparison on the Combined Cycle Power Plant (CCPP) dataset.

Reproduces the five-model study from the internship report and writes
verified metrics + figures to ../results and ../figures.

Usage (from the 01-ai-ml-internship folder):
    python src/run_models.py
"""
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split, KFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "Data.csv"
FIG = ROOT / "figures"
RES = ROOT / "results"
FIG.mkdir(exist_ok=True)
RES.mkdir(exist_ok=True)

SEED = 0
PALETTE = {"ink": "#0B2545", "teal": "#13A89E", "amber": "#F2A541", "grey": "#8D99AE"}
sns.set_theme(style="whitegrid", font_scale=1.0)

df = pd.read_csv(DATA)
X = df[["AT", "V", "AP", "RH"]].values
y = df["PE"].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEED)

# Model definitions. The first five mirror the internship report (same split and seed).
models = {
    "Multiple Linear": LinearRegression(),
    "Polynomial (deg 4)": make_pipeline(PolynomialFeatures(degree=4), LinearRegression()),
    "SVR (RBF)": make_pipeline(StandardScaler(), SVR(kernel="rbf")),
    "Decision Tree": DecisionTreeRegressor(random_state=SEED),
    "Random Forest (10 trees)": RandomForestRegressor(n_estimators=10, random_state=SEED),
    # Extension beyond the original report: a larger forest.
    "Random Forest (100 trees)": RandomForestRegressor(n_estimators=100, random_state=SEED, n_jobs=-1),
}

cv = KFold(n_splits=5, shuffle=True, random_state=SEED)
rows, preds = [], {}
for name, model in models.items():
    model.fit(X_train, y_train)
    p = model.predict(X_test)
    preds[name] = p
    cv_scores = cross_val_score(model, X, y, cv=cv, scoring="r2", n_jobs=-1)
    rows.append({
        "model": name,
        "r2_test": r2_score(y_test, p),
        "mae_mw": mean_absolute_error(y_test, p),
        "rmse_mw": float(np.sqrt(mean_squared_error(y_test, p))),
        "r2_cv5_mean": cv_scores.mean(),
        "r2_cv5_std": cv_scores.std(),
    })

results = pd.DataFrame(rows).sort_values("r2_test", ascending=False).reset_index(drop=True)
results.round(4).to_csv(RES / "model_comparison.csv", index=False)
(RES / "model_comparison.json").write_text(results.round(4).to_json(orient="records", indent=2))
print(results.round(4).to_string(index=False))

# ---- Figure 1: correlation heatmap
fig, ax = plt.subplots(figsize=(6, 5))
sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap="RdBu_r", center=0, ax=ax, cbar_kws={"shrink": .8})
ax.set_title("Feature correlation (CCPP)", loc="left", fontweight="bold")
fig.tight_layout(); fig.savefig(FIG / "01_correlation_heatmap.png", dpi=160); plt.close(fig)

# ---- Figure 2: feature distributions
fig, axes = plt.subplots(1, 5, figsize=(16, 3.2))
for ax, col in zip(axes, df.columns):
    sns.histplot(df[col], ax=ax, color=PALETTE["teal"], bins=30)
    ax.set_title(col, fontweight="bold"); ax.set_xlabel("")
fig.suptitle("Feature distributions", x=0.01, ha="left", fontweight="bold")
fig.tight_layout(); fig.savefig(FIG / "02_distributions.png", dpi=160); plt.close(fig)

# ---- Figure 3: model comparison
fig, ax = plt.subplots(figsize=(8, 4.2))
order = results.sort_values("r2_test")
colors = [PALETTE["amber"] if "10 trees" in m else PALETTE["teal"] for m in order["model"]]
ax.barh(order["model"], order["r2_test"], color=colors)
for i, v in enumerate(order["r2_test"]):
    ax.text(v + 0.002, i, f"{v*100:.2f}%", va="center", fontsize=9)
ax.set_xlim(order["r2_test"].min() - 0.03, 1.0)
ax.set_xlabel("R² on held-out test set (20%)")
ax.set_title("Model comparison — R² (higher is better)", loc="left", fontweight="bold")
fig.tight_layout(); fig.savefig(FIG / "03_model_comparison.png", dpi=160); plt.close(fig)

# ---- Figure 4: actual vs predicted for the report's best model
best = "Random Forest (10 trees)"
fig, ax = plt.subplots(figsize=(5.5, 5.5))
ax.scatter(y_test, preds[best], s=8, alpha=.5, color=PALETTE["ink"])
lim = [y.min() - 2, y.max() + 2]
ax.plot(lim, lim, color=PALETTE["amber"], lw=1.5, label="perfect prediction")
ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("Actual PE (MW)"); ax.set_ylabel("Predicted PE (MW)")
ax.set_title(f"Actual vs predicted — {best}", loc="left", fontweight="bold", fontsize=10)
ax.legend(); fig.tight_layout(); fig.savefig(FIG / "04_actual_vs_predicted.png", dpi=160); plt.close(fig)

# ---- Figure 5: feature importance (100-tree forest)
rf = models["Random Forest (100 trees)"]
imp = pd.Series(rf.feature_importances_, index=["AT", "V", "AP", "RH"]).sort_values()
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.barh(imp.index, imp.values, color=PALETTE["teal"])
ax.set_title("Random forest feature importance", loc="left", fontweight="bold")
fig.tight_layout(); fig.savefig(FIG / "05_feature_importance.png", dpi=160); plt.close(fig)

(RES / "feature_importance.json").write_text(json.dumps(imp.round(4).to_dict(), indent=2))
print("\nFeature importance:", imp.round(4).to_dict())
