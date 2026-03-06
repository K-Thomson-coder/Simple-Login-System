from fastapi import FastAPI

from app.db import engine
from app.models import Base  # Base is imported from models : to execute models/user.py to create table
from app.routes import auth

app = FastAPI()

Base.metadata.create_all(bind=engine)  # creates the table

app.include_router(auth.router)