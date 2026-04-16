import matplotlib.pyplot as plt
import pandas as pd
from src.config import PLOT_FILE, TREND_FILE, STORE_FILE, ITEM_FILE


def save_validation_plot(valid_df: pd.DataFrame, valid_pred):
    plot_df = valid_df.copy()
    plot_df["predicted_sales"] = valid_pred
    daily = plot_df.groupby("date")[["sales", "predicted_sales"]].sum().reset_index()
    plt.figure(figsize=(12, 5))
    plt.plot(daily["date"], daily["sales"], label="Actual Sales")
    plt.plot(daily["date"], daily["predicted_sales"], label="Predicted Sales")
    plt.title("Actual vs Predicted Sales (Validation Period)")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.tight_layout()
    plt.savefig(PLOT_FILE)
    plt.close()


def save_eda_plots(train_df: pd.DataFrame):
    daily = train_df.groupby("date")["sales"].sum().reset_index()
    plt.figure(figsize=(12, 5))
    plt.plot(daily["date"], daily["sales"])
    plt.title("Daily Total Sales Trend")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(TREND_FILE)
    plt.close()

    store_sales = train_df.groupby("store")["sales"].sum().sort_values()
    plt.figure(figsize=(10, 5))
    store_sales.plot(kind="bar")
    plt.title("Total Sales by Store")
    plt.xlabel("Store")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(STORE_FILE)
    plt.close()

    item_sales = train_df.groupby("item")["sales"].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(12, 5))
    item_sales.plot(kind="bar")
    plt.title("Top 10 Items by Total Sales")
    plt.xlabel("Item")
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(ITEM_FILE)
    plt.close()
