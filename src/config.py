from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"
MODELS_DIR = BASE_DIR / "models"
OUTPUTS_DIR = BASE_DIR / "outputs"
FORECAST_DIR = OUTPUTS_DIR / "forecasts"
REPORT_DIR = OUTPUTS_DIR / "reports"
RECOMMENDATION_DIR = OUTPUTS_DIR / "recommendations"

TRAIN_FILE = RAW_DATA_DIR / "train.csv"
TEST_FILE = RAW_DATA_DIR / "test.csv"
SAMPLE_SUBMISSION_FILE = RAW_DATA_DIR / "sample_submission.csv"
MODEL_FILE = MODELS_DIR / "sales_forecast_model.joblib"
METRICS_FILE = REPORT_DIR / "metrics.txt"
INVENTORY_FILE = RECOMMENDATION_DIR / "inventory_recommendations.csv"
PREDICTION_FILE = FORECAST_DIR / "test_predictions.csv"
PLOT_FILE = REPORT_DIR / "actual_vs_predicted.png"
TREND_FILE = REPORT_DIR / "sales_trend.png"
STORE_FILE = REPORT_DIR / "store_sales.png"
ITEM_FILE = REPORT_DIR / "top_items.png"

for path in [PROCESSED_DATA_DIR, MODELS_DIR, FORECAST_DIR, REPORT_DIR, RECOMMENDATION_DIR]:
    path.mkdir(parents=True, exist_ok=True)
