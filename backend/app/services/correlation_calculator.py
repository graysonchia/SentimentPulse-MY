from datetime import date

import numpy as np
from sqlalchemy import Date, cast, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.article import Article
from app.models.correlation import CorrelationSnapshot
from app.models.market import MarketData


def sentiment_label(value: float) -> str:
    return "positive" if value > 0.05 else "negative" if value < -0.05 else "neutral"


async def calculate_correlations(db: AsyncSession) -> int:
    sentiment_rows = (
        await db.execute(
            select(
                cast(Article.published_at, Date).label("date"),
                func.avg(Article.finbert_score).label("sentiment_avg"),
            )
            .where(Article.finbert_score.is_not(None))
            .group_by(cast(Article.published_at, Date))
            .order_by(cast(Article.published_at, Date))
        )
    ).all()
    sentiments = {row.date: float(row.sentiment_avg) for row in sentiment_rows}
    output = []
    for symbol in ("^KLSE", "MYRUSD=X"):
        market = list(
            await db.scalars(
                select(MarketData)
                .where(MarketData.symbol == symbol)
                .order_by(MarketData.date)
            )
        )
        pairs = [
            (sentiments.get(market[i - 1].date), market[i].change_pct)
            for i in range(1, len(market))
            if sentiments.get(market[i - 1].date) is not None
            and market[i].change_pct is not None
        ]
        coefficient = float(np.corrcoef(np.array(pairs).T)[0, 1]) if len(pairs) >= 2 else None
        for i in range(1, len(market)):
            previous_sentiment = sentiments.get(market[i - 1].date)
            if previous_sentiment is None:
                continue
            output.append(
                {
                    "date": market[i].date,
                    "symbol": symbol,
                    "sentiment_avg": previous_sentiment,
                    "sentiment_label": sentiment_label(previous_sentiment),
                    "market_close": market[i].close,
                    "market_change_pct": market[i].change_pct,
                    "correlation_score": coefficient,
                }
            )
    if output:
        statement = insert(CorrelationSnapshot).values(output)
        statement = statement.on_conflict_do_update(
            constraint="uq_correlation_date_symbol",
            set_={
                "sentiment_avg": statement.excluded.sentiment_avg,
                "sentiment_label": statement.excluded.sentiment_label,
                "market_close": statement.excluded.market_close,
                "market_change_pct": statement.excluded.market_change_pct,
                "correlation_score": statement.excluded.correlation_score,
            },
        )
        await db.execute(statement)
        await db.commit()
    return len(output)
