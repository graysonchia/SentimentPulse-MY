import math
from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.article import Article
from app.schemas.article import PaginatedArticles

router = APIRouter(prefix="/api/articles", tags=["articles"])


@router.get("", response_model=PaginatedArticles)
async def list_articles(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    source: str | None = None,
    label: str | None = Query(None, pattern="^(positive|negative|neutral)$"),
    days: int | None = Query(None, ge=1, le=3650),
    db: AsyncSession = Depends(get_db),
) -> PaginatedArticles:
    filters = []
    if source:
        filters.append(Article.source.ilike(f"%{source}%"))
    if label:
        filters.append(Article.finbert_label == label)
    if days:
        filters.append(
            Article.published_at >= datetime.now(timezone.utc) - timedelta(days=days)
        )

    total = await db.scalar(select(func.count(Article.id)).where(*filters)) or 0
    result = await db.scalars(
        select(Article)
        .where(*filters)
        .order_by(Article.published_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    return PaginatedArticles(
        items=list(result),
        total=total,
        page=page,
        page_size=page_size,
        pages=math.ceil(total / page_size) if total else 0,
    )
