import asyncio

from app.database import AsyncSessionLocal
from app.services.correlation_calculator import calculate_correlations


async def main() -> None:
    async with AsyncSessionLocal() as db:
        count = await calculate_correlations(db)
        print(f"Upserted {count} correlation snapshots.")


if __name__ == "__main__":
    asyncio.run(main())
