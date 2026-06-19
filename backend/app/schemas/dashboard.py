from pydantic import BaseModel


class DashboardStats(BaseModel):
    total_articles: int
    today_sentiment: float | None
    today_sentiment_label: str
    klci_close: float | None
    myrusd_rate: float | None
    correlation_coefficient: float | None
