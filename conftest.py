from datetime import datetime
import json
from pathlib import Path
from commons.variables import BASE_URL
from pages.login_page import LoginPage
from pages.base_page import BasePage

import pytest, allure

from playwright.sync_api import Page, Browser, BrowserContext
from commons.variables import STORAGE_NAME
from commons.test_data.account_data import AccountCases

import ddddocr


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
def setup_page(context: BrowserContext) -> Page:
    page = context.new_page()
    login = LoginPage(page)
    login.page.goto(BASE_URL)

    if "Login" in page.url:
        # 登入流程
        # result = login.check_Captcha()
        result = '0000'
        login.login(
            AccountCases.ADMIN.login_name,
            AccountCases.ADMIN.pd,
            result
            )
        login.click_login_btn()
        page.context.storage_state(path="state.json")

    base = BasePage(page)
    yield base, page
    page.close()

@pytest.fixture
def today_date():
    return datetime.now().strftime("%Y%m%d")

@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    if "critical" in item.keywords:
        allure.dynamic.severity(allure.severity_level.CRITICAL)
    elif "low" in item.keywords:
        allure.dynamic.severity(allure.severity_level.MINOR)