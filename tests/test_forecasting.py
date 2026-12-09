import numpy as np
import pandas as pd
import pytest


from src.models.forecasting import forecast_future_sales

@pytest.mark.parametrize("store, days", [
    ("STR-1006", 7),
    ("STR-1234", 30)
])

def test_valid_forecast(store, days):

    forecast = forecast_future_sales(store, days)

    assert len(forecast) == days
    assert forecast.isnull().sum().sum() == 0
    assert np.isfinite(forecast["PredictedSales"]).all()
    assert (forecast["PredictedSales"] >= 0).all()
    assert (forecast["Store"] == store).all()

    expected_dates = pd.date_range(
        start="2026-03-01",
        periods=days,
        freq="D"
    )

    assert forecast["Date"].tolist() == list(expected_dates)

    print(f"PASS: {days}-day forecast for {store}")


def test_invalid_inputs():

    test_cases = [
        ("STR-9999", 7),
        ("STR-1006", 0),
        ("STR-1006", -5),
        ("STR-1006", 31),
        ("STR-1006", 7.5)
    ]

    for store, days in test_cases:

        try:
            forecast_future_sales(store, days)

        except ValueError:
            print(f"PASS: Invalid input {store}, {days}")

        else:
            raise AssertionError(
                f"Invalid input accepted: {store}, {days}"
            )


if __name__ == "__main__":

    test_valid_forecast("STR-1006", 7)
    test_valid_forecast("STR-1234", 30)
    test_invalid_inputs()

    print("\nAll forecasting tests passed.")