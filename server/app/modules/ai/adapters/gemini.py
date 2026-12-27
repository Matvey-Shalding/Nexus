import logging
import time

from app.core.config import settings
from app.core.error import MissingAPIKey
from app.modules.ai.adapters.ai_adapter import AIAdapter
from app.modules.ai.schemas import (
    ProviderConfig,
    ProviderResponseError,
    TestConnectionResponse,
)
from google.genai import Client, errors, types
from google.genai.client import AsyncClient as GeminiAsyncClient
from httpx2 import AsyncClient, HTTPError, NetworkError, TimeoutException

logger = logging.getLogger(__name__)


class Gemini(AIAdapter):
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
                timeout=self.DEFAULT_TIMEOUT_SECONDS * 1000,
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
            logger.warning("Gemini connection test timed out")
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
