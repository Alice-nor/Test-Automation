"""設備資訊"""
from playwright.sync_api import Page, expect
from pages.device_management.device_management_page import DeviceManagementPage

import os

path_to_screenshot_and_file = "screenshot & download" #截圖資料夾路徑
path_to_screenshot_and_file_download = "screenshot & download"


# 定義下載事件處理程序
def on_download(download):
    # 設置文件保存路徑
    download_path = os.path.join( path_to_screenshot_and_file_download, download.suggested_filename)
    download.save_as(download_path)
    print(f"文件已保存到：{download_path}")


def test_searchSystem(page: Page):
    """驗證子系統搜尋功能正常"""
    deviceInfo_page = DeviceManagementPage(page = page)

    #開啟後台
    deviceInfo_page.enter_backstage_button.click()
    deviceInfo_page.enter_deviceInfo_button.click()
    
    # #驗證搜尋子系統
    deviceInfo_page.search_deviceinfo(ListType = 1, searchType = 0)


def test_searchdevice(page: Page):
    """驗證設備類別搜尋功能正常"""
    deviceInfo_page = DeviceManagementPage(page = page)

    #開啟後台
    deviceInfo_page.enter_backstage_button.click()
    deviceInfo_page.enter_deviceInfo_button.click()
    
    # #驗證搜尋子系統
    deviceInfo_page.search_deviceinfo(ListType = 2, searchType = 2)


def test_searchkeywords(page: Page):
    """驗證設備類別搜尋功能正常"""
    deviceInfo_page = DeviceManagementPage(page = page)
    device = deviceInfo_page.test_device_name
    
    #開啟後台
    deviceInfo_page.enter_backstage_button.click()
    deviceInfo_page.enter_deviceInfo_button.click()

    #驗證搜尋關鍵字&驗證點位於平面圖顯示正常(先確認該設備點位有拉至平面圖上)   
    page.get_by_placeholder('輸入關鍵字...').fill(device)
    device_name = page.locator('.syt-tbody .ng-scope td').nth(1).text_content()
    assert device == device_name, print(f"""關鍵字搜尋設備 {device_name} 異常""")
    

def test_exportFile(page: Page):
    """驗證匯出excel與ods功能正常"""
    deviceInfo_page = DeviceManagementPage(page = page)
    device = deviceInfo_page.test_device_name

    #開啟後台
    deviceInfo_page.enter_backstage_button.click()
    deviceInfo_page.enter_deviceInfo_button.click()

    #驗證搜尋關鍵字   
    page.get_by_placeholder('輸入關鍵字...').fill(device)

    #绑定下载事件處理程序到頁面上
    page.on('download', on_download)

    #下載excel與ods檔案
    page.get_by_text("匯出Excel").click()
    page.get_by_text("匯出Ods").click()


def test_devicePoint(page: Page):
    """驗證匯出excel與ods功能正常"""
    deviceInfo_page = DeviceManagementPage(page = page)
    device = deviceInfo_page.test_device_name

    #開啟後台
    deviceInfo_page.enter_backstage_button.click()
    deviceInfo_page.enter_deviceInfo_button.click()

    #驗證點位於平面圖顯示正常(先確認該設備點位有拉至平面圖上)   
    page.get_by_placeholder('輸入關鍵字...').fill(device)

    """印出無正常顯示於平面圖上的設備"""
    page.locator('.btn-function-map-marker').click()

    try:
        expect(page.locator('.device-point')) != None
    except AssertionError:
        print(f"""{device} 未正常顯示於平面圖上""")











    
