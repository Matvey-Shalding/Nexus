from aiogram import Router

from .settings import router as settings_router
from .start import router as start_router
from .task import router as task_router

root_router = Router()

root_router.include_router(settings_router)

root_router.include_router(start_router)

root_router.include_router(task_router)
