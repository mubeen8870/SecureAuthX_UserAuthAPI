# Password validation, hashing, reuse check


# auth/password_handler.py
from passlib.context import CryptContext
from fastapi import HTTPException
import re

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def validate_new_password(new_password: str, history: list):
    if len(new_password) < 8 or len(new_password) > 20:
        raise HTTPException(status_code=400, detail="Password must be between 8 to 20 characters")
    if not re.search(r"[A-Z]", new_password):
        raise HTTPException(status_code=400, detail="Must contain at least one uppercase letter")
    if not re.search(r"[a-z]", new_password):
        raise HTTPException(status_code=400, detail="Must contain at least one lowercase letter")
    if not re.search(r"[0-9]", new_password):
        raise HTTPException(status_code=400, detail="Must contain at least one digit")
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", new_password):
        raise HTTPException(status_code=400, detail="Must contain at least one special character")

    for old in history:
        if verify_password(new_password, old):
            raise HTTPException(status_code=400, detail="Password reuse is not allowed")
