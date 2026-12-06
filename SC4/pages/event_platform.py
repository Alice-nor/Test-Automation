from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from commons.test_data.platform_data import *

import time, allure

class EventPlatformPage(BasePage):
    """
    後台 平台事件總覽頁面
    """
    url = "/Manage/Platform"

    def __init__(self, page: Page, route: str=url) -> None:
        super().__init__(page, route)
        self.page = page
        self.base_page = BasePage(page)
        
        #搜尋事件欄位
        self.search_event_name_input = self.page.get_by_placeholder('事件名稱')
        self.search_button = self.page.get_by_text('搜尋')

        #新增事件 step1 事件設定
        self.add_event_button = self.page.get_by_test_id('add_event_button')
        self.event_name_input = self.page.get_by_test_id('event_name_input')
        self.event_active_button = self.page.get_by_test_id('event_active_button').nth(0)
        self.choose_event_level_dropdown = self.page.get_by_test_id('choose_event_level_dropdown')
        self.choose_event_level_list = self.page.get_by_test_id('choose_event_level_list')
        self.choose_event_category_dropdown = self.page.get_by_test_id('choose_event_category_dropdown')
        self.choose_event_category_list = self.page.get_by_test_id('choose_event_category_list')
        self.next_step_button = self.page.get_by_test_id('next_step_button')

        #新增事件 step2 觸發條件設定
        self.choose_event_type_dropdown = self.page.get_by_placeholder('請選擇事件類型')
        self.choose_event_type_list = self.page.get_by_test_id('choose_event_type_list')
        self.create_point_button = self.page.get_by_test_id('create_point_button')
        self.attribute_point_button = self.page.get_by_text('屬性點位')
        self.device_point_button = self.page.get_by_text('設備點位')
        self.choose_point_system_dropdown = self.page.locator(".css-1gtrd1i .css-1jf37tt").first
        self.choose_point_system_list = self.page.get_by_test_id('choose_point_system_list')
        self.point_name_input = self.page.get_by_placeholder('請搜尋關鍵字')
        self.choose_point_list = self.page.locator('tbody').nth(1)
        self.added_point_list = self.page.get_by_test_id('added_point_list')
        self.added_item = self.added_point_list.locator('div div div').nth(0)
        self.confirm_button = self.page.get_by_test_id('confirm_button')
        self.previous_step_button = self.page.get_by_test_id('previous_step_button')
        self.step2_finish_button = self.page.get_by_text('完成')

        #新增事件 step3 連動項目設定
        self.choose_floor_plan_dropdown = self.page.get_by_test_id('choose_floor_plan_dropdown')
        self.choose_attribute_system_dropdown = self.page.locator('.css-1kvej43 .css-1jf37tt')
        self.choose_attribute_system_list = self.page.get_by_test_id('choose_attribute_system_list')
        self.search_point_input = self.page.get_by_test_id('search_point_input')
        self.choose_interaction_system = self.choose_attribute_system_list.locator('ul li')
        self.choose_interaction_list = self.page.locator('.css-1kvej43 .css-cd4f4a tr').first
        self.choose_point_list = self.page.get_by_test_id('choose_point_list')
        self.auto_interaction_button = self.page.get_by_test_id('auto_interaction_button')
        self.interaction_switch_button = self.page.get_by_test_id('interaction_switch_button')

        #新增事件 step4 通知聯絡設定
        self.search_contact_name_input = self.page.get_by_test_id('search_contact_name_input')
        self.choose_contact_list = self.page.get_by_test_id('choose_notification_list')
        self.auto_notification_button = self.page.get_by_test_id('auto_notification_button')
        self.notification_switch_button = self.page.get_by_test_id('notification_switch_button')
        self.finish_button = self.page.get_by_test_id('finish_button')

        #設定通知媒介
        self.notify_all = self.page.get_by_test_id('check_all_notification')
        self.notify_email = self.page.get_by_test_id('check_email_notification')
        self.notify_line = self.page.get_by_test_id('check_line_notification')
        self.notify_telegram = self.page.get_by_test_id('check_telegram_notification')
        self.notify_app = self.page.get_by_test_id('check_app_notification')

        #事件跳窗
        self.event_dialog = self.page.get_by_test_id('event_dialog')
        self.event_basic_info = self.page.get_by_test_id('event_basic_info')
        self.event_interaction_info = self.page.get_by_test_id('event_interaction_info')
        self.event_notification_button = self.page.get_by_test_id('event_notification_button')
        self.event_interaction_button = self.page.get_by_test_id('event_interaction_button_one')
        self.event_notification_detail_info = self.page.get_by_test_id('event_notification_list').locator('tr td').nth(0)
        self.event_notification_result_info = self.page.get_by_test_id('event_notification_list').locator('tr td').nth(1)
        self.event_interaction_detail_info = self.page.get_by_test_id('event_interaction_list_one').locator('tr td').nth(0)
        self.event_interaction_result_info = self.page.get_by_test_id('event_interaction_list_one').locator('tr td').nth(1)
        self.close_dialog_button = self.page.get_by_test_id('close_dialog_button')
        self.event_actual_name = self.event_basic_info.locator('tr td').nth(0)
        self.event_actual_system = self.event_basic_info.locator('tr td').nth(3)

        #查看事件跳窗
        self.check_event_button = self.page.get_by_test_id('check_event_button').last
        self.event_name_dialog = self.page.get_by_test_id('event_name_dialog')
        self.event_status_dialog = self.page.get_by_test_id('event_status_dialog')
        self.event_interaction_dialog = self.page.get_by_test_id('event_interaction_dialog')
        self.event_notification_dialog = self.page.get_by_test_id('event_notification_dialog')
        self.event_trigger_attributes_list = self.page.locator('.MuiListItem-gutters').nth(11)
        self.event_interaction_list = self.page.locator('.MuiListItem-gutters').nth(11)
        self.event_notification_list = self.page.locator('.MuiListItem-gutters').nth(12)

        #事件列表
        self.event_name_list = self.page.get_by_test_id('event_name_list')
        self.active_interaction_list = self.page.get_by_test_id('active_interaction_list').locator('input')
        self.active_notification_list = self.page.get_by_test_id('active_notification_list').locator('input')
        self.copy_event_button = self.page.get_by_test_id('copy_event_button')
        self.edit_event_button = self.page.get_by_test_id('edit_event_button').last
        self.delete_event_button = self.page.get_by_test_id('delete_event_button').last

    @property
    def activate_event_button(self):
        return self.page.locator('.MuiSwitch-input').last
    
    @property
    def check_activate_event_notification(self):
        return self.active_notification_list.last
    
    @property
    def check_activate_event_interaction(self):
        return self.active_interaction_list.last
    
    def is_interaction_active(self) -> bool:
        """檢查連動是否已啟用"""
        self.check_activate_event_interaction.wait_for(state="attached", timeout=5000)
        checked = self.check_activate_event_interaction.is_checked()
        return checked
    
    def is_notification_active(self) -> bool:
        """檢查通知是否已啟用"""
        self.check_activate_event_notification.wait_for(state="attached", timeout=5000)
        checked = self.check_activate_event_notification.is_checked()
        return checked
    
    def is_event_active(self) -> bool:
        """檢查事件是否已啟用"""
        self.activate_event_button.wait_for(state="attached", timeout=5000)
        checked = self.activate_event_button.is_checked()
        return checked

    def navigate(self):
        """導至平台事件總覽頁面"""
        self.base_page.navigate(self.url)

    def add_event(self, urgentEventData: urgentEventData, 
                  BaseEventData: BaseEventData, 
                  numericEventData: numericEventData,
                  interactionAttributeData: interactionAttributeData):
        with allure.step("新增數值事件"):
            self.add_event_step1(urgentEventData)
            self.add_event_step2(BaseEventData, numericEventData)
            self.add_event_step3(BaseEventData, interactionAttributeData)
            self.add_event_step4(BaseEventData)

    def add_event_step1(self, data: urgentEventData):
        """新增事件 step1"""
        self.add_event_button.click()
        self.event_name_input.fill(data.urgent_event_name)
        self.event_active_button.click()

        #選擇緊急事件
        self.choose_event_level_dropdown.click()
        self.choose_event_level_list.locator('ul li').nth(data.event_level_urgent_num).click()
        self.choose_event_category_dropdown.click()
        self.choose_event_category_list.locator('ul li').nth(data.event_category_urgent_num).click()
        self.next_step_button.click()

    def add_event_step2(self, BaseEventData: BaseEventData, numericEventData: numericEventData):
        """新增事件 step2"""
        #搜尋系統、關鍵字
        self.choose_event_type_dropdown.click()
        self.choose_event_type_list.locator('ul li').nth(numericEventData.numeric_event_type_num).click()
        self.create_point_button.click()
        self.attribute_point_button.click()
        self.choose_point_system_dropdown.fill(BaseEventData.point_system)
        self.choose_point_system_list.locator('ul li').nth(BaseEventData.point_system_num).click()
        #選擇點位
        self.point_name_input.fill(numericEventData.point_item)
        self.choose_point_list.locator('tr').nth(numericEventData.point_item_num).click()

        with allure.step("驗證選擇點位正常顯示於已加入列表中"):
            self.base_page.check_contain_text(
                self.added_point_list,
                numericEventData.point_item
            )
        self.confirm_button.click()
        self.next_step_button.click()


    def add_event_step3(self, 
                        BaseEventData: BaseEventData, 
                        interactionAttributeData: interactionAttributeData):
        """新增事件 step3"""
        #搜尋系統、關鍵字
        self.page.get_by_text(interactionAttributeData.select_map).click()
        self.choose_attribute_system_dropdown.fill(BaseEventData.interaction_system)
        self.choose_interaction_system.nth(interactionAttributeData.name_num).click()
        self.search_point_input.fill(interactionAttributeData.name)
        self.choose_interaction_list.click()
        self.auto_interaction_button.click()
        self.interaction_switch_button.click()
        self.next_step_button.click()

    def add_event_step4(self, data: BaseEventData):
        """新增事件 step4"""
        self.search_contact_name_input.fill(data.contact_name)
        self.notify_email.check()
        self.auto_notification_button.click()
        self.notification_switch_button.click()

    def check_event_detail_dialog(self,
                                 urgentEventData: urgentEventData,
                                 eventRecordData: eventRecordData,
                                 numericEventData: numericEventData):
        """確認查看事件有正常顯示"""
        self.check_event_button.click()
        self.base_page.check_contain_text(self.event_name_dialog, urgentEventData.urgent_event_name)
        self.base_page.check_contain_text(self.event_status_dialog, eventRecordData.event_status)
        self.base_page.check_contain_text(self.event_trigger_attributes_list, numericEventData.point_item )
        self.base_page.check_contain_text(self.event_interaction_dialog, eventRecordData.interaction_status)
        self.base_page.check_contain_text(self.event_notification_dialog, eventRecordData.notification_status)
        self.close_dialog_button.click()

    def check_event_dialog(self, errorData: errorData):
        """確認事件跳窗有正常顯示"""
        try:
            self.event_dialog.wait_for(state='visible', timeout=10000) 
        except Exception as e:
            error_msg = f"{errorData.event_dialog} error log: {e}"
            print(error_msg)
            raise AssertionError(error_msg)
    
    def check_event_detail_info(self, 
                               urgentEventData: urgentEventData, 
                               BaseEventData: BaseEventData, 
                               errorData: errorData):
        """確認事件跳窗中基本資料的資訊內容"""
        assert self.event_actual_name.text_content().strip() == urgentEventData.urgent_event_name, errorData.event_name
        assert self.event_actual_system.text_content().strip() == BaseEventData.point_system, errorData.sybsystem_name

    def check_event_notification(self, 
                                 eventRecordData: eventRecordData, 
                                 BaseEventData: BaseEventData):
        """確認事件跳窗中通知的資訊內容"""
        with allure.step("驗證事件通知結果為成功"):
            self.event_notification_button.click()
            self.base_page.check_contain_text(self.event_notification_detail_info, BaseEventData.notify_email)
            self.base_page.check_contain_text(self.event_notification_result_info, eventRecordData.notification_result, 1000)
    
    def check_event_interaction(self, 
                                eventRecordData: eventRecordData, 
                                interactionAttributeData: interactionAttributeData):
        """確認事件跳窗中連動的資訊內容"""
        with allure.step("驗證事件連動結果為成功"):
            self.event_interaction_button.click()
            self.base_page.check_contain_text(self.event_interaction_detail_info, interactionAttributeData.name)
            self.base_page.check_contain_text(self.event_interaction_result_info, eventRecordData.interaction_result, 1000)

    def close_event_interaction(self, errorData: errorData):
        """關閉連動動作"""
        if self.is_interaction_active():
            self.base_page.assert_dialog(
                errorData.close_interaction,
                self.active_interaction_list.last
            )
    
    def close_event_notification(self, errorData: errorData):
        """關閉連動通知"""
        if self.is_notification_active():
            self.base_page.assert_dialog(
                errorData.close_notification,
                self.active_notification_list.last
            )

    def check_event_info(self, 
                        errorData: errorData, 
                        urgentEventData: urgentEventData,
                        eventRecordData: eventRecordData, 
                        BaseEventData: BaseEventData, 
                        interactionAttributeData: interactionAttributeData):
        """確認事件跳窗資訊內容"""
        try:
            #驗證跳窗正常顯示
            self.check_event_dialog(errorData)

            #等待連動資訊出現
            self.event_interaction_info.wait_for(state='visible', timeout=10000)
            
            #驗證跳窗基本資訊
            self.check_event_detail_info(urgentEventData, BaseEventData, errorData)

            #驗證自動通知
            self.check_event_notification(eventRecordData, BaseEventData)
            
            #驗證自動連動
            self.check_event_interaction(eventRecordData, interactionAttributeData)

            self.close_dialog_button.click()

        except Exception as e:
            raise RuntimeError(f"例外狀況 error log: {e}")    

    def enable_event(self, eventRecordData: eventRecordData, errorData: errorData):
        """啟用事件"""
        try:
            #關閉通知、連動
            self.close_event_interaction(errorData)
            self.close_event_notification(errorData)

            if not self.is_event_active():
                #若未啟用
                self.activate_event_button.click()
                self.check_event_dialog(errorData)
                expect(self.event_interaction_info).not_to_be_visible(timeout=5000)
            
            self.close_dialog_button.click()
            self.check_event_button.click()
            self.base_page.check_contain_text(self.event_status_dialog, eventRecordData.event_status)

        except Exception as e:
            raise RuntimeError(f"啟用事件異常 error log: {e}")
            
    def close_event(self):
        """關閉事件"""
        try:         
            if self.is_event_active():
                self.activate_event_button.click()
                expect(self.event_dialog).not_to_be_visible(timeout=5000)
                
            self.check_event_button.click()
            self.base_page.check_contain_text(self.event_status_dialog, '停止')

        except Exception as e:
            raise RuntimeError(f"關閉事件異常 error log: {e}")
    
