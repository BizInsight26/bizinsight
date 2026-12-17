import pandas as pd
import pytest

from src.analysis.business_analysis import analyze_store_performance
from src.recommendations.recommendation_engine import generate_business_recommendations


def sales(store, start, end, amount):
    return pd.DataFrame({
        "Store": store,
        "Date": pd.date_range(start, end),
        "Sales": amount,
        "COGS": amount * 0.6,
        "GrossProfit": amount * 0.4,
        "QuantitySold": 1,
    })


def store_windows(store, previous, recent):
    return pd.concat([
        sales(store, "2025-11-02", "2025-12-01", previous),
        sales(store, "2025-12-02", "2025-12-31", recent),
    ], ignore_index=True)


def test_store_trends_and_decline_recommendations():
    rows = pd.concat([
        store_windows("Growing", 100, 105),
        store_windows("Declining", 100, 95),
        store_windows("Stable up", 100, 104.99),
        store_windows("Stable down", 100, 95.01),
        sales("Declining", "2025-11-01", "2025-11-01", 300),
    ], ignore_index=True)
    performance = analyze_store_performance(rows)
    stores = performance.set_index("Store")

    assert stores["RecentSalesTrend"].to_dict() == {
        "Growing": "Growing",
        "Declining": "Declining",
        "Stable up": "Stable",
        "Stable down": "Stable",
    }
    assert stores.loc["Growing", "RecentSalesChangePct"] == 5
    assert stores.loc["Declining", "RecentSalesChangePct"] == -5
    assert stores.loc["Declining", "NetSales"] == stores.loc["Growing", "NetSales"] == 6150
    assert stores.loc["Declining", "ActiveDays"] == 61
    assert stores.loc["Declining", "AverageDailySales"] == pytest.approx(6150 / 61)

    recommendations = generate_business_recommendations({
        "monthly_performance": pd.DataFrame(),
        "store_performance": performance,
        "sales_anomalies": pd.DataFrame(),
    })
    assert recommendations[["Category", "Type", "Entity", "Priority"]].values.tolist() == [
        ["Store Performance", "Declining Store Sales", "Declining", "Medium"]
    ]
    assert "5.00%" in recommendations.iloc[0]["Finding"]


@pytest.mark.parametrize("missing_date", ["2025-11-02", "2025-12-15", "2025-12-31"])
def test_store_trend_requires_all_dates_in_both_shared_windows(missing_date):
    rows = store_windows("Gapped", 100, 80)
    rows = rows[rows["Date"] != pd.Timestamp(missing_date)]
    # Extra transactions on the same calendar date do not fill a gap.
    extra = rows.iloc[[0]].assign(Date=lambda frame: frame["Date"] + pd.Timedelta(hours=8))
    performance = analyze_store_performance(
        pd.concat([rows, extra, store_windows("Complete", 100, 100)])
    ).set_index("Store")

    assert performance.loc["Complete", "RecentSalesTrend"] == "Stable"
    assert pd.isna(performance.loc["Gapped", "RecentSalesTrend"])
    assert pd.isna(performance.loc["Gapped", "RecentSalesChangePct"])


@pytest.mark.parametrize("previous", [0, -100])
def test_store_trend_requires_a_positive_earlier_daily_average(previous):
    store = analyze_store_performance(store_windows("Store", previous, 100)).iloc[0]

    assert pd.isna(store["RecentSalesTrend"])
    assert pd.isna(store["RecentSalesChangePct"])
