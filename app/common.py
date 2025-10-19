from motor.motor_asyncio import AsyncIOMotorClient
import os

MONGODB_URL = os.getenv(
    "MONGODB_URL",
    "mongodb+srv://gugapriyaantl_db_user:zHMHfWVfkxAVRRgh@taskbar.wvgkmzv.mongodb.net/?retryWrites=true&w=majority&appName=taskbar"
)

client = AsyncIOMotorClient(MONGODB_URL)
db = client["taskbar"]
