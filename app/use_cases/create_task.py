from typing import Optional, List
from datetime import datetime
from bson import ObjectId
from ..repositories.task_repository import TaskRepository
from ..repositories.category_repository import CategoryRepository
from ..repositories.tag_repository import TagRepository
from ..repositories.task_relationship_repositories import TaskCategoryRepository, TaskTagRepository

class CreateTaskUseCase:
    def __init__(
        self,
        task_repo: TaskRepository,
        category_repo: CategoryRepository,
        tag_repo: TagRepository,
        task_category_repo: TaskCategoryRepository,
        task_tag_repo: TaskTagRepository,
    ):
        self.task_repo = task_repo
        self.category_repo = category_repo
        self.tag_repo = tag_repo
        self.task_category_repo = task_category_repo
        self.task_tag_repo = task_tag_repo

    async def execute(
        self,
        title: str,
        description: str | None,
        due_date: datetime | None,
        status: str,
        category_ids: list[str] | None,
        tag_ids: list[str] | None,
    ):
        task_id = await self.task_repo.create({
            "title": title,
            "description": description,
            "due_date": due_date,
            "status": status,
            "deleted": False,
        })

        # link relationships (if provided)
        if category_ids:
            for cid in category_ids:
                await self.task_category_repo.link(task_id, cid)
        if tag_ids:
            for tid in tag_ids:
                await self.task_tag_repo.link(task_id, tid)

        return {"id": task_id, "title": title, "description": description, "due_date": due_date, "status": status, "deleted": False}
