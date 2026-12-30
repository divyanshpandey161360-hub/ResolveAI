
from getpass import getpass
from datetime import datetime, timezone

from pymongo import ASCENDING
from pymongo.errors import DuplicateKeyError

from app.database.mongo import users_collection
from app.auth.security import get_password_hash


# Ensure usernames are unique
users_collection.create_index(
    [("username", ASCENDING)],
    unique=True
)


# Get administrator credentials
username = input("Enter admin username: ").strip().lower()

if not username:
    raise ValueError("Username cannot be empty")


# Check whether user already exists
if users_collection.find_one({"username": username}):
    raise ValueError("This username already exists")


password = getpass("Enter admin password: ")
confirm_password = getpass("Confirm admin password: ")


if password != confirm_password:
    raise ValueError("Passwords do not match")

if len(password) < 12:
    raise ValueError("Password must contain at least 12 characters")


# Prepare user document
admin_document = {

    "username": username,

    "password_hash": get_password_hash(password),

    "role": "admin",

    "is_active": True,

    "created_at": datetime.now(timezone.utc)

}


# Save administrator in MongoDB
try:

    users_collection.insert_one(admin_document)

except DuplicateKeyError:
    raise ValueError("This username already exists")


print("\nAdministrator created successfully!")
print("Username:", username)
print("Role: admin")
