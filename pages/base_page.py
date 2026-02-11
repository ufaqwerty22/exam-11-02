from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page, url: str):
        self.page: Page = page
        self.url: str = url

    def open_site(self):
        return self.page.goto(self.url)

    def get_current_url(self):
        return self.page.url