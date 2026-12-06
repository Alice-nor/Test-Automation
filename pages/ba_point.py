from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.login_page import LoginPage
from commons.test_data.ba_data import *

import time, allure

class BaPoint(BasePage):
    """
    後台 BA點位編輯
    """
    url = "/Manage/BAPoint"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.page = page
        self.login_page = LoginPage(page)
        self.base_page = BasePage(page)

        #子系統設定
        self.subsystem_setting_button = self.page.locator('.css-616ggw').nth(0)
        self.subsystem_keyword_input = self.page.get_by_placeholder('請輸入關鍵字')
        self.subsystem_list = self.page.locator('.css-ug5hdb').last
        self.delete_subsystem_button = self.page.locator('.css-8tjczl').last

        #子系統設定-子系統類別
        self.edit_subsystem_type_button = self.page.locator('.css-681egw').nth(0)
        self.search_subsystem_type_input = self.page.get_by_placeholder('請輸入名稱').first
        self.subsystem_type_list = self.page.locator('.css-lpcnhw .css-ug5hdb')
        self.add_subsystem_type_button = self.page.locator('.css-vmgox4')
        self.choose_subsystem_type_name_input = self.page.get_by_placeholder('請輸入名稱').last
        self.choose_subsystem_type_custom_name_input = self.page.get_by_placeholder('請輸入中文名稱')
        self.choose_icon_pic_dropdown = self.page.get_by_placeholder('請選擇Icon圖片')
        self.choose_icon_pic_list = self.page.locator('[role="option"]')
        self.confirm_button = self.page.get_by_test_id('confirm_button')
        self.close_dialog_button = self.page.get_by_test_id('close_dialog_button')
        self.delete_device_type_button = self.page.locator('.css-1f5dqlh .css-8tjczl').last

        #子系統設定-新增子系統
        self.add_subsystem_button = self.page.locator('.css-681egw').last
        self.choose_subsystem_name_input = self.page.get_by_placeholder('請輸入名稱')
        self.choose_subsystem_type_dropdown = self.page.get_by_placeholder('請選擇子系統類別').last
        self.choose_subsystem_type_list = self.page.locator('[role="option"]').nth(0)
        self.choose_service_type_dropdown = self.page.get_by_placeholder('請選擇服務類別').last
        self.choose_service_type_list = self.page.locator('[role="option"]')
        self.confirm_subsystem_button = self.page.locator('.css-52ld98')

        #設備設定
        self.device_setting_button = self.page.locator('.css-616ggw').nth(1)
        self.device_keyword_input = self.page.get_by_placeholder('請輸入關鍵字')
        self.device_list = self.page.locator('.css-ug5hdb').last
        self.delete_device_button = self.page.locator('.css-8tjczl').last

        #設備設定-設備類別
        self.edit_device_type_button = self.page.locator('.css-681egw').nth(0)
        self.search_device_type_input = self.page.get_by_placeholder('請輸入名稱').first
        self.device_type_list = self.page.locator('.css-1f5dqlh .css-ug5hdb').last
        self.add_device_type_button = self.page.locator('.css-vmgox4')
        self.choose_device_type_name_input = self.page.get_by_placeholder('請輸入名稱').last
        self.choose_device_type_custom_name_input = self.page.get_by_placeholder('請輸入中文名稱')
        self.choose_device_type_icon_pic_dropdown = self.page.get_by_placeholder('請選擇Icon圖片')
        self.choose_device_type_icon_pic_list = self.page.locator('[role="option"]')
        self.confirm_button = self.page.get_by_test_id('confirm_button')
        self.delete_device_type_button = self.page.locator('.css-1f5dqlh .css-8tjczl').last

        #設備設定-新增設備
        self.add_device_button = self.page.locator('.css-681egw').last
        self.choose_device_id_input = self.page.get_by_placeholder('請輸入設備ID')
        self.choose_device_name_input = self.page.get_by_placeholder('請輸入設備名稱')
        self.choose_device_type_dropdown = self.page.get_by_placeholder('請選擇設備類別').last
        self.choose_device_type_list = self.page.locator('[role="option"]')
        self.choose_subsystem_dropdown = self.page.get_by_placeholder('請選擇子系統').last
        self.choose_subsystem_list = self.page.locator('[role="option"]')
        self.activate_device_button = self.page.locator('.css-qir81b').last
        self.confirm_device_button = self.page.locator('.css-52ld98')

        #設備屬性設定
        self.device_attribute_setting_button = self.page.locator('.css-616ggw').nth(2)
        self.attribute_keyword_input = self.page.get_by_placeholder('請輸入關鍵字')
        self.attribute_list = self.page.locator('.css-ug5hdb').last
        self.delete_attribute_button = self.page.locator('.css-8tjczl').last

        #設備屬性設定-設備屬性類別
        self.edit_attribute_type_button = self.page.locator('.css-681egw').first
        self.search_attribute_type_button = self.page.get_by_placeholder('請輸入名稱')
        self.device_attribute_type_list = self.page.locator('.css-1f5dqlh .css-ug5hdb').last
        self.add_attribute_type_button = self.page.locator('.css-vmgox4')
        self.choose_attribute_type_name_input = self.page.get_by_placeholder('請輸入名稱').last
        self.choose_attribute_type_custom_name_input = self.page.get_by_placeholder('請輸入中文名稱')
        self.delete_attribute_type_button = self.page.locator('.css-1f5dqlh .css-8tjczl')

        #設備屬性設定-設備屬性
        self.add_attribute_button = self.page.locator('.css-681egw').last
        self.choose_attribute_id_input = self.page.get_by_placeholder('請輸入屬性ID')
        self.choose_attribute_name_input = self.page.get_by_placeholder('請輸入屬性名稱')
        self.choose_attribute_type_dropdown = self.page.get_by_placeholder('請選擇屬性類別')
        self.choose_attribute_type_list = self.page.locator('[role="option"]').first
        self.choose_device_attribute_type_dropdown = self.page.get_by_placeholder('請選擇設備屬性類別').last
        self.choose_device_attribute_type_list = self.page.locator('[role="option"]').first
        self.choose_device_dropdown = self.page.get_by_placeholder('請選擇設備').last
        self.choose_device_list = self.page.locator('[role="option"]').first
        self.activate_attribute_button = self.page.locator('.css-1m9pwf3').last

    
    def direct_right_page(self, settingPage):
        """切換頁籤"""
        if settingPage.get_attribute("aria-selected") == "false":
            settingPage.click()

    def add_subsystem_type(self, data: SubsystemTypeData):
        """新增子系統類別"""
        self.add_subsystem_type_button.click()
        self.choose_subsystem_type_name_input.fill(data.name)
        self.choose_subsystem_type_custom_name_input.fill(data.custom_name)
        self.choose_icon_pic_dropdown.click()
        self.choose_icon_pic_list.nth(data.icon_image_num).click()
    
    def add_subsystem(self, 
                      SubsystemData: SubsystemData, 
                      SubsystemTypeData: SubsystemTypeData):
        """新增子系統"""
        self.add_subsystem_button.click()
        self.choose_subsystem_name_input.fill(SubsystemData.name)
        self.choose_subsystem_type_dropdown.fill(SubsystemTypeData.name)
        self.choose_subsystem_type_list.click()
        self.choose_service_type_dropdown.click()
        self.choose_service_type_list.nth(SubsystemData.service_type_num).click()

    def add_device_type(self, data: DeviceTypeData):
        """新增設備類別"""
        self.add_device_type_button.click()
        self.choose_device_type_name_input.fill(data.name)
        self.choose_device_type_custom_name_input.fill(data.device_type)
        self.choose_device_type_icon_pic_dropdown.click()
        self.choose_device_type_icon_pic_list.nth(data.icon_pic_num).click()
    
    def add_device(self, 
                   DeviceData: DeviceData, 
                   DeviceTypeData: DeviceTypeData, 
                   SubsystemData: SubsystemData):
        """新增設備"""
        self.add_device_button.click()
        self.choose_device_id_input.fill(DeviceData.ID)
        self.choose_device_name_input.fill(DeviceData.ID)
        self.choose_device_type_dropdown.fill(DeviceTypeData.name)
        self.choose_device_type_list.nth(DeviceData.device_type_num).click()
        self.choose_subsystem_dropdown.fill(SubsystemData.name)
        self.choose_subsystem_list.nth(DeviceData.subsystem_num).click()
        self.activate_device_button.click()
    
    def add_attribute_type(self, data: AttributeTypeData):
        """新增屬性類別"""
        self.add_attribute_type_button.click()
        self.choose_attribute_type_name_input.fill(data.name)
        self.choose_attribute_type_custom_name_input.fill(data.custom_name)
    
    def add_attribute(self, 
                      AttributeData: AttributeData, 
                      AttributeTypeData: AttributeTypeData, 
                      DeviceData: DeviceData):
        """新增屬性"""
        self.add_attribute_button.click()
        self.choose_attribute_id_input.fill(AttributeData.ID)
        self.choose_attribute_name_input.fill(AttributeData.name)
        self.choose_attribute_type_dropdown.fill(AttributeData.attribute_type)
        self.choose_attribute_type_list.last.click()
        self.choose_device_attribute_type_dropdown.fill(AttributeTypeData.name)
        self.choose_device_attribute_type_list.last.click()
        self.choose_device_dropdown.fill(DeviceData.ID)
        self.choose_device_list.click()
        self.activate_attribute_button.click()

