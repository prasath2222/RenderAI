from sqlalchemy import Column, DateTime, Numeric, String, BigInteger, JSON
from app.models.base import BaseModel

class DriftAlert(BaseModel):
    __tablename__ = "drift_alerts"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    alert_type = Column(String(50), nullable=False)  # feature, prediction, performance, regime
    metric_name = Column(String(100), nullable=False)
    value = Column(Numeric(18, 8))
    threshold = Column(Numeric(18, 8))
    severity = Column(String(20), nullable=False)  # WARNING, CRITICAL
    message = Column(String(500))
    details = Column(JSON)

    __table_args__ = (
        Index("idx_drift_alerts_timestamp", "timestamp"),
        Index("idx_drift_alerts_type", "alert_type"),
    )