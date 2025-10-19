from fastapi import APIRouter, Depends
from ..schemas.tag import TagCreate, TagOut
from ..use_cases.create_tag import CreateTagUseCase
from ..container import resolve

router = APIRouter(prefix="/tags", tags=["tags"])

@router.post("", response_model=TagOut, status_code=201)
async def create_tag(
    payload: TagCreate,
    uc: CreateTagUseCase = Depends(resolve(CreateTagUseCase))
):
    """Create a new tag."""
    result = await uc.execute(name=payload.name)
    return result
