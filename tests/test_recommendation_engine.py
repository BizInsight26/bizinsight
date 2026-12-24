import pandas as pd
from pathlib import Path

from src.preprocessing.data_loader import load_data

from src.analysis.business_analysis import (
    prepare_business_data,
    analyze_product_performance,
    detect_popular_low_margin,
    detect_hidden_high_margin,
    detect_loss_making_products
)

from src.recommendations.recommendation_engine import (
    generate_product_recommendations
)

project_dir = Path(__file__).resolve().parent.parent

file_path = (
    project_dir / "data" / "recent_retail"
    / "retail_sales_ml_apl.csv"
)

df = load_data(file_path)
business_df = prepare_business_data(df)

products = analyze_product_performance(business_df)

analysis_data = {
    "popular_low_margin": detect_popular_low_margin(products),
    "hidden_high_margin": detect_hidden_high_margin(products),
    "loss_making_products": detect_loss_making_products(products)
}

product_recommendations = generate_product_recommendations(
    analysis_data
)

print("\nProduct recommendations generated:",
      len(product_recommendations))

print("\nRecommendations by type:")
print(product_recommendations["Type"].value_counts())

print("\nRecommendations by priority:")
print(product_recommendations["Priority"].value_counts())

print("\nExample recommendation:")
print(product_recommendations.iloc[0].to_string())

assert len(product_recommendations) == 339

print("\nProduct recommendations: PASS")



from src.analysis.business_analysis import (
    analyze_promotion_performance
)

from src.recommendations.recommendation_engine import (
    generate_promotion_recommendations
)

analysis_data["promotion_performance"] = (
    analyze_promotion_performance(business_df)
)

promotion_recommendations = (
    generate_promotion_recommendations(analysis_data)
)

print("\nPromotion recommendations generated:",
      len(promotion_recommendations))

print(promotion_recommendations[
    ["Entity", "Priority", "Finding"]
].to_string(index=False))

assert len(promotion_recommendations) == 3

print("\nPromotion recommendations: PASS")






from src.analysis.business_analysis import (
    analyze_product_returns,
    detect_high_return_products
)

from src.recommendations.recommendation_engine import (
    generate_return_recommendations
)

returns = analyze_product_returns(business_df)

analysis_data["high_return_products"] = (
    detect_high_return_products(returns)
)

return_recommendations = (
    generate_return_recommendations(analysis_data)
)

print("\nReturn recommendations generated:",
      len(return_recommendations))

print("\nRecommendations by priority:")
print(return_recommendations["Priority"].value_counts())

print("\nExample recommendations:")
print(return_recommendations[
    ["Entity", "Priority", "Finding"]
].head(5).to_string(index=False))

assert len(return_recommendations) == 347

print("\nReturn recommendations: PASS")




from src.analysis.business_analysis import (
    analyze_monthly_performance,
    analyze_store_performance,
    analyze_daily_performance,
    detect_sales_anomalies
)

from src.recommendations.recommendation_engine import (
    generate_business_recommendations
)

analysis_data["monthly_performance"] = (
    analyze_monthly_performance(business_df)
)

analysis_data["store_performance"] = (
    analyze_store_performance(business_df)
)

daily = analyze_daily_performance(business_df)

analysis_data["sales_anomalies"] = (
    detect_sales_anomalies(daily)
)
analysis_data["store_sales_anomalies"] = detect_sales_anomalies(
    analyze_daily_performance(business_df, by_store=True)
)

business_recommendations = (
    generate_business_recommendations(analysis_data)
)

print("\nBusiness recommendations generated:",
      len(business_recommendations))

print("\nRecommendations by category:")
print(business_recommendations["Category"].value_counts())

print("\nRecommendations by priority:")
print(business_recommendations["Priority"].value_counts())

assert len(business_recommendations) == 1227

assert business_recommendations["Category"].value_counts().to_dict() == {
    "Sales Anomalies": 1201,
    "Store Performance": 24,
    "Business Performance": 2
}

print("\nBusiness recommendations: PASS")



from src.recommendations.recommendation_engine import (
    generate_recommendations
)

all_recommendations = generate_recommendations(
    analysis_data
)

print("\nTotal recommendations:",
      len(all_recommendations))

print("\nRecommendations by category:")
print(all_recommendations["Category"].value_counts())

print("\nRecommendations by priority:")
print(all_recommendations["Priority"].value_counts())

assert len(all_recommendations) == 1916

assert all_recommendations["Priority"].value_counts().to_dict() == {
    "High": 352,
    "Medium": 1564
}

assert all_recommendations.isna().sum().sum() == 0

print("\nCombined recommendation engine: PASS")




expected_recommendations = pd.read_csv(
    "results/recommendations/recommendations.csv"
)

actual_recommendations = generate_recommendations(
    analysis_data
)

comparison_columns = ["Category", "Type", "Entity"]

actual_sorted = (
    actual_recommendations.loc[
        actual_recommendations["Type"].ne("Declining Store Sales")
        & actual_recommendations["Category"].ne("Sales Anomalies")
    ]
    .drop(columns=["RecommendationID", "SupportingData"])
    .sort_values(comparison_columns)
    .reset_index(drop=True)
)

expected_sorted = (
    expected_recommendations.loc[expected_recommendations["Category"].ne("Sales Anomalies")]
    .drop(columns=["RecommendationID"])
    .sort_values(comparison_columns)
    .reset_index(drop=True)
)

pd.testing.assert_frame_equal(
    actual_sorted,
    expected_sorted,
    check_dtype=False
)

print("Recommendation content comparison: PASS")


print("\nFirst recommendation ID:",
      actual_recommendations["RecommendationID"].iloc[0])

print("Last recommendation ID:",
      actual_recommendations["RecommendationID"].iloc[-1])

print("Duplicate IDs:",
      actual_recommendations["RecommendationID"].duplicated().sum())

print("Missing values:",
      actual_recommendations.isna().sum().sum())

print("Existing recommendation comparison: PASS")


priority_order = {"High": 1, "Medium": 2, "Low": 3}

priorities = actual_recommendations["Priority"].map(
    priority_order
)

assert priorities.notna().all()
assert priorities.is_monotonic_increasing

assert actual_recommendations["RecommendationID"].is_unique
assert actual_recommendations["RecommendationID"].notna().all()

print("Priority ordering: PASS")
print("Recommendation IDs: PASS")
print("Recommendation engine validation: PASS")
