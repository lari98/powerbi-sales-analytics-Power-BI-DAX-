"""
Data Preparation for Power BI Sales Analytics
Generates and prepares sales data optimized for Power BI import.
"""

import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

np.random.seed(42)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")


def generate_date_table():
    """Generate a complete date dimension table for Power BI."""
    dates = pd.date_range("2023-01-01", "2025-12-31")
    df = pd.DataFrame({
        "Date": dates,
        "Year": dates.year,
        "Quarter": dates.quarter,
        "QuarterLabel": ["Q" + str(q) for q in dates.quarter],
        "Month": dates.month,
        "MonthName": dates.strftime("%B"),
        "MonthShort": dates.strftime("%b"),
        "YearMonth": dates.strftime("%Y-%m"),
        "Week": dates.isocalendar().week.astype(int),
        "DayOfWeek": dates.dayofweek,
        "DayName": dates.strftime("%A"),
        "IsWeekend": dates.dayofweek >= 5,
        "IsCurrentYear": dates.year == 2025,
        "FiscalYear": dates.year,
        "FiscalQuarter": dates.quarter,
    })
    return df


def generate_customers():
    """Generate DACH customer data."""
    n = 3000
    countries = {"DE": 0.60, "AT": 0.22, "CH": 0.18}
    cities = {
        "DE": ["Berlin", "München", "Hamburg", "Frankfurt", "Köln", "Stuttgart", "Düsseldorf", "Leipzig"],
        "AT": ["Wien", "Graz", "Linz", "Salzburg", "Innsbruck"],
        "CH": ["Zürich", "Bern", "Basel", "Genf", "Luzern"],
    }
    segments = ["Enterprise", "Mittelstand", "SMB", "Consumer"]
    segment_weights = [0.10, 0.25, 0.30, 0.35]
    industries = ["Technology", "Manufacturing", "Retail", "Healthcare", "Finance", "Education"]

    records = []
    for i in range(n):
        country = np.random.choice(list(countries.keys()), p=list(countries.values()))
        city = np.random.choice(cities[country])
        reg_date = datetime(2023, 1, 1) + timedelta(days=np.random.randint(0, 900))

        records.append({
            "CustomerID": f"CUST-{i+1:05d}",
            "CustomerName": f"Customer {i+1}",
            "Country": country,
            "CountryName": {"DE": "Deutschland", "AT": "Österreich", "CH": "Schweiz"}[country],
            "City": city,
            "Segment": np.random.choice(segments, p=segment_weights),
            "Industry": np.random.choice(industries),
            "RegistrationDate": reg_date.strftime("%Y-%m-%d"),
            "IsActive": np.random.random() > 0.08,
        })
    return pd.DataFrame(records)


def generate_products():
    """Generate product catalog."""
    categories = {
        "Software": {"items": ["CRM License", "ERP Module", "Analytics Suite", "Security Platform", "Cloud Storage"],
                     "price_range": (100, 5000)},
        "Hardware": {"items": ["Laptop", "Monitor", "Server", "Printer", "Network Switch"],
                     "price_range": (200, 3000)},
        "Services": {"items": ["Consulting", "Training", "Support", "Implementation", "Migration"],
                     "price_range": (500, 10000)},
        "Accessories": {"items": ["Keyboard", "Mouse", "Headset", "Webcam", "Docking Station"],
                        "price_range": (20, 300)},
    }

    records = []
    pid = 1
    for cat, info in categories.items():
        for item in info["items"]:
            for variant in range(np.random.randint(3, 8)):
                price = np.random.uniform(*info["price_range"])
                records.append({
                    "ProductID": f"PROD-{pid:05d}",
                    "ProductName": f"{item} {'Pro' if variant % 2 == 0 else 'Standard'} v{variant+1}",
                    "Category": cat,
                    "SubCategory": item,
                    "ListPrice": round(price, 2),
                    "Cost": round(price * np.random.uniform(0.35, 0.60), 2),
                    "IsActive": True,
                })
                pid += 1
    return pd.DataFrame(records)


def generate_sales(customers, products):
    """Generate 2+ years of sales transactions."""
    n = 80000
    cust_ids = customers["CustomerID"].tolist()
    prod_ids = products["ProductID"].tolist()
    prices = dict(zip(products["ProductID"], products["ListPrice"]))
    costs = dict(zip(products["ProductID"], products["Cost"]))

    channels = ["Direct", "Partner", "Online", "Marketplace"]
    channel_weights = [0.30, 0.25, 0.30, 0.15]

    records = []
    order_id = 1
    for _ in range(n):
        order_date = datetime(2023, 7, 1) + timedelta(
            days=np.random.randint(0, 730),
            hours=np.random.randint(7, 20),
        )

        # Seasonal: higher in Q4
        if order_date.month in [11, 12]:
            if np.random.random() > 0.6:
                new_month = np.random.choice([11, 12])
                try:
                    order_date = order_date.replace(month=new_month)
                except ValueError:
                    order_date = order_date.replace(month=new_month, day=28)

        prod = np.random.choice(prod_ids)
        qty = np.random.choice([1, 1, 1, 2, 3, 5])
        unit_price = prices[prod]
        unit_cost = costs[prod]
        discount = np.random.choice([0, 0, 0, 5, 10, 15, 20, 25])

        records.append({
            "OrderID": f"ORD-{order_id:07d}",
            "OrderDate": order_date.strftime("%Y-%m-%d"),
            "CustomerID": np.random.choice(cust_ids),
            "ProductID": prod,
            "Quantity": qty,
            "UnitPrice": round(unit_price, 2),
            "UnitCost": round(unit_cost, 2),
            "DiscountPct": discount,
            "Revenue": round(unit_price * qty * (1 - discount / 100), 2),
            "Cost": round(unit_cost * qty, 2),
            "Profit": round(unit_price * qty * (1 - discount / 100) - unit_cost * qty, 2),
            "Channel": np.random.choice(channels, p=channel_weights),
        })
        order_id += 1

    return pd.DataFrame(records)


def main():
    os.makedirs(RAW_DIR, exist_ok=True)
    os.makedirs(PROCESSED_DIR, exist_ok=True)

    print("Power BI Sales Analytics - Data Preparation")
    print("=" * 50)

    # Generate data
    print("\n[1/4] Generating date dimension...")
    dates = generate_date_table()
    dates.to_csv(os.path.join(PROCESSED_DIR, "dim_date.csv"), index=False)
    print(f"  dim_date: {len(dates)} rows")

    print("[2/4] Generating customers...")
    customers = generate_customers()
    customers.to_csv(os.path.join(PROCESSED_DIR, "dim_customer.csv"), index=False)
    print(f"  dim_customer: {len(customers)} rows")

    print("[3/4] Generating products...")
    products = generate_products()
    products.to_csv(os.path.join(PROCESSED_DIR, "dim_product.csv"), index=False)
    print(f"  dim_product: {len(products)} rows")

    print("[4/4] Generating sales transactions...")
    sales = generate_sales(customers, products)
    sales.to_csv(os.path.join(PROCESSED_DIR, "fact_sales.csv"), index=False)
    print(f"  fact_sales: {len(sales):,} rows")

    print(f"\n  Total Revenue: EUR {sales['Revenue'].sum():,.2f}")
    print(f"  Total Profit: EUR {sales['Profit'].sum():,.2f}")
    print(f"  Avg Order Value: EUR {sales['Revenue'].mean():,.2f}")
    print(f"  Date Range: {sales['OrderDate'].min()} to {sales['OrderDate'].max()}")
    print(f"\nData ready for Power BI import at: {PROCESSED_DIR}")


if __name__ == "__main__":
    main()
