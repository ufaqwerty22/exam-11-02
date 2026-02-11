from playwright.sync_api import Page

from pages.base_page import BasePage
from components.header_component import HeaderComponent
from components.categories_component import CategoriesComponent
from components.catalog_component import CatalogComponent
from components.pagination_component import PaginationComponent
from components.footer_component import FooterComponent


class StorePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page, 'https://www.demoblaze.com')

    def get_header_component(self):
        return HeaderComponent(self.page)

    def get_categories_component(self):
        return CategoriesComponent(self.page)

    def get_catalog_component(self):
        return CatalogComponent(self.page)

    def get_pagination_component(self):
        return PaginationComponent(self.page)

    def get_footer_component(self):
        return FooterComponent(self.page)
