from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    due_date: Optional[datetime] = None
    status: str = Field(default="pending", pattern="^(pending|in_progress|done|overdue)$")
    category_ids: Optional[list[str]] = None
    tag_ids: Optional[list[str]] = None

class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: str
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    status: str
    deleted: bool = False
    categories: list[dict] = []
    tags: list[dict] = []

class TaskStatusUpdate(BaseModel):
    status: str = Field(..., pattern="^(pending|in_progress|done|overdue)$")
