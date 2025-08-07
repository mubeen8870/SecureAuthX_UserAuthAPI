# Request/Response Schemas
# auth/schemas.py
from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional
import re

class UserRegister(BaseModel):
    email_or_phone: str = Field(..., description="Email or Phone")
    first_name: str
    last_name: str
    dob: str
    doj: str
    address: str
    comment: Optional[str] = ""
    active: bool = True
    password: str

    @validator("email_or_phone")
    def validate_username(cls, v):
        if not v:
            raise ValueError("Email or Phone cannot be empty")
        if not ("@" in v or v.isdigit()):
            raise ValueError("Must be a valid email or phone number")
        return v

    @validator("password")
    def validate_password(cls, v):
        if len(v) < 8 or len(v) > 20:
            raise ValueError("Password must be between 8-20 characters")
        if not re.search(r"[A-Z]", v):
            raise ValueError("Must include at least one uppercase letter")
        if not re.search(r"[a-z]", v):
            raise ValueError("Must include at least one lowercase letter")
        if not re.search(r"[0-9]", v):
            raise ValueError("Must include at least one digit")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", v):
            raise ValueError("Must include at least one special character")
        return v

class UserLogin(BaseModel):
    email_or_phone: str
    password: str

class PasswordChange(BaseModel):
    old_password: str
    new_password: str

class ForgotPasswordRequest(BaseModel):
    email_or_phone: str

class ResetPasswordRequest(BaseModel):
    new_password: str

class UpdateContact(BaseModel):
    new_email_or_phone: str
