import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

from .settings import settings
from .container import create_container
from .controllers.tasks import router as tasks_router
from .controllers.categories import router as categories_router
from .controllers.tags import router as tags_router
from .use_cases.mark_overdue import MarkOverdueTasksUseCase

load_dotenv()

def create_app() -> FastAPI:
    app = FastAPI(title="TaskBoard API", version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.on_event("startup")
    async def on_startup():
        client = AsyncIOMotorClient(settings.MONGO_URI)
        app.state.db_client = client
        app.state.container = create_container(client)

        # background loop to mark overdue tasks hourly (bonus)
        async def overdue_loop():
            uc: MarkOverdueTasksUseCase = app.state.container.resolve(MarkOverdueTasksUseCase)
            while True:
                try:
                    await uc.execute()
                except Exception as e:
                    # log in real app
                    pass
                await asyncio.sleep(3600)  # 1 hour
        app.state.overdue_task = asyncio.create_task(overdue_loop())

    @app.on_event("shutdown")
    async def on_shutdown():
        if hasattr(app.state, "overdue_task"):
            app.state.overdue_task.cancel()
        if hasattr(app.state, "db_client"):
            app.state.db_client.close()

    app.include_router(tasks_router)
    app.include_router(categories_router)
    app.include_router(tags_router)

    return app

app = create_app()
