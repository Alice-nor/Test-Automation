import math
import time
import os
import pandas as pd
from playwright.sync_api import Page, sync_playwright
from pages.base_page import BasePage
from commons.variables import varable as va
from sharewareFunction.ExportErrorLog import export_log, LogLevel
from datetime import datetime

class DeviceManagementPage(BasePage):
    def __init__(self, page: Page, route: str="/Manage/Account") -> None:
        super().__init__(page, route)

        self.t_year = time.localtime().tm_year
        self.t_month = time.localtime().tm_mon
        self.t_day = time.localtime().tm_mday

        self.enter_backstage_button = self.page.get_by_test_id('enter_backend_button')

        # 確保 每日檢查 目錄存在
        LOG_DIR = "DaliyCheckLog"
        if not os.path.exists(LOG_DIR):
            os.makedirs(LOG_DIR)
        
        #運轉紀錄頁面 - 測試資料
        self.test_system_name = '全部'

        #運轉紀錄頁面
        self.enter_devicePage_button = self.page.get_by_test_id('open_device_list_button')
        self.enter_operationRecord_button = self.page.get_by_text('設備運轉紀錄')

        self.choose_startdate_button = self.page.get_by_test_id('start_date_picker')
        self.choose_singledate_button = self.page.locator(f'td[data-value="{self.t_day-2}"][data-month="{self.t_month-1}"][data-year="{self.t_year}"]').nth(0)

        self.choose_deviceproperty_button = self.page.get_by_test_id('choose_attribute_dialog_button')
        self.choose_propertypoint_button = self.page.get_by_text('屬性點位')
        self.choose_system_button = self.page.get_by_test_id('choose_system_list_button')
        self.dropdown_menu = self.page.locator('#virtualize-demo-listbox')
        self.dropdown_menu_all = self.page.get_by_text('全部')
        self.search_name_input = self.page.get_by_placeholder('請搜尋關鍵字')
        self.choose_attribute_botton = self.page.get_by_test_id('attribute_list').nth(0)
        self.close_button = self.page.get_by_test_id('ControlPointRoundedIcon')
        self.confirm_button = self.page.get_by_text('送出')

        self.file_path = f'BAS資料庫.csv'
        self.batch_size = 5 #設備屬性一次最多能搜尋的數量
        # 設定匯出異常紀錄檔名
        self.file_name = os.path.join(LOG_DIR,f'{datetime.now().strftime('%Y%m%d')} 運轉紀錄異常之設備屬性.csv')

        #儲存當日無資訊之設備屬性
        #檢查是否存在 Csv 檔
        if os.path.exists(self.file_name):
            try:
                # 如果文件存在，讀取現有數據
                self.df = pd.read_csv(self.file_name, encoding='utf-8-sig')
            except Exception as e:
                print(f"讀取 CSV 文件時出錯: {e}")
                export_log(LogLevel.ERROR,str(e))
                # 如果讀取失敗，創建空的 DataFrame
                self.df = pd.DataFrame(columns=["時間","屬性名稱","異常內容"])
        else:
            # 如果文件不存在，創建空的 DataFrame
            self.df = pd.DataFrame(columns=["時間","屬性名稱","異常內容"])

    def read_names_from_excel(self, file_path):
        """
        讀取 Csv 檔中的名稱
        :param file_path: Csv 檔的路徑
        :return: 名稱列表
        """
        try:
            df = pd.read_csv(file_path, usecols=[1], header=0, encoding="utf-8-sig")
            names = df.iloc[1:].dropna().squeeze().tolist()
            return names
        except Exception as e:
            print(f"讀取 Csv 檔時出錯: {e}")
            export_log(LogLevel.ERROR,str(e))
            return []

    def check_AttributeInfo(self):
        """
        重複步驟
        """
        #先確認要查詢的點位
        names = self.read_names_from_excel(self.file_path)
        if not names:
            print('缺少需要檢查點位的csv檔案')
            return
               
        #進入頁面
        self.enter_backstage_button.click()
        self.enter_devicePage_button.click()
        self.enter_operationRecord_button.click()

        #選擇起始時間
        self.choose_startdate_button.click()
        self.choose_singledate_button.click()
        
        batches = [names[i:i + self.batch_size] for i in range(0, len(names), self.batch_size)]
        for batch in batches:
            #歷程記錄
            export_log(LogLevel.INFO,f"已選擇{batch}")
            #選擇點位
            self.choose_deviceproperty_button.click()

            #如果已經選擇點位，則刪除
            delete_attribute_buttons = self.page.locator('[data-testid="ClearRoundedIcon"]')

            # 確保至少有按鈕需要刪除
            if delete_attribute_buttons.count() > 0:
                try:
                    while delete_attribute_buttons.count() > 0:
                        # 確保操作目標是當前的第一個按鈕
                        button = delete_attribute_buttons.first
                        
                        # 等待按鈕存在並可見
                        button.wait_for(state="attached", timeout=5000)  # 確保按鈕附加到 DOM
                        button.wait_for(state="visible", timeout=5000)   # 確保按鈕可見
                        
                        # 點擊按鈕刪除
                        button.click()

                        # 等待按鈕被刪除，避免在 DOM 尚未更新完成時再次操作
                        self.page.wait_for_timeout(500)  # 小的延遲，讓 DOM 更新
                except Exception as e:
                    print(f"刪除按鈕失敗: {e}")
                    export_log(LogLevel.ERROR,str(e))
            else:
                False

            self.choose_propertypoint_button.click()
            self.choose_system_button.click()
            self.dropdown_menu_all.click()

            item_name = None
            try:
                for name in batch:
                    # 如果 name 為數字且為 NaN，則將其轉成空字串
                    if isinstance(name, float) and math.isnan(name):
                        export_log(LogLevel.INFO,f"已選擇{batch}，但{name}為NaN")
                        valid_name = ""
                    else:
                        valid_name = name

                    self.search_name_input.fill(valid_name)
                    self.choose_attribute_botton.click()
                    item_name = name
            except Exception as e:
                print(e)
                export_log(LogLevel.ERROR,str(e))
                pass
            

            #關閉跳窗&確認
            self.close_button.click()
            self.confirm_button.click()
            try:
                self.page.get_by_text(item_name).nth(1).wait_for(state="visible", timeout=20000)
            except Exception as e:
                print(e)
                export_log(LogLevel.ERROR,str(e))
    
    def save_abnormal_file(self, resultname: str, reason: str):
        """
        儲存異常內容於Csv 檔中，只會新增沒有重複的內容，
        若屬性名稱與時間都重複的話，略過不新增
        """
        #現在時間
        now_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        # 模擬異常內容
        new_error = {
            "時間": now_time,
            "屬性名稱": resultname,
            "異常內容": reason,
        }

        # 檢查是否已存在相同的名稱和時間
        existing_rows = self.df[
            (self.df["屬性名稱"] == new_error["屬性名稱"]) &
            (self.df["時間"] == new_error["時間"])
        ]

        if not existing_rows.empty:
            #條目已存在，略過新增
            return False
        else:
            # 使用 concat 來添加新異常到 DataFrame
            self.df = pd.concat([self.df, pd.DataFrame([new_error])], ignore_index=True)

            # 保存到 CSV
            try:
                self.df.to_csv(self.file_name, index=False, encoding='utf-8-sig')
            except Exception as e:
                print(f"保存 CSV 文件時出錯: {e}") 
                export_log(LogLevel.ERROR,str(e))  

    def is_operation_records_api(self, response_json):
        """
        檢查 JSON 響應是否包含 `operationRecords` 的數據。
        """
        try:
            return "data" in response_json and "operationRecords" in response_json["data"]
        except Exception as e:
            return False

    # 攔截響應
    def on_response(self, response):
        try:
            # 嘗試解析 JSON 響應
            json_data = response.json()

            # 判斷是否為 operationRecords 的 API
            if self.is_operation_records_api(json_data):                
                # 進一步處理數據，例如判斷數據是否異常
                operation_records = json_data.get("data", {}).get("operationRecords", {}).get("data", [])
                for record in operation_records:
                    name = record.get("name", "")
                    result = record.get("result", "")
                    type = record.get("type", "")

                    # 驗證數據是否為空
                    if result == False:
                        self.save_abnormal_file(name, '該設備屬性找不到運轉紀錄')
                        export_log(LogLevel.INFO,f"找不到設備屬性：{name} 的運轉紀錄")
                        continue
                    
                    '''
                    以下類別為目前仍有在更新點位的類別
                    若有其他類別未做到判斷式，會印出提醒
                    需再另外做該類別的判斷方法
                    '''
                    if type == '一氧化碳CO':
                        self.test_co(record)
                        continue

                    if type == '二氧化硫SO2':
                        self.test_so2(record)
                        continue

                    if type == '二氧化氮NO2':
                        self.test_no2(record)
                        continue
                    
                    if type == '二氧化碳CO2':
                        self.test_co2(record)
                        continue

                    if type == '分貝':
                        self.test_db(record)
                        continue
                    
                    if type == '日照強度Lux':
                        self.test_lux(record)
                        continue

                    if type == '甲醛':
                        self.test_hcho(record)
                        continue

                    if type == '地震強度':
                        self.test_earthquakeIntensity(record)
                        continue

                    if type == '即時空氣品質指標':
                        self.test_AQI(record)
                        continue

                    if type == '降雨強度':
                        self.test_rainfallIntensity(record)
                        continue

                    if type == '降雨量':
                        self.test_rainfall(record)
                        continue
                    
                    if type == '風向':
                        self.test_windDirection(record)
                        continue

                    if type == '風速':
                        self.test_windSpeed(record)
                        continue

                    if type == '氧氣O2':
                        #先PASS
                        continue

                    if type == '臭氧O3':
                        self.test_o3(record)
                        continue

                    if type == '細懸浮微粒PM2.5':
                        self.test_pm2(record)
                        continue

                    if type == '揮發性有機化合物':
                        self.test_voc(record)
                        continue

                    if type == '紫外線UV index':
                        self.test_uv(record)
                        continue
                    
                    if type == '紫外線UV-A':
                        self.test_uvA(record)
                        continue
                    
                    if type == '溫度':
                        self.test_temp(record)
                        continue
                    
                    if type == '濕度':
                        self.test_humidity(record)
                        continue
                    
                    if type == '懸浮微粒PM10':
                        self.test_pm10(record)
                        continue

                    if type == '淹水警報':
                        #PASS
                        continue
                    

                    #若沒有符合的屬性
                    print(f'''此設備屬性類別還未有處理的方法： {type}''')

                else:
                    False

            else:
                return False

        except Exception as e:
            # 如果響應不是 JSON 或解析失敗，直接忽略
            return False
        
    def get_validation_result(self):
        """返回驗證結果"""
        return self.validation_result


    # 驗證一氧化碳CO
    def test_co(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_co:
                self.save_abnormal_file(name, f'一氧化碳數據異常高，數值為： {str(numeric_value)}')

    # 驗證二氧化硫SO2
    def test_so2(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_so2:
                self.save_abnormal_file(name, f'二氧化硫數據異常高，數值為： {str(numeric_value)}')

    # 驗證二氧化氮NO2
    def test_no2(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_no2:
                self.save_abnormal_file(name, f'二氧化氮數據異常高，數值為： {str(numeric_value)}')

    # 驗證CO2濃度
    def test_co2(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_co2:
                self.save_abnormal_file(name, f'二氧化碳數值異常高，數值為： {str(numeric_value)}')
            
            if numeric_value < va.min_co2:
                self.save_abnormal_file(name, f'二氧化碳數值異常低，數值為： {str(numeric_value)}')
    
    # 驗證分貝
    def test_db(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_db:
                self.save_abnormal_file(name, f'分貝異常高，數值為： {str(numeric_value)}')
            
            if numeric_value < va.min_db:
                self.save_abnormal_file(name, f'分貝異常低，數值為： {str(numeric_value)}')
    
    # 驗證日照強度Lux
    def test_lux(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_lux:
                self.save_abnormal_file(name, f'日照強度Lux異常高，數值為： {str(numeric_value)}')

    # 驗證甲醛
    def test_hcho(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_hcho:
                self.save_abnormal_file(name, f'甲醛數值異常高，數值為： {str(numeric_value)}')

    # 驗證地震強度
    def test_earthquakeIntensity(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_earthquakeIntensity:
                self.save_abnormal_file(name, f'地震強度數值異常高，數值為： {str(numeric_value)}')

    # 驗證即時空氣品質指標
    def test_AQI(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_AQI:
                self.save_abnormal_file(name, f'即時空氣品質指標數值異常高，數值為： {str(numeric_value)}')

            if numeric_value < va.min_AQI:
                self.save_abnormal_file(name, f'即時空氣品質指標數值異常低，數值為： {str(numeric_value)}')

    # 驗證降雨強度
    def test_rainfallIntensity(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_rainfallIntensity:
                self.save_abnormal_file(name, f'降雨強度數值異常高，數值為： {str(numeric_value)}')


    # 驗證降雨量
    def test_rainfall(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_rainfall:
                self.save_abnormal_file(name, f'降雨量異常高，數值為： {str(numeric_value)}')

    # 驗證風向
    def test_windDirection(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_windDirection:
                self.save_abnormal_file(name, f'風向數值異常高，數值為： {str(numeric_value)}')
    
    # 驗證風速
    def test_windSpeed(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_windSpeed:
                self.save_abnormal_file(name, f'風速數值異常高，數值為： {str(numeric_value)}')

    # 驗證氧氣O2(目前先PASS)

    # 驗證臭氧O3
    def test_o3(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_o3:
                self.save_abnormal_file(name, f'臭氧O3數值異常高，數值為： {str(numeric_value)}')
    
    # 驗證細懸浮微粒PM2.5
    def test_pm2(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_pm2:
                self.save_abnormal_file(name, f'細懸浮微粒PM2.5數值異常高，數值為： {str(numeric_value)}')

    # 驗證揮發性有機化合物
    def test_voc(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_voc:
                self.save_abnormal_file(name, f'揮發性有機化合物數值異常高，數值為： {str(numeric_value)}')

    
    # 驗證紫外線UV index
    def test_uv(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_uv:
                self.save_abnormal_file(name, f'紫外線UV index數值異常高，數值為： {str(numeric_value)}')

    # 驗證紫外線UV-A
    def test_uvA(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_uvA:
                self.save_abnormal_file(name, f'紫外線UV-A數值異常高，數值為： {str(numeric_value)}')

            if numeric_value < va.main_uvA:
                self.save_abnormal_file(name, f'紫外線UV-A數值異常低，數值為： {str(numeric_value)}')

    # 驗證溫度
    def test_temp(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_temp:
                self.save_abnormal_file(name, f'溫度數值異常高，數值為： {str(numeric_value)}')

            if numeric_value < va.min_temp:
                self.save_abnormal_file(name, f'溫度數值異常低，數值為： {str(numeric_value)}')

    # 驗證濕度
    def test_humidity(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_humidity:
                self.save_abnormal_file(name, f'濕度數值異常高，數值為： {str(numeric_value)}')

            if numeric_value < va.min_humidity:
                self.save_abnormal_file(name, f'濕度數值異常低，數值為： {str(numeric_value)}')
    
    # 驗證懸浮微粒PM10
    def test_pm10(self, datas):
        name = datas.get("name", "")
        values = datas.get("records", "")

        for value in values:
            value = value.get("value", "")
            numeric_value = float(value)

            if numeric_value > va.max_pm10:
                self.save_abnormal_file(name, f'懸浮微粒PM10數值異常高，數值為： {str(numeric_value)}')

            if numeric_value < va.min_pm10:
                self.save_abnormal_file(name, f'懸浮微粒PM10數值異常低，數值為： {str(numeric_value)}')
