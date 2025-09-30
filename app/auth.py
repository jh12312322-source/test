import os
from datetime import datetime, timedelta
from jose import jwt

SECRET = os.getenv("JWT_SECRET")
ALGO = "HS256"
ACCESS_EXPIRE_MINUTES = 60

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET, algorithm=ALGO)
