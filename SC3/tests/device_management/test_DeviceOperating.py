"""運轉時數"""
from playwright.sync_api import Page
from pages.device_management.device_management_page import DeviceManagementPage


def test_DeviceOperating(page: Page):
    deviceOperation_page = DeviceManagementPage(page = page)

    #開啟後台
    deviceOperation_page.enter_backstage_button.click()
    deviceOperation_page.enter_deviceOperation_button.click()

    #新增運轉紀錄
    deviceOperation_page.create_record_button.click()
    deviceOperation_page.choose_devicepoint.click()
    deviceOperation_page.check_button.click()

    """驗證運轉時數是否成功新增"""
    deviceOperation_page.search_device_input.fill('4F_M01')
    


