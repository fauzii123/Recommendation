from pymongo import MongoClient
from app.services.config import get_mongo_uri, MONGODB_DATABASE


def get_mongo_client():
    return MongoClient(get_mongo_uri())


def get_database():
    client = get_mongo_client()
    return client[MONGODB_DATABASE]


# ========================
# GET RAW DATA
# ========================
def get_raw_posts(collection_name="posts", limit=100):
    db = get_database()
    collection = db[collection_name]

    return list(collection.find().limit(limit))


# ========================
# INSERT CLEAN DATA
# ========================
def insert_clean_data(collection_name, data):
    db = get_database()
    collection = db[collection_name]

    if isinstance(data, list):
        collection.insert_many(data)
    else:
        collection.insert_one(data)