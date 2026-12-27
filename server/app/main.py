from contextlib import asynccontextmanager

import httpx2
from app.core.config import settings
from app.core.database import engine
from app.modules.ai.router import ai_router
from app.modules.auth.router import auth_router
from app.modules.bot.router import bot_router
from app.modules.settings.router import settings_router
from app.modules.tasks.router import tasks_router
from app.modules.telegram.router import telegram_router
from app.modules.users.router import users_router
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

# enable .env configuration

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))

    async with httpx2.AsyncClient(timeout=10) as client:
        app.state.http_client = client
        yield

    await engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "ok"}


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router=auth_router)
app.include_router(router=users_router)
app.include_router(router=tasks_router)
app.include_router(router=telegram_router)
app.include_router(router=bot_router)
app.include_router(router=ai_router)
app.include_router(router=settings_router)
