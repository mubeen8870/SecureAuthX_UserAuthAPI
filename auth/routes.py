# Routes file will go here
# auth/routes.py
from fastapi import APIRouter, Depends, HTTPException, status, Request
from auth.schemas import UserRegister, UserLogin, PasswordChange, ForgotPasswordRequest, ResetPasswordRequest, UpdateContact
from auth.utils import (register_user, authenticate_user, create_access_token, logout_user,
                         change_user_password, request_password_reset, reset_password,
                         update_user_contact)

from auth.dependencies import get_current_user
from datetime import timedelta

router = APIRouter()

@router.post("/register")
def register(user: UserRegister):
    return register_user(user)

@router.post("/login")
def login(data: UserLogin):
    return authenticate_user(data)

@router.post("/logout")
def logout(request: Request, current_user=Depends(get_current_user)):
    return logout_user(current_user, request)

@router.post("/change-password")
def change_password(data: PasswordChange, current_user=Depends(get_current_user)):
    return change_user_password(current_user, data)

@router.post("/forget-password")
def forgot_password(data: ForgotPasswordRequest):
    return request_password_reset(data.email_or_phone)

@router.post("/reset-password/{reset_id}")
def reset_pass(reset_id: str, data: ResetPasswordRequest):
    return reset_password(reset_id, data.new_password)

@router.put("/update-contact")
def update_contact(data: UpdateContact, current_user=Depends(get_current_user)):
    return update_user_contact(current_user, data)


