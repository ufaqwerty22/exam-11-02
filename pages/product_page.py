from playwright.sync_api import Page, Locator
from pages.base_page import BasePage
from controls.button_control import ButtonControl
from components.header_component import HeaderComponent


class ProductPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page, 'https://www.demoblaze.com/prod.html')
        self.add_to_cart = ButtonControl(self.page, page.locator('//a[contains(text(), "Add to cart")]'))

    def get_header_component(self):
        return HeaderComponent(self.page)

    def click_add_to_cart(self):
        self.add_to_cart.click()