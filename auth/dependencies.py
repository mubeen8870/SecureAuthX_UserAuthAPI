# Dependency functions (get_current_user etc.)
# auth/dependencies.py
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from auth.jwt_handler import decode_token
from auth.models import get_user_by_email_or_phone

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    identifier = decode_token(token)
    user = get_user_by_email_or_phone(identifier)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    return user
