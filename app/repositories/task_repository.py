from .base import BaseRepository
from bson import ObjectId
from typing import Optional, List, Dict, Any
from datetime import datetime

class TaskRepository(BaseRepository):
    COLLECTION = "tasks"

    async def create(self, data: Dict[str, Any]) -> str:
        data.setdefault("deleted", False)
        data.setdefault("created_at", datetime.utcnow())
        result = await self.coll(self.COLLECTION).insert_one(data)
        return str(result.inserted_id)

    async def get(self, task_id: str) -> Optional[Dict[str, Any]]:
        return await self.coll(self.COLLECTION).find_one({"_id": ObjectId(task_id), "deleted": False})

    async def soft_delete(self, task_id: str) -> bool:
        res = await self.coll(self.COLLECTION).update_one(
            {"_id": ObjectId(task_id), "deleted": False},
            {"$set": {"deleted": True}}
        )
        return res.modified_count == 1

    async def update_status(self, task_id: str, status: str) -> bool:
        res = await self.coll(self.COLLECTION).update_one(
            {"_id": ObjectId(task_id), "deleted": False},
            {"$set": {"status": status}}
        )
        return res.modified_count == 1

    async def search(
        self,
        limit: int,
        cursor: Optional[str] = None,
        q: Optional[str] = None,
        category_id: Optional[str] = None,
        tag_id: Optional[str] = None,
    ) -> tuple[list[Dict[str, Any]], Optional[str]]:
        tasks_coll = self.coll(self.COLLECTION)
        match = {"deleted": False}

        if q:
            match["$or"] = [
                {"title": {"$regex": q, "$options": "i"}},
                {"description": {"$regex": q, "$options": "i"}},
            ]

        if category_id:
            rel = self.coll("tasks_categories").find({"category_id": ObjectId(category_id)})
            task_ids = [doc["_id"] async for doc in rel]  # will fill below
            task_ids = [d.get("task_id") for d in task_ids]
            match["_id"] = {"$in": task_ids} if task_ids else {"$in": []}

        if tag_id:
            rel = self.coll("tasks_tags").find({"tag_id": ObjectId(tag_id)})
            task_ids2 = [doc["_id"] async for doc in rel]
            task_ids2 = [d.get("task_id") for d in task_ids2]
            if "_id" in match:
                match["_id"]["$in"] = list(set(match["_id"]["$in"]).intersection(set(task_ids2)))
            else:
                match["_id"] = {"$in": task_ids2} if task_ids2 else {"$in": []}

        if cursor:
            try:
                last_id = ObjectId(cursor)
                match["_id"] = {"$lt": last_id} if "_id" not in match else {**match["_id"], "$lt": last_id}
            except Exception:
                pass

        cursor_db = tasks_coll.find(match).sort("_id", -1).limit(limit + 1)
        docs = [doc async for doc in cursor_db]
        next_cursor = None
        if len(docs) > limit:
            next_cursor = str(docs[-1]["_id"])
            docs = docs[:limit]
        return docs, next_cursor
