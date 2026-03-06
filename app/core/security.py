# imports for password
from passlib.context import CryptContext

# imports for token
from jose import jwt
from datetime import datetime, timedelta, timezone
import os

# password

pwd_context = CryptContext(
    schemes = ["bcrypt"],
    deprecated = "auto"
)

def hash_password(password : str) -> str :  # to hash the password & returns encrypted string
    return pwd_context.hash(password)

def verify_password(plain_password : str, hashed_password : str) -> bool : # to compare and veryfy if the password is correct safely
    return pwd_context.verify(plain_password, hashed_password)

# token

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))

def create_access_token(data : dict) :
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp" : expire})

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm = ALGORITHM)

    return encoded_jwt