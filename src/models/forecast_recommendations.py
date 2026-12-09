import pandas as pd


def generate_forecast_recommendations(
    predictions,
    historical_sales,
    store_id
):
    recommendations = []

    historical_average = float(historical_sales["Sales"].mean())
    forecast_average = float(predictions["PredictedSales"].mean())

    def add_recommendation(
        title, priority, finding, action, metrics, dates=None
    ):
        recommendations.append({
            "RecommendationID": f"FC-{len(recommendations) + 1:03d}",
            "Category": "Sales Forecasting",
            "Type": title,
            "Entity": str(store_id),
            "Priority": priority,
            "Finding": finding,
            "Recommendation": action,
            "Metrics": metrics,
            "AffectedDates": dates if dates is not None else []
        })

    # 1. Expected sales growth or decline
    if historical_average > 0:

        change = (
            (forecast_average - historical_average)
            / historical_average
        ) * 100

        metrics = {
            "HistoricalAverage": round(historical_average, 2),
            "ForecastAverage": round(forecast_average, 2),
            "ChangePercentage": round(change, 2)
        }

        if change >= 15:
            add_recommendation(
                "Expected Sales Growth",
                "Medium",
                f"Daily sales are projected to increase by {change:.1f}%.",
                "Review inventory availability and staffing capacity "
                "to prepare for the projected increase.",
                metrics
            )

        elif change <= -15:
            add_recommendation(
                "Expected Sales Decline",
                "High",
                f"Daily sales are projected to decrease by {abs(change):.1f}%.",
                "Review purchasing quantities and consider targeted "
                "promotions to support sales.",
                metrics
            )

    if forecast_average > 0:

        # 2. High-sales opportunities
        high_days = predictions[
            predictions["PredictedSales"] >= forecast_average * 1.30
        ]

        if not high_days.empty:

            peak = high_days.loc[
                high_days["PredictedSales"].idxmax()
            ]

            dates = pd.to_datetime(
                high_days["Date"]
            ).dt.strftime("%Y-%m-%d").tolist()

            peak_date = pd.Timestamp(peak["Date"]).strftime("%Y-%m-%d")
            peak_sales = float(peak["PredictedSales"])

            add_recommendation(
                "High-Sales Opportunities",
                "Medium",
                f"{len(high_days)} days are projected to exceed "
                "the forecast average by at least 30%.",
                f"Prioritize stock availability and staffing reviews, "
                f"particularly on {peak_date}, when sales are "
                f"projected to reach {peak_sales:,.2f}.",
                {
                    "AffectedDays": len(high_days),
                    "ForecastAverage": round(forecast_average, 2),
                    "PeakSales": round(peak_sales, 2),
                    "PeakDate": peak_date
                },
                dates
            )

        # 3. Low-sales risk
        low_days = predictions[
            predictions["PredictedSales"] <= forecast_average * 0.70
        ]

        if not low_days.empty:

            lowest = low_days.loc[
                low_days["PredictedSales"].idxmin()
            ]

            dates = pd.to_datetime(
                low_days["Date"]
            ).dt.strftime("%Y-%m-%d").tolist()

            lowest_date = pd.Timestamp(lowest["Date"]).strftime("%Y-%m-%d")
            lowest_sales = float(lowest["PredictedSales"])

            add_recommendation(
                "Low-Sales Risk",
                "Medium",
                f"{len(low_days)} days are projected to fall "
                "at least 30% below the forecast average.",
                f"Consider targeted promotions, particularly on "
                f"{lowest_date}, when sales are projected to "
                f"reach only {lowest_sales:,.2f}.",
                {
                    "AffectedDays": len(low_days),
                    "ForecastAverage": round(forecast_average, 2),
                    "LowestSales": round(lowest_sales, 2),
                    "LowestDate": lowest_date
                },
                dates
            )

    return recommendations