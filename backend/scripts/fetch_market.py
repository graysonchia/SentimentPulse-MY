import asyncio

from app.database import AsyncSessionLocal
from app.services.market_fetcher import fetch_and_store_market


async def main() -> None:
    async with AsyncSessionLocal() as db:
        count = await fetch_and_store_market(db)
        print(f"Upserted {count} market rows.")


if __name__ == "__main__":
    asyncio.run(main())
