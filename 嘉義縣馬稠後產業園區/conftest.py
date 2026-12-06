from datetime import datetime
import json
from pathlib import Path

import pytest
import ddddocr

from playwright.sync_api import BrowserContext, Page
#2025/02/06 新增引用參數BASE_URL，就不用維護兩個網址了
from commons.variables import STORAGE_NAME,BASE_URL



#base_url = 'https://demo.ew-demo.com/web/Login'

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args) -> dict:
    return {
        **browser_type_launch_args,
        "headless" : False,
    }

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args) -> dict:
    #如果沒有紀錄Session的檔案(state.json)就建立
    if not Path(STORAGE_NAME).is_file():
        with open(file=STORAGE_NAME, mode="w", encoding="utf-8") as file:
            json.dump({}, file)
    

    return {
        **browser_context_args,
        "ignore_https_errors" : True,
        "viewport": {
            "width": 1920,
            "height": 1080
        },
        "storage_state" : STORAGE_NAME
    }

@pytest.fixture
def page(context: BrowserContext) -> Page:
    page = context.new_page()
    
    #登入，導至SC 4.0
    page.goto(BASE_URL)

    '''
    2025/02/06新增，由於在測試站與實際案場有差異，考量測試站的Url一定會有「demo」，因此用if...else分割
    '''
    if "demo" in page.url:
        if "Login" in page.url:

            #填入帳號、密碼與驗證碼
            page.locator(".MuiInputBase-input").nth(0).fill("admin")
            page.locator(".MuiInputBase-input").nth(1).fill("8ik,(OL>")
            page.locator(".MuiInputBase-input").nth(2).fill("0000")
            # page.locator(".MuiInputBase-input").nth(2).fill(result)

            #點擊登入
            page.locator('button.MuiButtonBase-root').click()
            page.wait_for_timeout(1000)

            page.context.storage_state(path="state.json")
        #如果已經登入，就不管他，跳過
        else:
            page.context.storage_state(path="state.json")

        return page
    
    else:
        if "Login" in page.url:
            page.get_by_test_id('captcha_pic').screenshot(path="captcha.png")

            #當驗證碼並非為固定數字時，請使用以下方法判斷驗證碼內容
            #呼叫、使用套件
            ocr = ddddocr.DdddOcr()

            with open("captcha.png", 'rb') as f:
                img_bytes = f.read()
            result = ocr.classification(img_bytes)
            print(result)

            #填入帳號、密碼與驗證碼
            page.locator(".MuiInputBase-input").nth(0).fill("admin")
            page.locator(".MuiInputBase-input").nth(1).fill("Inwellcom-3edc")
            page.locator(".MuiInputBase-input").nth(2).fill(result)

            #點擊登入
            page.locator('button.MuiButtonBase-root').click()
            page.wait_for_timeout(1000)

            page.context.storage_state(path="state.json")

        return page



@pytest.fixture
def today_date():
    return datetime.now().strftime("%Y%m%d")