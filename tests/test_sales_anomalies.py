import pandas as pd
import pytest

from src.analysis.business_analysis import analyze_daily_performance, detect_sales_anomalies
from src.recommendations.recommendation_engine import generate_sales_anomaly_recommendations


def seasonal_sales():
    dates = pd.date_range("2025-01-06", "2025-03-30")
    return pd.DataFrame([
        {
            "Store": store,
            "Date": date,
            "Sales": weekday_sales * (2 if date.dayofweek >= 5 else 1),
            "GrossProfit": 0,
        }
        for store, weekday_sales in (("STR-1", 100), ("STR-2", 200))
        for date in dates
    ])


def test_weekends_are_compared_with_their_own_weekday_history():
    data = seasonal_sales()
    for by_store in (False, True):
        daily = analyze_daily_performance(data, by_store=by_store)
        assert detect_sales_anomalies(daily).empty
        scored = daily[daily["ExpectedSales"].notna()]
        assert (scored["NetSales"] == scored["ExpectedSales"]).all()


def test_store_detection_preserves_spike_and_catches_drop_diluted_in_total():
    data = seasonal_sales()
    spike = pd.Timestamp("2025-03-05")
    drop = pd.Timestamp("2025-03-11")
    data.loc[data["Store"].eq("STR-2") & data["Date"].eq(spike), "Sales"] = 500
    data.loc[data["Store"].eq("STR-1") & data["Date"].eq(drop), "Sales"] = 10
    business = detect_sales_anomalies(analyze_daily_performance(data))
    store = detect_sales_anomalies(analyze_daily_performance(data, by_store=True))

    assert business["Date"].tolist() == [spike]
    assert business.iloc[0]["SalesDeviation"] == 100
    assert store[["Store", "Date", "AnomalyType"]].values.tolist() == [
        ["STR-2", spike, "Unusually High Sales"],
        ["STR-1", drop, "Unusually Low Sales"],
    ]
    assert store["ExpectedSales"].tolist() == [200, 100]
    assert store["NetSales"].tolist() == [500, 10]
    assert store["SalesDeviation"].tolist() == [150, -90]
    recommendations = generate_sales_anomaly_recommendations(business, store)
    assert [rec["Entity"] for rec in recommendations] == [
        "STR-2 · 2025-03-05", "STR-1 · 2025-03-11",
    ]
    assert recommendations[1]["SupportingData"] == [
        {"Label": "Actual net sales", "Value": 10, "Unit": "amount"},
        {"Label": "Expected net sales", "Value": 100, "Unit": "amount"},
        {"Label": "Sales deviation", "Value": -90, "Unit": "percent"},
    ]


def test_baseline_uses_recent_matching_dates_and_excludes_the_current_date():
    mondays = pd.to_datetime([
        "2025-01-06", "2025-01-13", "2025-01-20", "2025-01-27",
        "2025-02-03", "2025-02-10", "2025-02-17", "2025-04-07",
    ])
    data = pd.DataFrame({
        "Date": mondays,
        "Sales": [100, 100, 100, 1000, 100, 100, 300, 1000],
        "GrossProfit": 0,
    })
    daily = analyze_daily_performance(data).set_index("Date")
    assert daily.iloc[:4]["ExpectedSales"].isna().all()
    assert daily.loc["2025-02-17", "ExpectedSales"] == 100
    assert daily.loc["2025-02-17", "SalesDeviation"] == 200
    assert pd.isna(daily.loc["2025-04-07", "ExpectedSales"])


def test_usual_variability_can_require_more_than_a_forty_percent_change():
    data = pd.DataFrame({
        "Date": pd.date_range("2025-01-01", periods=7, freq="7D"),
        "Sales": [90, 110, 160, 220, 70, 180, 220],
        "GrossProfit": 0,
    })
    daily = analyze_daily_performance(data)
    latest = daily.iloc[-1]
    assert 40 < latest["SalesDeviation"] < latest["SalesDeviationThreshold"]
    assert latest["Date"] not in detect_sales_anomalies(daily)["Date"].tolist()


@pytest.mark.parametrize("sales", [0, -100])
def test_nonpositive_expected_sales_cannot_produce_percentage_anomalies(sales):
    data = seasonal_sales().assign(Sales=sales)
    daily = analyze_daily_performance(data, by_store=True)
    assert daily["ExpectedSales"].notna().any()
    assert daily["SalesDeviation"].isna().all()
    assert detect_sales_anomalies(daily).empty


def test_recommendations_keep_distinct_store_events_and_opposite_directions():
    def spike(date, **fields):
        return {
            "Date": pd.Timestamp(date),
            "AnomalyType": "Unusually High Sales",
            "SalesDeviation": 120,
            "NetSales": 220,
            "ExpectedSales": 100,
            **fields,
        }

    one_store = spike("2025-03-05", Store="STR-1")
    stores = pd.DataFrame([one_store, one_store, spike("2025-03-05", Store="STR-2")])
    business = pd.DataFrame([
        spike("2025-03-05"),
        spike("2025-03-05", AnomalyType="Unusually Low Sales", SalesDeviation=-60, NetSales=40),
        spike("2025-03-06"),
    ])

    recommendations = generate_sales_anomaly_recommendations(business, stores)
    assert [(rec["Entity"], rec["Type"]) for rec in recommendations] == [
        ("STR-1 · 2025-03-05", "Unusually High Sales"),
        ("STR-2 · 2025-03-05", "Unusually High Sales"),
        ("2025-03-05", "Unusually Low Sales"),
        ("2025-03-06", "Unusually High Sales"),
    ]
