from pydantic import BaseModel
import os

class Settings(BaseModel):
    MONGO_URI: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    DB_NAME: str = os.getenv("DB_NAME", "taskboard_db")
    APP_ENV: str = os.getenv("APP_ENV", "dev")

settings = Settings()
