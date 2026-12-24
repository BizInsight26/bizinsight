from pathlib import Path
import numpy as np

from src.pipeline import (
    run_business_analysis,
    run_sales_forecast
)

project_dir = Path(__file__).resolve().parents[1]

dataset_path = (
    project_dir / "data/recent_retail/retail_sales_ml_apl.csv"
)


def test_business_pipeline():

    results = run_business_analysis(dataset_path)

    metadata = results["metadata"]
    analysis = results["analysis"]
    recommendations = results["recommendations"]

    assert metadata["total_records"] == 125751
    assert metadata["total_stores"] == 40
    assert metadata["total_products"] == 2326

    assert len(analysis) == 13
    assert len(analysis["high_return_products"]) == 347
    assert len(analysis["sales_anomalies"]) == 33
    assert len(analysis["store_sales_anomalies"]) == 1330

    assert np.isclose(
        analysis["business_kpis"]["NetSales"],
        10482110.25
    )

    assert len(recommendations) == 1916
    assert recommendations["RecommendationID"].is_unique
    assert recommendations.isnull().sum().sum() == 0

    assert (recommendations["Priority"] == "High").sum() == 352
    assert (recommendations["Priority"] == "Medium").sum() == 1564

    print("PASS: Business analysis pipeline")
    print("PASS: KPI validation")
    print("PASS: Recommendation integration")


def test_forecasting_pipeline():

    forecast = run_sales_forecast("STR-1006", days=7)

    assert len(forecast) == 7
    assert forecast.isnull().sum().sum() == 0
    assert np.isfinite(forecast["PredictedSales"]).all()
    assert (forecast["PredictedSales"] >= 0).all()

    assert np.isclose(
        forecast["PredictedSales"].sum(),
        12436.79
    )

    print("PASS: Forecasting pipeline")


if __name__ == "__main__":

    test_business_pipeline()
    test_forecasting_pipeline()

    print("\nAll pipeline tests passed.")
