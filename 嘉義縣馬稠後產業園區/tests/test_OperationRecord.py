"""運轉記錄"""
from playwright.sync_api import Page
import datetime
import pandas as pd
import os
from pages.device_management_page import DeviceManagementPage
from sharewareFunction.SendMail import SendMail as sm
from sharewareFunction.ExportErrorLog import export_log, LogLevel


# Playwright 預設的 state.json 檔案位置
STATE_FILE = "state.json"  # 或者 "./playwright/.auth/state.json" 根據你的專案調整
# 取得今日日期
today_str = datetime.datetime.now().strftime("%Y%m%d")

def test_GetAbnormalAttribute(page: Page):
    try:
        #刪除state.json
        #clear_state_file()
        export_log(LogLevel.INFO,"-----開始腳本-----" )
        print("Debug: 開始寫入 LOG")  # 確保這行有被執行
        """匯出找不到運轉紀錄的設備屬性"""
        operationRecord_page = DeviceManagementPage(page = page)
        
        # 註冊攔截器
        page.on("response", operationRecord_page.on_response)
        operationRecord_page.check_AttributeInfo()
        print("Debug: 結束寫入 LOG")  # 確保這行有被執行
        export_log(LogLevel.INFO,"結束腳本")
        # 設定 `DaliyCheckLog` 內的 CSV 檔案名稱
        LOG_DIR = "DaliyCheckLog"
        csv_filename = f"{today_str} 運轉紀錄異常之設備屬性.csv"
        csv_filepath = os.path.join(LOG_DIR, csv_filename)
        #測試寄信功能
        sm.send_email("馬稠後每日自動化腳本結果通知","腳本跑完ㄌ",csv_filepath)

    except Exception as e:
        print(f"發生錯誤: {e}")  # 確保錯誤能顯示
        export_log(LogLevel.ERROR,str(e))
        errorReason=str(e)
        # 設定 `logs` 內的 CSV 檔案名稱
        LOG_DIR = "logs"
        csv_filename = f"MonitorPythonLog_{today_str}.txt"
        sm.send_email("馬稠後每日自動化腳本結果通知",f"腳本出錯ㄌ，發生原因是：{errorReason}",csv_filepath)
    '''
    finally:
        #刪除state.json
        clear_state_file()

    '''
    '''
def clear_state_file():
    """檢查並刪除 state.json"""
    try:
        if os.path.exists(STATE_FILE):
            os.close(STATE_FILE)
            os.remove(STATE_FILE)
            print("state.json 已刪除，確保乾淨的瀏覽器狀態。")
            export_log("state.json 已刪除，確保乾淨的瀏覽器狀態。", LogLevel.INFO)
        else:
            print("state.json 不存在，無需移除。")
            export_log("state.json 不存在，無需移除。", LogLevel.INFO)
    except Exception as e:
        print(f"發生錯誤: {e}")  # 確保錯誤能顯示
        #刪除state.json
        export_log(str(e), LogLevel.ERROR)
    '''


    
