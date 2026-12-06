from playwright.sync_api import Page, expect

from pages.base_page import BasePage

class AccountManagementPage(BasePage):
    def __init__(self, page: Page, route: str="/Manage/Account") -> None:
        super().__init__(page, route)

        self.enter_backstage_button = self.page.locator('.link-icon-setting')

        #帳號管理頁面
        self.enter_accountPage_button = self.page.get_by_text('帳號管理').nth(1)
        self.add_account_button = page.locator('.btn-outline')
        self.edit_account_button = page.locator('.syt-tbody .ng-scope .td-nowrap .btn-function-edit').nth(0)
        self.name_input = page.get_by_placeholder('請輸入使用者名稱')
        self.account_input = page.get_by_placeholder('請輸入登入帳號')
        self.phone_input = page.get_by_placeholder('請輸入通訊錄電話')
        self.email_input = page.get_by_placeholder('請輸入電子郵件')
        self.delete_account_button = self.page.locator('.syt-tbody .ng-scope .td-nowrap .btn-function-delete').nth(0)
        self.confirm_button = self.page.locator('.modal-footer .btn-primary').nth(2)

        #帳號管理頁面 - 測試資料
        self.test_name_edit = page.get_by_placeholder('請輸入使用者名稱')
        self.test_phone_edit = page.get_by_placeholder('請輸入通訊錄電話')
        self.test_email_edit = page.get_by_placeholder('請輸入電子郵件')

        #使用者日誌頁面
        self.enter_userLogPage_button = self.page.get_by_text('使用者日誌')
        self.search_month_button = page.get_by_text('月報表')
        self.search_year_button = page.get_by_text('年報表')
        self.search_confirm_button = page.get_by_text('搜尋')

    #新增/修改帳號填入表單內容
    def fill_in_account_form(self, name: str, phone: str, email: str, account: str | None):
        self.name_input.fill(name)
        if account:
            self.account_input.fill(account)
        self.phone_input.fill(phone)
        self.email_input.fill(email)
        self.page.get_by_text('確定').nth(0).click()

    #刪除帳號
    def delete_account(self):
        self.delete_account_button.click()
        self.confirm_button.click()


    #驗證使用者日誌
    def search_data(self):

        userLog = self.page.locator('.syt-tbody .ng-scope').nth(0)
        range_value = self.page.locator('.date').input_value()

        try:
            """印出當日/月/年無資料的"""
            if expect(userLog).not_to_be_empty() == None:
                #下載excel與ods檔案
                self.page.get_by_text("匯出Excel").nth(0).click()
                self.page.get_by_text("匯出Ods").nth(0).click()

                """印出清單與chart數量不同的內容"""
                self.page.get_by_text('顯示圖表').click()

                #3種類別：使用者、日誌類別、類別內容
                for i in range(3):
                    self.page.locator('#selectCategory').click() 
                    self.page.locator('.dropdown.open .dropdown-menu li').nth(i).click()
                    self.page.get_by_text('顯示清單').click()
                    self.page.locator('#chartDetailModal .modal-close').click()
                    list = self.page.query_selector_all('#chartDetailModal .modal-body tbody:nth-child(2) .ng-scope')

                    n = -1
                    for item in list:
                        n = n + 1

                        categorylist_day = item.query_selector('td:nth-child(odd) span')
                        number_day = item.query_selector('td:nth-child(even)')
                        chart_day_list = self.page.locator('.amcharts-chart-div g g g g').nth(n)
                        chart_text = chart_day_list.get_attribute('aria-label')

                        if chart_text.lstrip().startswith(categorylist_day.text_content()):
                            assert chart_text.replace(",","").endswith(number_day.text_content()), print(f"""{range_value} 報表 使用者日誌統計清單與圖表中，累計次數不相同""")
                        else:
                            print(chart_text.lstrip(),categorylist_day.text_content())
                            print(f"""{range_value} 報表 使用者日誌統計清單與圖表中，類別名稱不相同""")
                    
                    #下載excel與ods檔案
                    self.page.get_by_text("匯出Excel").nth(1).click()
                    self.page.get_by_text("匯出Ods").nth(1).click() 

            else:
                print(f"""{range_value} 使用者日誌無內容""")       
        except Exception as e:
            print(e)
