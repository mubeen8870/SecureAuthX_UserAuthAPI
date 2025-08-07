# MongoDB Models
# auth/models.py

from pymongo import MongoClient
from datetime import datetime
import os

# MongoDB connection (adjust URI as needed)
client = MongoClient("mongodb://localhost:27017")
db = client["secureauthx"]
users_collection = db["users"]
password_reset_collection = db["password_resets"]

# MongoDB document helpers

def get_user_by_email_or_phone(identifier: str):
    return users_collection.find_one({"email_or_phone": identifier})

def create_user(user_data: dict):
    user_data["created_at"] = datetime.utcnow()
    user_data["password_history"] = [user_data["password"]]
    user_data["last_password_change"] = datetime.utcnow()
    user_data["forgot_count"] = 0
    users_collection.insert_one(user_data)


def update_user_password(identifier: str, new_password: str):
    users_collection.update_one(
        {"email_or_phone": identifier},
        {
            "$set": {
                "password": new_password,
                "last_password_change": datetime.utcnow()
            },
            "$push": {
                "password_history": new_password
            }
        }
    )


def store_password_reset_request(identifier: str, reset_id: str):
    password_reset_collection.insert_one({
        "email_or_phone": identifier,
        "reset_id": reset_id,
        "created_at": datetime.utcnow(),
        "used": False
    })


def get_reset_request(reset_id: str):
    return password_reset_collection.find_one({"reset_id": reset_id, "used": False})

def mark_reset_as_used(reset_id: str):
    password_reset_collection.update_one({"reset_id": reset_id}, {"$set": {"used": True}})

def update_email_or_phone(identifier: str, new_value: str):
    users_collection.update_one({"email_or_phone": identifier}, {"$set": {"email_or_phone": new_value}})


def increment_forgot_count(identifier: str):
    users_collection.update_one({"email_or_phone": identifier}, {"$inc": {"forgot_count": 1}})

def reset_forgot_count(identifier: str):
    users_collection.update_one({"email_or_phone": identifier}, {"$set": {"forgot_count": 0}})

def get_forgot_count(identifier: str):
    user = get_user_by_email_or_phone(identifier)
    return user.get("forgot_count", 0) if user else 0
