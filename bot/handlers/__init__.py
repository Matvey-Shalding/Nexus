from aiogram import Router

from .fallback import router as fallback_router
from .settings import router as settings_router
from .start import router as start_router
from .task.create import router as create_task_router
from .task.get import router as get_task_router

root_router = Router()

root_router.include_router(settings_router)

root_router.include_router(start_router)

root_router.include_router(create_task_router)

root_router.include_router(get_task_router)

root_router.include_router(fallback_router)
