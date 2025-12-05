"""
Pilgrim management router
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from uuid import UUID
from datetime import datetime

from app.database import get_db
from app.models.pilgrim import Pilgrim
from app.models.tent import Tent
from app.models.hotel import Hotel

router = APIRouter()


class PilgrimRegister(BaseModel):
    name: str
    phone: str
    language: str = "bn"  # bn, ar, en, ur
    tent_id: UUID = None
    hotel_id: UUID = None


class PilgrimResponse(BaseModel):
    id: UUID
    name: str
    phone: str
    language: str
    tent_id: UUID = None
    hotel_id: UUID = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


@router.post("/register", response_model=PilgrimResponse)
async def register_pilgrim(
    pilgrim_data: PilgrimRegister,
    db: Session = Depends(get_db)
):
    """Register a new pilgrim"""
    # Check if phone already exists
    existing = db.query(Pilgrim).filter(Pilgrim.phone == pilgrim_data.phone).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Phone number already registered"
        )
    
    # Validate tent_id if provided
    if pilgrim_data.tent_id:
        tent = db.query(Tent).filter(Tent.id == pilgrim_data.tent_id).first()
        if not tent:
            raise HTTPException(
                status_code=404,
                detail="Tent not found"
            )
    
    # Validate hotel_id if provided
    if pilgrim_data.hotel_id:
        hotel = db.query(Hotel).filter(Hotel.id == pilgrim_data.hotel_id).first()
        if not hotel:
            raise HTTPException(
                status_code=404,
                detail="Hotel not found"
            )
    
    new_pilgrim = Pilgrim(
        name=pilgrim_data.name,
        phone=pilgrim_data.phone,
        language=pilgrim_data.language,
        tent_id=pilgrim_data.tent_id,
        hotel_id=pilgrim_data.hotel_id
    )
    
    db.add(new_pilgrim)
    db.commit()
    db.refresh(new_pilgrim)
    
    return PilgrimResponse(
        id=new_pilgrim.id,
        name=new_pilgrim.name,
        phone=new_pilgrim.phone,
        language=new_pilgrim.language,
        tent_id=new_pilgrim.tent_id,
        hotel_id=new_pilgrim.hotel_id,
        created_at=new_pilgrim.created_at
    )


@router.get("/{pilgrim_id}", response_model=PilgrimResponse)
async def get_pilgrim(
    pilgrim_id: UUID,
    db: Session = Depends(get_db)
):
    """Get pilgrim by ID"""
    pilgrim = db.query(Pilgrim).filter(Pilgrim.id == pilgrim_id).first()
    if not pilgrim:
        raise HTTPException(
            status_code=404,
            detail="Pilgrim not found"
        )
    return PilgrimResponse(
        id=pilgrim.id,
        name=pilgrim.name,
        phone=pilgrim.phone,
        language=pilgrim.language,
        tent_id=pilgrim.tent_id,
        hotel_id=pilgrim.hotel_id,
        created_at=pilgrim.created_at
    )


@router.get("/phone/{phone}", response_model=PilgrimResponse)
async def get_pilgrim_by_phone(
    phone: str,
    db: Session = Depends(get_db)
):
    """Get pilgrim by phone number"""
    pilgrim = db.query(Pilgrim).filter(Pilgrim.phone == phone).first()
    if not pilgrim:
        raise HTTPException(
            status_code=404,
            detail="Pilgrim not found"
        )
    return PilgrimResponse(
        id=pilgrim.id,
        name=pilgrim.name,
        phone=pilgrim.phone,
        language=pilgrim.language,
        tent_id=pilgrim.tent_id,
        hotel_id=pilgrim.hotel_id,
        created_at=pilgrim.created_at
    )

