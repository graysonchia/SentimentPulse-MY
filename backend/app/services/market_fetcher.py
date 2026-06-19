import asyncio
from datetime import date

import yfinance as yf
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.market import MarketData

SYMBOLS = ("^KLSE", "MYRUSD=X")


def _download(symbol: str):
    frame = yf.download(symbol, period="2y", interval="1d", auto_adjust=False, progress=False)
    if frame.empty:
        return []
    close = frame["Close"]
    if getattr(close, "ndim", 1) > 1:
        close = close.iloc[:, 0]
    change = close.pct_change() * 100
    return [
        {
            "symbol": symbol,
            "date": index.date() if hasattr(index, "date") else date.fromisoformat(str(index)),
            "close": float(value),
            "change_pct": None if change.loc[index] != change.loc[index] else float(change.loc[index]),
        }
        for index, value in close.dropna().items()
    ]


async def fetch_and_store_market(db: AsyncSession) -> int:
    batches = await asyncio.gather(*(asyncio.to_thread(_download, symbol) for symbol in SYMBOLS))
    rows = [row for batch in batches for row in batch]
    if rows:
        statement = insert(MarketData).values(rows)
        statement = statement.on_conflict_do_update(
            constraint="uq_market_symbol_date",
            set_={"close": statement.excluded.close, "change_pct": statement.excluded.change_pct},
        )
        await db.execute(statement)
        await db.commit()
    return len(rows)
