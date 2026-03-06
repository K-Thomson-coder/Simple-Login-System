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


class UserLogin(BaseModel) :
    email : EmailStr
    password : str

class Token(BaseModel) :
    access_token : str
    token_type : str