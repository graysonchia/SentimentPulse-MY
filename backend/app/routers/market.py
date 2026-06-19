from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.market import MarketData
from app.schemas.market import MarketDataOut

router = APIRouter(prefix="/api/market", tags=["market"])
SYMBOL_MAP = {"KLCI": "^KLSE", "MYRUSD": "MYRUSD=X", "^KLSE": "^KLSE", "MYRUSD=X": "MYRUSD=X"}


@router.get("", response_model=list[MarketDataOut])
async def market_history(
    symbol: str = Query("KLCI"),
    db: AsyncSession = Depends(get_db),
) -> list[MarketDataOut]:
    db_symbol = SYMBOL_MAP.get(symbol.upper(), symbol)
    rows = await db.scalars(
        select(MarketData)
        .where(MarketData.symbol == db_symbol)
        .order_by(MarketData.date.desc())
        .limit(90)
    )
    return list(reversed(list(rows)))
