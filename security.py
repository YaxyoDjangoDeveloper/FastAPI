import jwt
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from config import SECRET_KEY, ALGORITM, ACCESS_TOKEN_TIME, REFRESH_TOKEN_TIME

password_hash = PasswordHash.recommended()

def password_hash_func(password):
    hashed_password = password_hash.hash(password)
    return hashed_password

def check_hash_password(password, hashed_password):
    check = password_hash.verify(password, hashed_password)
    return check

def create_access_token(username):
    a = {
        "sub": username,
        "type": "access",
        "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_TIME)
    }
    token = jwt.encode(a, SECRET_KEY, ALGORITM)
    return token

def create_refresh_token(username):
    a = {
        "sub": username,
        "type": "refresh",
        "exp": datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_TIME)
    }
    token = jwt.encode(a, SECRET_KEY, ALGORITM)
    return token

def decode_token(token):
    data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITM])
    return data
