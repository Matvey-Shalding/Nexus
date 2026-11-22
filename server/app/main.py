from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from api.routes.auth import auth_router
from api.routes.bot import bot_router
from api.routes.tasks import tasks_router
from api.routes.telegram import telegram_router
from api.routes.users import users_router
from app.database import engine

# enable .env configuration

load_dotenv()


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))

    yield

    await engine.dispose()


app = FastAPI(lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "ok"}


origins = [
    "http://localhost:3000",
    "http://45.138.25.80:3000",
    "https://cachyos-x8664.tail80563f.ts.net/auth/login",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # Allows requests from your specific frontend domains
    allow_credentials=True,  # Allows cookies/auth headers to pass through
    allow_methods=["*"],  # Allows all HTTP methods (POST, GET, OPTIONS, PUT, etc.)
    allow_headers=["*"],  # Allows all custom request headers (like Authorization)
)

app.include_router(router=auth_router)
app.include_router(router=users_router)
app.include_router(router=tasks_router)
app.include_router(router=telegram_router)
app.include_router(router=bot_router)
