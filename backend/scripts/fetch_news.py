import asyncio

from app.database import AsyncSessionLocal
from app.services.news_fetcher import fetch_and_store_news


async def main() -> None:
    async with AsyncSessionLocal() as db:
        count = await fetch_and_store_news(db)
        print(f"Inserted {count} news articles.")


if __name__ == "__main__":
    asyncio.run(main())
