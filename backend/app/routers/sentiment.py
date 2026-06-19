from datetime import date, timedelta

from fastapi import APIRouter, Depends
from sqlalchemy import Date, cast, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.article import Article
from app.models.correlation import CorrelationSnapshot
from app.schemas.sentiment import CorrelationOut, DailySentiment

router = APIRouter(prefix="/api/sentiment", tags=["sentiment"])


@router.get("/summary", response_model=list[DailySentiment])
async def sentiment_summary(
    db: AsyncSession = Depends(get_db),
) -> list[DailySentiment]:
    day = cast(Article.published_at, Date).label("date")
    rows = (
        await db.execute(
            select(
                day,
                func.coalesce(func.avg(Article.vader_score), 0).label("vader_avg"),
                func.coalesce(func.avg(Article.finbert_score), 0).label("finbert_avg"),
                func.count(Article.id).label("article_count"),
            )
            .where(Article.published_at >= date.today() - timedelta(days=29))
            .group_by(day)
            .order_by(day)
        )
    ).all()
    return [
        DailySentiment(
            date=row.date,
            vader_avg=float(row.vader_avg),
            finbert_avg=float(row.finbert_avg),
            article_count=row.article_count,
        )
        for row in rows
    ]


@router.get("/correlation", response_model=list[CorrelationOut])
async def correlation_data(
    db: AsyncSession = Depends(get_db),
) -> list[CorrelationOut]:
    rows = await db.scalars(
        select(CorrelationSnapshot)
        .order_by(CorrelationSnapshot.date.desc(), CorrelationSnapshot.symbol)
        .limit(180)
    )
    return list(reversed(list(rows)))
