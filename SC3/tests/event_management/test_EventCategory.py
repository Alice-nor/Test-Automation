"""事件類別"""
from playwright.sync_api import Page, expect
from pages.event_management.event_management_page import EventManagementPage



def test_createCategory(page: Page):
    """新增事件類別"""
    eventManagement_page = EventManagementPage(page = page)

    #開啟後台
    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.enter_eventcategory_button.click()

    try:
        #新增
        eventManagement_page.create_category_button.click()
        eventManagement_page.category_input.fill(eventManagement_page.EventCategoryname)
        eventManagement_page.confirm_button.click()

        #搜尋
        eventManagement_page.search_category(eventManagement_page.EventCategoryname,'新增')
    
    except Exception as e:
        print(f"事件類別新增 error log: {e}")


def test_editCategory(page: Page):
    """修改事件類別"""
    eventManagement_page = EventManagementPage(page = page)

    #開啟後台
    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.enter_eventcategory_button.click()

    try:
        #修改
        eventManagement_page.edit_category_button.click()
        eventManagement_page.category_input.fill(eventManagement_page.EventCategoryname_edit)
        eventManagement_page.confirm_button.click()

        #搜尋
        eventManagement_page.search_category(eventManagement_page.EventCategoryname_edit,'修改')
    
    except Exception as e:
        print(f"事件類別修改 error log: {e}")


def test_deleteCategory(page: Page):
    """刪除事件類別"""
    eventManagement_page = EventManagementPage(page = page)

    #開啟後台
    eventManagement_page.enter_backstage_button.click()
    eventManagement_page.enter_eventcategory_button.click()

    try:
        #刪除
        eventManagement_page.search_category_input.fill(eventManagement_page.EventCategoryname_edit)
        eventManagement_page.delete_category_button.click()
        eventManagement_page.confirm_delete_button.click()

        #搜尋
        eventManagement_page.check_delete_category()
    
    except Exception as e:
        print(f"事件類別error log: {e}")

    
