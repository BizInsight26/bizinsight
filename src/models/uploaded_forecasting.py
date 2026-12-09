import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from src.models.forecasting import add_calendar_features


FEATURES = [
    "DayOfWeek",
    "Month",
    "Day",
    "Quarter",
    "IsWeekend",
    "IsChristmasSeason",
    "IsChristmasEve",
    "IsValentinesDay",
    "IsBlackFriday",
    "SalesLag7",
    "SalesLag14",
    "RollingMean7",
    "RollingMean30",
    "RecentSalesTrend"
]


def prepare_daily_sales(data, store_id):

    required = ["Store", "Date", "Sales"]

    if not all(column in data.columns for column in required):
        raise ValueError("Missing required sales columns.")

    store_data = data[
        data["Store"].astype(str) == str(store_id)
    ].copy()

    if store_data.empty:
        raise ValueError("Unknown store ID.")

    store_data["Date"] = pd.to_datetime(
        store_data["Date"]
    ).dt.normalize()

    store_data["Sales"] = pd.to_numeric(
        store_data["Sales"], errors="raise"
    )

    if not np.isfinite(store_data["Sales"]).all():
        raise ValueError("Invalid sales values.")

    daily = (
        store_data.groupby("Date")["Sales"]
        .sum()
        .sort_index()
        .reset_index()
    )

    if len(daily) < 90:
        raise ValueError(
            "At least 90 recorded sales days are required."
        )

    return daily


def build_features(history, date):

    past = history[history.index < date]

    recent7 = past[
        past.index >= date - pd.Timedelta(days=7)
    ]

    recent30 = past[
        past.index >= date - pd.Timedelta(days=30)
    ]

    weekday_average = past[
        past.index.dayofweek == date.dayofweek
    ].mean()

    fallback = (
        weekday_average
        if pd.notna(weekday_average)
        else past.mean()
    )

    mean7 = recent7.mean()
    mean30 = recent30.mean()

    if pd.isna(mean7) or pd.isna(mean30):
        return None

    target = pd.DataFrame({"Date": [date]})

    target = add_calendar_features(target)

    target["SalesLag7"] = past.get(
        date - pd.Timedelta(days=7),
        fallback
    )

    target["SalesLag14"] = past.get(
        date - pd.Timedelta(days=14),
        fallback
    )

    target["RollingMean7"] = mean7
    target["RollingMean30"] = mean30

    target["RecentSalesTrend"] = (
        mean7 / mean30 if mean30 > 0 else 0
    )

    return target[FEATURES]


def create_training_data(daily):

    history = daily.set_index("Date")["Sales"]

    feature_rows = []
    targets = []

    for date, sales in history.items():

        if date < history.index.min() + pd.Timedelta(days=30):
            continue

        features = build_features(history, date)

        if features is None:
            continue

        feature_rows.append(features)
        targets.append(sales)

    if len(feature_rows) < 60:
        raise ValueError(
            "Insufficient usable historical data."
        )

    X = pd.concat(feature_rows, ignore_index=True)
    y = np.array(targets)

    return X, y


def forecast_uploaded_sales(data, store_id, days=7):

    if not isinstance(days, int) or not 1 <= days <= 30:
        raise ValueError(
            "Forecast period must be between 1 and 30 days."
        )

    daily = prepare_daily_sales(data, store_id)

    X, y = create_training_data(daily)

    split = int(len(X) * 0.8)

    X_train = X.iloc[:split]
    X_validation = X.iloc[split:]

    y_train = y[:split]
    y_validation = y[split:]

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=15,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )

    # Train and evaluate chronologically
    model.fit(X_train, y_train)

    validation_predictions = np.maximum(
        model.predict(X_validation), 0
    )

    mae = mean_absolute_error(
        y_validation,
        validation_predictions
    )

    rmse = np.sqrt(
        mean_squared_error(
            y_validation,
            validation_predictions
        )
    )

    # Retrain using all available historical data
    model.fit(X, y)

    history = daily.set_index("Date")["Sales"].copy()

    last_date = history.index.max()

    forecast_dates = pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=days,
        freq="D"
    )

    predictions = []

    for date in forecast_dates:

        features = build_features(history, date)

        if features is None:
            raise ValueError(
                "Insufficient recent sales history."
            )

        prediction = max(
            float(model.predict(features)[0]),
            0
        )

        predictions.append({
            "Store": str(store_id),
            "Date": date,
            "PredictedSales": round(prediction, 2)
        })

        # Recursive forecasting
        history.loc[date] = prediction

    return {
        "predictions": pd.DataFrame(predictions),
        "historical_sales": daily.tail(30),
        "evaluation": {
            "mae": round(float(mae), 2),
            "rmse": round(float(rmse), 2),
            "training_samples": split,
            "validation_samples": len(X) - split
        }
    }