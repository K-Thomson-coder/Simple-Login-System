from fastapi import APIRouter, Depends
from app.core import get_current_user
from app.models import User
from app.schemas import UserResponse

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
        "username" : current_user.username
    }

# Extract token from request header
# Calls get_current_user()
# Decodes token
# Fetch user from database
# Inject the user info into current_user