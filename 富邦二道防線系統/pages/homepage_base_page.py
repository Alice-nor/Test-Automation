from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from commons.variables import BASE_URL
import time

class HomepageBasePage(BasePage):
    def __init__(self, page: Page, route: str="/Home/Event") -> None:
        super().__init__(page, route)
        
        self.baseUrl = BASE_URL
        self.path_to_screenshot = "screenshot"
        self.t_year = time.localtime().tm_year
        self.t_month = time.localtime().tm_mon
        self.t_day = time.localtime().tm_mday

        #共用
        self.close_popup_button = self.page.locator('.modal-dialog .modal-close').nth(0)

        #首頁
        self.homepage_title = self.page.locator('.page-header-title')
        self.homepage_floortitle = self.page.locator('.content-title .ng-binding')
        self.selectFloorPlan_dropdown = self.page.locator('.edit-bar .default-input')
        self.floorPlan_button = self.page.locator('.showTooltip').nth(0)
        self.cameraSystem_button = self.page.locator('.showTooltip').nth(1)
        self.notification_button = self.page.locator('.showTooltip').nth(2)
        self.daily_button = self.page.locator('.showTooltip').nth(3)
        self.introduction_button = self.page.locator('.showTooltip').nth(4)
        self.close_intrPopup_button = self.page.locator('.modal-dialog .modal-close').nth(3)
        self.backend_button = self.page.locator('.showTooltip').nth(5)
        self.logout_button = self.page.locator('.showTooltip').nth(6)
        self.daily_popup = self.page.locator('.modal-dialog').first
        self.introduction_popup = self.page.locator('.modal-dialog').nth(3)
        self.enter_frontend_button = self.page.locator('.fa-desktop')


        #緊急事件列表頁面
        self.enter_urgentEventPage_button = self.page.locator('.link-icon-notification')

        #一般事件列表頁面
        self.enter_normalEventPage_button = self.page.get_by_text('一般事件列表')

        #緊急&一般事件列表頁面共用
        self.select_system_dropdown = self.page.locator('.filter-panel .default-select')
        self.search_system_button = self.page.get_by_text('搜尋')
        self.go_lastPage_button = self.page.locator('.last.paginate_button').nth(0)
        self.popup_info = self.page.locator('.col-detail-content .formarea-content.ng-binding')
        self.enter_returnPage_button = self.page.get_by_text('回報詳情')

        #帳號管理
        self.enter_account_button = self.page.get_by_text('帳號管理').nth(1)
        self.add_account_button = page.locator('.btn-outline')
        self.name_input = page.get_by_placeholder('請輸入使用者名稱')
        self.account_input = page.get_by_placeholder('請輸入登入帳號')
        self.phone_input = page.get_by_placeholder('請輸入通訊錄電話')
        self.email_input = page.get_by_placeholder('請輸入電子郵件')
        self.pw_input = page.get_by_placeholder('請輸入密碼')
        self.pw_again_input = page.get_by_placeholder('請輸入確認密碼').nth(0)
        self.user_button = page.locator('.fa-user-circle')
        self.account_logout_button = page.get_by_text('登出')
        self.deleteAccount_button = self.page.locator('.syt-tbody .ng-scope .td-nowrap .btn-function-delete').nth(0)
        self.confirm_button = self.page.locator('.modal-footer .btn-primary').nth(2)

    #測試站測試資料範圍
    def set_timeRange(self):
        self.page.locator('.start-date').click()
        self.page.get_by_text('2024年 八月').click()
        self.page.get_by_text('2024年').nth(0).click()
        self.page.get_by_text('2023').click()
        self.page.get_by_text('11月').click()
        self.page.get_by_text(' 搜尋').click()

    #驗證篩選子系統功能
    def search_system(self, type: str):
        systemList = self.page.query_selector_all('.filter-panel .dropdown-menu li')
        startdate = self.page.locator('.start-date').input_value()
        enddate = self.page.locator('.end-date').input_value()

        #篩選條件並印出未有資料的子系統
        for system in systemList:
            self.select_system_dropdown.click()
            system.click()
            self.search_system_button.click()
            eventList = self.page.locator('#urgentTable .ng-scope').nth(0)

            #驗證未有資料的子系統
            try:
                expect(eventList).not_to_be_empty()
            except AssertionError:
                print(f"""{system.text_content()} {startdate} ~ {enddate} 無{type}事件""")
    
    #進入最後一頁
    def go_lastpage(self):
        try:
            expect(self.go_lastPage_button).not_to_have_class('last paginate_button disabled')
            self.go_lastPage_button.click()
            self.page.wait_for_timeout(5000)
        except:
            #無法點擊至最後一頁則不理會
            self.page.wait_for_timeout(5000)

    #驗證跳窗基本資料
    def test_basicInfo(self):
        eventList = self.page.query_selector_all('#urgentTable .ng-scope')
        eventList1 = self.page.locator('#urgentTable .ng-scope').nth(0)

        #印出未有資料的緊急事件列表
        if eventList1.is_visible() == False:
            print('緊急事件列表為空')
        else:
            for event in eventList:
                event.query_selector('.btn-more').click()
                eventName = self.popup_info.nth(0)
                eventTime = self.popup_info.nth(1)
                eventStatus = self.popup_info.nth(2)
                eventSystem = self.popup_info.nth(3)
                eventDevice = self.popup_info.nth(4)
                eventLocation = self.popup_info.nth(5)

                #驗證事件名稱、時間、狀態、子系統、設備與地點不為空
                try:
                    expect(eventName).not_to_be_empty() == None
                    expect(eventTime).not_to_be_empty() == None
                    expect(eventStatus).not_to_be_empty() == None
                    expect(eventSystem).not_to_be_empty() == None
                    expect(eventDevice).not_to_be_empty() == None
                    expect(eventLocation).not_to_be_empty() == None
                    self.close_popup_button.click()
                except Exception as e:
                    self.close_popup_button.click()
                    print(event.query_selector('td:nth-child(3)').text_content(),
                          event.query_selector('td:nth-child(5)').text_content(),
                          '事件的基本資訊顯示異常')
                    print(e)

    #驗證跳窗連動資訊
    def test_linkedInfo(self):
        eventList = self.page.query_selector_all('#urgentTable .ng-scope')
        eventList1 = self.page.locator('#urgentTable .ng-scope').nth(0)

        #印出未有資料的緊急事件列表
        if eventList1.is_visible() == False:
            print('緊急事件列表為空')
        else:
            for event in eventList:
                #印出連動資訊結果為進行中、失敗的內容
                event.query_selector('.btn-more').click()
                eventName = self.popup_info.nth(0)
                eventTime = self.popup_info.nth(1)
                
                linkedActionList = self.page.query_selector_all('#eventProcessRecordTable .syt-tbody .ng-scope')
                linkedAction = self.page.locator('#eventProcessRecordTable .syt-tbody .ng-scope').nth(0)
                try:
                    expect(linkedAction).to_be_visible() == None
                    for detail in linkedActionList:
                        if detail.query_selector('td:nth-child(2)').text_content() == '進行中':
                            print(eventName.text_content(), 
                                  eventTime.text_content(),
                                  detail.query_selector('td:nth-child(1)').text_content(),
                                  '連動持續進行中')
                        if detail.query_selector('td:nth-child(2)').text_content() == '失敗':
                            print(eventName.text_content(), 
                                  eventTime.text_content(),
                                  detail.query_selector('td:nth-child(1)').text_content(),
                                  '連動持續進行中')
                        else:
                            #連動結果成功則不理會
                            continue
                    self.close_popup_button.click()  
                except AssertionError:
                    self.close_popup_button.click()
                

    #驗證回報內容與列表中顯示的狀態
    def test_returnRecord(self):
        eventList = self.page.query_selector_all('#urgentTable .ng-scope')
        eventList1 = self.page.locator('#urgentTable .ng-scope').nth(0)

        #印出未有資料的緊急事件列表
        if eventList1.is_visible() == False:
            print('緊急事件列表為空')
        else:
            for event in eventList:
                #印出回報為已結案、未結案是否與欄位顯示相同
                event.query_selector('.btn-more').click()
                self.enter_returnPage_button.click()
                returnRecord = self.page.locator('#eventReportTable .syt-tbody .ng-scope').nth(0)          
                try:
                    expect(returnRecord).to_be_visible()
                    returnStatus = (returnRecord.locator('td').nth(2).text_content()).replace(" ","")
                    self.close_popup_button.click()
                    if returnStatus == '已結案':
                        assert event.query_selector('.badge-secondary').text_content() == '已結案'
                    else:
                        assert event.query_selector('.badge-danger').text_content() == '未結案'
                except:
                    #沒有回報紀錄則關閉不驗證
                    self.close_popup_button.click()
    
    
    #驗證Moxa斷線事件，底色為粉色
    def test_bgColor(self):
        eventList = self.page.query_selector_all('#urgentTable .ng-scope')
        eventList1 = self.page.locator('#urgentTable .ng-scope').nth(0)

        #印出未有資料的緊急事件列表
        if eventList1.is_visible() == False:
            print('緊急事件列表為空')
        else:
            for event in eventList:
                eventName = self.popup_info.nth(0)
                if eventName.text_content() == 'Moxa斷線':
                    assert event.get_attribute('style') == 'background-color: rgb(255, 236, 236);'
                    #非為Moxa斷線事件則不驗證


    #新增帳號填入表單內容
    def fill_in_account_form(self, name: str, phone: str, email: str, pw: str, account: str | None):
        self.name_input.fill(name)
        if account:
            self.account_input.fill(account)
        self.phone_input.fill(phone)
        self.email_input.fill(email)
        self.pw_input.fill(pw)
        self.pw_again_input.fill(pw)
        self.page.locator('.default-select').nth(2).click()
        self.page.get_by_text('一般管理員').click()
        """
        子系統權限
        全選：     ('.input-check').nth(0)
        消防系統： ('.input-check').nth(1)
        監視系統： ('.input-check').nth(2)

        後台功能權限
        全選：     ('.input-check').nth(3)
        設備管理： ('.input-check').nth(4)
        通知管理： ('.input-check').nth(5)
        平台管理： ('.input-check').nth(6)
        圖面管理： ('.input-check').nth(7)
        事件管理： ('.input-check').nth(8)
        連動管理： ('.input-check').nth(9)
        """
        self.page.locator('.input-check').nth(4).click()
        self.page.locator('.input-check').nth(5).click()
        self.page.locator('.input-check').nth(6).click()
        self.page.get_by_text('確定').nth(0).click()

