"""後台 平台事件總覽"""
import pytest, allure
from pages.event_platform import EventPlatformPage
from commons.test_data.platform_data import *
from commons.test_data.ba_data import *

@allure.epic("後台管理系統")
@allure.feature("平台事件總覽-緊急事件")
class TestUrgentEvent:
    """緊急事件"""

    @pytest.fixture(autouse=True)
    def setup(self, setup_page):
        self.base, self.page = setup_page
        self.event_page = EventPlatformPage(self.page)
        self.base.navigate('/Manage/Platform')
        yield

    @pytest.mark.critical
    @allure.title("驗證可正常新增事件(預設自動通知/連動)")
    def test_add_event(self):

        with allure.step("新增緊急數值事件"):
            self.event_page.add_event(
                urgentEventCases.VALID,
                BaseEventCases.VALID,
                numericEventCases.VALID,
                interactionAttributeCases.VALID
                )
        
        with allure.step("確認新增成功訊息"):
            self.base.assert_dialog(
                '新增緊急事件',
                self.event_page.finish_button
            )
        
        with allure.step("確認緊急事件跳窗資訊"):
            self.event_page.check_event_info(
                errorCases.VALID,
                urgentEventCases.VALID,
                eventRecordCases.VALID,
                BaseEventCases.VALID,
                interactionAttributeCases.VALID
            )

    @pytest.mark.critical
    @allure.title("確認查看事件有正常顯示")
    def test_event_detail(self):
        with allure.step("搜尋事件"):
            self.base.search_item(
                self.event_page.search_event_name_input,
                urgentEventCases.VALID.urgent_event_name,
                self.event_page.search_button
            )
        with allure.step("查看事件內容有正常顯示"):   
            self.event_page.check_event_detail_dialog(
                urgentEventCases.VALID,
                eventRecordCases.VALID,
                numericEventCases.VALID
            )   

    @pytest.mark.critical
    @allure.title("驗證可正常關閉事件")
    def test_close_event(self):
        with allure.step("搜尋事件"):
            self.base.search_item(
                self.event_page.search_event_name_input,
                urgentEventCases.VALID.urgent_event_name,
                self.event_page.search_button
            )

        with allure.step("關閉事件"):
            self.event_page.close_event()

    @pytest.mark.critical
    @allure.title("驗證可正常啟用事件")
    def test_enable_event(self):
        with allure.step("搜尋事件"):
            self.base.search_item(
                self.event_page.search_event_name_input,
                urgentEventCases.VALID.urgent_event_name,
                self.event_page.search_button
            )
        
        with allure.step("啟用事件"):
            #啟用事件(預設改為不連動動作、通知)
            self.event_page.enable_event(
                eventRecordCases.VALID,
                errorCases.VALID
            )

    @allure.title("驗證可搜尋事件")
    def test_search_event(self):
        with allure.step("搜尋事件"):
            self.base.search_item(
                self.event_page.search_event_name_input,
                urgentEventCases.VALID.urgent_event_name,
                self.event_page.search_button
            )

        with allure.step("驗證事件搜尋結果顯示"):
            self.base.expect_to_be_visible(
                self.event_page.event_name_list.last
            )

    @pytest.mark.low
    @allure.title("驗證可複製事件")
    def test_copy_event(self):
        with allure.step("搜尋事件"):
            self.base.search_item(
                self.event_page.search_event_name_input,
                urgentEventCases.VALID.urgent_event_name,
                self.event_page.search_button
            )
        
        count = self.event_page.event_name_list.count()
        with allure.step("複製事件"):
            self.event_page.copy_event_button.last.click()
            self.event_page.confirm_button.click()
        
        new_count = self.event_page.event_name_list.count()
        with allure.step("確認複製事件成功"):
            assert new_count > count
    
    
    @allure.title("驗證可刪除事件")
    def test_delete_event(self):
        with allure.step("搜尋事件"):
            self.base.search_item(
                self.event_page.search_event_name_input,
                urgentEventCases.VALID.urgent_event_name,
                self.event_page.search_button
            )

        with allure.step("刪除事件"):
            while self.event_page.event_name_list.count() > 0:
                self.base.delete_item(
                    self.event_page.delete_event_button.last,
                    self.event_page.confirm_button
                )


# @allure.epic("後台管理系統")
# @allure.feature("平台事件總覽-一般事件")
# class TestNormalEvent:
#     """一般事件"""

#     @pytest.fixture(autouse=True)
#     def setup(self, setup_page):
#         self.base, self.page = setup_page
#         self.event_page = EventPlatformPage(self.page)
#         self.base.navigate('/Manage/Platform')
#         yield
    

#     @allure.title("驗證可修改事件(緊急事件改為一般事件)")
#     def test_edit_event(self):
#         with allure.step("搜尋事件"):
#             self.base.search_item(
#                 self.event_page.search_event_name_input,
#                 self.event_page.urgent_event_name,
#                 self.event_page.search_button
#             )

#         with allure.step("修改事件"):
#             self.base.expect_to_be_visible(
#                 self.event_page.event_name_list.last
#             )
            
#             self.event_page.edit_event_button.click()
#             self.event_page.event_name_input.fill(self.event_page.normal_event_name)
#             self.event_page.choose_event_level_dropdown.click()
#             self.event_page.choose_normal_level.click()
#             self.event_page.next_step_button.click()
#             self.event_page.step2_finish_button.click()

#         with allure.step("驗證一般事件於事件列表中顯示"):
#             self.base.open_event_list.click()
#             self.base.normal_event_button.click()
#             self.base.search_event_name_input.fill(self.event_page.normal_event_name)
#             self.base.search_event_button.click()
#             self.base.expect_to_be_visible(self.base.event_list)
    
#     @allure.title("驗證可刪除事件")
#     def test_delete_event(self):
#         with allure.step("搜尋事件"):
#             self.base.search_item(
#                 self.event_page.search_event_name_input,
#                 self.event_page.normal_event_name,
#                 self.event_page.search_button
#             )

#         with allure.step("刪除事件"):
#             while self.event_page.event_name_list.count() > 0:
#                 self.base.delete_item(
#                     self.event_page.delete_event_button.last,
#                     self.event_page.confirm_button
#                 )