import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import Ridge

from src.features import get_feature_columns
from src.config import MODEL_FILE


def time_based_split(df: pd.DataFrame):
    split_date = df["date"].max() - pd.Timedelta(days=90)
    train_part = df[df["date"] <= split_date].copy()
    valid_part = df[df["date"] > split_date].copy()
    return train_part, valid_part


def build_model():
    feature_cols = get_feature_columns()
    categorical = ["store", "item", "month", "day_of_week", "quarter", "is_weekend"]
    numeric = [c for c in feature_cols if c not in categorical]

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
            ("num", StandardScaler(), numeric),
        ]
    )

    model = Ridge(alpha=2.0)
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])
    return pipeline


def evaluate_model(y_true, y_pred):
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    return {
        "MAE": round(float(mean_absolute_error(y_true, y_pred)), 4),
        "RMSE": round(float(rmse), 4),
        "R2": round(float(r2_score(y_true, y_pred)), 4),
    }


def train_and_validate(train_df: pd.DataFrame):
    feature_cols = get_feature_columns()
    train_part, valid_part = time_based_split(train_df)

    model = build_model()
    model.fit(train_part[feature_cols], train_part["sales"])
    valid_pred = model.predict(valid_part[feature_cols])
    valid_pred = np.maximum(valid_pred, 0)

    metrics = evaluate_model(valid_part["sales"], valid_pred)
    joblib.dump(model, MODEL_FILE)
    return model, valid_part, valid_pred, metrics


def predict_test(model, test_df: pd.DataFrame):
    feature_cols = get_feature_columns()
    pred = model.predict(test_df[feature_cols])
    pred = np.maximum(pred, 0)
    return pred
