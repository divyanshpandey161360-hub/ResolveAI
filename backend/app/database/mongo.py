
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient


# Step 1: Locate the main ResolveAI directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]


# Step 2: Load the .env file from the project root
load_dotenv(PROJECT_ROOT / ".env")


# Step 3: Read MongoDB configuration
MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DATABASE = os.getenv("MONGODB_DATABASE")

if not MONGODB_URI:
    raise ValueError("MONGODB_URI is missing from .env")

if not MONGODB_DATABASE:
    raise ValueError("MONGODB_DATABASE is missing from .env")


# Step 4: Create the MongoDB client
client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
)


# Step 5: Select our ResolveAI database
db = client[MONGODB_DATABASE]


# Step 6: Select the tickets collection
tickets_collection = db["tickets"]
users_collection = db["users"]


# Step 7: Test the connection
def test_mongodb_connection():

    client.admin.command("ping")

    return True
