from motor.motor_asyncio import AsyncIOMotorClient
from .config import MONGO_URI, MONGO_DB, USERS_COLLECTION

client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB]
users_collection = db[USERS_COLLECTION]