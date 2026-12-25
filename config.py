import os
from dotenv import load_dotenv

load_dotenv()

DB_PATH = os.getenv("DB_PATH")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITM = "HS256"
ACCESS_TOKEN_TIME = int(os.getenv("ACCESS_TOKEN_TIME"))
REFRESH_TOKEN_TIME = int(os.getenv("REFRESH_TOKEN_TIME"))
RESEND_API_KEY = os.getenv("RESEND_API_KEY")
EMAIL_FROM = os.getenv("EMAIL_FROM")

MAIL_USERNAME=os.getenv("MAIL_USERNAME")
MAIL_PASSWORD=os.getenv("MAIL_PASSWORD")
MAIL_FROM=os.getenv("MAIL_FROM")