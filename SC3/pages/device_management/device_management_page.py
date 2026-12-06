from playwright.sync_api import Page, expect

from pages.base_page import BasePage

class DeviceManagementPage(BasePage):
    def __init__(self, page: Page, route: str="/Manage/Account") -> None:
        super().__init__(page, route)

        self.enter_backstage_button = self.page.locator('.link-icon-setting')

        #子系統資訊頁面
        self.enter_systemInfo_button = self.page.get_by_text('子系統資訊')

        #設備資訊頁面
        self.enter_deviceInfo_button = self.page.get_by_text('設備資訊')

        #設備資訊頁面 - 測試資料
        self.test_device_name = 'Server CHIAMING-PC-192.168.87.3'

        #運轉紀錄頁面
        self.enter_operationRecord_button = self.page.get_by_text('運轉紀錄')
        self.choose_deviceproperty_button = self.page.locator('.search-select').nth(0)
        self.choose_propertypoint_button = self.page.get_by_text('屬性點位')
        self.close_button = self.page.locator('.modal-close').nth(1)
        self.confirm_button = self.page.get_by_text('送出')
        self.export_excel_button = self.page.locator('.operationExportBtn').nth(0)
        self.export_ods_button = self.page.locator('.operationExportBtn').nth(1)

        #設備資訊頁面 - 測試資料
        self.test_deviceRecord_name = '6F-M01-6 室內溫度 ()'

        #運轉時數設定頁面
        self.enter_deviceOperation_button = self.page.get_by_text('運轉時數設定')
        self.create_record_button = self.page.get_by_text('新增')
        self.choose_devicepoint = self.page.locator('.fp-device').nth(0)
        self.check_button = self.page.get_by_text('確定').nth(0)
        self.search_device_input = self.page.locator('.edit-bar').get_by_placeholder('.搜尋...')
    
    
    #驗證設備資訊的搜尋功能
    def search_deviceinfo(self, ListType: str, searchType: str):
        selectList = self.page.query_selector_all(f"""#bs-select-{ListType} ul li""")
        for item in selectList:
            self.page.locator('.search-select').nth(searchType).click()
            item.click()
            list = self.page.locator('.syt-tbody .ng-scope').nth(0)
            title = item.text_content()
            
            """印出無設備的子系統/設備類別"""
            try:
                expect(list).not_to_be_empty()
            except AssertionError:
                print(f"""{title} 子系統/設備類別無設備""")
            
        self.page.locator('.search-select').nth(searchType).click()
        self.page.locator(f"""#bs-select-{ListType} ul li""").nth(0).click()
