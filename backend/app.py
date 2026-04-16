from pathlib import Path
from typing import Any, Dict
import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from src.run_pipeline import run_full_pipeline
from src.config import PREDICTION_FILE, INVENTORY_FILE, METRICS_FILE, REPORT_DIR

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="Retail Forecasting API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def safe_read_csv(path: Path) -> pd.DataFrame:
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()


def safe_read_metrics(path: Path) -> Dict[str, Any]:
    metrics = {}
    if not path.exists():
        return metrics
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metrics[key.strip()] = value.strip()
    return metrics


@app.get('/api/health')
def health():
    return {"status": "ok", "message": "Backend is running"}


@app.get('/api/summary')
def summary():
    pred_df = safe_read_csv(Path(PREDICTION_FILE))
    inv_df = safe_read_csv(Path(INVENTORY_FILE))
    metrics = safe_read_metrics(Path(METRICS_FILE))

    total_forecast = float(pred_df['sales'].sum()) if not pred_df.empty else 0.0
    avg_forecast = float(pred_df['sales'].mean()) if not pred_df.empty else 0.0
    reorder_count = int((inv_df['stock_status'] == 'Reorder Needed').sum()) if not inv_df.empty else 0
    healthy_count = int((inv_df['stock_status'] == 'Stock Healthy').sum()) if not inv_df.empty else 0

    return {
        "metrics": metrics,
        "cards": {
            "total_forecast_sales": round(total_forecast, 2),
            "avg_forecast_sales": round(avg_forecast, 2),
            "reorder_needed_count": reorder_count,
            "healthy_stock_count": healthy_count,
        }
    }


@app.get('/api/recommendations')
def recommendations(limit: int = 20):
    inv_df = safe_read_csv(Path(INVENTORY_FILE))
    if inv_df.empty:
        return []
    cols = [
        'store', 'item', 'forecast_daily_avg', 'next_90d_demand', 'safety_stock',
        'reorder_point', 'current_stock', 'reorder_qty', 'stock_status'
    ]
    available = [c for c in cols if c in inv_df.columns]
    data = inv_df[available].sort_values(['stock_status', 'reorder_qty'], ascending=[True, False]).head(limit)
    return data.to_dict(orient='records')


@app.get('/api/top-items')
def top_items(limit: int = 10):
    inv_df = safe_read_csv(Path(INVENTORY_FILE))
    if inv_df.empty:
        return []
    grouped = (
        inv_df.groupby('item', as_index=False)['next_90d_demand']
        .sum()
        .sort_values('next_90d_demand', ascending=False)
        .head(limit)
    )
    return grouped.to_dict(orient='records')


@app.post('/api/run-pipeline')
def run_pipeline_api():
    run_full_pipeline()
    return {"status": "success", "message": "Pipeline executed and outputs refreshed."}


@app.get('/api/charts/{chart_name}')
def get_chart(chart_name: str):
    allowed = {
        'sales_trend.png',
        'store_sales.png',
        'top_items.png',
        'actual_vs_predicted.png',
    }
    if chart_name not in allowed:
        return {"error": "Chart not allowed"}
    chart_path = Path(REPORT_DIR) / chart_name
    if not chart_path.exists():
        return {"error": "Chart not found"}
    return FileResponse(chart_path)


app.mount('/', StaticFiles(directory=FRONTEND_DIR, html=True), name='frontend')
