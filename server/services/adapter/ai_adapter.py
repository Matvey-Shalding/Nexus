from abc import ABC, abstractmethod

from app.schemas.ai_provider import ProviderConfig, TestConnectionResponse
from httpx2 import AsyncClient


class AIAdapter(ABC):
    config: ProviderConfig

    http_client: AsyncClient

    def __init__(self, config: ProviderConfig, client: AsyncClient) -> None:
        self.config = config
        self.http_client = client

    @abstractmethod
    async def test_connection(self) -> TestConnectionResponse:
        pass
