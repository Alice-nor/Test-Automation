from datetime import datetime
import json
from pathlib import Path

import pytest

from playwright.sync_api import BrowserContext, Page
from commons.variables import STORAGE_NAME

# import ddddocr

base_url = 'https://192.168.100.197:4433'

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args) -> dict:
    return {
        **browser_type_launch_args,
        "headless" : False,
    }

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args) -> dict:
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
    ### [登入] ###
    #導至SC 3.0
    page.goto(base_url)
    #抓驗證碼的位置
    #page.locator("#img-captcha").screenshot(path="captcha.png")
    
    # 當驗證碼並非為固定數字時，請使用以下方法判斷驗證碼內容

    #呼叫、使用套件
    # ocr = ddddocr.DdddOcr()

    #套件使用方法(如該方法github所寫照著使用)
    # with open("captcha.png", 'rb') as f:
    #     img_bytes = f.read()
    
    #得到結果
    # result = ocr.classification(img_bytes)

    #輸出結果驗證碼內容
    # print(result)
    # -----------------------

    if "Login" in page.url:
        page.locator("#CaptchaCode").fill("1111")
        #填入帳號密碼
        page.locator("#loginUserName").fill("admin")
        page.locator("#Password").fill("8ik,(OL>")
        #點擊登入
        page.locator('.btn-md').click()
        page.wait_for_timeout(1000)

        page.context.storage_state(path="state.json")

    return page


@pytest.fixture
def today_date():
    return datetime.now().strftime("%Y%m%d")