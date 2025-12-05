"""
Tent model
"""
from sqlalchemy import Column, String, Float, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime, timezone
from app.database import Base


class Tent(Base):
    __tablename__ = "tents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    block = Column(String(50), nullable=False)
    tent_number = Column(String(50), nullable=False)
    gps_lat = Column(Float, nullable=False)
    gps_lng = Column(Float, nullable=False)
    agency_id = Column(UUID(as_uuid=True), ForeignKey("agencies.id"), nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationships
    agency = relationship("Agency", back_populates="tents")
    pilgrims = relationship("Pilgrim", back_populates="tent")

