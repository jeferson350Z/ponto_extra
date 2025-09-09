from .database import users_collection
from .models import UserCreate, UserUpdate
from pymongo.errors import DuplicateKeyError
from bson import ObjectId

async def init_index():
    await users_collection.create_index("email", unique=True)

def obj_id_str(obj):
    return str(obj) if isinstance(obj, ObjectId) else obj

def fix_id(user):
    user["id"] = obj_id_str(user["_id"])
    del user["_id"]
    return user

async def create_user(user: UserCreate):
    try:
        result = await users_collection.insert_one(user.model_dump())
        user_in_db = await users_collection.find_one({"_id": result.inserted_id})
        return fix_id(user_in_db)
    except DuplicateKeyError:
        return None

async def get_user_by_id(user_id: str):
    if not ObjectId.is_valid(user_id):
        return None, "invalid"
    user = await users_collection.find_one({"_id": ObjectId(user_id)})
    if user:
        return fix_id(user), None
    return None, "not_found"

async def update_user(user_id: str, user: UserUpdate):
    if not ObjectId.is_valid(user_id):
        return None, "invalid"
    update_data = {k: v for k, v in user.model_dump().items() if v is not None}
    if not update_data:
        return None, "empty"
    try:
        res = await users_collection.update_one(
            {"_id": ObjectId(user_id)}, {"$set": update_data}
        )
        if res.matched_count:
            user = await users_collection.find_one({"_id": ObjectId(user_id)})
            return fix_id(user), None
        return None, "not_found"
    except DuplicateKeyError:
        return None, "duplicate"

async def delete_user(user_id: str):
    if not ObjectId.is_valid(user_id):
        return "invalid"
    res = await users_collection.delete_one({"_id": ObjectId(user_id)})
    if res.deleted_count:
        return "deleted"
    return "not_found"

async def list_users(q=None, min_age=None, max_age=None, is_active=None, page=1, limit=10):
    query = {}
    if q:
        query["name"] = {"$regex": q, "$options": "i"}
    if min_age is not None or max_age is not None:
        query["age"] = {}
        if min_age is not None:
            query["age"]["$gte"] = min_age
        if max_age is not None:
            query["age"]["$lte"] = max_age
    if is_active is not None:
        query["is_active"] = is_active

    skip = (page - 1) * limit
    cursor = users_collection.find(query).sort("name", 1).skip(skip).limit(limit)
    users = []
    async for user in cursor:
        users.append(fix_id(user))
    return users