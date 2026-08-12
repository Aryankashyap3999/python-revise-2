from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = "postgresql+psycopg://aryankashyap:Ary%403002@localhost/python_db"

class Base(DeclarativeBase):    
    pass

engine = create_engine(DATABASE_URL)