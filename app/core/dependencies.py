from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError

from app.db import get_db
from app.models import User
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl = "auth/login") # tells to get token from auth/login [URL]

def get_current_user(token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)) :

    try :
        payload = jwt.decode(token, SECRET_KEY, algorithms = ALGORITHM) #decodes token which contains {"sub" : user_id}
        user_id = int(payload.get("sub")) # extract the id from token

        if user_id is None :
            raise HTTPException(status_code = 401, detail = "1. Invalid token")
        
    except JWTError :
        raise HTTPException(status_code = 401, detail = "2. Invalid token")
    
    user = db.query(User).filter(User.id == user_id).first() # finds the useer in database

    if user is None :
        raise HTTPException(status_code = 401, detail = "User not found")
    
    return user # returns authenticated user