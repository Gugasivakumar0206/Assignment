from .base import BaseRepository
from bson import ObjectId
from typing import Dict, Any, List

class TaskCategoryRepository(BaseRepository):
    COLLECTION = "tasks_categories"

    async def link(self, task_id: str, category_id: str):
        await self.coll(self.COLLECTION).insert_one({
            "task_id": ObjectId(task_id),
            "category_id": ObjectId(category_id),
        })

    async def find_categories_for_task(self, task_id: str) -> list[dict]:
        cur = self.coll(self.COLLECTION).find({"task_id": ObjectId(task_id)})
        return [doc async for doc in cur]

class TaskTagRepository(BaseRepository):
    COLLECTION = "tasks_tags"

    async def link(self, task_id: str, tag_id: str):
        await self.coll(self.COLLECTION).insert_one({
            "task_id": ObjectId(task_id),
            "tag_id": ObjectId(tag_id),
        })

    async def find_tags_for_task(self, task_id: str) -> list[dict]:
        cur = self.coll(self.COLLECTION).find({"task_id": ObjectId(task_id)})
        return [doc async for doc in cur]
