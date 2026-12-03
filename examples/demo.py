# & ".\.venv\Scripts\python.exe" -m pip install -e .

from dash import html
import numpy as np
from autogrid_dash import Dashboard, DashboardConfig, AutoGrid, Page, normalize_fig
from autogrid_dash.charts import create_bar_chart, create_scatter_plot

from overview_page import OverviewPage
from table_page import Table

class Config(DashboardConfig):
    SIDEBAR_ITEMS = [
        {"name": "Table",  "id": "table"},
        {"name": "Overview", "id": "overview"},
        {"name": "Revenue & Profit",  "id": "revenue"},
        {"name": "Customer Intelligence",  "id": "customer"},
        {"name": "Product Performance",  "id": "product"},
        {"name": "Geographic Analysis",  "id": "geo"},
        {"name": "Target Tracking",  "id": "target"},
        {"name": "Risk Analysis",  "id": "risk"},
        {"name": "Forecasting",  "id": "forecast"},
    ]
    DASHBOARD_TITLE = "Business Intelligence Dashboard"
    DASHBOARD_SUBTITLE = "داشبورد هوش تجاری"

# kpi can be None
kpis = [
        {"title": "Total Revenue", "value": "$2.85M", "change": "▲ 12.6% vs PY"},
        {"title": "Total Profit", "value": "$426.8K", "change": "▲ 8.7% vs PY"},
        {"title": "Profit Margin", "value": "14.96%", "change": "▼ 2.1% vs PY"},
        {"title": "Total Orders", "value": "18,735", "change": "▲ 10.3% vs PY"},
        {"title": "Avg Order Value", "value": "$152.01", "change": "▲ 2.1% vs PY"},
        {"title": "Repeat Customer Rate", "value": "28.43%", "change": "▲ 5.3% vs PY"},
    ]


if __name__ == "__main__":
    dashboard = Dashboard(config=Config(), kpi=kpis, theme='default')
    # print(dashboard.page_registry.get_all_page_ids())

    dashboard.register_custom_page("overview", OverviewPage)
    dashboard.register_custom_page("table", Table)
    dashboard.run()

