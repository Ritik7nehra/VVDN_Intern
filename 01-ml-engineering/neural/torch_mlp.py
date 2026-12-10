"""
PyTorch regression baseline for the CCPP data (MLP with early stopping on a validation split).

STATUS: written to demonstrate the PyTorch workflow; it was NOT executed in the environment where this repository was
authored (PyTorch could not be installed there). Run it locally and compare with the scikit-learn MLP in
experiments/model_comparison_tuned.csv (R2 about 0.944 on the same split).

    pip install torch
    python neural/torch_mlp.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from torch import nn

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from ccpp_ml import DATA_PATH, FEATURES, TARGET  # noqa: E402

torch.manual_seed(0); np.random.seed(0)
df = pd.read_csv(DATA_PATH)
X_tr, X_te, y_tr, y_te = train_test_split(df[FEATURES].values, df[TARGET].values, test_size=0.2, random_state=0)
X_tr, X_val, y_tr, y_val = train_test_split(X_tr, y_tr, test_size=0.15, random_state=0)

xs, ys = StandardScaler().fit(X_tr), StandardScaler().fit(y_tr.reshape(-1, 1))     # fit on training data only
t = lambda a: torch.tensor(a, dtype=torch.float32)
Xtr, Xval, Xte = t(xs.transform(X_tr)), t(xs.transform(X_val)), t(xs.transform(X_te))
ytr, yval = t(ys.transform(y_tr.reshape(-1, 1))), t(ys.transform(y_val.reshape(-1, 1)))

model = nn.Sequential(nn.Linear(4, 64), nn.ReLU(), nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 1))
opt = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-5)
loss_fn = nn.MSELoss()
loader = torch.utils.data.DataLoader(torch.utils.data.TensorDataset(Xtr, ytr), batch_size=128, shuffle=True)

best, best_state, patience, wait = float("inf"), None, 25, 0
for epoch in range(400):
    model.train()
    for xb, yb in loader:
        opt.zero_grad(); loss_fn(model(xb), yb).backward(); opt.step()
    model.eval()
    with torch.no_grad():
        val = loss_fn(model(Xval), yval).item()
    if val < best - 1e-5:
        best, best_state, wait = val, {k: v.clone() for k, v in model.state_dict().items()}, 0
    else:
        wait += 1
        if wait >= patience:
            break

model.load_state_dict(best_state); model.eval()
with torch.no_grad():
    pred = ys.inverse_transform(model(Xte).numpy()).ravel()
print(f"epochs={epoch + 1}  test R2={r2_score(y_te, pred):.4f}  MAE={mean_absolute_error(y_te, pred):.3f} MW")
