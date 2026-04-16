import numpy as np
import pandas as pd


def create_time_features(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    data["year"] = data["date"].dt.year
    data["month"] = data["date"].dt.month
    data["day"] = data["date"].dt.day
    data["day_of_week"] = data["date"].dt.dayofweek
    data["day_of_year"] = data["date"].dt.dayofyear
    data["week_of_year"] = data["date"].dt.isocalendar().week.astype(int)
    data["quarter"] = data["date"].dt.quarter
    data["is_weekend"] = (data["day_of_week"] >= 5).astype(int)

    # cyclic encoding for seasonality
    data["month_sin"] = np.sin(2 * np.pi * data["month"] / 12)
    data["month_cos"] = np.cos(2 * np.pi * data["month"] / 12)
    data["dow_sin"] = np.sin(2 * np.pi * data["day_of_week"] / 7)
    data["dow_cos"] = np.cos(2 * np.pi * data["day_of_week"] / 7)
    data["doy_sin"] = np.sin(2 * np.pi * data["day_of_year"] / 365)
    data["doy_cos"] = np.cos(2 * np.pi * data["day_of_year"] / 365)
    return data


def get_feature_columns():
    numeric_features = [
        "store", "item", "year", "month", "day", "day_of_week", "day_of_year",
        "week_of_year", "quarter", "is_weekend", "month_sin", "month_cos",
        "dow_sin", "dow_cos", "doy_sin", "doy_cos"
    ]
    return numeric_features
