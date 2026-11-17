import os

from dotenv import load_dotenv


class Config:
    load_dotenv()

    BOT_API_TOKEN = str(os.getenv("BOT_API_TOKEN"))

    BOT_ID = str(os.getenv("BOT_ID"))

    API_URL = str(os.getenv("API_URL"))

    BASE_URL = str(os.getenv("BASE_URL"))


config = Config()
