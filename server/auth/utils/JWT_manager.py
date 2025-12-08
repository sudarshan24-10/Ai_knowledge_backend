import jwt
from settings import config
from fastapi import HTTPException, status

SECRET_KEY = config["JWT_SECRET"]
ALGORITHM = "HS256"

def create_jwt_token(payload: dict) -> str:
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_jwt_token(token: str):
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return
