
from app.database.mongo import (
    test_mongodb_connection,
    db,
    tickets_collection
)

try:

    # Test the MongoDB connection
    if test_mongodb_connection():

        print("MongoDB connected successfully!")

        print("Database:", db.name)

        print("Collection:", tickets_collection.name)

except Exception as e:

    print("MongoDB connection failed!")
    print("Error:", e)
