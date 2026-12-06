#用戶帳號管理
from dataclasses import dataclass
from datetime import datetime

today = datetime.now().strftime("%Y%m%d")

@dataclass
class AccountData:
    name: str
    login_name: str
    pd: str
    cell_num: str
    email: str
    verification_code: str
    new_pd: str

#帳號
class AccountCases:
    ADMIN = AccountData(
        name = None,
        login_name = "admin",
        pd = "7ujm*IK<",
        cell_num = None,
        email = None,
        verification_code = None,
        new_pd = None
    )
    
    VALID = AccountData(
        name = f"帳號-{today}",
        login_name = "testAccount",
        pd = None,
        cell_num = "0900000000",
        email = "test@gmail.com",
        verification_code = None,
        new_pd = "7ujm*IK<"
    )

    DUPLICATE = AccountData(
        name = None,
        login_name = "testAccount",
        pd = "8ik,(OL>)",
        cell_num = None,
        email = None,
        verification_code = None,
        new_pd = None,
    )

    INVALID = AccountData(
        name = None,
        login_name = "invalidTestAccount",
        pd = "8ik,(OL>)",
        cell_num = None,
        email = None,
        verification_code = "wrong_verification",
        new_pd = None
    )

    EMPTY = AccountData(
        name = "",
        login_name = "",
        pd = "",
        cell_num = "",
        email = "",
        verification_code = "",
        new_pd = ""
    )
