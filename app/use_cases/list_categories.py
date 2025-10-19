from typing import List
from ..repositories.category_repository import CategoryRepository
from ..schemas.category import CategoryOut

class ListCategoriesUseCase:
    def __init__(self, category_repo: CategoryRepository):
        self.category_repo = category_repo

    async def execute(self) -> List[CategoryOut]:
        categories = await self.category_repo.list_all()
        return [CategoryOut(**c) for c in categories]
