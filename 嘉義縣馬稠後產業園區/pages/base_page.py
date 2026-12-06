from playwright.sync_api import Page

from commons.variables import BASE_URL

class BasePage:
    def __init__(self, page: Page, route: str) -> None:
        self.page = page
        self.route = route

    def navigate(self):
        self.page.goto(BASE_URL + self.route)
        # self.page.wait_for_load_state('networkidle')
        self.page.wait_for_timeout(100)

