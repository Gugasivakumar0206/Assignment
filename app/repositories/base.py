from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection

class BaseRepository:
    def __init__(self, client: AsyncIOMotorClient, db_name: str):
        self.client = client
        self.db = client[db_name]

    def coll(self, name: str) -> AsyncIOMotorCollection:
        return self.db[name]
