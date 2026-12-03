from abc import ABC
from dash import html, dash_table, dcc
import dash_bootstrap_components as dbc
import pandas as pd
from autogrid_dash.pages import Page
import dash
from dash import dash_table, html, dcc
import pandas as pd
import plotly.express as px

df = px.data.gapminder().query("year == 2007")

family = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Vazirmatn', 'Vazir', 'IRANSans', 'Tahoma', sans-serif"

table = html.Div(
    style={
        'background': 'var(--bg)',
        'minHeight': '100vh',
        'padding': '40px',
        'fontFamily': family
    },
    children=[
        html.H1(
            '',
            style={'color': 'var(--text)', 'textAlign': 'center', 'marginBottom': '30px'}
        ),
        
        dash_table.DataTable(
            id='glass-table',
            columns=[{"name": i, "id": i} for i in df.columns],
            data=df.to_dict('records'),
            
            style_table={
                'overflowX': 'auto',
                'borderRadius': '16px',
                'backdropFilter': 'blur(12px)',
                'background': 'var(--bg-card)',
                'border': '1px solid var(--bg-sidebar)'
            },
            
            style_header={
                'backgroundColor': 'var(--bg-card)',
                'color': 'var(--text)',
                'fontWeight': 'bold',
                'textAlign': 'center',
                'border': '1px solid var(--bg-sidebar)',
                'fontFamily': family,
                'fontSize': '14px'
            },
            
            style_cell={
                'textAlign': 'center',
                'backgroundColor': 'rgba(30, 41, 59, 0.4)',
                'color': 'var(--text)',
                'border': '1px solid rgba(255, 255, 255, 0.05)',
                'padding': '12px',
                'fontFamily': family,
                'fontSize': '12px'
            },
            
            style_data_conditional=[
                {'if': {'row_index': 'odd'}, 'backgroundColor': 'rgba(255, 255, 255, 0.02)'},
                {'if': {'column_id': 'lifeExp'}, 'color': '#4ade80'},
                {'if': {'column_id': 'gdpPercap'}, 'color': '#fbbf24'}
            ],
            
            sort_action='native',
            filter_action='native',
            page_size=10,
            page_action='native',
            
            style_cell_conditional=[{
                'if': {'column_id': 'country'},
                'textAlign': 'left'
            }]
        )
    ]
)

class Table(Page):
    def render(self):
        return table