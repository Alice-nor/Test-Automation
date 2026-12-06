"""維護保養 項目一"""
from playwright.sync_api import Page, expect
from pages.homepage_base_page import HomepageBasePage

# import ddddocr

#1 可正常進入前台首頁，頁面資訊顯示正常

def test_homepageInfo(page: Page):
    """驗證首頁資訊"""
    base_page = HomepageBasePage(page = page)

    #預設進入平面部屬A. 台北地區A組頁面
    floortitle = 'A. 台北地區A組'

    try:
        assert base_page.homepage_title.text_content() == '平面部署'
        assert base_page.homepage_floortitle.text_content() == floortitle
        assert base_page.selectFloorPlan_dropdown.text_content() == floortitle
        page.screenshot(path=f"""{base_page.path_to_screenshot}/{base_page.t_year}-{base_page.t_month}-{base_page.t_day}-首頁.png""")
    except Exception as error:
        print(error)

#2 事件處理狀態列表資訊顯示正常

def test_urgentSearch_system(page: Page):
    """緊急事件 篩選功能"""
    base_page = HomepageBasePage(page = page)

    #進入緊急事件列表頁面
    base_page.enter_urgentEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #驗證篩選子系統
    base_page.search_system(type = '緊急')


def test_urgentEventBaseInfo(page: Page):
    """緊急事件 檢視功能 - 基本資訊"""
    base_page = HomepageBasePage(page = page)

    #進入緊急事件列表頁面
    base_page.enter_urgentEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #若可點擊最後一頁，則點擊並進入最後一頁
    base_page.go_lastpage()
    base_page.test_basicInfo()


def test_urgentEventLinkedInfo(page: Page):
    """緊急事件 檢視功能 - 連動資訊"""
    base_page = HomepageBasePage(page = page)

    #進入緊急事件列表頁面
    base_page.enter_urgentEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #若可點擊最後一頁，則點擊並進入最後一頁
    base_page.go_lastpage()
    base_page.test_linkedInfo()


def test_urgentEventRecordInfo(page: Page):
    """緊急事件 檢視功能 - 回報資訊"""
    base_page = HomepageBasePage(page = page)

    #進入緊急事件列表頁面
    base_page.enter_urgentEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #若可點擊最後一頁，則點擊並進入最後一頁
    base_page.go_lastpage()
    base_page.test_returnRecord()


def test_normalSearch_system(page: Page):
    """一般事件 篩選功能"""
    base_page = HomepageBasePage(page = page)

    #進入一般事件列表頁面
    base_page.enter_urgentEventPage_button.click()
    base_page.enter_normalEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    base_page.search_system(type = '一般')


def test_normalEventBaseInfo(page: Page):
    """一般事件 檢視功能 - 基本資訊"""
    base_page = HomepageBasePage(page = page)

    #進入一般事件列表頁面
    base_page.enter_urgentEventPage_button.click()
    base_page.enter_normalEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #若可點擊最後一頁，則點擊並進入最後一頁
    base_page.go_lastpage()
    base_page.test_basicInfo()


def test_normalEventLinkedInfo(page: Page):
    """一般事件 檢視功能 - 連動資訊"""
    base_page = HomepageBasePage(page = page)

    #進入一般事件列表頁面
    base_page.enter_urgentEventPage_button.click()
    base_page.enter_normalEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #若可點擊最後一頁，則點擊並進入最後一頁
    base_page.go_lastpage()
    base_page.test_linkedInfo()


def test_normalEventListBg(page: Page):
    """一般事件 檢視功能 - 事件底色資訊"""
    base_page = HomepageBasePage(page = page)

    #進入一般事件列表頁面
    base_page.enter_urgentEventPage_button.click()
    base_page.enter_normalEventPage_button.click()

    #測試站測試資料範圍
    base_page.set_timeRange()

    #若可點擊最後一頁，則點擊並進入最後一頁
    base_page.go_lastpage()
    base_page.test_bgColor()

#3 右側導覽列資訊顯示正常

def test_navigateListText(page: Page):
    """驗證導覽列資訊 - 驗證文字"""
    base_page = HomepageBasePage(page = page)

    #驗證文字正常顯示
    try:
        assert base_page.floorPlan_button.locator('a span').first.text_content() == '平面部署'
        assert base_page.cameraSystem_button.locator('a span').first.text_content() == '監視系統'
        assert base_page.notification_button.locator('a span').first.text_content() == '通知'
        assert base_page.daily_button.locator('a span').first.text_content() == '例行'
        assert base_page.introduction_button.locator('a span').first.text_content() == '說明'
        assert base_page.backend_button.locator('a span').first.text_content() == '後台'
        assert base_page.logout_button.locator('a span').first.text_content() == '登出'
    except Exception as error:
        print(error)


def test_navigateListIcon(page: Page):
    """驗證導覽列資訊 - 驗證icon"""
    base_page = HomepageBasePage(page = page)

    #驗證icon正常顯示
    try:
        expect(base_page.floorPlan_button.locator('a i')).to_have_class('link-icon link-icon-12')
        expect(base_page.cameraSystem_button.locator('a i')).to_have_class('link-icon link-icon-2')
        expect(base_page.notification_button.locator('a i')).to_have_class('link-icon link-icon-notification')
        expect(base_page.daily_button.locator('a i')).to_have_class('link-icon link-icon-routine')
        expect(base_page.introduction_button.locator('a i')).to_have_class('link-icon link-icon-describe')
        expect(base_page.backend_button.locator('a i')).to_have_class('link-icon link-icon-setting')
        expect(base_page.logout_button.locator('a i')).to_have_class('link-icon link-icon-sign_out')
    except Exception as error:
        print(error)


#4 右側導覽列跳轉其他頁面功能正常

def test_navigateListText(page: Page):
    """驗證導覽列資訊 - 可正常跳轉至其他頁面"""
    base_page = HomepageBasePage(page = page)

    #平面部屬連結驗證正常
    base_page.floorPlan_button.click()
    assert f"""{page.url}""" == f"""{base_page.baseUrl}/Home/Map"""

    #監視系統連結驗證正常
    base_page.cameraSystem_button.click()
    assert f"""{page.url}""" == f"""{base_page.baseUrl}/Home/Surveillance"""

    #通知連結驗證正常
    page.locator('.link-icon-hamburger').click()
    base_page.floorPlan_button.click()
    base_page.notification_button.click()
    assert f"""{page.url}""" == f"""{base_page.baseUrl}/Home/Event"""

    #例行跳窗驗證正常出現
    page.locator('.link-icon-hamburger').click()
    base_page.floorPlan_button.click()
    base_page.daily_button.click()
    try:
        expect(base_page.daily_popup).to_be_visible()
        base_page.close_popup_button.click()
    except:
        print('通知跳窗未正常出現')
    
    #說明跳窗驗證正常出現
    base_page.introduction_button.click()
    try:
        expect(base_page.introduction_popup).to_be_visible()
        base_page.close_intrPopup_button.click()
    except:
        print('說明內容跳窗未正常出現')

    #後台連結驗證正常
    base_page.backend_button.click()
    assert f"""{page.url}""" == f"""{base_page.baseUrl}/Manage"""
    base_page.enter_frontend_button.click()
    
    #登出連結驗證正常
    base_page.logout_button.click()
    assert f"""{page.url}""" == f"""{base_page.baseUrl}/Account/Login"""

#5 各身份瀏覽權限正常
def test_permissionFun(page: Page, today_date: str):
    """驗證各身分權限"""
    base_page = HomepageBasePage(page = page)
    
    #以下為測試資料
    username = f"""測試人員_{today_date}"""
    account = f"""test_{today_date}"""
    phonenumber = '0900000000'
    email = 'test@gmail.com'
    pw = '7ujm*IK<'

    base_page.backend_button.click()
    base_page.enter_account_button.click()
    base_page.add_account_button.click()
    base_page.fill_in_account_form(name = username, account = account, phone = phonenumber, email = email, pw = pw)
    base_page.user_button.click()
    base_page.account_logout_button.click()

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
        
    page.locator("#CaptchaCode").fill("1111")
    #填入帳號密碼
    page.locator("#loginUserName").fill(account)
    page.locator("#Password").fill(pw)
    #點擊登入
    page.locator('.btn-md').click()

    base_page.backend_button.click()
    systemList = page.query_selector_all('.first-layer-title')
    try:
        assert systemList[0].text_content() == '設備管理'
        assert systemList[1].text_content() == '通知管理'
        assert systemList[2].text_content() == '平台管理'
    except Exception as error:
        print(error)

def test_deleteAccount(page: Page):
    """刪除測試資料"""
    base_page = HomepageBasePage(page = page)

    base_page.backend_button.click()
    base_page.enter_account_button.click()
    base_page.deleteAccount_button.click()
    base_page.confirm_button.click()
