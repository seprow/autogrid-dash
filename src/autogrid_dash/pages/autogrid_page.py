from dash import html
from .page_handler import Page


class AutoGridPage(Page):

    def render(self):
        return html.Div(
            [
                html.H3("AutoGrid", className="default-page"),
            ],
            className="page-content"
        )