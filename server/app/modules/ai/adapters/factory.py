from app.modules.ai.adapters.ai_adapter import AIAdapter
from app.modules.ai.adapters.gemini import Gemini
from app.modules.ai.adapters.ollama import Ollama

adapters: dict[str, type[AIAdapter]] = {"gemini": Gemini, "ollama": Ollama}


def get_adapter_by_slug(slug: str) -> type[AIAdapter] | None:
    return adapters.get(slug, None)
