"""子系統資訊"""
from playwright.sync_api import Page, expect
from pages.device_management.device_management_page import DeviceManagementPage

def test_SystemInfo(page: Page):
    """驗證是否有未上線的系統"""   
    
    systemInfo_page = DeviceManagementPage(page = page)
    
    #開啟後台
    systemInfo_page.enter_backstage_button.click()
    systemInfo_page.enter_systemInfo_button.click()

    systemList = page.query_selector_all('.syt-tbody .ng-scope td:nth-child(1)')
    for item in systemList:
        item = item.text_content()
        systemName = page.locator('.syt-tbody .ng-scope td:nth-child(2)').nth(int(item)-1).text_content()
        checkitem = page.locator('.syt-tbody .ng-scope td:nth-child(5) i:nth-child(odd)').nth(int(item)-1)

        """印出未上線的子系統"""
        try:
            expect(checkitem).to_have_class("fa fa-check text-color-success") == None
        except AssertionError:
            print(f"""{systemName} 系統未上線!!""")


        


