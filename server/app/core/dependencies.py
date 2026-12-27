from functools import cache
from typing import Annotated

from app.core.database import get_db
from app.core.encrypt.encrypt import EncryptService
from app.core.encrypt.fernet_encrypt import FernetEncryptService
from fastapi import Depends, Request
from httpx2 import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession

db_dependency = Annotated[AsyncSession, Depends(get_db)]


def get_httpx_client(request: Request) -> AsyncClient:
    return request.app.state.http_client


httpx_client_dependency = Annotated[AsyncClient, Depends(get_httpx_client)]


@cache
def get_encrypt_service() -> EncryptService:
    return FernetEncryptService()


encrypt_service_dependency = Annotated[EncryptService, Depends(get_encrypt_service)]
