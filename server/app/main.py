from contextlib import asynccontextmanager

import httpx2
from api.routes.ai import ai_router
from api.routes.auth import auth_router
from api.routes.bot import bot_router
from api.routes.settings import settings_router
from api.routes.tasks import tasks_router
from api.routes.telegram import telegram_router
from api.routes.users import users_router
from app.database import engine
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


origins = [
    "http://localhost:3000",
    "http://45.138.25.80:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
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
