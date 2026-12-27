from typing import Annotated

from app.core.dependencies import db_dependency
from app.modules.ai.repository import AIRepository
from app.modules.settings.repository import SettingsRepository
from app.modules.settings.service import SettingsService
from fastapi import Depends


def get_settings_repository(db: db_dependency) -> SettingsRepository:
    return SettingsRepository(db)


settings_repository_dependency = Annotated[
    SettingsRepository, Depends(get_settings_repository)
]


def get_settings_service(
    settings_repository: settings_repository_dependency,
    db: db_dependency,
) -> SettingsService:
    return SettingsService(settings_repository, AIRepository(db), db)


settings_service_dependency = Annotated[SettingsService, Depends(get_settings_service)]
