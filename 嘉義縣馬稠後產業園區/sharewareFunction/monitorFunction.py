import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def load_app_settings(file_path="appsettings.json"):
    """
    Load application settings from a JSON file.

    Args:
        file_path (str): Path to the JSON settings file.

    Returns:
        dict: The settings loaded from the JSON file.
    """
    try:
        with open(file_path, 'r') as file:
            return json.load(file)
    except Exception as e:
        print(f"Failed to load settings: {e}")
        return {}

#寄信的Function，發信的參數在appsetting內設定，需輸入主旨跟內文
def SendMail(subject, body):
    result=''
    #讀取appsetting檔
    setting = load_app_settings()
    #讀取節點
    systemParameter=setting.get("SystemParameter",{})
    mailParameter=setting.get("MailParameter",{})

    #smtp_server="smtp.gmail.com"
    #smtp_port=587
    #SMTP SERVRE，預設走GOOGLE信箱
    smtp_server=mailParameter.get("SmtpServer","smtp.gmail.com")
    #SMTP SERVRE，預設走587Port
    smtp_port=mailParameter.get("SmtpPort",587)
    #發信信箱
    sender_email=mailParameter.get("UserName","ennowellalarm@gmail.com")
    #發信信箱的程式密碼
    sender_password=mailParameter.get("Password","yvghksolwjtmbrmm")
    #受信人
    recipient_email=mailParameter.get("SendMailList","carlos.chuang@ennowell.com,alice.liu@ennowell.com")

    try:
        # Create the email header
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = recipient_email
        msg['Subject'] = subject

        # Attach the email body
        msg.attach(MIMEText(body, 'plain'))

        # Connect to the SMTP server and send the email
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Upgrade the connection to secure
        server.login(sender_email, sender_password)
        
        server.sendmail(sender_email, recipient_email, msg.as_string())
        server.quit()

        result='寄信成功ㄌ'

    except Exception as e:
        result='就是失敗ㄌ，錯誤原因是:'+e

    return result