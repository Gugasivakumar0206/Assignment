from fastapi import APIRouter, HTTPException
from ..schemas.category import CategoryCreate, CategoryOut
from ..repositories.category_repository import CategoryRepository
from ..use_cases.create_category import CreateCategoryUseCase
from ..use_cases.list_categories import ListCategoriesUseCase

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=CategoryOut)
async def create_category(category: CategoryCreate):
    """
    Create a new category
    """
    try:
        repo = CategoryRepository()
        use_case = CreateCategoryUseCase(repo)
        result = await use_case.execute(category)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create category: {e}")

@router.get("/", response_model=list[CategoryOut])
async def list_categories():
    """
    List all categories
    """
    try:
        repo = CategoryRepository()
        use_case = ListCategoriesUseCase(repo)
        result = await use_case.execute()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list categories: {e}")
