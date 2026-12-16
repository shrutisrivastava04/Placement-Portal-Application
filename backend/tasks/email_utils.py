import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

SERVER_SMTP_HOST = "localhost"
SERVER_SMTP_PORT = 1025

SENDER_ADDRESS = "placementportal@ppa.com"

def send_email(to_address, subject, message, content='plain', attachment=None):
    msg=MIMEMultipart()
    
    msg['To'] = to_address
    msg['From'] = SENDER_ADDRESS
    msg['Subject'] = subject
    
    msg.attach(MIMEText(message, content))
    
    if attachment:
        with open(attachment, "rb") as file:
            part = MIMEApplication(file.read(), Name=attachment)
        
        part['Content-Disposition'] = f'attachment; filename="{attachment}"'
        msg.attach(part)
        
    server=smtplib.SMTP(
        host = SERVER_SMTP_HOST,
        port = SERVER_SMTP_PORT
    )
    
    server.sendmail(
        SENDER_ADDRESS,
        to_address, msg.as_string()
    )
    
    server.quit()
    
    return True
