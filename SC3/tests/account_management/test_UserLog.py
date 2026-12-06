"""使用者日誌"""
from playwright.sync_api import Page, expect
from pages.account_management.account_management_page import AccountManagementPage
import os

path_to_screenshot_and_file = "screenshot & download" #截圖資料夾路徑
path_to_screenshot_and_file_download = "screenshot & download\使用者日誌"

# 定義下載事件處理程序
def on_download(download):
    # 設置文件保存路徑
    base_path = path_to_screenshot_and_file_download
    filename = download.suggested_filename
    download_path = os.path.join(base_path, filename)
    
    # 如果文件已存在，添加遞增的數字
    counter = 1
    while os.path.exists(download_path):
        name, ext = os.path.splitext(filename)
        new_filename = f"{name}-{counter}{ext}"
        download_path = os.path.join(base_path, new_filename)
        counter += 1

    download.save_as(download_path)
    print(f"文件已保存到：{download_path}")


def test_day_UserLog(page: Page):
    """驗證使用者日誌日報表可正常查詢與匯出"""
    userLog_page = AccountManagementPage(page = page)
    userLog_page.enter_backstage_button.click()
    userLog_page.enter_userLogPage_button.click()

    #绑定下载事件處理程序到頁面上
    page.on('download', on_download)
    #驗證日報表
    userLog_page.search_data()


def test_month_UserLog(page: Page):
    """驗證使用者日誌月報表可正常查詢與匯出"""
    userLog_page = AccountManagementPage(page = page)
    userLog_page.enter_backstage_button.click()
    userLog_page.enter_userLogPage_button.click()

    #绑定下载事件處理程序到頁面上
    page.on('download', on_download)
    #驗證月報表
    userLog_page.search_month_button.click()
    userLog_page.search_confirm_button.click()
    userLog_page.search_data()


def test_year_UserLog(page: Page):
    """驗證使用者日誌年報表可正常查詢與匯出"""
    userLog_page = AccountManagementPage(page = page)
    userLog_page.enter_backstage_button.click()
    userLog_page.enter_userLogPage_button.click()

    #绑定下载事件處理程序到頁面上
    page.on('download', on_download)   
    #驗證年報表
    userLog_page.search_year_button.click()
    userLog_page.search_confirm_button.click()
    userLog_page.search_data()








    