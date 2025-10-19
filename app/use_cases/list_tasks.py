from typing import Optional
from ..repositories.task_repository import TaskRepository
from ..repositories.category_repository import CategoryRepository
from ..repositories.tag_repository import TagRepository
from ..repositories.task_relationship_repositories import TaskCategoryRepository, TaskTagRepository
from ..utils import serialize_doc

class ListTasksUseCase:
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

    async def execute(self, limit: int = 10, cursor: Optional[str] = None, q: Optional[str] = None, category_id: Optional[str] = None, tag_id: Optional[str] = None):
        docs, next_cursor = await self.task_repo.search(limit=limit, cursor=cursor, q=q, category_id=category_id, tag_id=tag_id)

        # hydrate categories and tags for each task
        items = []
        for d in docs:
            task_id = str(d["_id"])
            cat_links = await self.task_category_repo.find_categories_for_task(task_id)
            tag_links = await self.task_tag_repo.find_tags_for_task(task_id)
            cats = []
            if cat_links:
                cat_ids = [str(x["category_id"]) for x in cat_links]
                cats = [ {"id": str(c["_id"]), "name": c["name"]} for c in await self.category_repo.list_many(cat_ids) ]
            tags = []
            if tag_links:
                tag_ids = [str(x["tag_id"]) for x in tag_links]
                tags = [ {"id": str(t["_id"]), "name": t["name"]} for t in await self.tag_repo.list_many(tag_ids) ]
            item = serialize_doc(d)
            item["categories"] = cats
            item["tags"] = tags
            items.append(item)

        return {"items": items, "next_cursor": next_cursor}
