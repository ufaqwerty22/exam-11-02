from playwright.sync_api import Page
from components.base_component import BaseComponent
from components.product_card import ProductCardComponent
from controls.button_control import ButtonControl


class CatalogComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page, page.locator('#tbodyid'))

    def get_product_by_name(self, name):
        return ProductCardComponent(self.page, self.wrapper.locator
        (f'//a[contains(text(), "{name}")]//ancestor::div[@class="card h-100"]'))