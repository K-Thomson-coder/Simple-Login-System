from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
# APIRouter : creates route group
# Depends : inject database

from sqlalchemy.orm import Session # Session : SQLAlchemy DB session

from app.db import get_db
from app.models import User # database model
from app.schemas import UserCreate, UserResponse, Token # request and response schema
from app.core import hash_password # encrypt password

from app.schemas import UserLogin
from app.core import verify_password, create_access_token

router = APIRouter(
    prefix = "/auth",
    tags = ["Auth"]
)

@router.post("/register", response_model=UserResponse,
             summary = "Register a new user",
             description = "Creates a new user account with hashed password"
             )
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


@router.post("/login", response_model = Token,
             summary = "Authenticate user",
             description = "Verifies user credential and returns a JWT access token"
             ) 
def login(form_data : OAuth2PasswordRequestForm = Depends(), db : Session = Depends(get_db)) :
    # find user
    db_user = db.query(User).filter(User.email == form_data.username).first()

    if not db_user :
        raise HTTPException(status_code = 400, detail = "Invalid credentials")
    
    # verify password
    if not verify_password(form_data.password, db_user.hashed_password) :
        raise HTTPException(status_code = 400, detail = "Invalid credentials")

    # create jwt token    
    token = create_access_token({"sub" : str(db_user.id)})

    #return token
    return {
        "access_token" : token,
        "token_type" : "bearer"
    }