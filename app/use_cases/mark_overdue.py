from datetime import datetime, timezone
from ..repositories.task_repository import TaskRepository

class MarkOverdueTasksUseCase:
    def __init__(self, task_repo: TaskRepository):
        self.task_repo = task_repo

    async def execute(self):
        # mark tasks past due (pending or in_progress) as overdue
        coll = self.task_repo.coll(self.task_repo.COLLECTION)
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        await coll.update_many(
            {
                "deleted": False,
                "due_date": {"$lt": now},
                "status": {"$in": ["pending", "in_progress"]},
            },
            {"$set": {"status": "overdue"}}
        )
