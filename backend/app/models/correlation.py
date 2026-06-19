from datetime import date

from sqlalchemy import Date, Float, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class CorrelationSnapshot(Base):
    __tablename__ = "correlation_snapshots"
    __table_args__ = (
        UniqueConstraint("date", "symbol", name="uq_correlation_date_symbol"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[date] = mapped_column(Date, index=True)
    symbol: Mapped[str] = mapped_column(String(20), index=True)
    sentiment_avg: Mapped[float] = mapped_column(Float)
    sentiment_label: Mapped[str] = mapped_column(String(20))
    market_close: Mapped[float] = mapped_column(Float)
    market_change_pct: Mapped[float | None] = mapped_column(Float)
    correlation_score: Mapped[float | None] = mapped_column(Float)
