import time
from abc import ABC, abstractmethod

from app.schemas.ai_provider import (
    ProviderConfig,
    ProviderResponseError,
    TestConnectionResponse,
    provider_error_messages,
)
from httpx2 import AsyncClient


class AIAdapter(ABC):
    config: ProviderConfig

    http_client: AsyncClient

    DEFAULT_TIMEOUT_SECONDS = 10

    def __init__(self, config: ProviderConfig, client: AsyncClient) -> None:
        self.config = config
        self.http_client = client

    @abstractmethod
    async def test_connection(self) -> TestConnectionResponse:
        pass

    @staticmethod
    def _elapsed_ms(start: float) -> int:
        return round((time.perf_counter() - start) * 1000)

    def _failure_response(
        self, start: float, error: ProviderResponseError
    ) -> TestConnectionResponse:
        return TestConnectionResponse(
            is_success=False,
            latency_milliseconds=self._elapsed_ms(start),
            error=error,
            error_message=provider_error_messages[error],
        )
