import pymongo

from src.mongo import client


def create_db_in_mongo(db_name: str):
    user_db = client[db_name]
    user_db.create_collection("basic_collection")
