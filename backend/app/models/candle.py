from sqlalchemy import Column, DateTime, Numeric, String, BigInteger
from app.models.base import BaseModel

class Candle(BaseModel):
    __tablename__ = "candles"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    time = Column(DateTime, nullable=False, index=True)
    symbol = Column(String(20), nullable=False, index=True)
    timeframe = Column(String(10), nullable=False, default="4H")
    open = Column(Numeric(18, 8), nullable=False)
    high = Column(Numeric(18, 8), nullable=False)
    low = Column(Numeric(18, 8), nullable=False)
    close = Column(Numeric(18, 8), nullable=False)
    volume = Column(Numeric(24, 8), nullable=False)
    source = Column(String(20), nullable=False, default="okx")

    # Composite index for fast queries
    __table_args__ = (
        Index("idx_candles_symbol_time", "symbol", "time", unique=True),
    )