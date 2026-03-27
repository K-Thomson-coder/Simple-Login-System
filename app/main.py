from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db import engine
from app.models import Base  # Base is imported from models : to execute models/user.py to create table
from app.routes import auth, users

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title = "Simple Login System API",
    description = "A beginner-friendly system built with FastAPI, PostgreSQL and JWT",
    version = "1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

app.mount("/frontend", StaticFiles(directory = "frontend"), name = "frontend")

@app.get("/")
def read_root() :
    return FileResponse("frontend/login.html")


app.include_router(auth.router)
app.include_router(users.router)