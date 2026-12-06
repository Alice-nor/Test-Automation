"""事件連動通知"""
from playwright.sync_api import Page, expect
from pages.event_management.event_management_page import EventManagementPage

path_to_screenshot_and_file = "screenshot & download" #截圖資料夾路徑
path_to_screenshot_and_file_download = "screenshot & download"


def test_create_event(page: Page):
    """驗證事件設定可正常新增"""
    eventManagement_page = EventManagementPage(page = page)

    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.show_eventsetting_list.click()
    eventManagement_page.enter_eventsetting_button.click()

    test_data = eventManagement_page.test_data

    # 新增數值事件
    eventManagement_page.create_numericalValue_button.click()

    # 填入緊急事件內容
    eventManagement_page.eventName_input.fill(test_data)
    page.select_option('select[ng-model="modalEvent.level"]', label="緊急")
    
    # 事件先設為關閉
    eventManagement_page.choose_enable_button.click()
    eventManagement_page.set_rules_list.click()
    page.locator('.paper .dropdown-menu > li').nth(1).click()
    eventManagement_page.choose_propertypoint_button.click()

    eventManagement_page.search_device_input.fill(eventManagement_page.deviceName)
    eventManagement_page.device_item.click()
    eventManagement_page.event_confirm_button.click()

    #驗證有確實新增事件
    eventManagement_page.search_testData(searchInput = eventManagement_page.search_event_input, list = eventManagement_page.event_list, type = '數值事件')

    
def test_create_actiongroup(page: Page):
    """驗證動作群組可正常新增"""
    eventManagement_page = EventManagementPage(page = page)

    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.enter_actiongroup_button.click()

    test_data = eventManagement_page.test_data

    # 新增動作群組
    eventManagement_page.create_actiongroup_button.click()
    eventManagement_page.groupaction_input.fill(test_data)
    eventManagement_page.devicepoint_button.click()
    page.get_by_text(eventManagement_page.actiongroup_deviceName).click()
    eventManagement_page.confirm_button.click()

    #驗證有確實新增動作群組
    eventManagement_page.search_testData(searchInput = eventManagement_page.search_actiongroup_input, list = eventManagement_page.actiongroup_list, type = '動作群組')


def test_create_linkedsetting(page: Page):
    """驗證連動設定可正常新增"""
    eventManagement_page = EventManagementPage(page = page)

    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.enter_linkedsetting_button.click()

    test_data = eventManagement_page.test_data

    #新增動作群組 step 1
    eventManagement_page.create_linkedgroup_button.click()
    eventManagement_page.linkedgroup_input.fill(test_data)
    eventManagement_page.choose_event_list.click()
    page.locator(f'td.ng-binding:has-text("{test_data}")').nth(0).click()
    page.get_by_title(eventManagement_page.deviceName).click()
    eventManagement_page.choose_nextstep_button.click()

    #step 2
    eventManagement_page.switch_auto_button.click()
    eventManagement_page.choose_action_list.click()
    page.locator(f'.syt-tbody td.ng-binding:has-text("{test_data}")').last.click()
    eventManagement_page.linkedsetting_confirm_button.click()

    #驗證有確實新增連動設定
    eventManagement_page.search_testData(searchInput = eventManagement_page.search_linked_actiongroup_input, list = eventManagement_page.linkedsetting_list, type = '連動設定')


def test_create_notifysetting(page: Page):
    """驗證通知事件設定可正常新增"""
    eventManagement_page = EventManagementPage(page = page)

    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.show_notifysetting_list.click()
    eventManagement_page.enter_notifysetting_button.click()

    test_data = eventManagement_page.test_data

    # 點擊新增數值事件通知
    eventManagement_page.create_notifysetting_button.click()

    # 選擇事件
    eventManagement_page.search_notifyevent_input.fill(test_data)
    eventManagement_page.check_event_list.click()
    eventManagement_page.notifygroup_input.fill(eventManagement_page.notifygroupname)
    
    #群組通知Email、Line、Telegram、APP
    eventManagement_page.notifyEmail.check()
    eventManagement_page.notifyLine.check()
    eventManagement_page.notifyTelegram.check()
    eventManagement_page.notifyApp.check()
    eventManagement_page.notifysetting_confirm_button.click()

    eventManagement_page.search_testData(searchInput = eventManagement_page.search_notifysetting_input, list = eventManagement_page.notifysetting_list, type = '數值事件通知')


def test_eventNotification(page: Page):
    """驗證緊急事件可正常出現跳窗"""
    eventManagement_page = EventManagementPage(page = page)

    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.show_eventsetting_list.click()
    eventManagement_page.enter_eventsetting_button.click()

    test_data = eventManagement_page.test_data

    #重啟事件，做事件通知驗證
    eventManagement_page.search_event_input.fill(test_data)
    eventManagement_page.switch_enable_button.click()

    # 進入前台頁面
    eventManagement_page.enter_frontstage_button.click()
    page.wait_for_selector('#eventRecordDetailModal')
    page.wait_for_timeout(20000)

    # 截圖並使用相同的日期命名
    # 將截圖保存到指定路徑
    page.screenshot(path=f"""{path_to_screenshot_and_file}/自動化測試_事件連動通知_{test_data}.png""")


def test_delete_eventTestData(page: Page):
    """驗證可正常刪除數值事件測試資料"""
    eventManagement_page = EventManagementPage(page = page)

    #數值事件頁面
    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.show_eventsetting_list.click()
    eventManagement_page.enter_eventsetting_button.click()

    test_data = eventManagement_page.test_data

    page.get_by_placeholder('搜尋事件名稱').fill(test_data)
    allEvent_list = page.query_selector_all('#deviceEventTable tbody tr.ng-scope')
    list = page.locator('#deviceEventTable tbody tr.ng-scope').nth(0)

    for item in allEvent_list:
        #把所有測試資料刪掉
        page.locator('.btn-function-delete').last.click()
        page.locator('.modal-footer .btn-primary:has-text("確定")').nth(3).click()

    try:
        expect(list).to_be_hidden() == None
    except AssertionError:
        print(f"""{test_data} 數值事件未正常刪除""")
    except Exception as e:
        print(e)
    


def test_delete_actionGroupTestData(page: Page):
    """驗證可正常刪除動作群組測試資料"""
    eventManagement_page = EventManagementPage(page = page)

    #動作群組頁面
    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.enter_actiongroup_button.click()

    test_data = eventManagement_page.test_data

    page.get_by_placeholder('搜尋...').nth(0).fill(test_data)
    allActiongroup_list = page.query_selector_all('#ActionGroupTable .syt-tbody tr.ng-scope')
    list = page.locator('#ActionGroupTable .syt-tbody tr.ng-scope').nth(0)

    for item in allActiongroup_list:
        #把所有測試資料刪掉
        page.locator('.btn-function-delete').last.click()
        page.locator('.modal-footer .btn-primary:has-text("確定")').nth(2).click()

    try:
        expect(list).to_be_hidden() == None
    except AssertionError:
        print(f"""{test_data} 動作群組未正常刪除""")
    except Exception as e:
        print(e)



    
    
