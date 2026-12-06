"""後台 帳號管理"""
import pytest, allure
from pages.base_page import BasePage
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.account_manage import AccountManagePage
from commons.test_data.account_data import *

@allure.epic("後台管理系統")
@allure.feature("帳號管理")
class TestAddAccount:
    """帳號管理驗證"""

    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.account_page = AccountManagePage(self.page)
        self.login_page = LoginPage(self.page)
        self.base.navigate('/Manage/Account')
        yield

    @pytest.mark.critical
    @allure.title("驗證可正常新增並且啟用帳號")
    def test_add_account(self):
        with allure.step("新增帳號"):
            self.account_page.add_account(
                AccountCases.VALID
            )

        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增帳號',
                self.account_page.confirm_button
            )
        
        with allure.step("啟用帳號"):
            self.account_page.enable_account(
                AccountCases.VALID
            )

    @pytest.mark.critical
    @allure.title("驗證帳號正常啟用")
    def test_check_account_activated(self):
        self.login_page.check_login()
        with allure.step("確認新增的帳號狀態為啟用中"):
            self.account_page.check_account_activated(AccountCases.VALID)
   
class TestDeleteAccount:

    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.account_page = AccountManagePage(self.page)
        self.login_page = LoginPage(self.page)
        self.base.navigate('/Manage/Account')
        yield

    @allure.title("驗證可刪除帳號")
    def test_delete_account(self):
        self.account_page.delete_account(AccountCases.VALID.name)
