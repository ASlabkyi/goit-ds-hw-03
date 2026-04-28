import os

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import PyMongoError

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URL, server_api=ServerApi("1"))
db = client[DB_NAME]
cats_collection = db['cats']

def db_initial():

    try:
        cats_collection.insert_many([
    {
        'name': 'Lama',
        'age': 2,
        'features': ['ходить в лоток', 'не дає себе гладити', 'сірий'],
    },
    {
        'name': 'Liza',
        'age': 4,
        'features': ['ходить в лоток', 'дає себе гладити', 'білий'],
    },
    {
        'name': 'Boris',
        'age': 12,
        'features': ['ходить в лоток', 'не дає себе гладити', 'сірий'],
    },
    {
        'name': 'Murzik',
        'age': 1,
        'features': ['ходить в лоток', 'дає себе гладити', 'чорний'],
    },
])
        print('Database initialised')
    except PyMongoError as e:
        print(e)

if __name__ == '__main__':
    db_initial()