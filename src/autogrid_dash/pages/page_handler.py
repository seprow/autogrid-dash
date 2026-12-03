from abc import ABC, abstractmethod
import importlib
import inspect
from pathlib import Path
from dash import html


class Page(ABC):
    
    def __init__(self, config):
        self.config = config
    
    @abstractmethod
    def render(self):
        pass
    
    def get_container(self):
        return html.Div(
            self.render(), 
            className="page-content"
        )


class DefaultPage(Page):
 
    def render(self):
        return html.Div([
            html.H3("Welcome to Dashboard", className="default-page"),
            html.P("Select a menu item from sidebar", className="default-page"),
        ], className="page-content")


class PageRegistry:
    """
    Manages dashboard pages through automatic discovery or manual registration.
    """
    def __init__(self, config):

        self.config = config
        self.pages = {}
        self._load_pages()
    
    def _load_pages(self):
        """
        Automatically discover and register page classes.

        Searches the current pages directory for modules matching
        '*_page.py'. Classes defined in these modules that inherit from Page
        are registered using their module filenames as page IDs.

        Note:
            Page IDs must match the corresponding IDs defined in
            config.SIDEBAR_ITEMS.

        Example:
            autogrid_dash/pages/overview_page.py
            -> self.pages['overview'] = OverviewPage
        """

        pages_dir = Path(__file__).resolve().parent
        
        if pages_dir.exists():
            for page_file in pages_dir.glob("*_page.py"):
                module_name = f"autogrid_dash.pages.{page_file.stem}"
                try:
                    module = importlib.import_module(module_name)
                    for name, obj in inspect.getmembers(module):
                        if (inspect.isclass(obj) and issubclass(obj, Page) 
                            and obj != Page and obj != DefaultPage):
                            page_id = page_file.stem.replace("_page", "")
                            self.pages[page_id] = obj
                except Exception as e:
                    print(f"Error loading page {page_file}: {e}")
        
    
    def register_page(self, page_id, page_class):
        """
        Manually register a page class.

        Args:
            page_id (str): Unique identifier used to retrieve the page.
            page_class (type): Concrete Page subclass to register.
        """
        if issubclass(page_class, Page):
            self.pages[page_id] = page_class
    
    def get_page(self, page_id):
        page_class = self.pages.get(page_id)
        if page_class:
            return page_class(self.config)
        return DefaultPage(self.config)
    
    def get_all_page_ids(self):
        return list(self.pages.keys())
    

