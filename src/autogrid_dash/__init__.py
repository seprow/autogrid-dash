from .dashboard import Dashboard
from .config import DashboardConfig
from .grid_system import AutoGrid
from .pages import Page, DefaultPage, PageRegistry
from .components import (
    create_kpi_card, 
    create_kpi_row, 
    create_chart_card, 
    format_number, 
    normalize_fig
)

__version__ = "0.2.0"
__all__ = [
    "Dashboard", 
    "DashboardConfig", 
    "AutoGrid", 
    "Page", 
    "DefaultPage", 
    "PageRegistry",
    "create_kpi_card", 
    "create_kpi_row", 
    "create_chart_card", 
    "format_number", 
    "normalize_fig"
]
