"""
Pilgrim model
"""
from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime, timezone
from app.database import Base


class Pilgrim(Base):
    __tablename__ = "pilgrims"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False, unique=True)
    language = Column(String(10), default="bn", nullable=False)  # bn, ar, en, ur
    tent_id = Column(UUID(as_uuid=True), ForeignKey("tents.id"), nullable=True)
    hotel_id = Column(UUID(as_uuid=True), ForeignKey("hotels.id"), nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

    # Relationships
    tent = relationship("Tent", back_populates="pilgrims")
    hotel = relationship("Hotel", back_populates="pilgrims")

