from typing import Annotated

from app.core.dependencies import db_dependency
from app.modules.telegram.repository import LinkRepository, TelegramAccountRepository
from app.modules.telegram.service import LinkService, TelegramAccountService
from app.modules.users.dependencies import user_repository_dependency
from fastapi import Depends


def get_link_repository(db: db_dependency) -> LinkRepository:
    return LinkRepository(db)


link_repository_dependency = Annotated[LinkRepository, Depends(get_link_repository)]


def get_telegram_account_repository(db: db_dependency) -> TelegramAccountRepository:
    return TelegramAccountRepository(db)


telegram_account_repository_dependency = Annotated[
    TelegramAccountRepository, Depends(get_telegram_account_repository)
]


def get_link_service(
    link_repository: link_repository_dependency,
    account_repository: telegram_account_repository_dependency,
    db: db_dependency,
) -> LinkService:
    return LinkService(link_repository, account_repository, db)


link_service_dependency = Annotated[LinkService, Depends(get_link_service)]


def get_telegram_account_service(
    link_service: link_service_dependency,
    account_repository: telegram_account_repository_dependency,
    user_repository: user_repository_dependency,
    db: db_dependency,
) -> TelegramAccountService:
    return TelegramAccountService(link_service, account_repository, user_repository, db)


telegram_account_service_dependency = Annotated[
    TelegramAccountService, Depends(get_telegram_account_service)
]
