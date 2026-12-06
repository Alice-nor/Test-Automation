"""登入頁面"""
import pytest, allure
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.account_manage import AccountManagePage
from pages.log_management.user_log import UserLogPage
from commons.test_data.account_data import *
from commons.base_data import DialogType 
from commons.test_data.log_management.user_log_data import SearchUserLogCases

@allure.epic("登入頁面")
@allure.feature("驗證還未啟用帳號的錯誤登入")
class TestLoginError:


    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.account_page = AccountManagePage(self.page)
        self.login_page = LoginPage(self.page)
        self.user_log_page = UserLogPage(self.page)
        self.base.navigate('/Login')
        yield

    @allure.title("驗證必填欄位為空")
    def test_fill_nothing(self):
        self.login_page.logout()
        self.login_page.login(
            AccountCases.EMPTY.login_name,
            AccountCases.EMPTY.pd
        )
        self.base.assert_dialog(
            '必填欄位為空',
            self.login_page.login_button,
            expected_type = DialogType.ERROR
        )

    @allure.title("驗證登入未註冊帳號")
    def test_login_unregister_account(self):
        self.login_page.logout()
        self.login_page.login(
            AccountCases.INVALID.login_name,
            AccountCases.INVALID.pd
        )
        self.base.assert_dialog(
            '登入未註冊帳號',
            self.login_page.login_button,
            expected_type = DialogType.ERROR
        )

    @allure.title("驗證未開通帳號")
    def test_not_activated_account(self):
        self.base.navigate('/Manage/Account')
        self.account_page.delete_account(AccountCases.VALID.name)
        self.account_page.add_account(AccountCases.VALID)
        self.base.assert_dialog(
            '新增帳號',
            self.account_page.confirm_button
        )
        self.login_page.logout()

        with allure.step(f"登入未開通帳號"):
            self.login_page.login(
                AccountCases.VALID.login_name,
                AccountCases.VALID.pd
            )
        
            self.base.assert_dialog(
                '登入未開通帳號',
                self.login_page.login_button,
                expected_type = DialogType.ERROR
            )

        with allure.step(f"未開通輸入錯誤驗證碼"):
            self.login_page.check_edit_pd_window(
                AccountCases.VALID.pd,
                AccountCases.VALID.new_pd,
                AccountCases.INVALID.verification_code,
                expected_type = DialogType.ERROR
            )
    

@allure.epic("登入頁面")
@allure.feature("驗證啟用帳號")
class TestActivateAccount:

    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.account_page = AccountManagePage(self.page)
        self.login_page = LoginPage(self.page)
        self.base.navigate('/Login')
        yield

    @allure.title("驗證填入錯誤密碼達到三次")
    def test_fill_wrong_pd(self):
        self.login_page.logout()
        retries = 3
        for attemp in range(retries):
            with allure.step(f"輸入錯誤密碼第{attemp+1}次"):
                self.login_page.login(
                    AccountCases.DUPLICATE.login_name,
                    AccountCases.DUPLICATE.pd
                )
                self.base.assert_dialog(
                    '填入錯誤密碼',
                    self.login_page.login_button,
                    expected_type = DialogType.ERROR
                )

        with allure.step("使用者日誌確認帳號被鎖住訊息"):
            self.login_page.login(
                AccountCases.ADMIN.login_name,
                AccountCases.ADMIN.pd,
            )
            self.login_page.click_login_btn()
            self.base.navigate('/Manage/record/user')
            self.user_log_page.search_user_log(
                SearchUserLogCases.VALID.account_security_type,
                SearchUserLogCases.VALID.category_content_login,
                SearchUserLogCases.VALID.log_lock_desc
            )


@allure.epic("登入頁面")
@allure.feature("驗證忘記密碼")
class TestForgetPd:

    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.account_page = AccountManagePage(self.page)
        self.login_page = LoginPage(self.page)
        self.base.navigate('/Login')
        yield