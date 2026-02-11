from playwright.sync_api import Page, Locator
from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class ProductCardComponent(BaseComponent):
    def __init__(self, page: Page, wrapper: Locator):
        super().__init__(page, wrapper)
        self.name = ButtonControl(self.page, self.wrapper.locator('//*[contains(@class, "hrefch")]'))
        self.image = ButtonControl(self.page, self.wrapper.locator('//img[contains(@class, "img-fluid")]'))

    def get_name_of_product(self):
        return self.name

    def get_image(self):
        return self.image

    # def click_name(self):
    #     self.name.click()
    #
    # def click_image(self):