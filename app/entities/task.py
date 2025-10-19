from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Task:
    title: str
    description: Optional[str]
    due_date: Optional[datetime]
    status: str  # pending | in_progress | done | overdue
    deleted: bool = False
