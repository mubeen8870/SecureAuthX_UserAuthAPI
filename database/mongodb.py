# MongoDB Connection

# database/mongodb.py
from pymongo import MongoClient

# Replace with your MongoDB URI
MONGO_URL = "mongodb://localhost:27017"
client = MongoClient(MONGO_URL)

# Access the database
db = client["secureauthx"]

# Access the collections
users_collection = db["users"]
password_reset_collection = db["password_resets"]
