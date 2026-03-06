from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes = ["bcrypt"],
    deprecated = "auto"
)

def hash_password(password : str) -> str :  # to hash the password & returns encrypted string
    return pwd_context.hash(password)

def verify_password(plain_password : str, hashed_password : str) -> bool : # to compare and veryfy if the password is correct safely
    return pwd_context.verify(plain_password, hashed_password)