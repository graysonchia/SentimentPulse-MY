from datetime import date

from fastapi import APIRouter, Depends
from sqlalchemy import Date, cast, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.article import Article
from app.models.correlation import CorrelationSnapshot
from app.models.market import MarketData
from app.schemas.dashboard import DashboardStats

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


async def latest_market(db: AsyncSession, symbol: str) -> float | None:
    return await db.scalar(
        select(MarketData.close)
        .where(MarketData.symbol == symbol)
        .order_by(MarketData.date.desc())
        .limit(1)
    )


@router.get("/stats", response_model=DashboardStats)
async def dashboard_stats(db: AsyncSession = Depends(get_db)) -> DashboardStats:
    total = await db.scalar(select(func.count(Article.id))) or 0
    sentiment = await db.scalar(
        select(func.avg(Article.finbert_score)).where(
            cast(Article.published_at, Date) == date.today()
        )
    )
    correlation = await db.scalar(
        select(CorrelationSnapshot.correlation_score)
        .where(CorrelationSnapshot.symbol == "^KLSE")
        .order_by(CorrelationSnapshot.date.desc())
        .limit(1)
    )
    value = float(sentiment) if sentiment is not None else None
    label = "positive" if value is not None and value > 0.05 else "negative" if value is not None and value < -0.05 else "neutral"
    return DashboardStats(
        total_articles=total,
        today_sentiment=value,
        today_sentiment_label=label,
        klci_close=await latest_market(db, "^KLSE"),
        myrusd_rate=await latest_market(db, "MYRUSD=X"),
        correlation_coefficient=correlation,
    )
