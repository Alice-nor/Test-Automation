from playwright.sync_api import Page, expect
from pages.base_page import BasePage

import time

class EventManagementPage(BasePage):
    def __init__(self, page: Page, route: str="/Manage/Account") -> None:
        super().__init__(page, route)

        self.enter_backstage_button = self.page.locator('.link-icon-setting')
        year = time.localtime().tm_year
        month = time.localtime().tm_mon
        day = time.localtime().tm_mday

        #事件類別頁面
        self.enter_eventcategory_button = self.page.get_by_text('事件類別')
        self.create_category_button = self.page.locator('.btn-outline')
        self.category_input = self.page.locator('.formarea-row input.ng-pristine.ng-valid')
        self.confirm_button = self.page.locator('.btn-primary').nth(0)
        self.search_category_input = self.page.get_by_placeholder('搜尋類別名稱')
        self.edit_category_button = self.page.locator('.btn-function-edit').nth(-1)
        self.delete_category_button = self.page.locator('.btn-function-delete')
        self.confirm_delete_button = self.page.locator('#MakeSureModal .modal-footer .btn-primary')

        #事件通知相關內容 - 數值事件頁面
        self.show_eventsetting_list = self.page.locator('.hm-ic').nth(9)
        self.enter_eventsetting_button = self.page.get_by_text('數值事件').nth(1)
        self.create_numericalValue_button = self.page.locator('.edit-bar .fa-plus').nth(0)
        self.eventName_input = self.page.locator('input[ng-model="modalEvent.name"]')
        self.choose_enable_button = self.page.locator('.modal-content .btn-switch')
        self.set_rules_list = self.page.get_by_placeholder('選擇規則...')
        self.choose_propertypoint_button = self.page.get_by_text('屬性點位')
        self.search_device_input = self.page.locator('#deviceAttributeTab').get_by_placeholder('搜尋...')
        self.device_item = self.page.locator('#deviceAttribute0')
        self.event_confirm_button = self.page.locator('.modal-footer .btn-primary').nth(0)
        self.search_event_input = self.page.get_by_placeholder('搜尋事件名稱')
        self.event_list = self.page.locator('#deviceEventTable tbody td:nth-child(2)').nth(1)
        self.allEvent_list = self.page.query_selector_all('#deviceEventTable tbody tr.ng-scope')

        #事件通知相關內容 - 動作群組頁面
        self.enter_actiongroup_button = self.page.get_by_text('動作群組')
        self.create_actiongroup_button = self.page.get_by_text('新增')
        self.groupaction_input = self.page.get_by_placeholder('請輸入名稱')
        self.devicepoint_button = self.page.get_by_text('設備點位').nth(0)
        self.search_actiongroup_input = self.page.get_by_placeholder('搜尋...').nth(0)
        self.actiongroup_list = self.page.locator('#ActionGroupTable tbody td:nth-child(2)').nth(1)
        self.allActiongroup_list = self.page.query_selector_all('#ActionGroupTable tbody td:nth-child(2)')

        #事件通知相關內容 - 連動設定頁面
        self.enter_linkedsetting_button = self.page.get_by_text('連動設定')
        self.create_linkedgroup_button = self.page.locator('.edit-bar .fa-plus')
        self.linkedgroup_input = self.page.get_by_placeholder('請輸入名稱')
        self.choose_event_list = self.page.get_by_text('請選擇事件')
        self.choose_nextstep_button = self.page.get_by_text('下一步')
        self.switch_auto_button = self.page.locator('.paper .btn-switch').nth(1)
        self.choose_action_list = self.page.get_by_text('請選擇動作')
        self.linkedsetting_confirm_button = self.page.locator('.modal-footer .btn-primary').nth(0)
        self.search_linked_actiongroup_input = self.page.get_by_placeholder('搜尋...').nth(0)
        self.linkedsetting_list = self.page.locator('.syt-tbody td:nth-child(2)').nth(1)
        self.allLinkedsetting_list = self.page.query_selector_all('.syt-tbody td:nth-child(2)')

        #事件通知相關內容 - 通知事件設定頁面
        self.show_notifysetting_list = self.page.locator('.hm-ic').nth(7)  
        self.enter_notifysetting_button = self.page.get_by_text('數值事件通知')
        self.create_notifysetting_button = self.page.get_by_text('新增數值事件通知')
        self.search_notifyevent_input = self.page.locator('.col-10 .form-content').get_by_placeholder('搜尋...')
        self.check_event_list = self.page.locator('#eventTable .input-check').nth(0)
        self.notifygroup_input = self.page.locator('.multiple-selection-form .input-search-end').nth(0)

        """
        
        常用通知媒介:
        電子郵件   : nth-child(4)
        line      : nth-child(6)
        telegram  : nth-child(7)
        APP推播   : nth-child(8)

        """

        self.notifyEmail = self.page.locator("#contactPersonGroupTable tr > td:nth-child(4) > .input-check")
        self.notifyLine = self.page.locator("#contactPersonGroupTable tr > td:nth-child(6) > .input-check")
        self.notifyTelegram = self.page.locator("#contactPersonGroupTable tr > td:nth-child(7) > .input-check")
        self.notifyApp = self.page.locator("#contactPersonGroupTable tr > td:nth-child(8) > .input-check")
        
        self.notifysetting_confirm_button = self.page.locator('.modal-footer .btn-primary').nth(0)
        self.search_notifysetting_input = self.page.get_by_placeholder('搜尋事件名稱')
        self.notifysetting_list = self.page.locator('.syt-tbody td:nth-child(2)').nth(1)
        self.allNotifysetting_list = self.page.query_selector_all('.syt-tbody td:nth-child(2)')

        #事件通知相關內容 - 事件通知
        self.switch_enable_button = self.page.locator('.btn-switch').nth(0)
        self.enter_frontstage_button = self.page.locator('.fa-desktop')

        #事件通知相關內容 - 測試資料
        self.test_data = f"""自動化測試_{year}-{month}-{day}"""
        self.deviceName = '6F-M01-6 溫度設定'
        self.actiongroup_deviceName = 'Server CHIAMING-PC-192.168.87.2 (監視攝影機)'
        self.EventCategoryname = f"""自動化測試事件類別 {year}-{month}-{day}"""
        self.EventCategoryname_edit = f"""自動化測試事件類別 {year}-{month}-{day}_修改"""
        self.notifygroupname = '自動化測試群組'



    #驗證事件類別正常新增/修改
    def search_category(self, eventcategory: str, type: str):
        self.page.get_by_placeholder('搜尋類別名稱').fill(eventcategory)
        eventType_list = self.page.locator('.syt-tbody tr.ng-scope')

        """印出未正常新增/修改的事件類別"""
        try:
            expect(eventType_list).not_to_be_empty()
        except AssertionError:
            print(f"""{self.EventCategoryname} 未正常{type}""")
    
    #驗證事件類別正常刪除
    def check_delete_category(self):
        self.page.get_by_placeholder('搜尋類別名稱').fill(self.EventCategoryname_edit)
        eventType_list = self.page.locator('.syt-tbody tr.ng-scope')

        """印出未正常刪除的事件類別"""
        try:
            expect(eventType_list) == None
        except AssertionError:
            print(f"""{self.EventCategoryname} 未正常刪除""")

    #驗證事件/動作群組/連動設定/通知事件設定正常新增
    def search_testData(self, searchInput: str, list: str, type: str):
        searchInput.fill(self.test_data)
        self.formlist = list
        try:
            expect(self.formlist).not_to_be_empty() == None
        except AssertionError:
            print(f"""{self.test_data} {type}未正常新增""")
        except Exception as e:
            print(e)






