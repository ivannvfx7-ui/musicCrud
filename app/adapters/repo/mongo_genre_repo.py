from app.infrastructure.db import db
from bson import ObjectId
from typing import List, Optional
import asyncio

COLLECTION = "genres"

async def ensure_indexes():
    await db[COLLECTION].create_index("name", unique=True)

asyncio.get_event_loop().create_task(ensure_indexes())

class MongoGenreRepository:

    @staticmethod
    async def create(genre: dict) -> str:
        res = await db[COLLECTION].insert_one(genre)
        return str(res.inserted_id)

    @staticmethod
    async def list_all() -> List[dict]:
        cursor = db[COLLECTION].find({})
        return [doc async for doc in cursor]

    @staticmethod
    async def get_by_id(genre_id: str) -> Optional[dict]:
        try:
            oid = ObjectId(genre_id)
        except Exception:
            return None
        return await db[COLLECTION].find_one({"_id": oid})

    @staticmethod
    async def get_by_name(name: str) -> Optional[dict]:
        return await db[COLLECTION].find_one({"name": name})

    @staticmethod
    async def update(genre_id: str, data: dict) -> Optional[dict]:
        try:
            oid = ObjectId(genre_id)
        except Exception:
            return None
        await db[COLLECTION].update_one({"_id": oid}, {"$set": data})
        return await MongoGenreRepository.get_by_id(genre_id)

    @staticmethod
    async def delete(genre_id: str) -> bool:
        try:
            oid = ObjectId(genre_id)
        except Exception:
            return False
        res = await db[COLLECTION].delete_one({"_id": oid})
        return res.deleted_count == 1
