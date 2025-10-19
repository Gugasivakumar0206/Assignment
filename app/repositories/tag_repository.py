from .base import BaseRepository
from typing import Optional, Dict, Any
from bson import ObjectId

class TagRepository(BaseRepository):
    COLLECTION = "tags"

    async def create(self, data: Dict[str, Any]) -> str:
        result = await self.coll(self.COLLECTION).insert_one(data)
        return str(result.inserted_id)

    async def get(self, _id: str):
        return await self.coll(self.COLLECTION).find_one({"_id": ObjectId(_id)})

    async def list_many(self, ids: list[str]):
        oids = [ObjectId(i) for i in ids]
        cur = self.coll(self.COLLECTION).find({"_id": {"$in": oids}})
        return [doc async for doc in cur]
