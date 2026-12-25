from .db import Base
from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from enum import Enum

class Role(str, Enum):
    USER = "user"
    MANAGER = "manager"
    ADMIN = "admin"


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    password: Mapped[str] = mapped_column(String(300))
    role: Mapped[str] = mapped_column(default=Role.USER)

# Payments