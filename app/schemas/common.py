from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

class IDModel(BaseModel):
    id: str = Field(..., description="Hex string ObjectId")

class PaginationResponse(BaseModel):
    items: list
    next_cursor: Optional[str] = None
