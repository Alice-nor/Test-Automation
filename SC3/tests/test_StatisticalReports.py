"""前台 統計報表"""
from playwright.sync_api import Page
import time, os
path_to_screenshot_and_file = "screenshot & download" #截圖資料夾路徑
path_to_screenshot_and_file_download = "screenshot & download"

t_year = time.localtime().tm_year
t_month = time.localtime().tm_mon
t_day = time.localtime().tm_mday

# 定義下載事件處理程序
def on_download(download):
    # 設置文件保存路徑
    download_path = os.path.join( path_to_screenshot_and_file_download, download.suggested_filename)
    download.save_as(download_path)
    print(f"文件已保存到：{download_path}")


def test_GetMonthValue(page: Page):
    """取得月報表中數值為0的天數"""

    page.goto('http://192.168.100.197/Power/ReportAnalysis') 
    
    #點擊月報表，並點擊查詢
    page.locator('.ng-binding.ng-scope').nth(3).click()
    page.locator('.btn-outline').click()

    #撈出列表內所有數值，若為0則打印出來
    date = 0
    #每日用電量列表
    page.wait_for_selector('td.ng-binding:nth-child(even)')  #等待目標元素出現
    energy_list = page.query_selector_all('td.ng-binding:nth-child(even)')

    #遍歷每日用電量
    for value in energy_list:
        energyvalue = value.text_content().strip()
        energyvalue = float((energyvalue.replace(" ","")))
    
        if date == 0:
            if energyvalue == 0.0: #若該月電能為0
                print(f"""{t_year}-{t_month}的合計電能為0""")
        else:
            if energyvalue == 0.0: #若該日電能為0
                print(f"""{t_year}-{t_month}-{date}的電能為0""")
        date = date + 1
    
    
    """下載檔案並截圖"""     
    #绑定下载事件處理程序到頁面上
    page.on('download', on_download)

    #下載excel與ods檔案
    page.get_by_title("匯出Excel").click()
    page.get_by_title("匯出Ods").click()

    #打開匯出的檔案並截圖對我來說過難，有空再回來鑽研怎麼寫，現階段要自己打開檔案並自行比對💪 -Alice

    page.screenshot(path=f"""{path_to_screenshot_and_file}/{t_year}-{t_month}用電報表-.png""")
    page.wait_for_timeout(5000)


    #點擊年報表並截圖
    page.locator('.ng-binding.ng-scope').nth(4).click()
    page.locator('.btn-outline').click()
    page.screenshot(path=f"""{path_to_screenshot_and_file}/{t_year}-用電報表--.png""")





    
