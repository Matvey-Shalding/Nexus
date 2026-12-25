from services.adapter.ai_adapter import AIAdapter
from services.adapter.gemini import Gemini

adapters: dict[str, type[AIAdapter]] = {"gemini": Gemini}


def get_adapter_by_slug(slug: str) -> type[AIAdapter] | None:
    return adapters.get(slug, None)
