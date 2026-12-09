import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from src.models.uploaded_forecasting import (
    prepare_daily_sales,
    create_training_data
)


def evaluate_forecasting_models(data, store_id):

    daily = prepare_daily_sales(data, store_id)

    X, y = create_training_data(daily)

    # Chronological 80/20 split
    split = int(len(X) * 0.8)

    X_train = X.iloc[:split]
    X_validation = X.iloc[split:]

    y_train = y[:split]
    y_validation = y[split:]

    # Baseline: previous seven-day average
    baseline_predictions = np.maximum(
        X_validation["RollingMean7"].to_numpy(),
        0
    )

    # Random Forest
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    rf_predictions = np.maximum(
        model.predict(X_validation),
        0
    )

    results = []

    for name, predictions in [
        ("Rolling Average Baseline", baseline_predictions),
        ("Random Forest", rf_predictions)
    ]:

        mae = mean_absolute_error(
            y_validation, predictions
        )

        rmse = np.sqrt(
            mean_squared_error(y_validation, predictions)
        )

        results.append({
            "Store": store_id,
            "Model": name,
            "MAE": round(float(mae), 2),
            "RMSE": round(float(rmse), 2),
            "TrainingSamples": len(X_train),
            "ValidationSamples": len(X_validation)
        })

    return pd.DataFrame(results)