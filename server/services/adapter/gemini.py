import logging
import time

from app.config import settings
from app.error import MissingAPIKey
from app.schemas.ai_provider import (
    ProviderConfig,
    ProviderResponseError,
    TestConnectionResponse,
    provider_error_messages,
)
from google.genai import Client, errors, types
from google.genai.client import AsyncClient as GeminiAsyncClient
from httpx2 import AsyncClient, HTTPError, NetworkError, TimeoutException
from services.adapter.ai_adapter import AIAdapter

logger = logging.getLogger(__name__)


class Gemini(AIAdapter):
    DEFAULT_TIMEOUT_MS = 10_000

    _sdk_client: GeminiAsyncClient

    def __init__(self, config: ProviderConfig, client: AsyncClient) -> None:
        super().__init__(config, client)

        api_key = (config.api_key or "").strip()
        if not api_key:
            raise MissingAPIKey()

        self._sdk_client = Client(
            api_key=api_key,
            http_options=types.HttpOptions(
                httpx_async_client=client,
                timeout=self.DEFAULT_TIMEOUT_MS,
                base_url=settings.GEMINI_BASE_URL,
            ),
        ).aio

    @staticmethod
    def _map_status_code(status_code: int | None) -> ProviderResponseError:
        match status_code:
            case 400 | 401 | 403:
                return ProviderResponseError.INVALID_CREDENTIALS
            case 429:
                return ProviderResponseError.RATE_LIMITED
            case 504:
                return ProviderResponseError.TIMEOUT
            case _:
                return ProviderResponseError.UPSTREAM_ERROR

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

    async def test_connection(self) -> TestConnectionResponse:
        start = time.perf_counter()
        try:
            await self._sdk_client.models.list(
                config=types.ListModelsConfig(page_size=1)
            )
            return TestConnectionResponse(
                is_success=True,
                latency_milliseconds=self._elapsed_ms(start),
            )

        except errors.APIError as exc:
            error = self._map_status_code(exc.code)
            logger.warning(
                "Gemini connection test failed with APIError (code=%s, mapped=%s)",
                exc.code,
                error.value,
            )
            return self._failure_response(start, error)

        except TimeoutException:
            logger.warning(
                "Gemini connection test timed out after %sms", self.DEFAULT_TIMEOUT_MS
            )
            return self._failure_response(start, ProviderResponseError.TIMEOUT)

        except NetworkError as exc:
            logger.warning(
                "Gemini connection test network error: %s: %s",
                type(exc).__name__,
                exc,
                exc_info=True,
            )
            return self._failure_response(
                start, ProviderResponseError.ENDPOINT_UNREACHABLE
            )

        except HTTPError as exc:
            logger.warning("Gemini connection test HTTP error: %s", type(exc).__name__)
            return self._failure_response(start, ProviderResponseError.UPSTREAM_ERROR)
