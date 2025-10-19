from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from ..schemas.task import TaskCreate, TaskOut, TaskStatusUpdate
from ..use_cases.create_task import CreateTaskUseCase
from ..use_cases.list_tasks import ListTasksUseCase
from ..use_cases.update_task_status import UpdateTaskStatusUseCase
from ..use_cases.delete_task import DeleteTaskUseCase
from ..container import resolve

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("", response_model=TaskOut, status_code=201)
async def create_task(
    payload: TaskCreate,
    uc: CreateTaskUseCase = Depends(resolve(CreateTaskUseCase))
):
    """Create a new task."""
    res = await uc.execute(
        title=payload.title,
        description=payload.description,
        due_date=payload.due_date,
        status=payload.status,
        category_ids=payload.category_ids or [],
        tag_ids=payload.tag_ids or [],
    )
    res["categories"] = []
    res["tags"] = []
    return res


@router.get("", status_code=200)
async def list_tasks(
    limit: int = Query(10, ge=1, le=100),
    cursor: Optional[str] = None,
    q: Optional[str] = None,
    category_id: Optional[str] = None,
    tag_id: Optional[str] = None,
    uc: ListTasksUseCase = Depends(resolve(ListTasksUseCase)),
):
    """List tasks with optional filters."""
    return await uc.execute(limit=limit, cursor=cursor, q=q, category_id=category_id, tag_id=tag_id)


@router.patch("/{task_id}/status", status_code=200)
async def update_status(
    task_id: str,
    payload: TaskStatusUpdate,
    uc: UpdateTaskStatusUseCase = Depends(resolve(UpdateTaskStatusUseCase))
):
    """Update a task’s status."""
    ok = await uc.execute(task_id=task_id, status=payload.status)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}


@router.delete("/{task_id}", status_code=200)
async def delete_task(
    task_id: str,
    uc: DeleteTaskUseCase = Depends(resolve(DeleteTaskUseCase))
):
    """Soft delete a task."""
    ok = await uc.execute(task_id=task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"ok": True}
