from punq import Container
from motor.motor_asyncio import AsyncIOMotorClient

from .settings import settings
from .repositories.task_repository import TaskRepository
from .repositories.category_repository import CategoryRepository
from .repositories.tag_repository import TagRepository
from .repositories.task_relationship_repositories import TaskCategoryRepository, TaskTagRepository

from .use_cases.create_task import CreateTaskUseCase
from .use_cases.create_category import CreateCategoryUseCase
from .use_cases.create_tag import CreateTagUseCase
from .use_cases.list_tasks import ListTasksUseCase
from .use_cases.update_task_status import UpdateTaskStatusUseCase
from .use_cases.delete_task import DeleteTaskUseCase
from .use_cases.mark_overdue import MarkOverdueTasksUseCase

def create_container(client: AsyncIOMotorClient) -> Container:
    container = Container()

    # repositories with explicit factory functions to inject client and db name
    container.register(TaskRepository, factory=lambda: TaskRepository(client, settings.DB_NAME))
    container.register(CategoryRepository, factory=lambda: CategoryRepository(client, settings.DB_NAME))
    container.register(TagRepository, factory=lambda: TagRepository(client, settings.DB_NAME))
    container.register(TaskCategoryRepository, factory=lambda: TaskCategoryRepository(client, settings.DB_NAME))
    container.register(TaskTagRepository, factory=lambda: TaskTagRepository(client, settings.DB_NAME))

    # use-cases
    container.register(CreateTaskUseCase)
    container.register(CreateCategoryUseCase)
    container.register(CreateTagUseCase)
    container.register(ListTasksUseCase)
    container.register(UpdateTaskStatusUseCase)
    container.register(DeleteTaskUseCase)
    container.register(MarkOverdueTasksUseCase)
    return container

# Dependency resolver for FastAPI
def resolve(cls):
    def _resolver(request):
        container = request.app.state.container
        return container.resolve(cls)
    return _resolver
