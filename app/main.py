from fastapi import FastAPI

from app.db import engine
from app.models import Base  # Base is imported from models : to execute models/user.py to create table
from app.routes import auth, users

app = FastAPI(
    title = "Simple Login System API",
    description = "A beginner-friendly system built with FastAPI, PostgreSQL and JWT",
    version = "1.0.0"
)

@app.get("/")
def health_check() :
    return {"status" : "API running"}

Base.metadata.create_all(bind=engine)  # creates the table

app.include_router(auth.router)
app.include_router(users.router)