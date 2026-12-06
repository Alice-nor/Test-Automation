"""前台 用電分析"""
from playwright.sync_api import Page
import time
path_to_screenshot_and_file = "screenshot & download" #截圖資料夾路徑

def test_GeteverydayConsumption(page: Page):
    """取得當月每天的用電截圖"""
    t_year = time.localtime().tm_year
    t_month = time.localtime().tm_mon
    t_day = time.localtime().tm_mday

    page.goto('http://192.168.100.197/Power/ElectricityAnalysis') 
    js="""document.getElementById('dateTimePicker').removeAttribute("readonly");"""
    page.evaluate(js)

    for num in range(t_day):
        num = num + 1 #跳過0

        date=f"""
            var element = document.getElementById('dateTimePicker');
            element.value = '{t_year}-{t_month}-{num}';
            // 觸發事件
            element.dispatchEvent(new Event('change', {{ bubbles: true }}));
        """

        page.evaluate(date)
        page.screenshot(path=f"""{path_to_screenshot_and_file}/用電分析-{t_year}-{t_month}/{t_year}-{t_month}-{num}.png""")


    
