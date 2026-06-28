from sqlalchemy import Column, DateTime, String, BigInteger, JSON, Integer, Boolean
from app.models.base import BaseModel

class ModelVersion(BaseModel):
    __tablename__ = "model_versions"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    version = Column(String(20), nullable=False, unique=True, index=True)
    trained_at = Column(DateTime, nullable=False)
    is_production = Column(Boolean, default=False)
    metrics = Column(JSON)  # {auc, f1, accuracy, etc.}
    feature_count = Column(Integer)
    data_rows = Column(Integer)
    data_start = Column(DateTime)
    data_end = Column(DateTime)
    notes = Column(String(500))

    __table_args__ = (
        Index("idx_model_versions_is_production", "is_production"),
    )