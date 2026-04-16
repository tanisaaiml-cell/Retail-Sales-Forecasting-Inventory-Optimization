import pandas as pd
import streamlit as st
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
PRED_FILE = BASE_DIR / "outputs" / "forecasts" / "test_predictions.csv"
INV_FILE = BASE_DIR / "outputs" / "recommendations" / "inventory_recommendations.csv"
METRICS_FILE = BASE_DIR / "outputs" / "reports" / "metrics.txt"
PLOT_FILE = BASE_DIR / "outputs" / "reports" / "actual_vs_predicted.png"
TREND_FILE = BASE_DIR / "outputs" / "reports" / "sales_trend.png"
STORE_FILE = BASE_DIR / "outputs" / "reports" / "store_sales.png"
ITEM_FILE = BASE_DIR / "outputs" / "reports" / "top_items.png"

st.set_page_config(page_title="Retail Forecast Dashboard", layout="wide")

st.markdown("""
<style>
.main {background-color: #f7f9fc;}
.block-container {padding-top: 1rem;}
.card {padding: 1rem; border-radius: 14px; background: white; box-shadow: 0 4px 14px rgba(0,0,0,0.06);}
</style>
""", unsafe_allow_html=True)

st.title("🛒 Retail Sales Forecasting & Inventory Optimization Dashboard")
st.caption("Built on your exact train/test dataset with forecasting + reorder recommendations")

if not PRED_FILE.exists() or not INV_FILE.exists():
    st.warning("Run `python main.py` first so the outputs are created.")
    st.stop()

pred_df = pd.read_csv(PRED_FILE)
inv_df = pd.read_csv(INV_FILE)

col1, col2, col3 = st.columns(3)
col1.metric("Predictions Generated", f"{len(pred_df):,}")
col2.metric("Store-Item Recommendations", f"{len(inv_df):,}")
col3.metric("Reorder Alerts", f"{(inv_df['stock_status'] == 'Reorder Needed').sum():,}")

with st.expander("Model metrics"):
    if METRICS_FILE.exists():
        st.text(METRICS_FILE.read_text(encoding="utf-8"))

st.subheader("Forecasting charts")
if TREND_FILE.exists():
    st.image(str(TREND_FILE), caption="Daily Sales Trend")
if PLOT_FILE.exists():
    st.image(str(PLOT_FILE), caption="Actual vs Predicted Validation Sales")
if STORE_FILE.exists():
    st.image(str(STORE_FILE), caption="Store-wise Sales")
if ITEM_FILE.exists():
    st.image(str(ITEM_FILE), caption="Top Items")

st.subheader("Inventory recommendations")
status = st.selectbox("Filter by stock status", ["All"] + sorted(inv_df["stock_status"].unique().tolist()))
view = inv_df if status == "All" else inv_df[inv_df["stock_status"] == status]
st.dataframe(view.head(200), use_container_width=True)
