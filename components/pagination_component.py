from playwright.sync_api import Page
from components.base_component import BaseComponent


class PaginationComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page, page.locator('//ul[@class="pagination"]'))

    def click_by_name(self, name):
        self.wrapper.get_by_text(name).click()