from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel) :           # To register data sent by user
    email : EmailStr
    username : str
    password : str


class UserResponse(BaseModel) :         # To send back data [without password]
    id : int
    email : EmailStr
    username : str

    class Config :
        from_attributes = True