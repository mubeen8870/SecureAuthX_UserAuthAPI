# Utility functions like email sending, OTP gen
# auth/utils.py

from fastapi import HTTPException, status
from auth.models import *
from auth.jwt_handler import create_access_token
from auth.password_handler import verify_password, hash_password, validate_new_password
from auth.schemas import UserRegister
from datetime import datetime, timedelta
import uuid

# Dummy email sender

def send_email(to: str, subject: str, body: str):
    print(f"[EMAIL to {to}] {subject}: {body}")  # Replace with SMTP or email service

# Register User

def register_user(user: UserRegister):
    if get_user_by_email_or_phone(user.email_or_phone):
        raise HTTPException(status_code=400, detail="User already exists")
    user_dict = user.dict()
    user_dict["password"] = hash_password(user_dict["password"])
    create_user(user_dict)
    return {"msg": "User registered successfully"}

# Login User

def authenticate_user(data):
    user = get_user_by_email_or_phone(data.email_or_phone)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Incorrect password")

    # Force password change if >30 days
    if datetime.utcnow() - user["last_password_change"] > timedelta(days=30):
        raise HTTPException(status_code=403, detail="Password expired. Please change.")

    token = create_access_token(user["email_or_phone"])
    return {"access_token": token, "token_type": "bearer"}

# Logout

def logout_user(current_user, request):
    # In real world, add token to a denylist
    return {"msg": "Logged out successfully"}

# Change Password

def change_user_password(user, data):
    if not verify_password(data.old_password, user["password"]):
        raise HTTPException(status_code=403, detail="Old password does not match")
    validate_new_password(data.new_password, user.get("password_history", []))
    update_user_password(user["email_or_phone"], hash_password(data.new_password))
    return {"msg": "Password changed successfully"}

# Forgot Password

def request_password_reset(identifier):
    user = get_user_by_email_or_phone(identifier)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if get_forgot_count(identifier) >= 3:
        raise HTTPException(status_code=429, detail="Max reset attempts reached")

    reset_id = str(uuid.uuid4())
    store_password_reset_request(identifier, reset_id)
    increment_forgot_count(identifier)
    reset_link = f"https://secureauthx.com/reset-password/{reset_id}"
    send_email(identifier, "Reset Password", f"Click to reset: {reset_link} (valid 24 hours)")
    return {"msg": "Reset link sent"}

# Reset Password with link

def reset_password(reset_id: str, new_password: str):
    reset_doc = get_reset_request(reset_id)
    if not reset_doc:
        raise HTTPException(status_code=400, detail="Invalid or expired link")

    user = get_user_by_email_or_phone(reset_doc["email_or_phone"])
    validate_new_password(new_password, user.get("password_history", []))
    update_user_password(user["email_or_phone"], hash_password(new_password))
    mark_reset_as_used(reset_id)
    reset_forgot_count(user["email_or_phone"])
    return {"msg": "Password has been reset successfully"}

# Update Email or Phone

def update_user_contact(user, data):
    new_value = data.new_email_or_phone
    if get_user_by_email_or_phone(new_value):
        raise HTTPException(status_code=400, detail="Email or phone already in use")
    update_email_or_phone(user["email_or_phone"], new_value)
    return {"msg": "Contact information updated successfully"}
