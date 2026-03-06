from fastapi import APIRouter, Depends, HTTPException
# APIRouter : creates route group
# Depends : inject database

from sqlalchemy.orm import Session # Session : SQLAlchemy DB session

from app.db import get_db
from app.models import User # database model
from app.schemas.user import UserCreate, UserResponse # request and response schema
from app.core.security import hash_password # encrypt password

router = APIRouter(
    prefix = "/auth",
    tags = ["Auth"]
)

@router.post("/register", response_model=UserResponse)
def register_user(user : UserCreate, db : Session = Depends(get_db)) :

    existing_user = db.query(User).filter(User.email == user.email).first() # prevents same email from registering multiple times
    if existing_user :
        raise HTTPException(status_code = 400, detail = "Email already registered")
    
    new_user = User(
        email = user.email,
        username = user.username,
        hashed_password = hash_password(user.password)
    )

    db.add(new_user)        # stage object
    db.commit()             # write to DB
    db.refresh(new_user)    # get generated values (id)

    return new_user # returns values filtered by UserResponse [i.e; Password is not returned]