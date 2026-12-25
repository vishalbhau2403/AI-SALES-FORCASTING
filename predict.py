"""
Inference & Multi-Horizon Demand Forecasting Interface
Wraps the enterprise forecasting engine for both modular imports and legacy script compatibility.
"""
import os
import joblib
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional

from src.config import BEST_MODEL_PATH
from src.forecaster import Forecaster

_forecaster_instance: Optional[Forecaster] = None

def get_forecaster() -> Forecaster:
    global _forecaster_instance
    if _forecaster_instance is None:
        _forecaster_instance = Forecaster()
    return _forecaster_instance


def load_trained_model():
    """Legacy helper function."""
    if not os.path.exists(BEST_MODEL_PATH):
        raise FileNotFoundError(f"Model file '{BEST_MODEL_PATH}' not found. Please train models first.")
    return joblib.load(BEST_MODEL_PATH)


def predict_sales(
    date_str: str,
    product_name: str = "UltraBook Pro 15",
    region_name: str = "North",
    category: str = "Electronics",
    actual_price: float = 1299.0,
    discount_percent: float = 0.0,
    promotion_active: int = 0,
    marketing_spend: float = 150.0
) -> Dict[str, Any]:
    """
    Predicts sales revenue and unit demand for a specific SKU, date, and marketing conditions.
    """
    forecaster = get_forecaster()
    res = forecaster.predict_single(
        date_str=date_str,
        product_name=product_name,
        region_name=region_name,
        discount_percent=discount_percent,
        actual_price=actual_price,
        marketing_spend=marketing_spend,
        promotion_active=promotion_active
    )
    return {
        "Predicted_Sales": res["Predicted_Sales_USD"],
        "Estimated_Units": res["Estimated_Units"],
        "Gross_Profit": res["Gross_Profit_USD"],
        "Gross_Margin_Pct": res["Gross_Margin_Percent"],
        "Date": res["Date"],
        "Product": res["Product"],
        "Region": res["Region"]
    }


def forecast_range(
    start_date: str,
    days_count: int = 14,
    product_name: str = "UltraBook Pro 15",
    region_name: str = "North",
    category: str = "Electronics",
    actual_price: float = 1299.0,
    discount_percent: float = 0.0,
    promotion_active: int = 0,
    marketing_spend: float = 150.0
) -> List[Dict[str, Any]]:
    """
    Generates a multi-day sales forecast horizon with 95% confidence intervals.
    """
    forecaster = get_forecaster()
    df_res = forecaster.forecast_horizon(
        start_date=start_date,
        horizon_days=days_count,
        product_name=product_name,
        region_name=region_name,
        discount_percent=discount_percent,
        marketing_spend=marketing_spend
    )

    results = []
    for _, row in df_res.iterrows():
        results.append({
            "Date": row["Date"].strftime("%Y-%m-%d"),
            "Product": row["Product"],
            "Region": row["Region"],
            "Forecast_Sales": row["Forecast_Sales_USD"],
            "Forecast_Units": int(row["Forecast_Units"]),
            "CI_Lower": row["CI_Lower_USD"],
            "CI_Upper": row["CI_Upper_USD"],
            "Cumulative_Sales": row["Cumulative_Sales_USD"],
            "Cumulative_Units": int(row["Cumulative_Units"])
        })
    return results


def check_inventory_and_alert(
    product_name: str,
    current_stock: int,
    lead_time_days: int = 14,
    safety_stock_buffer: int = 40,
    reorder_point: int = 120,
    daily_burn_rate: float = 15.0
) -> Dict[str, Any]:
    """
    Evaluates stockout risk and returns supply chain alerts.
    """
    days_left = round(current_stock / max(0.1, daily_burn_rate), 1)
    
    if current_stock < safety_stock_buffer:
        status = "🚨 CRITICAL_STOCKOUT_RISK"
        msg = f"Stock ({current_stock}) below safety buffer ({safety_stock_buffer}). Depletion in ~{days_left} days!"
        action = "Expedited procurement order required immediately."
    elif current_stock <= reorder_point:
        status = "⚠️ REORDER_RECOMMENDED"
        msg = f"Stock ({current_stock}) reached Reorder Point ({reorder_point})."
        action = f"Place standard purchase order (Lead time: {lead_time_days} days)."
    else:
        status = "✅ HEALTHY_OPTIMAL"
        msg = f"Stock level ({current_stock}) is optimal. ~{days_left} days of supply."
        action = "No immediate replenishment required."

    return {
        "Product": product_name,
        "Current_Stock": current_stock,
        "Daily_Burn_Rate": round(daily_burn_rate, 1),
        "Days_Until_Stockout": days_left,
        "Reorder_Point": reorder_point,
        "Safety_Stock": safety_stock_buffer,
        "Status": status,
        "Message": msg,
        "Recommended_Action": action
    }
