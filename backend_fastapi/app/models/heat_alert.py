"""
Heat Alert model
"""
from sqlalchemy import Column, String, Float, DateTime
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime, timezone
from app.database import Base


class HeatAlert(Base):
    __tablename__ = "heat_alerts"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    temperature = Column(Float, nullable=False)
    heat_index = Column(Float, nullable=False)
    level = Column(String(20), nullable=False)  # level_1, level_2, danger
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

