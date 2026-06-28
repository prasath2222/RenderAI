from sqlalchemy import Column, DateTime, Numeric, String, BigInteger, Boolean
from app.models.base import BaseModel

class PaperTrade(BaseModel):
    __tablename__ = "paper_trades"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    entry_time = Column(DateTime, nullable=False, index=True)
    entry_price = Column(Numeric(18, 8), nullable=False)
    exit_time = Column(DateTime, nullable=True)
    exit_price = Column(Numeric(18, 8), nullable=True)
    signal = Column(String(10), nullable=False)  # BUY, SELL
    confidence = Column(Numeric(6, 5), nullable=False)
    pnl_pct = Column(Numeric(8, 4), nullable=True)
    pnl_usd = Column(Numeric(18, 8), nullable=True)
    holding_bars = Column(Integer, nullable=True)
    outcome_win = Column(Boolean, nullable=True)
    notes = Column(String(200))

    __table_args__ = (
        Index("idx_paper_trades_entry_time", "entry_time"),
    )