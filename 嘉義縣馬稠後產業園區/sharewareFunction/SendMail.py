import json
import smtplib
import os
import mimetypes
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.application import MIMEApplication
from email import encoders
from sharewareFunction.ExportErrorLog import export_log,LogLevel  # 匯入記錄日誌函式

class SendMail:
    @staticmethod
    def load_app_settings(file_path="sharewareFunction/appsettings.json"):
        """
        讀取 `appsettings.json` 設定檔
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return json.load(file)
        except Exception as e:
            print(f"無法載入設定檔: {e}")
            export_log(LogLevel.ERROR,f"無法載入設定檔: {e}" )
            return {}

    @staticmethod
    def send_email(subject, body, attachment_path=None):
        """
        發送郵件，若 `attachment_path` 指定檔案則附加附件，否則發送一般郵件
        """
        result = ''
        setting = SendMail.load_app_settings()

        # 讀取 `SystemParameter` 與 `MailParameter`
        systemParameter = setting.get("SystemParameter", {})
        mailParameter = setting.get("MailParameter", {})

        # 是否允許發送郵件
        allow_send_mail = systemParameter.get("SendMail", "false").lower() == "true"

        # SMTP 設定
        smtp_server = mailParameter.get("SmtpServer", "smtp.gmail.com")
        smtp_port = mailParameter.get("SmtpPort", 587)
        sender_email = mailParameter.get("UserName", "ennowellalarm@gmail.com")
        sender_password = mailParameter.get("Password", "yvghksolwjtmbrmm")

        # 收件人清單
        recipient_email = mailParameter.get("SendMailList", "")
        recipient_list = [email.strip() for email in recipient_email.split(",") if email.strip()]

        if not allow_send_mail:
            export_log(LogLevel.INFO,"系統設定為不發送郵件 (SystemParameter.SendMail = false)")
            return "系統設定為不發送郵件"

        if not recipient_list:
            export_log(LogLevel.ERROR,"錯誤: 沒有指定收件人 (MailParameter.SendMailList)")
            return "錯誤: 沒有指定收件人"

        try:
            # 建立郵件訊息
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = ", ".join(recipient_list)  # 多個收件人
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))

            # 如果有附件，則附加
            if attachment_path and os.path.exists(attachment_path):
                with open(attachment_path, "rb") as attachment:
                    part = MIMEApplication(attachment.read(), Name=os.path.basename(attachment_path))  # 指定檔名

                part['Content-Disposition'] = f'attachment; filename="{os.path.basename(attachment_path)}"'  # 明確設定檔名
                msg.attach(part)
    
                print(f"已附加附件: {os.path.basename(attachment_path)}")
                export_log(LogLevel.INFO, f"已附加附件: {os.path.basename(attachment_path)}")
            else:
                if attachment_path:
                    print("附件未找到，將發送無附件的郵件")
                    export_log(LogLevel.WARNING, "附件未找到，將發送無附件的郵件")

            # 連線 SMTP Server 發送郵件
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()  # 啟用 TLS 加密
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, recipient_list, msg.as_string())
            server.quit()

            result = '郵件發送成功'
            export_log(LogLevel.INFO,f"郵件已發送給 {recipient_list}")

        except Exception as e:
            result = f"郵件發送失敗，錯誤: {str(e)}"
            export_log(LogLevel.ERROR,result)

        return result
