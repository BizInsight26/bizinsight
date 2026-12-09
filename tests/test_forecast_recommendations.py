import pandas as pd

from src.models.forecast_recommendations import (
    generate_forecast_recommendations
)


def generate_test_recommendations(historical, predicted):

    history = pd.DataFrame({
        "Sales": historical
    })

    predictions = pd.DataFrame({
        "Date": pd.date_range(
            "2026-05-01",
            periods=len(predicted)
        ),
        "PredictedSales": predicted
    })

    return generate_forecast_recommendations(
        predictions,
        history,
        "TEST-STORE"
    )


def test_expected_sales_growth():

    results = generate_test_recommendations(
        [100] * 30,
        [130] * 7
    )

    assert results[0]["Type"] == "Expected Sales Growth"
    assert results[0]["Metrics"]["ChangePercentage"] == 30


def test_expected_sales_decline():

    results = generate_test_recommendations(
        [100] * 30,
        [70] * 7
    )

    assert results[0]["Type"] == "Expected Sales Decline"
    assert results[0]["Priority"] == "High"
    assert results[0]["Metrics"]["ChangePercentage"] == -30


def test_high_sales_opportunities():

    results = generate_test_recommendations(
        [100] * 30,
        [100, 100, 200]
    )

    recommendation = next(
        r for r in results
        if r["Type"] == "High-Sales Opportunities"
    )

    assert recommendation["Metrics"]["AffectedDays"] == 1
    assert recommendation["Metrics"]["PeakSales"] == 200
    assert recommendation["AffectedDates"] == ["2026-05-03"]


def test_low_sales_risk():

    results = generate_test_recommendations(
        [100] * 30,
        [100, 100, 20]
    )

    recommendation = next(
        r for r in results
        if r["Type"] == "Low-Sales Risk"
    )

    assert recommendation["Metrics"]["AffectedDays"] == 1
    assert recommendation["Metrics"]["LowestSales"] == 20
    assert recommendation["AffectedDates"] == ["2026-05-03"]


def test_stable_sales():

    results = generate_test_recommendations(
        [100] * 30,
        [100] * 7
    )

    assert results == []


def test_zero_sales():

    results = generate_test_recommendations(
        [0] * 30,
        [0] * 7
    )

    assert results == []