from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session
from config import DB_PATH
from typing import Annotated
from fastapi import Depends

engine = create_engine(DB_PATH)

class Base(DeclarativeBase):
    pass

def get_db():
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()

db_dependecy = Annotated[Session, Depends(get_db)]
