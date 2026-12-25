"""Small baseline for the taxi fare data: compare models with five-fold cross-validation."""
from pathlib import Path

import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.dummy import DummyRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

HERE = Path(__file__).resolve().parent
path = next(HERE.rglob("train.csv"))
data = pd.read_csv(path)
target = "total_amount"
X, y = data.drop(columns=[target]), data[target]
for col in list(X.columns):
    if "datetime" in col:
        when = pd.to_datetime(X.pop(col), errors="coerce")
        X[col + "_hour"], X[col + "_weekday"], X[col + "_unix"] = when.dt.hour, when.dt.dayofweek, when.astype("int64") / 1e9
unix = [c for c in X if c.endswith("_unix")]
if len(unix) == 2:
    X["trip_minutes"] = (X[unix[1]] - X[unix[0]]).abs() / 60
X = X.drop(columns=unix)
text = [c for c in X if X[c].dtype == object]
numbers = [c for c in X if c not in text]
print(f"{len(X):,} trips, {X.shape[1]} features, {int(data.isna().sum().sum()):,} missing values")

prepare = lambda: make_column_transformer(
    (make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), numbers),
    (OneHotEncoder(handle_unknown="ignore", sparse_output=False), text))
models = {"Always the average": DummyRegressor(), "Ridge": Ridge(), "Gradient boosting": HistGradientBoostingRegressor(random_state=0)}
print(f"{'':<20}{'R2':>8}{'mean error':>13}")
for name, model in models.items():
    s = cross_validate(make_pipeline(prepare(), model), X, y, cv=KFold(5, shuffle=True, random_state=0),
                       scoring=("r2", "neg_mean_absolute_error"))
    print(f"{name:<20}{s['test_r2'].mean():>8.3f}{-s['test_neg_mean_absolute_error'].mean():>13.2f}")
