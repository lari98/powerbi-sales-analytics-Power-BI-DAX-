# Power BI Sales Analytics

## Overview
A comprehensive sales analytics solution for a DACH e-commerce company, featuring Python data preparation, DAX measure library, and an interactive HTML dashboard prototype. Demonstrates the full analytics workflow from raw data to executive-level insights.

## Key Features
- **Python ETL**: Data cleaning, transformation, and preparation for Power BI
- **DAX Measures Library**: 30+ production-ready DAX formulas for common KPIs
- **Interactive Dashboard**: Self-contained HTML/JS dashboard (no Power BI license needed)
- **Executive KPIs**: Revenue, profit, customer metrics, product performance
- **Time Intelligence**: YTD, QTD, MTD, YoY growth, moving averages
- **DACH Market Segmentation**: Country-level analysis for DE/AT/CH

## Tech Stack
- **Python 3.10+** — pandas, numpy for data preparation
- **DAX** — Power BI measure definitions
- **HTML/CSS/JavaScript** — Interactive dashboard prototype
- **Chart.js** — Data visualization

## Project Structure
```
powerbi-sales-analytics/
├── src/
│   ├── data_prep.py              # Data generation and preparation
│   ├── build_dashboard.py        # HTML dashboard generator
│   └── analytics.py              # KPI calculation engine
├── dax/
│   ├── revenue_measures.dax      # Revenue & profit DAX formulas
│   ├── customer_measures.dax     # Customer analytics DAX formulas
│   └── time_intelligence.dax     # Time intelligence DAX patterns
├── data/
│   ├── raw/                      # Source data
│   └── processed/                # Power BI-ready data
├── docs/
│   └── dashboard.html            # Interactive dashboard
├── requirements.txt
└── README.md
```

## Quick Start
```bash
pip install -r requirements.txt

# Generate sample data and prepare for Power BI
python src/data_prep.py

# Calculate KPIs
python src/analytics.py

# Build interactive dashboard
python src/build_dashboard.py

# Open dashboard
open docs/dashboard.html
```

## DAX Measures Included
| Category | Measures |
|----------|----------|
| Revenue | Total Revenue, Gross Profit, Net Revenue, Avg Order Value |
| Growth | YoY Growth %, MoM Growth %, QoQ Growth % |
| Time Intel | YTD Revenue, MTD Revenue, Running Total, Moving Avg |
| Customer | New Customers, Returning %, CLV, Churn Rate |
| Product | Top N Products, Category Share %, ABC Classification |

## Relevance to DACH Market
- Power BI is the #1 BI tool in German enterprises
- DAX skills are highly sought after by consulting firms
- DACH-specific data model with EUR currency and regional segmentation
- Demonstrates end-to-end analytics project delivery

## Author
Muhammad Umer Lari — Data Analyst | Analytics Engineer
