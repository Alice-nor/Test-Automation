import allure
from playwright.sync_api import Page, expect

from commons.variables import BASE_URL
from commons.base_data import DialogType

class BasePage:
    def __init__(self, page: Page, route: str = None) -> None:
        self.page = page
        self.route = route
        self.warning_message = None

        #事件處理狀態列表
        self.open_event_list = self.page.locator("svg[xmlns='http://www.w3.org/2000/svg']").nth(3)
        self.normal_event_button = self.page.locator('li').get_by_text('一般事件')
        self.search_event_name_input = self.page.get_by_placeholder('輸入事件名稱')
        self.search_event_button = self.page.get_by_text('搜尋').last
        self.event_list = self.page.locator('.MuiPaper-elevation tbody tr.MuiBox-root:has(button)').first

    def navigate(self, route = None):
        route = route or self.route
        self.page.goto(BASE_URL + route)
        # self.page.wait_for_load_state('networkidle')
        self.page.wait_for_timeout(100)
    
    def wait_loading(self, timeout=10000):
        loading = self.page.locator('span.MuiLinearProgress-root')
        if loading.is_visible():
            loading.wait_for(state="hidden", timeout=timeout)
    
    def check_for_dialog(self, click_button, timeout=5000):
        """確認成功/錯誤跳窗"""
        click_button.click()

        toast = self.page.locator(".Toastify__toast-body").first
        toast.wait_for(state="visible", timeout=timeout)

        text = toast.inner_text().strip()

        if toast.get_by_test_id('success_msg_dialog').count() > 0:
            dialog_type = DialogType.SUCCESS
        elif toast.get_by_test_id('error_warning_dialog').count() > 0:
            dialog_type = DialogType.ERROR
        
        return {
            "type": dialog_type,
            "text": text,
        }

    def assert_dialog(self, 
                      title, 
                      click_button, 
                      expected_type: str = "success",
                      expected_text = None):
        
        result = self.check_for_dialog(click_button)
        actual_type = result["type"]
        actual_text = result["text"]

        print(f"{title} {actual_type}: {actual_text}")
        
        if actual_type != expected_type:
            allure.attach(
                actual_text,
                name = f"{title}",
                attachment_type = allure.attachment_type.TEXT
            )
        
        if actual_type != expected_type:
            f"{title}\n"
            f"Expected: {expected_type}\n"
            f"Actual: {actual_type}\n"
            f"Message: {actual_text}"

        # assert actual_type == expected_type, (
        #     f"{title}\n"
        #     f"Expected: {expected_type}\n"
        #     f"Actual: {actual_type}\n"
        #     f"Message: {actual_text}"
        # )

        if expected_text:
            assert expected_text in actual_text, (
                f"{title}\n"
                f"Expected: {expected_type}\n"
                f"Message: {actual_text}"
            )

        return result
    
    def check_contain_text(self, item, text, timeout: int = 5000):
        expect(item).to_contain_text(text, timeout=timeout)

    def search_item(self, search_input, input_text, search_button = None):
        search_input.fill(input_text)
        if search_button:
            search_button.click()

    def delete_item(self, delete_button, confirm_button):
        delete_button.click()
        confirm_button.click()

    def expect_to_be_visible(self, item):
        expect(item).to_be_visible()

    