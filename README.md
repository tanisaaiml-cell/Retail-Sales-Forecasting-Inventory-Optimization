# Retail Sales Forecasting & Inventory Optimization System

This is a beginner-friendly but portfolio-ready data science project built on the **exact dataset you provided**.

## Project goal
Predict future retail sales using historical store-item-date data and then convert those forecasts into inventory decisions like:
- safety stock
- reorder point
- reorder quantity
- stock health alerts

## Dataset used
- `data/raw/train.csv`
- `data/raw/test.csv`
- `data/raw/sample_submission.csv`

## Business problem
Retail companies need to know:
- how much demand is likely to come in the next days/weeks
- which products may go out of stock
- where inventory is too high or too low

This project solves that by combining:
1. **sales forecasting**
2. **inventory optimization logic**
3. **dashboard-style reporting**

## Tech stack
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit

## Folder structure
```text
Retail-Sales-Forecasting-Inventory-Optimization/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── raw/
│   │   ├── train.csv
│   │   ├── test.csv
│   │   └── sample_submission.csv
│   └── processed/
├── docs/
│   ├── github_upload_steps.md
│   └── proof_checklist.md
├── images/
├── models/
├── outputs/
│   ├── forecasts/
│   ├── recommendations/
│   └── reports/
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── features.py
│   ├── inventory.py
│   ├── modeling.py
│   ├── run_pipeline.py
│   └── visualization.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## How it works
### 1. Forecasting
The project reads the historical sales data and creates time-based features such as:
- year
- month
- day
- day of week
- quarter
- cyclic seasonality features

Then it trains a regression model to predict sales.

### 2. Inventory optimization
Using predicted demand, the project simulates:
- average forecast demand
- safety stock
- reorder point
- reorder quantity
- stock status

## Run locally
### Windows
```bash
python -m venv venv
venv\Scriptsctivate
pip install -r requirements.txt
python main.py
streamlit run app/streamlit_app.py
```

### Mac/Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
streamlit run app/streamlit_app.py
```

## Expected outputs
After running the pipeline, these files will be created:
- `outputs/forecasts/test_predictions.csv`
- `outputs/recommendations/inventory_recommendations.csv`
- `outputs/reports/metrics.txt`
- `outputs/reports/actual_vs_predicted.png`
- `outputs/reports/sales_trend.png`
- `outputs/reports/store_sales.png`
- `outputs/reports/top_items.png`

## Good screenshots for GitHub / LinkedIn
- dataset preview
- daily sales trend
- store-wise sales chart
- top items chart
- actual vs predicted chart
- inventory recommendation table
- Streamlit dashboard

## Resume bullets
- Built a retail sales forecasting and inventory optimization system using Python, Pandas, Scikit-learn, and Streamlit on store-item-date level sales data.
- Engineered time-series features and developed a forecasting pipeline to generate future demand predictions for unseen test periods.
- Designed inventory decision logic using safety stock, reorder point, and reorder quantity rules to simulate practical retail replenishment recommendations.


## Frontend + Backend Added

This project now includes a simple full-stack web version:

- **Backend:** FastAPI (`backend/app.py`)
- **Frontend:** HTML, CSS, JavaScript (`frontend/`)
- **Runner:** `run_web.py`

### Run the web app

```bash
pip install -r requirements.txt
python main.py
python run_web.py
```

Then open:

```text
http://127.0.0.1:8000
```

### Available API endpoints

- `/api/health`
- `/api/summary`
- `/api/recommendations`
- `/api/top-items`
- `/api/run-pipeline`
- `/api/charts/sales_trend.png`
- `/api/charts/store_sales.png`
- `/api/charts/top_items.png`
- `/api/charts/actual_vs_predicted.png`
