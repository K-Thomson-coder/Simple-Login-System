from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL") # gets the value of DATABASE_URL from .env 

engine = create_engine(DATABASE_URL)     # engine = connection between python program and PostgreSQL [database : login_db]

SessionLocal = sessionmaker(             # Creates SQL session [such as Insert data, Query data, Delete data]
    autocommit = False,
    autoflush = False,
    bind = engine
)

Base = declarative_base()                # Base will be inherited by all our models

# This is a FastAPI dependency
def get_db() :
    db = SessionLocal()
    try :
        yield db
    finally :
        db.close()