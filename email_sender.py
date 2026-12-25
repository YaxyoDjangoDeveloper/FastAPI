from fastapi_mail import FastMail, MessageType, MessageSchema, ConnectionConfig
from config import MAIL_USERNAME, MAIL_PASSWORD, MAIL_FROM

config = ConnectionConfig(
    MAIL_USERNAME=MAIL_USERNAME,
    MAIL_PASSWORD=MAIL_PASSWORD,
    MAIL_FROM=MAIL_FROM,
    MAIL_FROM_NAME="Email Message Test",
    MAIL_SERVER="smtp.gmail.com",
    MAIL_PORT=587,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True
)

sender = FastMail(config=config)

async def send_message_to_email(email, message):
    html = f"""
<div>
    <p>Siz uchun xabar: {message} </p>
</div>
"""
    message = MessageSchema(
        subject="Emailga Test Xabar",
        recipients=[email],
        body=html,
        subtype=MessageType.html
    )
    await sender.send_message(message=message)