import pandas as pd
import pytest

from src.analysis.business_analysis import analyze_monthly_performance


def daily_sales(start, end, amount):
    dates = pd.date_range(start, end)
    return pd.DataFrame({
        "Date": dates,
        "YearMonth": dates.strftime("%Y-%m"),
        "Sales": amount,
        "COGS": amount * 0.6,
        "GrossProfit": amount * 0.4,
        "QuantitySold": 1,
    })


def analyze(*periods):
    return analyze_monthly_performance(pd.concat(periods)).set_index("Month")


def test_stable_daily_sales_across_months_of_different_lengths():
    monthly = analyze(
        daily_sales("2025-01-01", "2025-01-31", 100),
        daily_sales("2025-02-01", "2025-02-28", 100),
    )

    assert monthly.loc["2025-01", "NetSales"] == 3100
    assert monthly.loc["2025-02", "NetSales"] == 2800
    assert monthly.loc["2025-02", "SalesGrowth"] == -9.68
    assert monthly.loc["2025-02", "DailySalesGrowth"] == 0


def test_genuine_decline_uses_daily_sales_change():
    monthly = analyze(
        daily_sales("2025-02-01", "2025-02-28", 100),
        daily_sales("2025-03-01", "2025-03-31", 95),
    )

    assert monthly.loc["2025-03", "SalesGrowth"] == 5.18
    assert monthly.loc["2025-03", "DailySalesGrowth"] == -5


@pytest.mark.parametrize("missing_date", ["2025-02-15", "2025-02-28"])
def test_skips_comparisons_on_both_sides_of_an_incomplete_month(missing_date):
    february = daily_sales("2025-02-01", "2025-02-28", 90)
    february = february[february["Date"] != pd.Timestamp(missing_date)].copy()
    extra_transaction = february.iloc[[0]].copy()
    extra_transaction["Date"] += pd.Timedelta(hours=8)
    monthly = analyze(
        daily_sales("2025-01-01", "2025-01-31", 100),
        february,
        extra_transaction,
        daily_sales("2025-03-01", "2025-03-31", 80),
    )

    assert monthly.loc["2025-02", "DaysRecorded"] == 27
    assert not monthly.loc["2025-02", "CompleteMonth"]
    assert monthly["DailySalesGrowth"].isna().all()


def test_skips_comparisons_across_missing_months_or_zero_baselines():
    monthly = analyze(
        daily_sales("2025-01-01", "2025-01-31", 100),
        daily_sales("2025-03-01", "2025-03-31", 0),
        daily_sales("2025-04-01", "2025-04-30", 80),
    )

    assert monthly["DailySalesGrowth"].isna().all()
