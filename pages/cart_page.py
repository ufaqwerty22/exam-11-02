from playwright.sync_api import Page
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page, 'https://www.demoblaze.com/cart.html')

    def click_place_order(self):
        self.page.locator('//button[contains(text(), "Place Order")]').click()

    def get_form(self):
        return self.page.locator('(//div[@class="modal-content"])[3]')