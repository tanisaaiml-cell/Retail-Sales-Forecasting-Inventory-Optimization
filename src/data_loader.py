import pandas as pd
from src.config import TRAIN_FILE, TEST_FILE


def load_data():
    train_df = pd.read_csv(TRAIN_FILE, parse_dates=["date"])
    test_df = pd.read_csv(TEST_FILE, parse_dates=["date"])
    return train_df, test_df


def basic_data_check(train_df: pd.DataFrame, test_df: pd.DataFrame) -> dict:
    return {
        "train_shape": train_df.shape,
        "test_shape": test_df.shape,
        "train_missing": train_df.isna().sum().to_dict(),
        "test_missing": test_df.isna().sum().to_dict(),
        "date_range_train": [str(train_df["date"].min().date()), str(train_df["date"].max().date())],
        "date_range_test": [str(test_df["date"].min().date()), str(test_df["date"].max().date())],
        "stores": int(train_df["store"].nunique()),
        "items": int(train_df["item"].nunique()),
    }
