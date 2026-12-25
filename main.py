from fastapi import FastAPI, status, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from database.db import db_dependecy
from database.models import User
from security import (
    password_hash_func, 
    check_hash_password,
    create_access_token,
    create_refresh_token,
)
from sqlalchemy import select
from schema import Register_In, Refresh_Token, Email_Message
from permissions import User_Check, Manager_Check, Admin_Check
from email_sender import send_message_to_email

app = FastAPI()


@app.get("/", status_code=status.HTTP_200_OK)
def get_healty(user: User_Check):
    return {
        "Status": True
    }

@app.get("/check-manager-status")
def check_manager_status(user: Manager_Check):
    return {
        "Status": True
    }

@app.get("/check-admin-status")
def check_admin_status(user: Admin_Check):
    return {
        "Status": True
    }

@app.post('/register')
def register(form: Register_In, db: db_dependecy):
    user_check = db.scalar(
        select(User).where(User.username == form.username)
    )
    if user_check:
        raise HTTPException(
            status_code=400,
            detail="Username band!"
        )
    username = form.username
    password = form.password
    h_password = password_hash_func(password)
    new_user = User(username=username, password=h_password)
    db.add(new_user)
    db.commit()
    access_token = create_access_token(username)
    refresh_token = create_refresh_token(username)
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

@app.post("/login")
def login_api(db: db_dependecy, form: OAuth2PasswordRequestForm = Depends()):
    user = db.scalar(
        select(User).where(User.username == form.username)
    )
    if user and check_hash_password(form.password, user.password):
        access_token = create_access_token(form.username)
        refresh_token = create_refresh_token(form.username)
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }
    else:
        raise HTTPException(
            status_code=401,
            detail="Login yoki Username xato!"
        )

# @app.post("refresh-token/")
# def refresh_token_api(form: Refresh_Token, db: db_dependecy):
#     user = get_user_by_token(form.refresh_token, "refresh", db)
#     access_token = create_access_token(user.username)
#     return {
#         "access_token": access_token,
#         "token_type": "bearer"
#     }

@app.post("/send-mail")
async def send_mail_api(request: Email_Message):
    data = request.model_dump()
    email = data.get("email")
    message = data.get("message")
    await send_message_to_email(email, message)
    return {
        "message": "Message Sent Successfully!"
    }

# Resend

import resend
from resend.exceptions import ResendError
from config import RESEND_API_KEY, EMAIL_FROM

resend.api_key = RESEND_API_KEY

@app.post("/resend-mail")
async def resend_mail(request: Email_Message):
    data = request.model_dump()
    email = data.get("email")
    message = data.get("message")
    html = f"""
<div>
    <p>{ message }</p>
</div>
"""
    try:
        result = await resend.Emails.send_async({
            "from": EMAIL_FROM,
            "to": [email],
            "subject": "Diqqat!",
            "html": html
        })
    except ResendError:
        raise HTTPException(status_code=502, detail="Emailga yuborib bo'lmadi!")

    return {
        "success": True,
        "id": result["id"]
    }