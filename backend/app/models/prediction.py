from sqlalchemy import Column, DateTime, Numeric, String, BigInteger, JSON
from app.models.base import BaseModel

class PredictionLog(BaseModel):
    __tablename__ = "prediction_logs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    model_version = Column(String(20), nullable=False)
    features = Column(JSON)  # snapshot of all features at prediction time
    probabilities = Column(JSON)  # {up, neutral, down}
    confidence = Column(Numeric(6, 5))
    price_at_prediction = Column(Numeric(18, 8))
    actual_outcome = Column(Numeric(18, 8), nullable=True)  # filled later
    resolved_at = Column(DateTime, nullable=True)

    __table_args__ = (
        Index("idx_prediction_logs_timestamp", "timestamp"),
    )