"""後台 BA點位編輯"""
import pytest, allure
from pages.base_page import BasePage
from playwright.sync_api import Page
from pages.login_page import LoginPage
from pages.ba_point import BaPoint
from commons.test_data.ba_data import *


@allure.epic("後台管理系統")
@allure.feature("BA系統管理")
class TestAddBaPoint:
    """帳號管理驗證-新增子系統/設備/屬性"""

    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.ba_point = BaPoint(self.page)
        self.login_page = LoginPage(self.page)
        self.base.navigate('/Manage/BAPoint')
        yield
    

    @pytest.mark.low
    @allure.title("驗證可正常新增子系統類別")
    def test_add_subsystem_type(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.subsystem_setting_button
        )

        with allure.step("新增子系統類別"):
            self.ba_point.edit_subsystem_type_button.click()
            self.ba_point.add_subsystem_type(
                SubsystemTypeCases.VALID
            )

        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增子系統類別',
                self.ba_point.confirm_button
            )

        with allure.step("搜尋子系統類別"):
            self.base.search_item(
                self.ba_point.search_subsystem_type_input,
                SubsystemTypeCases.VALID.name,
            )

            self.base.expect_to_be_visible(
                self.ba_point.subsystem_type_list
            )
        
        self.ba_point.close_dialog_button.click()
    

    @pytest.mark.low
    @allure.title("驗證可正常新增子系統")
    def test_add_subsystem(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.subsystem_setting_button
        )

        with allure.step("新增子系統"):
            self.ba_point.add_subsystem(
                SubsystemCases.VALID,
                SubsystemTypeCases.VALID
            )
        
        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增子系統',
                self.ba_point.confirm_subsystem_button
            )
        
        with allure.step("搜尋子系統"):
            self.base.search_item(
                self.ba_point.subsystem_keyword_input,
                SubsystemCases.VALID.name
            )
            self.base.wait_loading()
            self.base.expect_to_be_visible(
                self.ba_point.subsystem_list
            )

    @pytest.mark.low
    @allure.title("驗證可正常新增設備類別")
    def test_add_device_type(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_setting_button
        )

        with allure.step("新增設備類別"):
            self.ba_point.edit_device_type_button.click()
            self.ba_point.add_device_type(
               DeviceTypeCases.VALID
            )

        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增設備類別',
                self.ba_point.confirm_button
            )

        with allure.step("搜尋設備類別"):
            self.base.search_item(
                self.ba_point.search_device_type_input,
                DeviceTypeCases.VALID.name
            )
        
            self.base.expect_to_be_visible(
                self.ba_point.device_type_list
            )
        
        self.ba_point.close_dialog_button.click()
    

    @pytest.mark.low
    @allure.title("驗證可正常新增設備")
    def test_add_device(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_setting_button
        )

        with allure.step("新增設備"):
            self.ba_point.add_device(
                DeviceCases.VALID,
                DeviceTypeCases.VALID,
                SubsystemCases.VALID
            )
        
        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增設備',
                self.ba_point.confirm_device_button
            )
        
        with allure.step("搜尋設備"):
            self.base.search_item(
                self.ba_point.device_keyword_input,
                DeviceCases.VALID.ID
            )
            self.base.wait_loading()
            self.base.expect_to_be_visible(
                self.ba_point.device_list
            )
        
    
    @pytest.mark.low
    @allure.title("驗證可正常新增屬性類別")
    def test_add_attribute_type(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_attribute_setting_button
        )

        with allure.step("新增屬性類別"):
            self.ba_point.edit_attribute_type_button.click()
            self.ba_point.add_attribute_type(
                AttributeTypeCases.VALID
            )

        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增屬性類別',
                self.ba_point.confirm_button
            )

        with allure.step("搜尋屬性類別"):
            self.base.search_item(
                self.ba_point.search_attribute_type_button,
                AttributeTypeCases.VALID.name
            )

            self.base.expect_to_be_visible(
                self.ba_point.attribute_list
            )
        
        self.ba_point.close_dialog_button.click()
    

    @pytest.mark.low
    @allure.title("驗證可正常新增屬性")
    def test_add_attribute(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_attribute_setting_button
        )

        with allure.step("新增屬性"):
            self.ba_point.add_attribute(
                AttributeCases.VALID,
                AttributeTypeCases.VALID,
                DeviceCases.VALID
            )
        
        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增屬性',
                self.ba_point.confirm_button
            )
        
        with allure.step("搜尋屬性"):
            self.base.search_item(
                self.ba_point.attribute_keyword_input,
                AttributeCases.VALID.ID
            )
            self.base.wait_loading()
            self.base.expect_to_be_visible(
                self.ba_point.attribute_list
            )

class TestDeleteBaPoint:
    """帳號管理驗證-刪除子系統/設備/屬性"""

    @pytest.fixture(autouse=True)
    def setup(self,setup_page):
        self.base, self.page = setup_page
        self.ba_point = BaPoint(self.page)
        self.login_page = LoginPage(self.page)
        self.base.navigate('/Manage/BAPoint')
        yield
    

    @pytest.mark.low
    @allure.title("驗證可正常刪除屬性")
    def test_delete_attribute(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_attribute_setting_button
        )

        with allure.step("搜尋屬性"):
            self.base.search_item(
                self.ba_point.attribute_keyword_input,
                AttributeCases.VALID.ID
            )
        
        self.base.wait_loading()
        with allure.step("刪除屬性"):
            while self.ba_point.attribute_list.count() > 0:
                self.base.delete_item(
                    self.ba_point.delete_attribute_button,
                    self.ba_point.confirm_button
                )
    
    @pytest.mark.low
    @allure.title("驗證可正常刪除屬性類別")
    def test_delete_attribute_type(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_attribute_setting_button
        )

        with allure.step("搜尋屬性類別"):
            self.ba_point.edit_attribute_type_button.click()
            self.base.search_item(
                self.ba_point.search_attribute_type_button,
                AttributeTypeCases.VALID.name
            )
        
        with allure.step("刪除屬性類別"):
            while self.ba_point.device_attribute_type_list.count() > 0:
                self.base.delete_item(
                    self.ba_point.delete_attribute_type_button,
                    self.ba_point.confirm_button
                )
        self.ba_point.close_dialog_button.click()
    
    @pytest.mark.low
    @allure.title("驗證可正常刪除設備")
    def test_delete_device(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_setting_button
        )

        with allure.step("搜尋設備"):
            self.base.search_item(
                self.ba_point.device_keyword_input,
                DeviceCases.VALID.ID
            )
        
        self.base.wait_loading()
        with allure.step("刪除設備"):
            while self.ba_point.device_list.count() > 0:
                self.base.delete_item(
                    self.ba_point.delete_device_button,
                    self.ba_point.confirm_button
                )
    

    @pytest.mark.low
    @allure.title("驗證可正常刪除設備類別")
    def test_delete_device_type(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.device_setting_button
        )

        with allure.step("搜尋設備類別"):
            self.ba_point.edit_device_type_button.click()
            self.base.search_item(
                self.ba_point.search_device_type_input,
                DeviceTypeCases.VALID.name
            )
        
        with allure.step("刪除設備類別"):
            while self.ba_point.device_type_list.count() > 0:
                self.base.delete_item(
                    self.ba_point.delete_attribute_type_button,
                    self.ba_point.confirm_button
                )
        self.ba_point.close_dialog_button.click()


    @pytest.mark.low
    @allure.title("驗證可正常刪除子系統")
    def test_delete_subsystem(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.subsystem_setting_button
        )

        with allure.step("搜尋子系統"):
            self.base.search_item(
                self.ba_point.subsystem_keyword_input,
                SubsystemCases.VALID.name
            )
        
        self.base.wait_loading()
        with allure.step("刪除子系統"):
            while self.ba_point.subsystem_list.count() > 0:
                self.base.delete_item(
                    self.ba_point.delete_subsystem_button,
                    self.ba_point.confirm_button
                )
    

    @pytest.mark.low
    @allure.title("驗證可正常刪除子系統類別")
    def test_delete_subsystem_type(self):
        self.ba_point.direct_right_page(
            settingPage = self.ba_point.subsystem_setting_button
        )

        with allure.step("搜尋子系統類別"):
            self.ba_point.edit_device_type_button.click()
            self.base.search_item(
                self.ba_point.search_device_type_input,
                SubsystemTypeCases.VALID.name
            )
        
        with allure.step("刪除子系統類別"):
            while self.ba_point.subsystem_type_list.count() > 0:
                self.base.delete_item(
                    self.ba_point.delete_device_type_button,
                    self.ba_point.confirm_button
                )
        self.ba_point.close_dialog_button.click()