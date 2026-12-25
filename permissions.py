from typing import Annotated
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from sqlalchemy import select

from database.db import db_dependecy
from database.models import User, Role
from security import decode_token

oauth2schema = OAuth2PasswordBearer(tokenUrl='/login')

def get_user(token: Annotated[str, Depends(oauth2schema)], db: db_dependecy):
    data = decode_token(token)
    user = db.scalar(select(User).where(User.username == data["sub"]))
    if not user:
        raise HTTPException(
            status_code=401, 
            detail="Token yaroqsiz yoki muddati tugagan"
        )

    return user

User_Check = Annotated[User, Depends(get_user)]

def check_role(*args: Role):
    def checker(user: User_Check):
        if not user.role in args:
            raise HTTPException(
                status_code=403,
                detail="Kirish mumkin emas!"
            )
        return user
    return checker
        

Manager_Check = Annotated[User, Depends(check_role(Role.ADMIN, Role.MANAGER))]
Admin_Check = Annotated[User, Depends(check_role(Role.ADMIN))]