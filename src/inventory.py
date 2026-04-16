import numpy as np
import pandas as pd


def build_inventory_recommendations(train_df: pd.DataFrame, test_df: pd.DataFrame, predictions) -> pd.DataFrame:
    pred_df = test_df.copy()
    pred_df["predicted_sales"] = predictions

    hist_stats = (
        train_df.groupby(["store", "item"])["sales"]
        .agg(avg_daily_sales="mean", demand_std="std", max_daily_sales="max")
        .reset_index()
    )

    future_stats = (
        pred_df.groupby(["store", "item"])["predicted_sales"]
        .agg(forecast_daily_avg="mean", next_90d_demand="sum")
        .reset_index()
    )

    inventory = future_stats.merge(hist_stats, on=["store", "item"], how="left")
    inventory["demand_std"] = inventory["demand_std"].fillna(1)

    # simple virtual inventory simulation assumptions
    inventory["lead_time_days"] = 7
    inventory["service_level_z"] = 1.65   # approx 95% service level
    inventory["safety_stock"] = (
        inventory["service_level_z"]
        * inventory["demand_std"]
        * np.sqrt(inventory["lead_time_days"])
    ).round().astype(int)

    inventory["reorder_point"] = (
        inventory["forecast_daily_avg"] * inventory["lead_time_days"] + inventory["safety_stock"]
    ).round().astype(int)

    # current stock is simulated as a percentage of next cycle demand
    inventory["current_stock"] = (
        inventory["forecast_daily_avg"] * np.random.default_rng(42).uniform(3, 10, len(inventory))
    ).round().astype(int)

    inventory["reorder_qty"] = np.maximum(
        np.ceil(inventory["next_90d_demand"] * 0.25 - inventory["current_stock"]), 0
    ).astype(int)

    inventory["stock_status"] = np.where(
        inventory["current_stock"] <= inventory["reorder_point"],
        "Reorder Needed",
        "Stock Healthy"
    )

    inventory = inventory.sort_values(["stock_status", "reorder_qty"], ascending=[True, False])
    return inventory
