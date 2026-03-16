from jose import jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta

SECRET_KEY = "secret"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

# Utility functions for password hashing and token creation
def hash_password(password: str):
    return pwd_context.hash(password)

# Verify the provided password against the hashed password
def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

# Create a JWT access token with an expiration time
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=1)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
