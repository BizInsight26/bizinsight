import math

import pandas as pd


RECOMMENDATION_COLUMNS = [
    "Category", "Type", "Entity", "Priority", "Finding", "Recommendation",
    "SupportingData",
]


def supporting_data(*metrics):
    return [
        {"Label": label, "Value": float(value), "Unit": unit}
        for label, value, unit in metrics
        if pd.notna(value) and math.isfinite(value)
    ]


def generate_product_recommendations(data):

    recommendations = []

    for _, row in data["popular_low_margin"].iterrows():

        recommendations.append({
            "Category": "Product Profitability",
            "Type": "Popular but Low Margin",
            "Entity": row["ProductID"],
            "Priority": "High",
            "SupportingData": supporting_data(
                ("Net units sold", row["NetUnitsSold"], "quantity"),
                ("Gross margin", row["GrossMargin"], "percent"),
            ),
            "Finding": (
                f"Product sold {row['NetUnitsSold']:.0f} net units "
                f"with a gross margin of "
                f"{row['GrossMargin']:.2f}%."
            ),
            "Recommendation": (
                "Review the selling price and supplier costs. "
                "Consider testing a small price increase "
                "while monitoring sales volume."
            )
        })

    for _, row in data["hidden_high_margin"].iterrows():

        recommendations.append({
            "Category": "Product Profitability",
            "Type": "Hidden High Margin",
            "Entity": row["ProductID"],
            "Priority": "Medium",
            "SupportingData": supporting_data(
                ("Net units sold", row["NetUnitsSold"], "quantity"),
                ("Gross margin", row["GrossMargin"], "percent"),
            ),
            "Finding": (
                f"Product has a gross margin of "
                f"{row['GrossMargin']:.2f}% but sold only "
                f"{row['NetUnitsSold']:.0f} net units."
            ),
            "Recommendation": (
                "Improve product visibility and test targeted "
                "promotions while protecting profitability."
            )
        })

    for _, row in data["loss_making_products"].iterrows():

        recommendations.append({
            "Category": "Product Profitability",
            "Type": "Loss-Making Product",
            "Entity": row["ProductID"],
            "Priority": "High",
            "SupportingData": supporting_data(
                ("Gross loss", abs(row["GrossProfit"]), "amount"),
            ),
            "Finding": (
                f"Product generated a gross loss of "
                f"{abs(row['GrossProfit']):,.2f}."
            ),
            "Recommendation": (
                "Investigate pricing, discounts, returns "
                "and supplier costs before deciding "
                "whether to discontinue the product."
            )
        })

    return pd.DataFrame(recommendations, columns=RECOMMENDATION_COLUMNS)



def generate_promotion_recommendations(data):

    recommendations = []

    for _, row in data["promotion_performance"].iterrows():

        if row["SalesType"] == "Full Price":
            continue

        if row["GrossProfit"] < 0:

            priority = "High"
            recommendation = (
                "Review the discount strategy and product costs. "
                "Consider reducing discount depth or limiting "
                "discounts to selected products."
            )

        elif row["GrossMargin"] < 15:

            priority = "Medium"
            recommendation = (
                "Review discount levels and test alternatives "
                "that maintain a healthier profit margin."
            )

        else:
            continue

        recommendations.append({
            "Category": "Promotion Performance",
            "Type": "Low Promotion Profitability",
            "Entity": row["SalesType"],
            "Priority": priority,
            "SupportingData": supporting_data(
                ("Net sales", row["NetSales"], "amount"),
                ("Gross profit", row["GrossProfit"], "amount"),
                ("Gross margin", row["GrossMargin"], "percent"),
            ),
            "Finding": (
                f"Generated net sales of {row['NetSales']:,.2f} "
                f"and gross profit of {row['GrossProfit']:,.2f}, "
                f"with a gross margin of "
                f"{row['GrossMargin']:.2f}%."
            ),
            "Recommendation": recommendation
        })

    return pd.DataFrame(recommendations, columns=RECOMMENDATION_COLUMNS)



def generate_return_recommendations(data):

    recommendations = []

    for _, row in data["high_return_products"].iterrows():

        priority = (
            "High" if row["ReturnRate"] >= 20
            else "Medium"
        )

        recommendations.append({
            "Category": "Product Returns",
            "Type": "High Return Rate",
            "Entity": row["ProductID"],
            "Priority": priority,
            "SupportingData": supporting_data(
                ("Units returned", row["UnitsReturned"], "quantity"),
                ("Units sold", row["UnitsSold"], "quantity"),
                ("Return rate", row["ReturnRate"], "percent"),
                ("Return value", row["ReturnValue"], "amount"),
            ),
            "Finding": (
                f"Product recorded {row['UnitsReturned']:.0f} "
                f"returned units out of "
                f"{row['UnitsSold']:.0f} units sold, "
                f"with a return rate of "
                f"{row['ReturnRate']:.2f}% and a total "
                f"return value of {row['ReturnValue']:,.2f}."
            ),
            "Recommendation": (
                "Investigate the reasons for product returns. "
                "Review product quality, sizing accuracy, "
                "product descriptions and customer feedback. "
                "Consider discussing recurring issues "
                "with the supplier."
            )
        })

    return pd.DataFrame(recommendations, columns=RECOMMENDATION_COLUMNS)




def generate_business_recommendations(data):

    recommendations = []

    # Monthly performance
    for _, row in data["monthly_performance"].iterrows():

        if pd.isna(row["SalesGrowth"]):
            continue

        if row["SalesGrowth"] <= -10:

            recommendations.append({
                "Category": "Business Performance",
                "Type": "Declining Monthly Sales",
                "Entity": str(row["Month"]),
                "Priority": "High",
                "SupportingData": supporting_data(
                    ("Monthly net sales change", row["SalesGrowth"], "percent"),
                    ("Monthly net sales", row["NetSales"], "amount"),
                ),
                "Finding": (
                    f"Monthly net sales decreased by "
                    f"{abs(row['SalesGrowth']):.2f}% "
                    f"compared to the previous month."
                ),
                "Recommendation": (
                    "Investigate changes in customer demand, "
                    "product availability and promotional activity. "
                    "Consider testing targeted sales campaigns."
                )
            })

    # Store performance
    stores = data["store_performance"]

    average_daily_profit = stores["AverageDailyProfit"].median()

    for _, row in stores.iterrows():

        if row.get("RecentSalesTrend") == "Declining":

            recommendations.append({
                "Category": "Store Performance",
                "Type": "Declining Store Sales",
                "Entity": row["Store"],
                "Priority": "Medium",
                "SupportingData": supporting_data(
                    ("30-day change in average daily net sales", row["RecentSalesChangePct"], "percent"),
                ),
                "Finding": (
                    f"Average daily net sales fell "
                    f"{abs(row['RecentSalesChangePct']):.2f}% in the latest "
                    f"30 calendar days compared with the preceding 30 days."
                ),
                "Recommendation": (
                    "Check for stockouts, changes in opening hours, "
                    "promotions, or local demand during the recent period. "
                    "Prioritize the largest verified cause."
                )
            })

        if row["AverageDailyProfit"] < average_daily_profit * 0.70:

            recommendations.append({
                "Category": "Store Performance",
                "Type": "Underperforming Store",
                "Entity": row["Store"],
                "Priority": "Medium",
                "SupportingData": supporting_data(
                    ("Average daily gross profit", row["AverageDailyProfit"], "amount"),
                    ("Store median daily gross profit", average_daily_profit, "amount"),
                ),
                "Finding": (
                    f"Average daily gross profit is "
                    f"{row['AverageDailyProfit']:,.2f}, "
                    f"compared to the store median of "
                    f"{average_daily_profit:,.2f}."
                ),
                "Recommendation": (
                    "Review store operations, product assortment "
                    "and local customer demand. Compare performance "
                    "with higher-performing stores."
                )
            })

    recommendations.extend(generate_sales_anomaly_recommendations(
        data["sales_anomalies"], data.get("store_sales_anomalies", pd.DataFrame())
    ))

    return pd.DataFrame(recommendations, columns=RECOMMENDATION_COLUMNS)


def generate_sales_anomaly_recommendations(business_anomalies, store_anomalies):
    recommendations = []
    covered_business_events = set()
    recommended_events = set()

    for anomalies in (store_anomalies, business_anomalies):
        for row in anomalies.itertuples(index=False):
            deviation = row.SalesDeviation
            if deviation <= -50:
                recommendation = (
                    "Check inventory availability, opening hours and transaction "
                    "reporting for the affected date. If those are consistent, "
                    "review changes in local demand."
                )
            elif deviation >= 100:
                recommendation = (
                    "Check promotions, local events and unusually large "
                    "transactions. Verify the sales increase before repeating "
                    "any changes."
                )
            else:
                continue

            store = getattr(row, "Store", None)
            date = pd.Timestamp(row.Date).strftime("%Y-%m-%d")
            date_and_type = (date, row.AnomalyType)
            event = (store, *date_and_type)
            if event in recommended_events or (
                store is None and date_and_type in covered_business_events
            ):
                continue

            recommended_events.add(event)
            if store is not None:
                covered_business_events.add(date_and_type)

            location = f"at {store}" if store is not None else "across all stores"
            recommendations.append({
                "Category": "Sales Anomalies",
                "Type": row.AnomalyType,
                "Entity": f"{store} · {date}" if store is not None else date,
                "Priority": "High" if deviation < 0 else "Medium",
                "SupportingData": supporting_data(
                    ("Actual net sales", row.NetSales, "amount"),
                    ("Expected net sales", row.ExpectedSales, "amount"),
                    ("Sales deviation", deviation, "percent"),
                ),
                "Finding": (
                    f"Daily net sales {location} were {row.NetSales:,.2f}, "
                    f"compared with expected sales of {row.ExpectedSales:,.2f} "
                    f"({deviation:+.2f}%)."
                ),
                "Recommendation": recommendation,
            })

    return recommendations



def generate_recommendations(data):

    all_recommendations = pd.concat(
        [
            generate_product_recommendations(data),
            generate_promotion_recommendations(data),
            generate_return_recommendations(data),
            generate_business_recommendations(data)
        ],
        ignore_index=True
    )

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    all_recommendations["PriorityRank"] = (
        all_recommendations["Priority"].map(priority_order)
    )

    all_recommendations = (
        all_recommendations
        .sort_values("PriorityRank", kind="stable")
        .drop(columns=["PriorityRank"])
        .reset_index(drop=True)
    )

    all_recommendations.insert(
        0,
        "RecommendationID",
        [
            f"REC-{i:04d}"
            for i in range(1, len(all_recommendations) + 1)
        ]
    )

    return all_recommendations



def generate_all_recommendations(data):

    all_recommendations = pd.concat(
        [
            generate_product_recommendations(data),
            generate_promotion_recommendations(data),
            generate_return_recommendations(data),
            generate_business_recommendations(data)
        ],
        ignore_index=True
    )

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    all_recommendations["PriorityRank"] = (
        all_recommendations["Priority"].map(priority_order)
    )

    all_recommendations = (
        all_recommendations
        .sort_values("PriorityRank", kind="stable")
        .drop(columns=["PriorityRank"])
        .reset_index(drop=True)
    )

    all_recommendations.insert(
        0,
        "RecommendationID",
        [
            f"REC-{i:04d}"
            for i in range(1, len(all_recommendations) + 1)
        ]
    )

    return all_recommendations
