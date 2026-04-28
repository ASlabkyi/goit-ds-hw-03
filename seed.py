import json
from db import db

quotes_collection = db["quotes"]
authors_collection = db["authors"]


with open("quotes.json", "r", encoding="utf-8") as f:
    quotes = json.load(f)

with open("authors.json", "r", encoding="utf-8") as f:
    authors = json.load(f)


quotes_collection.delete_many({})
authors_collection.delete_many({})

quotes_collection.insert_many(quotes)
authors_collection.insert_many(authors)

print("Data imported successfully")