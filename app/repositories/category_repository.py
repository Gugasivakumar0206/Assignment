from ..common import db

class CategoryRepository:
    def __init__(self):
        self.collection = db["categories"]

    async def create(self, data: dict):
        result = await self.collection.insert_one(data)
        data["_id"] = str(result.inserted_id)
        return data

    async def list_all(self):
        categories = []
        async for category in self.collection.find():
            category["_id"] = str(category["_id"])
            categories.append(category)
        return categories
