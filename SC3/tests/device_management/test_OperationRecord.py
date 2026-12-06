"""運轉記錄"""
from playwright.sync_api import Page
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


def test_GetOperationRecord(page: Page):
    """匯出設備屬性的運轉紀錄並截圖"""
    operationRecord_page = DeviceManagementPage(page = page)
    device = operationRecord_page.test_deviceRecord_name

    #開啟後台
    operationRecord_page.enter_backstage_button.click()
    operationRecord_page.enter_operationRecord_button.click()

    #確認點位可正常查看曲線且可匯出檔案------
    operationRecord_page.choose_deviceproperty_button.click()
    operationRecord_page.choose_propertypoint_button.click()
    page.get_by_text(device).click()
    operationRecord_page.close_button.click()
    operationRecord_page.confirm_button.click()

    page.screenshot(path=f"""{path_to_screenshot_and_file}/後台-運轉紀錄.png""")

    #確認按鈕是否隱藏
    if operationRecord_page.export_excel_button.is_hidden():
        print(f"""{device} 此設備屬性無運轉紀錄，無法匯出檔案""")
    else:
        operationRecord_page.export_excel_button.click()
        operationRecord_page.export_ods_button.click()
        page.wait_for_timeout(5000)


    
