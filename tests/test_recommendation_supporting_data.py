import pandas as pd

from src.recommendations.recommendation_engine import generate_promotion_recommendations


def test_promotion_supporting_data_keeps_zero_and_omits_undefined_margin():
    recommendations = generate_promotion_recommendations({
        "promotion_performance": pd.DataFrame([{
            "SalesType": "Clearance",
            "NetSales": 0,
            "GrossProfit": -125.5,
            "GrossMargin": float("nan"),
        }]),
    })

    assert len(recommendations) == 1
    assert recommendations.iloc[0]["Priority"] == "High"
    assert recommendations.iloc[0]["SupportingData"] == [
        {"Label": "Net sales", "Value": 0, "Unit": "amount"},
        {"Label": "Gross profit", "Value": -125.5, "Unit": "amount"},
    ]
