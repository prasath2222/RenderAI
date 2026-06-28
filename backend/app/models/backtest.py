from sqlalchemy import Column, DateTime, Numeric, String, BigInteger, JSON, Integer
from app.models.base import BaseModel

class BacktestRun(BaseModel):
    __tablename__ = "backtest_runs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    run_time = Column(DateTime, nullable=False, index=True)
    pipeline_version = Column(String(20), nullable=False)
    model_name = Column(String(50), nullable=False)
    horizon = Column(String(10), nullable=False)
    regime = Column(String(30))
    n_trades = Column(Integer)
    win_rate = Column(Numeric(6, 4))
    profit_factor = Column(Numeric(8, 4))
    sharpe_ratio = Column(Numeric(8, 4))
    sortino_ratio = Column(Numeric(8, 4))
    calmar_ratio = Column(Numeric(8, 4))
    max_drawdown = Column(Numeric(8, 4))
    cagr = Column(Numeric(8, 4))
    avg_pnl_pct = Column(Numeric(8, 4))
    avg_hold_bars = Column(Numeric(8, 2))
    brier_score = Column(Numeric(8, 6))
    balanced_acc = Column(Numeric(6, 4))
    f1_score = Column(Numeric(6, 4))
    ece = Column(Numeric(6, 4))
    params_json = Column(JSON)
    notes = Column(String(500))

    __table_args__ = (
        Index("idx_backtest_runs_time", "run_time"),
        Index("idx_backtest_runs_model", "model_name"),
    )