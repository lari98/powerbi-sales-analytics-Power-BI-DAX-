"""
Dashboard Builder
Generates a self-contained interactive HTML dashboard from KPI data.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data", "processed")
DOCS_DIR = os.path.join(BASE_DIR, "docs")


def build_dashboard():
    """Build interactive HTML dashboard."""
    os.makedirs(DOCS_DIR, exist_ok=True)

    # Load KPIs
    with open(os.path.join(DATA_DIR, "dashboard_kpis.json"), "r") as f:
        kpis = json.load(f)

    # Extract data for charts
    monthly = kpis["monthly_trend"]
    months = [m["OrderDate"] for m in monthly]
    revenue_data = [round(m["revenue"], 0) for m in monthly]
    profit_data = [round(m["profit"], 0) for m in monthly]
    orders_data = [m["orders"] for m in monthly]

    country_labels = [c["CountryName"] for c in kpis["country_breakdown"]]
    country_values = [round(c["revenue"], 0) for c in kpis["country_breakdown"]]

    cat_labels = [c["Category"] for c in kpis["category_breakdown"]]
    cat_values = [round(c["revenue"], 0) for c in kpis["category_breakdown"]]
    cat_margins = [c["margin_pct"] for c in kpis["category_breakdown"]]

    channel_labels = [c["Channel"] for c in kpis["channel_breakdown"]]
    channel_values = [round(c["share_pct"], 1) for c in kpis["channel_breakdown"]]

    seg_labels = [s["Segment"] for s in kpis["segment_breakdown"]]
    seg_revenue = [round(s["revenue"], 0) for s in kpis["segment_breakdown"]]
    seg_customers = [s["customers"] for s in kpis["segment_breakdown"]]

    top_prod_names = [p["ProductName"][:25] for p in kpis["top_products"]]
    top_prod_revenue = [round(p["revenue"], 0) for p in kpis["top_products"]]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sales Analytics Dashboard | DACH Region</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif; background: #f0f2f5; color: #1a1a2e; }}
        .header {{ background: linear-gradient(135deg, #1B3A5C 0%, #2C7BE5 100%); color: white; padding: 25px 30px; }}
        .header h1 {{ font-size: 24px; font-weight: 600; }}
        .header p {{ opacity: 0.8; font-size: 14px; margin-top: 4px; }}
        .container {{ max-width: 1400px; margin: 0 auto; padding: 20px; }}
        .kpi-row {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 15px; margin-bottom: 20px; }}
        .kpi-card {{ background: white; border-radius: 10px; padding: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); border-left: 4px solid #2C7BE5; }}
        .kpi-card .label {{ font-size: 12px; text-transform: uppercase; color: #666; letter-spacing: 0.5px; }}
        .kpi-card .value {{ font-size: 28px; font-weight: 700; margin-top: 8px; color: #1B3A5C; }}
        .kpi-card .sub {{ font-size: 12px; color: #999; margin-top: 4px; }}
        .chart-grid {{ display: grid; grid-template-columns: 2fr 1fr; gap: 20px; margin-bottom: 20px; }}
        .chart-grid-equal {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }}
        .chart-card {{ background: white; border-radius: 10px; padding: 20px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }}
        .chart-card h3 {{ font-size: 16px; color: #1B3A5C; margin-bottom: 15px; font-weight: 600; }}
        canvas {{ max-height: 300px; }}
        .footer {{ text-align: center; color: #999; font-size: 12px; padding: 20px; }}
        @media (max-width: 1200px) {{ .kpi-row {{ grid-template-columns: repeat(3, 1fr); }} }}
        @media (max-width: 768px) {{ .kpi-row {{ grid-template-columns: repeat(2, 1fr); }} .chart-grid, .chart-grid-equal {{ grid-template-columns: 1fr; }} }}
    </style>
</head>
<body>
    <div class="header">
        <h1>Sales Analytics Dashboard</h1>
        <p>DACH Region | E-Commerce Performance Overview</p>
    </div>

    <div class="container">
        <div class="kpi-row">
            <div class="kpi-card">
                <div class="label">Total Revenue</div>
                <div class="value">EUR {kpis['total_revenue']/1000000:.1f}M</div>
                <div class="sub">All channels combined</div>
            </div>
            <div class="kpi-card" style="border-color:#00D97E;">
                <div class="label">Gross Profit</div>
                <div class="value" style="color:#00D97E;">EUR {kpis['total_profit']/1000000:.1f}M</div>
                <div class="sub">Margin: {kpis['gross_margin_pct']}%</div>
            </div>
            <div class="kpi-card" style="border-color:#6F42C1;">
                <div class="label">Total Orders</div>
                <div class="value" style="color:#6F42C1;">{kpis['total_orders']:,}</div>
                <div class="sub">Across all regions</div>
            </div>
            <div class="kpi-card" style="border-color:#F6C343;">
                <div class="label">Active Customers</div>
                <div class="value" style="color:#F6C343;">{kpis['total_customers']:,}</div>
                <div class="sub">DACH region</div>
            </div>
            <div class="kpi-card" style="border-color:#E63757;">
                <div class="label">Avg Order Value</div>
                <div class="value" style="color:#E63757;">EUR {kpis['avg_order_value']:,.0f}</div>
                <div class="sub">Per transaction</div>
            </div>
            <div class="kpi-card" style="border-color:#00B8D9;">
                <div class="label">Products</div>
                <div class="value" style="color:#00B8D9;">{len(kpis['category_breakdown'])} cat</div>
                <div class="sub">Active categories</div>
            </div>
        </div>

        <div class="chart-grid">
            <div class="chart-card">
                <h3>Monthly Revenue & Profit Trend</h3>
                <canvas id="trendChart"></canvas>
            </div>
            <div class="chart-card">
                <h3>Revenue by Country</h3>
                <canvas id="countryChart"></canvas>
            </div>
        </div>

        <div class="chart-grid-equal">
            <div class="chart-card">
                <h3>Category Performance</h3>
                <canvas id="categoryChart"></canvas>
            </div>
            <div class="chart-card">
                <h3>Channel Distribution</h3>
                <canvas id="channelChart"></canvas>
            </div>
        </div>

        <div class="chart-grid">
            <div class="chart-card">
                <h3>Top 10 Products by Revenue</h3>
                <canvas id="topProductsChart"></canvas>
            </div>
            <div class="chart-card">
                <h3>Customer Segments</h3>
                <canvas id="segmentChart"></canvas>
            </div>
        </div>
    </div>

    <div class="footer">
        Sales Analytics Dashboard | Built by Muhammad Umer Lari | Python + Chart.js
    </div>

    <script>
        const colors = {{
            primary: '#2C7BE5', success: '#00D97E', warning: '#F6C343',
            danger: '#E63757', purple: '#6F42C1', cyan: '#00B8D9',
            dark: '#1B3A5C', light: '#E3EBF6'
        }};

        // Revenue Trend
        new Chart(document.getElementById('trendChart'), {{
            type: 'line',
            data: {{
                labels: {json.dumps(months)},
                datasets: [{{
                    label: 'Revenue',
                    data: {json.dumps(revenue_data)},
                    borderColor: colors.primary,
                    backgroundColor: colors.light,
                    fill: true, tension: 0.3, borderWidth: 2
                }}, {{
                    label: 'Profit',
                    data: {json.dumps(profit_data)},
                    borderColor: colors.success,
                    backgroundColor: 'rgba(0,217,126,0.1)',
                    fill: true, tension: 0.3, borderWidth: 2
                }}]
            }},
            options: {{
                responsive: true, maintainAspectRatio: true,
                plugins: {{ legend: {{ position: 'top' }} }},
                scales: {{ y: {{ beginAtZero: true, ticks: {{ callback: v => 'EUR ' + (v/1000).toFixed(0) + 'K' }} }} }}
            }}
        }});

        // Country Pie
        new Chart(document.getElementById('countryChart'), {{
            type: 'doughnut',
            data: {{
                labels: {json.dumps(country_labels)},
                datasets: [{{ data: {json.dumps(country_values)}, backgroundColor: [colors.primary, colors.danger, colors.warning] }}]
            }},
            options: {{ responsive: true, plugins: {{ legend: {{ position: 'bottom' }} }} }}
        }});

        // Category Bar
        new Chart(document.getElementById('categoryChart'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(cat_labels)},
                datasets: [{{
                    label: 'Revenue (EUR)',
                    data: {json.dumps(cat_values)},
                    backgroundColor: [colors.primary, colors.success, colors.purple, colors.warning, colors.cyan]
                }}]
            }},
            options: {{
                responsive: true, indexAxis: 'y',
                scales: {{ x: {{ ticks: {{ callback: v => 'EUR ' + (v/1000000).toFixed(1) + 'M' }} }} }}
            }}
        }});

        // Channel Pie
        new Chart(document.getElementById('channelChart'), {{
            type: 'pie',
            data: {{
                labels: {json.dumps(channel_labels)},
                datasets: [{{ data: {json.dumps(channel_values)}, backgroundColor: [colors.primary, colors.success, colors.warning, colors.purple] }}]
            }},
            options: {{ responsive: true, plugins: {{ legend: {{ position: 'bottom' }} }} }}
        }});

        // Top Products
        new Chart(document.getElementById('topProductsChart'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(top_prod_names)},
                datasets: [{{
                    label: 'Revenue (EUR)',
                    data: {json.dumps(top_prod_revenue)},
                    backgroundColor: colors.primary
                }}]
            }},
            options: {{
                responsive: true, indexAxis: 'y',
                scales: {{ x: {{ ticks: {{ callback: v => 'EUR ' + (v/1000).toFixed(0) + 'K' }} }} }}
            }}
        }});

        // Segments
        new Chart(document.getElementById('segmentChart'), {{
            type: 'bar',
            data: {{
                labels: {json.dumps(seg_labels)},
                datasets: [{{
                    label: 'Revenue (EUR)',
                    data: {json.dumps(seg_revenue)},
                    backgroundColor: [colors.primary, colors.success, colors.warning, colors.purple]
                }}]
            }},
            options: {{
                responsive: true,
                scales: {{ y: {{ ticks: {{ callback: v => 'EUR ' + (v/1000000).toFixed(1) + 'M' }} }} }}
            }}
        }});
    </script>
</body>
</html>"""

    output_path = os.path.join(DOCS_DIR, "dashboard.html")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Dashboard built: {output_path}")
    return output_path


if __name__ == "__main__":
    build_dashboard()
