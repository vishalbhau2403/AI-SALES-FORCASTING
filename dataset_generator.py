import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_retail_sales_data(output_path="dataset/sales.csv", num_records=2500, random_seed=42):
    """
    Generates a realistic multi-year enterprise retail sales dataset.
    Includes temporal trends, seasonality, promotional campaigns,
    holiday spikes, regional distribution, and product categories.
    """
    np.random.seed(random_seed)
    random.seed(random_seed)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    products = [
        {"name": "UltraBook Pro Laptop", "category": "Electronics", "base_price": 1200.0, "base_demand": 15},
        {"name": "Nova 5G Smartphone", "category": "Electronics", "base_price": 750.0, "base_demand": 35},
        {"name": "Noise-Cancelling Headphones", "category": "Audio", "base_price": 180.0, "base_demand": 45},
        {"name": "Smart Fitness Watch", "category": "Wearables", "base_price": 150.0, "base_demand": 40},
        {"name": "Ergonomic Office Chair", "category": "Furniture", "base_price": 280.0, "base_demand": 20},
        {"name": "Mechanical Gaming Keyboard", "category": "Accessories", "base_price": 95.0, "base_demand": 50},
        {"name": "4K Ultra HD Monitor", "category": "Electronics", "base_price": 350.0, "base_demand": 25},
        {"name": "Wireless Charging Pad", "category": "Accessories", "base_price": 35.0, "base_demand": 80},
    ]

    regions = ["North", "South", "East", "West", "Central"]
    cities = {
        "North": ["New Delhi", "Chandigarh", "Jaipur"],
        "South": ["Bengaluru", "Chennai", "Hyderabad"],
        "East": ["Kolkata", "Bhubaneswar", "Patna"],
        "West": ["Mumbai", "Pune", "Ahmedabad"],
        "Central": ["Bhopal", "Indore", "Nagpur"]
    }

    start_date = datetime(2023, 1, 1)
    end_date = datetime(2026, 9, 30)
    total_days = (end_date - start_date).days

    records = []

    # Generate daily records distributed across products and regions
    current_date = start_date
    while current_date <= end_date:
        # Determine day characteristics
        month = current_date.month
        day_of_week = current_date.weekday()
        is_weekend = 1 if day_of_week in [5, 6] else 0
        
        # Holiday / Festival surge periods (Q4 holiday surge, mid-year summer sale, Diwali/Thanksgiving/New Year)
        is_holiday = 0
        if month in [10, 11, 12]:  # Q4 Festive Season
            is_holiday = 1
        elif month == 1 and current_date.day <= 5:  # New Year sale
            is_holiday = 1
        elif month in [7, 8] and current_date.day in [14, 15, 16, 25, 26]:  # Independence / Mid-year sale
            is_holiday = 1

        # Select a random subset of products sold each day
        num_sales_events = random.randint(2, 5)
        chosen_products = random.sample(products, k=min(num_sales_events, len(products)))

        for prod in chosen_products:
            region = random.choice(regions)
            city = random.choice(cities[region])
            
            # Promotion probability
            promo_chance = 0.4 if (is_holiday or is_weekend) else 0.2
            promotion_active = 1 if (random.random() < promo_chance) else 0

            # Discount percentage based on promotion
            if promotion_active:
                discount_percent = random.choice([10, 15, 20, 25, 30])
            else:
                discount_percent = random.choice([0, 0, 0, 5])

            actual_price = round(prod["base_price"] * (1 - (discount_percent / 100.0)), 2)

            # Marketing ad spend ($)
            marketing_spend = round(random.uniform(200, 2500) if promotion_active else random.uniform(50, 600), 2)

            # Demand calculation with seasonal multipliers
            seasonal_multiplier = 1.0
            if is_holiday:
                seasonal_multiplier += random.uniform(0.35, 0.75)
            if is_weekend:
                seasonal_multiplier += random.uniform(0.15, 0.30)
            if promotion_active:
                seasonal_multiplier += random.uniform(0.20, 0.50)

            # Yearly growth trend (5% per year)
            years_passed = (current_date.year - 2023)
            trend_multiplier = 1.0 + (years_passed * 0.08)

            noise = np.random.normal(0, 3)
            quantity = int(max(1, (prod["base_demand"] * seasonal_multiplier * trend_multiplier) + noise))
            sales_amount = round(quantity * actual_price, 2)

            # Warehouse current inventory level
            inventory_level = random.randint(30, 350)

            records.append({
                "Date": current_date.strftime("%Y-%m-%d"),
                "Product": prod["name"],
                "Category": prod["category"],
                "Region": region,
                "City": city,
                "Base_Price": prod["base_price"],
                "Discount_Percent": discount_percent,
                "Actual_Price": actual_price,
                "Quantity": quantity,
                "Sales": sales_amount,
                "Marketing_Spend": marketing_spend,
                "Promotion_Active": promotion_active,
                "Holiday_Season": is_holiday,
                "Weekend_Flag": is_weekend,
                "Current_Stock": inventory_level,
                "Month": month,
                "Quarter": (month - 1) // 3 + 1,
                "Year": current_date.year
            })

        current_date += timedelta(days=1)

    df = pd.DataFrame(records)
    # If more than desired records, sample or take top
    if len(df) > num_records:
        df = df.sample(n=num_records, random_state=random_seed).sort_values("Date").reset_index(drop=True)

    df.to_csv(output_path, index=False)
    print(f"[SUCCESS] Generated {len(df)} authentic retail transaction records.")
    print(f"[SAVED TO] {os.path.abspath(output_path)}")
    return df

if __name__ == "__main__":
    generate_retail_sales_data()
