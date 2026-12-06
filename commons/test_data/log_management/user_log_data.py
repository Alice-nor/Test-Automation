#使用者日誌
from dataclasses import dataclass
from datetime import datetime

today = datetime.now().strftime("%Y%m%d")

@dataclass
class SearchUserLogData:
    general_type: str
    account_security_type: str
    category_content_login : str
    log_lock_desc : str

class SearchUserLogCases:
    VALID = SearchUserLogData(
        general_type = "一般類型",
        account_security_type = "帳號安全",
        category_content_login = "登入",
        log_lock_desc = "帳號被鎖住"
    )
    


