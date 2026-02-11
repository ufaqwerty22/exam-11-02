from playwright.sync_api import Page
from components.base_component import BaseComponent


class CategoriesComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page, page.locator('//div[@class="list-group"]'))

    def get_categories_by_name(self, name):
        return self.wrapper.get_by_text(name)