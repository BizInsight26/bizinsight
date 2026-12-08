import joblib
import numpy as np
from pathlib import Path
import pandas as pd

models_dir = Path(__file__).resolve().parents[2] / "models"


def predict_sales_2026(input_features):
    model = joblib.load(
        models_dir / "advanced_random_forest_2026.pkl"
    )

    features = joblib.load(
        models_dir / "advanced_features_2026.pkl"
    )

    missing_features = [
        feature for feature in features
        if feature not in input_features.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing features: {missing_features}"
        )

    X = input_features[features].copy()

    if X.isnull().any().any():
        raise ValueError("Input contains missing values.")

    predictions = model.predict(X)

    return np.maximum(predictions, 0)


advanced_features = [
    "SalesLag7",
    "SalesLag14",
    "RollingMean7",
    "RollingMean30",
    "RecentSalesTrend"
]

def add_advanced_features(target_df, history_df):

    result = target_df.copy()
    history = history_df.copy()

    result["Date"] = pd.to_datetime(result["Date"])
    history["Date"] = pd.to_datetime(history["Date"])

    for feature in advanced_features:
        result[feature] = np.nan

    for store, group in result.groupby("Store"):

        store_history = history[
            history["Store"] == store
        ].set_index("Date")["Sales"].sort_index()

        for idx, row in group.iterrows():

            date = row["Date"]

            past = store_history[
                store_history.index < date
            ]

            # Calculate fallback for missing lag values
            weekday_average = past[
                past.index.dayofweek == date.dayofweek
            ].mean()

            fallback = (
                weekday_average
                if pd.notna(weekday_average)
                else past.mean()
            )

            # Calculate sales lag features
            for lag in [7, 14]:

                lag_value = past.get(
                    date - pd.Timedelta(days=lag),
                    np.nan
                )

                result.loc[idx, f"SalesLag{lag}"] = (
                    lag_value
                    if pd.notna(lag_value)
                    else fallback
                )

            # Calculate rolling averages
            mean7 = past[
                past.index >= date - pd.Timedelta(days=7)
            ].mean()

            mean30 = past[
                past.index >= date - pd.Timedelta(days=30)
            ].mean()

            result.loc[idx, "RollingMean7"] = mean7
            result.loc[idx, "RollingMean30"] = mean30

            # Calculate recent sales trend
            if pd.notna(mean30) and mean30 > 0:
                result.loc[idx, "RecentSalesTrend"] = (
                    mean7 / mean30
                )

    return result


def forecast_future_sales(store_id, days=7):

    if not isinstance(days, int) or not 1 <= days <= 30:
        raise ValueError(
            "Forecast period must be between 1 and 30 days."
        )

    history = joblib.load(
        models_dir / "historical_sales_2026.pkl"
    )

    history["Date"] = pd.to_datetime(history["Date"])

    if store_id not in history["Store"].unique():
        raise ValueError("Unknown store ID.")

    history = history[
        history["Store"] == store_id
    ].copy()

    last_date = history["Date"].max()

    forecast_dates = pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=days,
        freq="D"
    )

    forecast_results = []

    for date in forecast_dates:

        target = pd.DataFrame({
            "Store": [store_id],
            "Date": [date]
        })

        target = add_calendar_features(target)
        target = add_historical_features(target, history)
        target = add_store_features(target)
        target = add_advanced_features(target, history)

        prediction = float(
            predict_sales_2026(target)[0]
        )

        forecast_results.append({
            "Store": store_id,
            "Date": date,
            "PredictedSales": round(prediction, 2)
        })

        new_history = pd.DataFrame({
            "Store": [store_id],
            "Date": [date],
            "Sales": [prediction]
        })

        history = pd.concat(
            [history, new_history],
            ignore_index=True
        )

    return pd.DataFrame(forecast_results)



def add_calendar_features(target_df):

    result = target_df.copy()

    result["Date"] = pd.to_datetime(result["Date"])

    result["DayOfWeek"] = result["Date"].dt.dayofweek
    result["Month"] = result["Date"].dt.month
    result["Day"] = result["Date"].dt.day
    result["Quarter"] = result["Date"].dt.quarter

    result["IsWeekend"] = (
        result["DayOfWeek"] >= 5
    ).astype(int)

    result["IsChristmasSeason"] = (
        result["Month"] == 12
    ).astype(int)

    result["IsChristmasEve"] = (
        (result["Month"] == 12) &
        (result["Day"] == 24)
    ).astype(int)

    result["IsValentinesDay"] = (
        (result["Month"] == 2) &
        (result["Day"] == 14)
    ).astype(int)

    result["IsBlackFriday"] = (
        (result["Month"] == 11) &
        (result["DayOfWeek"] == 4) &
        (result["Day"].between(23, 29))
    ).astype(int)

    return result




def add_historical_features(target_df, history_df):

    result = target_df.copy()
    history = history_df.copy()

    result["Date"] = pd.to_datetime(result["Date"])
    history["Date"] = pd.to_datetime(history["Date"])

    history["DayOfWeek"] = history["Date"].dt.dayofweek

    result["PastStoreAvg"] = np.nan
    result["PastStoreWeekdayAvg"] = np.nan

    for idx, row in result.iterrows():

        past = history[
            (history["Store"] == row["Store"]) &
            (history["Date"] < row["Date"])
        ]

        result.loc[idx, "PastStoreAvg"] = (
            past["Sales"].mean()
        )

        weekday_sales = past[
            past["DayOfWeek"] == row["Date"].dayofweek
        ]

        result.loc[idx, "PastStoreWeekdayAvg"] = (
            weekday_sales["Sales"].mean()
        )

    return result




def add_store_features(target_df):

    result = target_df.copy()

    features = joblib.load(
        models_dir / "advanced_features_2026.pkl"
    )

    store_features = [
        feature for feature in features
        if feature.startswith("Store_")
    ]

    valid_stores = [
        feature.removeprefix("Store_")
        for feature in store_features
    ]

    if not result["Store"].isin(valid_stores).all():
        raise ValueError("Unknown store ID.")

    for feature in store_features:

        store = feature.removeprefix("Store_")

        result[feature] = (
            result["Store"] == store
        ).astype(int)

    return result
