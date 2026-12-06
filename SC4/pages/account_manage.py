from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.login_page import LoginPage
from commons.test_data.account_data import *

import allure

class AccountManagePage(BasePage):
    """
    後台 帳號管理頁面
    """
    url = "/Manage/Account"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.page = page
        self.login_page = LoginPage(page)
        self.base_page = BasePage(page)

        #新增帳號
        self.add_account_button = self.page.get_by_text('新增帳號')
        self.name_input = self.page.get_by_placeholder('請輸入姓名')
        self.login_account_input = self.page.get_by_placeholder('請輸入登入帳號')
        self.pd_account_input = self.page.get_by_placeholder('請輸入確認密碼')
        self.cellphone_num_input = self.page.get_by_placeholder('請輸入電話號碼')
        self.email_input = self.page.get_by_placeholder('請輸入Email')
        self.confirm_button = self.page.get_by_test_id('confirm_button')

        #啟用帳號
        self.not_activated_button = self.page.get_by_test_id('not_activated_button')
        self.verification_code_text = self.page.get_by_test_id('verification _code_text')
        self.close_dialog_button = self.page.get_by_test_id('close_dialog_button')
        
        #帳號頁面
        self.search_account_input = self.page.get_by_test_id('search_account_input')
        self.account_enable_status = self.page.get_by_test_id('CheckCircleIcon')
        self.account_name_list = self.page.locator('tbody tr:has(button)')
        self.delete_account_button = self.page.get_by_test_id('ClearRoundedIcon').first
        self.confirm_button = self.page.get_by_test_id('confirm_button')
    
    def navigate(self):
        """導至平台事件總覽頁面"""
        self.base_page.navigate(self.url)

    def search_account(self, name: str):
        """搜尋帳號"""
        self.search_account_input.fill(name)
    
    def add_account(self, data: AccountData):
        """新增帳號"""
        try:
            self.add_account_button.click()
            self.name_input.fill(data.name)
            self.login_account_input.fill(data.login_name)
            data.pd = self.pd_account_input.input_value()
            self.cellphone_num_input.fill(data.cell_num)
            self.email_input.fill(data.email)

        except Exception as e:
            raise RuntimeError(f"新增帳號失敗 error log:{e}")
    
    def get_verification_code(self, data: AccountData):
        """取得驗證碼"""
        self.search_account(data.name)
        self.not_activated_button.click()
        data.verification_code = self.verification_code_text.text_content()[:10]
        self.close_dialog_button.click()

    def enable_account(self, data: AccountData):
        """啟用帳號"""
        self.get_verification_code(AccountCases.VALID)
        self.login_page.logout()
        self.login_page.login(
            data.login_name,
            data.pd
            )
        self.login_page.click_login_btn()
        
        self.login_page.check_edit_pd_window(
            data.pd,
            data.new_pd,
            data.verification_code
            )
        
    def check_account_activated(self, data: AccountData):
        """確認帳號為啟用中"""
        self.base_page.search_item(self.search_account_input, data.name)
        expect(self.account_enable_status).to_be_visible()

    def delete_account(self, search_text):
        """刪除帳號"""
        with allure.step("搜尋帳號"):
            self.search_account(search_text)
        with allure.step("刪除帳號"):
            while self.account_name_list.count() > 0:
                self.base_page.delete_item(
                    self.delete_account_button,
                    self.confirm_button
                )
        



    
        
        





