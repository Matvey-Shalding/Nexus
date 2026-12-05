import os

from dotenv import load_dotenv


class Config:
    load_dotenv()

    BOT_API_TOKEN = str(os.getenv("BOT_API_TOKEN"))

    BOT_ID = str(os.getenv("BOT_ID"))

    API_URL = str(os.getenv("API_URL"))

    FRONTEND_URL = (os.getenv("FRONTEND_URL") or "http://localhost:3000").rstrip("/")

    TASKS_PER_PAGE = 5


config = Config()
