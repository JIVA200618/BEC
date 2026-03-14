from pymongo import MongoClient
import os

# MongoDB connection
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")

client = MongoClient(MONGO_URL)

db = client["aivacare"]

# Collections
patients_collection = db["patients"]
consultations_collection = db["consultations"]
prescriptions_collection = db["prescriptions"]
conversation_collection = db["conversations"]