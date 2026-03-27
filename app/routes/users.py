from fastapi import APIRouter, Depends
from app.core import get_current_user
from app.models import User
from app.schemas import UserResponse, UserPublic, UserBioUpdate

from app.db import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    prefix = "/users",
    tags = ["Users"]
)

@router.get("/me", response_model = UserResponse,
            summary = "Get current user",
            description = "Returns the authenticated user's information"
            )
def read_curret_user(current_user : User = Depends(get_current_user)) :
    return {
        "id" : current_user.id,
        "email" : current_user.email,
        "username" : current_user.username,
        "bio" : current_user.bio
    }

@router.put("/me")
def update_user(
    user_update : UserBioUpdate,
    db : Session = Depends(get_db),
    current_user : User = Depends(get_current_user)
) :
    current_user.bio = user_update.bio
    db.commit()
    db.refresh(current_user)
    return current_user

@router.get("/", response_model = list[UserPublic])
def get_users(db : Session = Depends(get_db)) :
    users = db.query(User).all()
    return users

# Extract token from request header
# Calls get_current_user()
# Decodes token
# Fetch user from database
# Inject the user info into current_user