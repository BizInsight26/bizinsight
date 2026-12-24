from src.preprocessing.data_loader import load_data

from src.analysis.business_analysis import (
    prepare_business_data,
    calculate_business_kpis,
    analyze_monthly_performance,
    analyze_product_performance,
    detect_popular_low_margin,
    detect_hidden_high_margin,
    detect_loss_making_products,
    analyze_store_performance,
    analyze_promotion_performance,
    analyze_product_returns,
    detect_high_return_products,
    analyze_daily_performance,
    detect_sales_anomalies
)

from src.recommendations.recommendation_engine import (
    generate_recommendations
)

from src.models.forecasting import forecast_future_sales


def run_business_analysis(file_path):

    # 1. Load and prepare the dataset
    raw_data = load_data(file_path)
    data = prepare_business_data(raw_data)

    # 2. Calculate business KPIs
    business_kpis = calculate_business_kpis(data)

    # 3. Analyze business performance
    monthly_performance = analyze_monthly_performance(data)
    product_performance = analyze_product_performance(data)
    store_performance = analyze_store_performance(data)
    promotion_performance = analyze_promotion_performance(data)
    return_analysis = analyze_product_returns(data)
    daily_performance = analyze_daily_performance(data)

    # 4. Detect business opportunities and problems
    popular_low_margin = detect_popular_low_margin(
        product_performance
    )

    hidden_high_margin = detect_hidden_high_margin(
        product_performance
    )

    loss_making_products = detect_loss_making_products(
        product_performance
    )

    high_return_products = detect_high_return_products(
        return_analysis
    )

    sales_anomalies = detect_sales_anomalies(
        daily_performance
    )
    store_sales_anomalies = detect_sales_anomalies(
        analyze_daily_performance(data, by_store=True)
    )

    # 5. Combine analysis results
    analysis_results = {
        "business_kpis": business_kpis,
        "monthly_performance": monthly_performance,
        "product_performance": product_performance,
        "popular_low_margin": popular_low_margin,
        "hidden_high_margin": hidden_high_margin,
        "loss_making_products": loss_making_products,
        "store_performance": store_performance,
        "promotion_performance": promotion_performance,
        "return_analysis": return_analysis,
        "high_return_products": high_return_products,
        "daily_performance": daily_performance,
        "sales_anomalies": sales_anomalies,
        "store_sales_anomalies": store_sales_anomalies
    }

    # 6. Generate recommendations
    recommendations = generate_recommendations(
        analysis_results
    )

    # 7. Return combined results
    return {
        "metadata": {
            "total_records": len(data),
            "total_stores": data["Store"].nunique(),
            "total_products": data["ProductID"].nunique(),
            "start_date": data["Date"].min(),
            "end_date": data["Date"].max()
        },
        "analysis": analysis_results,
        "recommendations": recommendations
    }


def run_sales_forecast(store_id, days=7):

    return forecast_future_sales(store_id, days)
