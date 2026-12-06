import logging
import os
from datetime import datetime

# 確保 log 目錄存在
LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# 設定日誌檔名（確保每天產生新的 Log 檔案）
LOG_FILE = os.path.join(LOG_DIR, f"MonitorPythonLog_{datetime.now().strftime('%Y%m%d')}.txt")

# 設定 Logger
logger = logging.getLogger("monitor_logger")
logger.setLevel(logging.DEBUG)  # 設定最低日誌級別
file_handler = logging.FileHandler(LOG_FILE, mode="a", encoding="utf-8")  # `a` 表示續寫
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", "%Y-%m-%d %H:%M:%S")
file_handler.setFormatter(formatter)

# 確保不重複添加 Handler
if not logger.handlers:
    logger.addHandler(file_handler)

class LogLevel:
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

def export_log(level,message):
    """
    記錄 Log 訊息，並確保每天建立新的 Log 檔案。
    :param message: Log 訊息
    :param level: Log 等級
    """
    level = level.upper()
    if level == LogLevel.DEBUG:
        logger.debug(message)
    elif level == LogLevel.INFO:
        logger.info(message)
    elif level == LogLevel.WARNING:
        logger.warning(message)
    elif level == LogLevel.ERROR:
        logger.error(message)
    elif level == LogLevel.CRITICAL:
        logger.critical(message)
    else:
        logger.info(message)  # 預設 INFO 級別