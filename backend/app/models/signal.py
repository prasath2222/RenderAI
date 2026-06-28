from sqlalchemy import Column, DateTime, Numeric, String, BigInteger, JSON, Boolean, SmallInteger
from app.models.base import BaseModel

class Signal(BaseModel):
    __tablename__ = "signals"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    bar_time = Column(DateTime, nullable=False, index=True)
    signal_time = Column(DateTime, nullable=False, index=True)
    horizon = Column(String(10), nullable=False)
    model_name = Column(String(50), nullable=False)
    model_version = Column(String(20), nullable=False)
    regime = Column(String(30))
    signal = Column(String(10), nullable=False)  # BUY, SELL, HOLD
    prob_up = Column(Numeric(6, 5), nullable=False)
    prob_neutral = Column(Numeric(6, 5), nullable=False)
    prob_down = Column(Numeric(6, 5), nullable=False)
    threshold_used = Column(Numeric(4, 3), nullable=False, default=0.60)
    price_usd = Column(Numeric(18, 8))
    price_inr = Column(Numeric(18, 4))
    outcome_price_usd = Column(Numeric(18, 8), nullable=True)
    outcome_time = Column(DateTime, nullable=True)
    outcome_pnl_pct = Column(Numeric(8, 4), nullable=True)
    outcome_win = Column(Boolean, nullable=True)
    top_features = Column(JSON)
    feature_count = Column(SmallInteger)
    data_rows_used = Column(Integer)

    __table_args__ = (
        Index("idx_signals_horizon_time", "horizon", "signal_time"),
        Index("idx_signals_model", "model_name", "signal_time"),
    )