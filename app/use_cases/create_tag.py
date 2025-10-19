from ..repositories.tag_repository import TagRepository

class CreateTagUseCase:
    def __init__(self, tag_repo: TagRepository):
        self.tag_repo = tag_repo

    async def execute(self, name: str):
        _id = await self.tag_repo.create({"name": name})
        return {"id": _id, "name": name}
