from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from commons.test_data.log_management.user_log_data import *

import time, allure

class UserLogPage(BasePage):
    """
    後台 使用者日誌頁面
    """
    url = "/Manage/record/user"

    def __init__(self, page: Page, route: str=url) -> None:
        super().__init__(page, route)
        self.page = page
        self.base_page = BasePage(page)


        self.date_picker = self.page.locator('.css-1szoi3s')
        self.daily_report_button = self.page.locator('.css-1e4ry58')
        self.monthly_report_button = self.page.locator('.css-1e4ry58')
        self.yearly_report_button = self.page.locator('.css-1tyrvm9')
        self.choose_log_category_dropdown = self.page.locator('.css-1jf37tt').nth(1)
        self.choose_log_category_list = self.page.locator('.css-17vgizd')
        self.choose_category_content_dropdown = self.page.locator('.css-1jf37tt').nth(2)
        self.choose_category_content_list = self.page.locator('.css-17vgizd ul')
        self.search_button = self.page.locator('.css-fhff87')
        self.user_log_list = self.page.locator('.css-cd4f4a tr').nth(0)

    def search_user_log(self, log_category, category_content, desc):
        """搜尋使用者日誌內容"""
        self.choose_log_category_dropdown.click()
        self.choose_log_category_list.get_by_role("option", name = log_category).click()
        # self.choose_category_content_dropdown.click()
        # self.choose_category_content_list.get_by_role("option", name = category_content).scroll_into_view_if_needed()
        self.search_button.click()
        self.base_page.check_contain_text(
            self.user_log_list,
            desc
        )

