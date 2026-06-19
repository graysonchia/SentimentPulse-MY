from datetime import date

from pydantic import BaseModel, ConfigDict


class MarketDataOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    date: date
    symbol: str
    close: float
    change_pct: float | None
