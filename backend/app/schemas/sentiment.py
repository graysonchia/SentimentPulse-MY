from datetime import date

from pydantic import BaseModel, ConfigDict


class DailySentiment(BaseModel):
    date: date
    vader_avg: float
    finbert_avg: float
    article_count: int


class CorrelationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    date: date
    symbol: str
    sentiment_avg: float
    sentiment_label: str
    market_close: float
    market_change_pct: float | None
    correlation_score: float | None
