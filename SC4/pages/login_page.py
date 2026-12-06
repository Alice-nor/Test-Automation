from playwright.sync_api import Page
from pages.base_page import BasePage
import ddddocr

class LoginPage:
    def __init__(self,page:Page):
        self.page = page
        self.base_page = BasePage(page)

        #登入頁面
        self.username_input = page.get_by_test_id("account_input")
        self.pd_input = page.get_by_test_id("pd_input")
        self.captcha_input = page.get_by_test_id("captcha_input")
        self.login_button = page.get_by_test_id("login_button")
        self.captcha_pic = page.get_by_test_id("captcha_pic")
        self.edit_pd_window = self.page.get_by_test_id('edit_pd_window')
        self.old_pd_input = self.page.get_by_test_id('old_pd_input')
        self.new_pd_input = self.page.get_by_test_id('new_pd_input')
        self.confirm_new_pd_input = self.page.get_by_test_id('confirm_new_pd_input')
        self.confirm_captcha_input = self.page.get_by_test_id('confirm_captcha_input')
        self.confirm_button = self.page.get_by_test_id('confirm_button')

        #前/後台登出相關按鈕
        self.frontend_loginout_button = self.page.get_by_test_id('frontend_loginout_button')
        self.setting_button = self.page.get_by_test_id('SettingsOutlinedIcon')
        self.backend_loginout_button = self.page.get_by_text('登出')
    
    def input_account(self, username):
        self.username_input.fill(username)
    
    def input_password(self, pd):
        self.pd_input.fill(pd)
    
    def input_verify_code(self, verifyCode):
        self.captcha_input.fill(verifyCode)
    
    def click_login_btn(self):
        self.base_page.assert_dialog(
            '登入系統',
            self.login_button
        )
    
    def check_captcha(self, retry=2):
        ocr = ddddocr.DdddOcr()
        for i in range(retry):
            self.page.wait_for_selector("[data-testid='captcha_pic']")
            self.captcha_pic.screenshot(path="captcha.png")
            with open("captcha.png", "rb") as f:
                result = ocr.classification(f.read()).upper()
            
            if result and len(result) >= 4:
                return result
            else:
                print(f"驗證碼識別失敗，第 {i+1} 次重試")
        raise ValueError("驗證碼識別失敗")

    def login(self, username, pd, verifyCode=None):
        if verifyCode is None:
            # verifyCode = self.check_captcha()
            verifyCode = '0000'
        
        self.input_account(username)
        self.input_password(pd)
        self.input_verify_code(verifyCode)
    
    def logout(self):
        """登出"""
        #辨認是前台/後台
        if self.frontend_loginout_button.is_visible():
            #前台
            self.frontend_loginout_button.click()
        else:
            #後台
            self.setting_button.click()
            self.backend_loginout_button.click()
    
    def check_edit_pd_window(self, old_pd, new_pd, verification_code):
        """確認修改密碼跳窗是否出現"""
        if self.edit_pd_window.is_visible():
            self.old_pd_input.fill(old_pd)
            self.new_pd_input.fill(new_pd)
            self.confirm_new_pd_input.fill(new_pd)
            self.confirm_captcha_input.fill(verification_code)
            self.base_page.assert_dialog(
                '修改密碼',
                self.confirm_button
            )
    
    def check_login(self):
        """確認正常登入"""
        if "Login" not in self.page.url:
            return True
        else:
            raise AssertionError("登入失敗：仍停留在登入頁")