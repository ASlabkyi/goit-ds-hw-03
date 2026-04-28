from pymongo.errors import PyMongoError
from db import db

cats_collection = db["cats"]


def show_all():
    try:
        cats = list(cats_collection.find())

        if not cats:
            print("No cats found")
            return

        for cat in cats:
            print(cat)

    except PyMongoError as e:
        print(f"Database error: {e}")


def find_by_name(name):
    try:
        cat = cats_collection.find_one({"name": name})

        if cat:
            print(cat)
        else:
            print("No cat found")

    except PyMongoError as e:
        print(f"Database error: {e}")


def update_age(name, age):
    try:
        result = cats_collection.update_one(
            {"name": name},
            {"$set": {"age": age}}
        )

        if result.matched_count == 0:
            print("No cat found")
        elif result.modified_count == 0:
            print("Age was not changed")
        else:
            print("Age updated successfully")

    except PyMongoError as e:
        print(f"Database error: {e}")


def add_new_feature(name, feature):
    try:
        result = cats_collection.update_one(
            {"name": name},
            {"$addToSet": {"features": feature}}
        )

        if result.matched_count == 0:
            print("No cat found")
        elif result.modified_count == 0:
            print("Feature already exists")
        else:
            print("Feature added successfully")

    except PyMongoError as e:
        print(f"Database error: {e}")


def delete_by_name(name):
    try:
        result = cats_collection.delete_one({"name": name})

        if result.deleted_count == 0:
            print("No cat found")
        else:
            print("Cat deleted successfully")

    except PyMongoError as e:
        print(f"Database error: {e}")


def delete_all():
    try:
        result = cats_collection.delete_many({})
        print(f"Deleted {result.deleted_count} cats")

    except PyMongoError as e:
        print(f"Database error: {e}")