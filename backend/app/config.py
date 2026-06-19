import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")


class Settings:
    app_name = "SentimentPulse MY API"
    database_url = os.getenv(
        "DATABASE_URL",
        "postgresql+asyncpg://postgres:postgres@localhost:5432/sentimentpulse",
    )
    secret_key = os.getenv("SECRET_KEY", "change-me")
    newsapi_key = os.getenv("NEWSAPI_KEY", "")


settings = Settings()
