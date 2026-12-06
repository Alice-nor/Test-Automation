"""帳號管理"""
from playwright.sync_api import Page

from pages.account_management.account_management_page import AccountManagementPage


def test_createAccount(page: Page, today_date: str):
    """驗證帳號的新增功能"""
    account_page = AccountManagementPage(page = page)

    #以下為測試資料
    username = f"""測試人員_{today_date}"""
    account = f"""test_{today_date}"""
    phonenumber = '0900000000'
    email = 'test@gmail.com'
    
    #開啟後台
    account_page.enter_backstage_button.click()
    account_page.enter_accountPage_button.click()

    #新增帳號
    account_page.add_account_button.click()
    account_page.fill_in_account_form(name = username, account = account, phone = phonenumber, email = email)

    """驗證帳號是否成功新增"""
    name_add = page.locator('.syt-tbody .ng-scope td:nth-child(2)').nth(0).text_content()
    assert name_add == username, print('帳號未成功新增')
    

def test_editAccount(page: Page, today_date: str):
    """驗證帳號的修改功能"""
    account_page = AccountManagementPage(page = page)

    #以下為測試資料
    username_edit = f"""測試人員_{today_date}_修改"""
    phonenumber_edit = '0900000022'
    email_edit = 'testtest@gmail.com'

    #開啟後台
    account_page.enter_backstage_button.click()
    account_page.enter_accountPage_button.click()

    #修改帳號
    account_page.edit_account_button.click()
    account_page.fill_in_account_form(name = username_edit, phone = phonenumber_edit, email = email_edit, account = None)

    """驗證帳號是否成功修改"""
    account_page.edit_account_button.click()
    assert account_page.test_name_edit.input_value() == username_edit, print('帳號姓名未成功修改')
    assert account_page.test_phone_edit.input_value() == phonenumber_edit, print('帳號電話未成功修改')
    assert account_page.test_email_edit.input_value() == email_edit, print('帳號電子信箱未成功修改')

def test_deleteAccount(page: Page, today_date: str):
    """驗證帳號的刪除功能"""
    account_page = AccountManagementPage(page = page)

    #以下為測試資料
    username_edit = f"""測試人員_{today_date}_修改"""

    #開啟後台
    account_page.enter_backstage_button.click()
    account_page.enter_accountPage_button.click()

    #刪除帳號
    account_page.delete_account()

    """驗證帳號是否成功刪除"""
    test_name = page.locator('.syt-tbody .ng-scope td:nth-child(2)').nth(0).text_content()
    assert test_name != username_edit, print('帳號未成功刪除')

def test_navigate_to_account_page(page: Page) -> None:
    account_page = AccountManagementPage(page = page)
    account_page.navigate()