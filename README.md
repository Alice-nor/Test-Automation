# Test Automation 自動化測試

QA們可自由於此新增/上傳自動化測試內容
可於專案內的 `readme` 檔案中詳述環境與工具等細節

## 壓力測試

使用 `locust` 進行壓力測試，請先依下列指令安裝 `locust`：

`pip install locust` (已包含在 `requirements.txt` 內)

### 啟動專案

壓力測試依據功能需求分類，相關檔案請參照 `/stress_test` 資料夾

依據測試需求，開啟終端機輸入：

`locust -f tests/stress_test/test_login.py -H https://url.to.testsite`

於瀏覽器開啟 `http://localhost:8089`，輸入使用者數量與間隔時間後即可開始測試

或直接使用參數列輸入直接開始測試
