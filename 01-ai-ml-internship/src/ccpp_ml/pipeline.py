"""Model definitions as scikit-learn Pipelines so preprocessing is fitted on training data only (no leakage)."""
from __future__ import annotations

from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor

SEED = 0


def baseline_models() -> dict:
    """The five model families from the internship, plus gradient boosting and a small neural net."""
    return {
        "Multiple Linear": Pipeline([("scale", StandardScaler()), ("m", LinearRegression())]),
        "Polynomial (deg 4)": Pipeline([("poly", PolynomialFeatures(degree=4)), ("scale", StandardScaler()), ("m", LinearRegression())]),
        "SVR (RBF)": Pipeline([("scale", StandardScaler()), ("m", SVR(kernel="rbf"))]),
        "Decision Tree": Pipeline([("m", DecisionTreeRegressor(random_state=SEED))]),
        "Random Forest": Pipeline([("m", RandomForestRegressor(n_estimators=100, random_state=SEED, n_jobs=-1))]),
        "Gradient Boosting": Pipeline([("m", HistGradientBoostingRegressor(random_state=SEED))]),
        "MLP (sklearn)": Pipeline([("scale", StandardScaler()),
                                   ("m", MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=600, early_stopping=True, random_state=SEED))]),
    }


def tuned_search_spaces() -> dict:
    """Hyper-parameter distributions for RandomizedSearchCV (keys are pipeline step 'm' parameters)."""
    from scipy.stats import loguniform, randint
    return {
        "Random Forest": (baseline_models()["Random Forest"], {
            "m__n_estimators": randint(100, 400), "m__max_depth": [None, 12, 18, 24],
            "m__min_samples_leaf": randint(1, 5), "m__max_features": [0.5, 0.75, 1.0]}),
        "Gradient Boosting": (baseline_models()["Gradient Boosting"], {
            "m__learning_rate": loguniform(0.03, 0.3), "m__max_iter": randint(150, 600),
            "m__max_leaf_nodes": randint(15, 63), "m__l2_regularization": loguniform(1e-3, 1.0)}),
        "SVR (RBF)": (baseline_models()["SVR (RBF)"], {
            "m__C": loguniform(1, 300), "m__gamma": loguniform(0.01, 1.0), "m__epsilon": loguniform(0.01, 0.5)}),
    }
