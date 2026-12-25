from functools import cache
from typing import Annotated

from app.database import get_db
from fastapi import Depends, Request
from httpx2 import AsyncClient
from repositories.ai import AIRepository
from services.ai import AIService
from services.encrypt.encrypt import EncryptService
from services.encrypt.fernet_encrypt import FernetEncryptService
from sqlalchemy.ext.asyncio import AsyncSession

db_dependency = Annotated[AsyncSession, Depends(get_db)]


def get_httpx_client(request: Request) -> AsyncClient:
    return request.app.state.http_client


httpx_client_dependency = Annotated[AsyncClient, Depends(get_httpx_client)]


def get_ai_repository(db: db_dependency) -> AIRepository:
    return AIRepository(db)


@cache
def get_encrypt_service() -> EncryptService:
    return FernetEncryptService()


def get_ai_service(
    ai_repository: Annotated[AIRepository, Depends(get_ai_repository)],
    encrypt_service: Annotated[EncryptService, Depends(get_encrypt_service)],
    db: db_dependency,
    httpx_client: Annotated[AsyncClient, Depends(get_httpx_client)],
) -> AIService:
    return AIService(ai_repository, encrypt_service, httpx_client, db)


ai_service_dependency = Annotated[AIService, Depends(get_ai_service)]
