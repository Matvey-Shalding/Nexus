import logging
import time
from json import JSONDecodeError

from app.core.error import MissingBaseURL, MissingModel
from app.modules.ai.adapters.ai_adapter import AIAdapter
from app.modules.ai.schemas import (
    ProviderConfig,
    ProviderResponseError,
    TestConnectionResponse,
)
from httpx2 import AsyncClient, HTTPError, NetworkError, Response, TimeoutException

logger = logging.getLogger(__name__)


class Ollama(AIAdapter):
    _model: str
    _base_url: str

    def __init__(self, config: ProviderConfig, client: AsyncClient) -> None:
        super().__init__(config, client)

        base_url = (config.base_url or "").strip().rstrip("/")
        if not base_url:
            raise MissingBaseURL()

        model = (config.model or "").strip()
        if not model:
            raise MissingModel()

        self._base_url = base_url
        self._model = model

    @staticmethod
    def _normalize_model_name(name: str) -> str:
        tail = name.rsplit("/", 1)[-1]
        return name if ":" in tail else f"{name}:latest"

    @staticmethod
    def _map_status_code(status_code: int | None) -> ProviderResponseError:
        match status_code:
            case 401 | 403:
                return ProviderResponseError.INVALID_CREDENTIALS
            case 402 | 429:
                return ProviderResponseError.RATE_LIMITED
            case 404:
                return ProviderResponseError.ENDPOINT_UNREACHABLE
            case 408 | 504:
                return ProviderResponseError.TIMEOUT
            case _:
                return ProviderResponseError.UPSTREAM_ERROR

    def _validate_tags_response(
        self, response: Response
    ) -> ProviderResponseError | None:
        try:
            body = response.json()
        except JSONDecodeError:
            logger.warning("Ollama connection test returned non-JSON payload")
            return ProviderResponseError.ENDPOINT_UNREACHABLE

        if not isinstance(body, dict):
            logger.warning("Ollama connection test returned unexpected JSON root type")
            return ProviderResponseError.ENDPOINT_UNREACHABLE

        models = body.get("models")
        if not isinstance(models, list):
            logger.warning(
                "Ollama connection test response is missing a valid 'models' list"
            )
            return ProviderResponseError.ENDPOINT_UNREACHABLE

        expected_model = self._normalize_model_name(self._model)
        for entry in models:
            if not isinstance(entry, dict):
                continue
            name = entry.get("name")
            if (
                isinstance(name, str)
                and self._normalize_model_name(name) == expected_model
            ):
                return None

        logger.warning(
            "Ollama endpoint is reachable, but configured model '%s' was not found",
            self._model,
        )
        return ProviderResponseError.ENDPOINT_UNREACHABLE

    async def test_connection(self) -> TestConnectionResponse:
        start = time.perf_counter()

        try:
            res = await self.http_client.get(
                f"{self._base_url}/api/tags",
                timeout=self.DEFAULT_TIMEOUT_SECONDS,
            )

            if res.status_code != 200:
                error = self._map_status_code(res.status_code)
                logger.warning(
                    "Ollama connection test failed with status %s (mapped=%s)",
                    res.status_code,
                    error.value,
                )
                return self._failure_response(start, error)

            validation_error = self._validate_tags_response(res)
            if validation_error is not None:
                return self._failure_response(start, validation_error)

            return TestConnectionResponse(
                is_success=True,
                latency_milliseconds=self._elapsed_ms(start),
            )

        except TimeoutException:
            logger.warning(
                "Ollama connection test timed out after %ss",
                self.DEFAULT_TIMEOUT_SECONDS,
            )
            return self._failure_response(start, ProviderResponseError.TIMEOUT)

        except NetworkError as exc:
            logger.warning(
                "Ollama connection test network error: %s: %s",
                type(exc).__name__,
                exc,
            )
            return self._failure_response(
                start, ProviderResponseError.ENDPOINT_UNREACHABLE
            )

        except HTTPError as exc:
            logger.warning("Ollama connection test HTTP error: %s", type(exc).__name__)
            return self._failure_response(start, ProviderResponseError.UPSTREAM_ERROR)
