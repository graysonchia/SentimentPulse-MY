from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ArticleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    source: str
    url: str
    published_at: datetime
    content: str
    vader_score: float | None
    vader_label: str | None
    finbert_score: float | None
    finbert_label: str | None


class PaginatedArticles(BaseModel):
    items: list[ArticleOut]
    total: int
    page: int
    page_size: int
    pages: int
