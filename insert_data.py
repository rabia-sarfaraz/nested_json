from pymongo import MongoClient
import json

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["nestedExample"]
collection = db["products"]

# Load JSON file
with open("nested_product.json") as file:
    data = json.load(file)

# Insert JSON data into MongoDB
collection.insert_one(data)

print("✅ Nested document inserted successfully!")
