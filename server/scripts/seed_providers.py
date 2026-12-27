import asyncio
from typing import Any

from app.core.database import SessionLocal, engine
from app.modules.ai.models import AI_Provider
from sqlalchemy.dialects.postgresql import insert

PROVIDERS: list[dict[str, Any]] = [
    {
        "name": "Google Gemini",
        "slug": "gemini",
        "description": "Fast, capable models for everyday assistants, reasoning, and multimodal tasks.",
        "icon_path": "/assets/providers/gemini.svg",
        "default_model": "gemini-4-hydrogen",
        "requires_api_key": True,
        "requires_base_url": False,
        "requires_model_name": False,
    },
    {
        "name": "OpenAI",
        "slug": "openai",
        "description": "General-purpose models with broad tool and ecosystem compatibility.",
        "icon_path": "/assets/providers/openai.svg",
        "default_model": "gpt-6.2-sol",
        "requires_api_key": True,
        "requires_base_url": False,
        "requires_model_name": False,
    },
    {
        "name": "Ollama",
        "slug": "ollama",
        "description": "Run local or self-hosted open models privately on your own endpoint.",
        "icon_path": "/assets/providers/ollama.svg",
        "default_model": None,
        "requires_api_key": False,
        "requires_base_url": True,
        "requires_model_name": True,
    },
]

MUTABLE_COLUMNS = (
    "name",
    "description",
    "icon_path",
    "default_model",
    "requires_api_key",
    "requires_base_url",
    "requires_model_name",
)


async def seed_ai_providers() -> None:
    stmt = insert(AI_Provider).values(PROVIDERS)
    upsert_stmt = stmt.on_conflict_do_update(
        index_elements=[AI_Provider.slug],
        set_={col: stmt.excluded[col] for col in MUTABLE_COLUMNS},
    )

    try:
        async with SessionLocal() as session:
            await session.execute(upsert_stmt)
            await session.commit()
    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(seed_ai_providers())
