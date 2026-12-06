"""前台 歷年用電分析"""
from playwright.sync_api import Page
import time, os
path_to_screenshot_and_file = "screenshot & download" #截圖資料夾路徑
path_to_screenshot_and_file_download = "screenshot & download"


# 定義下載事件處理程序
def on_download(download):
    # 設置文件保存路徑
    download_path = os.path.join( path_to_screenshot_and_file_download, download.suggested_filename)
    download.save_as(download_path)
    print(f"文件已保存到：{download_path}")

def test_GetYearConsumption(page: Page):
    """驗證各處電量總合計算是否正確"""

    page.goto('http://192.168.100.197/Power/ElectricityYearAnalysis')
    page.wait_for_selector('tr.ng-scope .ng-binding:nth-child(2)')  #等待目標元素出現

    #用電量列表
    energy_numberList = page.query_selector_all('tr.ng-scope .ng-binding:nth-child(2)')
    Total_energy = 0
    
    #遍歷所有用電量
    for number in energy_numberList:
        #取得用電量
        energyValue = number.text_content()

        #去除符號
        if energyValue != '-':
            energyValue = energyValue.replace(",","")
            Total_energy = Total_energy + int(energyValue)
        else:
            continue
  
    TotalYear_energy = page.locator('.rightnum').nth(1).text_content()
    TotalYear_energy = int(TotalYear_energy.replace(",","").replace("度",""))
    TotalYear_energy_title = page.locator('.col-content-main').text_content()
    TotalYear_energy_title = int(TotalYear_energy_title.replace(",","").replace("kWh",""))
    
    assert Total_energy == TotalYear_energy, "用電分析列表中，各月份用電量加總與下方年度用電量總計不相同！"
    assert TotalYear_energy == TotalYear_energy_title, "左側列表年度用電量總計與右側標題處的用電量總計不相同！" 
        


def test_GetYearElectricityBill(page: Page):
    """驗證各處電費總合計算是否正確"""

    page.goto('http://192.168.100.197/Power/ElectricityYearAnalysis')
    page.wait_for_selector('tr.ng-scope .ng-binding:nth-child(3)')  #等待目標元素出現

    #確認電費------
    electricityBill_numberList = page.query_selector_all('tr.ng-scope .ng-binding:nth-child(3)')
    Total_electricityBill = 0

    #遍歷所有電費
    for number in electricityBill_numberList:
        #取得用電量
        electricityBillValue = number.text_content()

        #去除符號
        if electricityBillValue != '-':
            electricityBillValue = electricityBillValue.replace(",","")
            Total_electricityBill = Total_electricityBill + int(electricityBillValue)
        else:
            continue
  
    TotalYear_electricityBill = page.locator('.rightnum').nth(0).text_content()
    TotalYear_electricityBill = int(TotalYear_electricityBill.replace(",","").replace("元",""))
    TotalYear_electricityBill_title = page.locator('.col-content').nth(4).text_content()
    TotalYear_electricityBill_title = int(TotalYear_electricityBill_title.replace(",","").replace("元",""))
    
    assert Total_electricityBill == TotalYear_electricityBill, "用電分析列表中，各月份電費加總與下方年度電費總計不相同！"
    assert TotalYear_electricityBill == TotalYear_electricityBill_title, "左側列表年度電費總計與右側標題處的電費總計不相同！"  


def test_DownloadFiles(page: Page):
    """下載檔案"""

    page.goto('http://192.168.100.197/Power/ElectricityYearAnalysis')

    t_year = time.localtime().tm_year

    #绑定下载事件處理程序到頁面上
    page.on('download', on_download)

    #下載excel與ods檔案
    page.get_by_title("匯出Excel").click()
    page.get_by_title("匯出Ods").click()


    #打開匯出的檔案並截圖對我來說過難，有空再回來鑽研怎麼寫，現階段要自己打開檔案並自行比對💪 -Alice

    page.screenshot(path=f"""{path_to_screenshot_and_file}/歷年用電分析-{t_year}.png""")
    page.wait_for_timeout(5000)

    #下載檔案方便與頁面確認結束------




    
