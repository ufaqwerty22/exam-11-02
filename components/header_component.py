from playwright.sync_api import Page
from components.base_component import BaseComponent
from controls.button_control import ButtonControl


class HeaderComponent(BaseComponent):
    def __init__(self, page: Page):
        super().__init__(page, page.locator('//*[contains(@class, "navbar")]'))
        self.logo_button = ButtonControl(self.page, self.wrapper.locator('#nava'))

    def click_logo(self):
        self.logo_button.click()

    def click_by_text(self, text):
        self.wrapper.get_by_text(text).click()