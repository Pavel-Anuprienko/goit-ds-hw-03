import json
from pymongo import MongoClient
from constants import MONGODB_URI

client = MongoClient(MONGODB_URI)

db = client['quotes_db']

authors_collection = db['authors']
quotes_collection = db['qoutes']

with open('authors.json', 'r', encoding='utf-8') as file:
    authors_data = json.load(file)

authors_collection.insert_many(authors_data)


with open('quotes.json', 'r', encoding='utf-8') as file:
    quotes_data = json.load(file)

quotes_collection.insert_many(quotes_data)

print("Дані імпортовано!")