"""
KPI Analytics Engine
Computes all dashboard KPIs from processed data.
Outputs JSON for the HTML dashboard.
"""

import pandas as pd
import numpy as np
import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data", "processed")


def load_data():
    """Load all processed datasets."""
    sales = pd.read_csv(os.path.join(DATA_DIR, "fact_sales.csv"))
    sales["OrderDate"] = pd.to_datetime(sales["OrderDate"])
    customers = pd.read_csv(os.path.join(DATA_DIR, "dim_customer.csv"))
    products = pd.read_csv(os.path.join(DATA_DIR, "dim_product.csv"))
    return sales, customers, products


def compute_kpis(sales, customers, products):
    """Compute all dashboard KPIs."""
    kpis = {}

    # Core metrics
    kpis["total_revenue"] = round(sales["Revenue"].sum(), 2)
    kpis["total_profit"] = round(sales["Profit"].sum(), 2)
    kpis["total_orders"] = sales["OrderID"].nunique()
    kpis["total_customers"] = sales["CustomerID"].nunique()
    kpis["avg_order_value"] = round(kpis["total_revenue"] / kpis["total_orders"], 2)
    kpis["gross_margin_pct"] = round(kpis["total_profit"] / kpis["total_revenue"] * 100, 1)

    # Monthly revenue trend
    monthly = sales.groupby(sales["OrderDate"].dt.to_period("M")).agg(
        revenue=("Revenue", "sum"),
        profit=("Profit", "sum"),
        orders=("OrderID", "nunique"),
        customers=("CustomerID", "nunique"),
    ).reset_index()
    monthly["OrderDate"] = monthly["OrderDate"].astype(str)
    kpis["monthly_trend"] = monthly.to_dict("records")

    # Revenue by country
    merged = sales.merge(customers[["CustomerID", "Country", "CountryName"]], on="CustomerID", how="left")
    country_rev = merged.groupby(["Country", "CountryName"]).agg(
        revenue=("Revenue", "sum"),
        orders=("OrderID", "nunique"),
        customers=("CustomerID", "nunique"),
    ).reset_index()
    country_rev["share_pct"] = round(country_rev["revenue"] / country_rev["revenue"].sum() * 100, 1)
    kpis["country_breakdown"] = country_rev.round(2).to_dict("records")

    # Revenue by category
    merged_prod = sales.merge(products[["ProductID", "Category"]], on="ProductID", how="left")
    cat_rev = merged_prod.groupby("Category").agg(
        revenue=("Revenue", "sum"),
        profit=("Profit", "sum"),
        orders=("OrderID", "nunique"),
    ).reset_index().sort_values("revenue", ascending=False)
    cat_rev["margin_pct"] = round(cat_rev["profit"] / cat_rev["revenue"] * 100, 1)
    kpis["category_breakdown"] = cat_rev.round(2).to_dict("records")

    # Revenue by channel
    channel_rev = sales.groupby("Channel").agg(
        revenue=("Revenue", "sum"),
        orders=("OrderID", "nunique"),
    ).reset_index().sort_values("revenue", ascending=False)
    channel_rev["share_pct"] = round(channel_rev["revenue"] / channel_rev["revenue"].sum() * 100, 1)
    kpis["channel_breakdown"] = channel_rev.round(2).to_dict("records")

    # Customer segments
    merged_seg = sales.merge(customers[["CustomerID", "Segment"]], on="CustomerID", how="left")
    seg_rev = merged_seg.groupby("Segment").agg(
        revenue=("Revenue", "sum"),
        customers=("CustomerID", "nunique"),
    ).reset_index().sort_values("revenue", ascending=False)
    seg_rev["rev_per_customer"] = round(seg_rev["revenue"] / seg_rev["customers"], 2)
    kpis["segment_breakdown"] = seg_rev.round(2).to_dict("records")

    # Top 10 products
    prod_rev = sales.merge(products[["ProductID", "ProductName", "Category"]], on="ProductID", how="left")
    top_products = prod_rev.groupby(["ProductID", "ProductName", "Category"]).agg(
        revenue=("Revenue", "sum"),
        units=("Quantity", "sum"),
    ).reset_index().sort_values("revenue", ascending=False).head(10)
    kpis["top_products"] = top_products.round(2).to_dict("records")

    return kpis


def main():
    print("Computing Sales Analytics KPIs...")
    sales, customers, products = load_data()
    kpis = compute_kpis(sales, customers, products)

    # Save KPIs as JSON
    output_path = os.path.join(DATA_DIR, "dashboard_kpis.json")
    with open(output_path, "w") as f:
        json.dump(kpis, f, indent=2, default=str)

    print(f"\nKey Metrics:")
    print(f"  Total Revenue: EUR {kpis['total_revenue']:,.2f}")
    print(f"  Total Profit: EUR {kpis['total_profit']:,.2f}")
    print(f"  Gross Margin: {kpis['gross_margin_pct']}%")
    print(f"  Total Orders: {kpis['total_orders']:,}")
    print(f"  Active Customers: {kpis['total_customers']:,}")
    print(f"  Avg Order Value: EUR {kpis['avg_order_value']:,.2f}")
    print(f"\nKPIs saved to: {output_path}")
    return kpis


if __name__ == "__main__":
    main()
