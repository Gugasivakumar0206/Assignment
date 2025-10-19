from ..repositories.category_repository import CategoryRepository
from ..schemas.category import CategoryCreate, CategoryOut

class CreateCategoryUseCase:
    def __init__(self, category_repo: CategoryRepository):
        self.category_repo = category_repo

    async def execute(self, category: CategoryCreate) -> CategoryOut:
        new_category = await self.category_repo.create(category.dict())
        return CategoryOut(**new_category)
