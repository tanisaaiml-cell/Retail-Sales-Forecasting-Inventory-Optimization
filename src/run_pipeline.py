from src.config import METRICS_FILE, PREDICTION_FILE, INVENTORY_FILE
from src.data_loader import load_data, basic_data_check
from src.features import create_time_features
from src.modeling import train_and_validate, predict_test
from src.inventory import build_inventory_recommendations
from src.visualization import save_validation_plot, save_eda_plots


def run_full_pipeline():
    print("Loading dataset...")
    train_df, test_df = load_data()
    checks = basic_data_check(train_df, test_df)
    print("Data summary:", checks)

    print("Creating time features...")
    train_features = create_time_features(train_df)
    test_features = create_time_features(test_df)

    print("Training forecasting model...")
    model, valid_df, valid_pred, metrics = train_and_validate(train_features)
    print("Validation metrics:", metrics)

    with open(METRICS_FILE, "w", encoding="utf-8") as f:
        f.write("Retail Sales Forecasting Metrics\n")
        f.write("=" * 40 + "\n")
        for key, value in metrics.items():
            f.write(f"{key}: {value}\n")

    print("Generating charts...")
    save_eda_plots(train_df)
    save_validation_plot(valid_df, valid_pred)

    print("Predicting future sales for the provided test set...")
    test_predictions = predict_test(model, test_features)
    submission = test_df[["id"]].copy()
    submission["sales"] = test_predictions.round(2)
    submission.to_csv(PREDICTION_FILE, index=False)

    print("Running inventory optimization logic...")
    inventory_df = build_inventory_recommendations(train_df, test_df, test_predictions)
    inventory_df.to_csv(INVENTORY_FILE, index=False)

    print("Done.")
    print(f"Saved predictions to: {PREDICTION_FILE}")
    print(f"Saved recommendations to: {INVENTORY_FILE}")
