"""
Location and navigation router
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from uuid import UUID

from app.database import get_db
from app.models.pilgrim import Pilgrim
from app.models.tent import Tent
from app.models.hotel import Hotel

router = APIRouter()


class LocationResponse(BaseModel):
    id: UUID
    gps_lat: float
    gps_lng: float
    block: str = None
    tent_number: str = None
    name: str = None
    floor: int = None
    room: str = None

    model_config = ConfigDict(from_attributes=True)


@router.get("/tent/{pilgrim_id}", response_model=LocationResponse)
async def get_tent_location(
    pilgrim_id: UUID,
    db: Session = Depends(get_db)
):
    """Get tent location for a pilgrim"""
    pilgrim = db.query(Pilgrim).filter(Pilgrim.id == pilgrim_id).first()
    if not pilgrim:
        raise HTTPException(
            status_code=404,
            detail="Pilgrim not found"
        )
    
    if not pilgrim.tent_id:
        raise HTTPException(
            status_code=404,
            detail="Pilgrim has no tent assigned"
        )
    
    tent = db.query(Tent).filter(Tent.id == pilgrim.tent_id).first()
    if not tent:
        raise HTTPException(
            status_code=404,
            detail="Tent not found"
        )
    
    return LocationResponse(
        id=tent.id,
        gps_lat=tent.gps_lat,
        gps_lng=tent.gps_lng,
        block=tent.block,
        tent_number=tent.tent_number
    )


@router.get("/hotel/{pilgrim_id}", response_model=LocationResponse)
async def get_hotel_location(
    pilgrim_id: UUID,
    db: Session = Depends(get_db)
):
    """Get hotel location for a pilgrim"""
    pilgrim = db.query(Pilgrim).filter(Pilgrim.id == pilgrim_id).first()
    if not pilgrim:
        raise HTTPException(
            status_code=404,
            detail="Pilgrim not found"
        )
    
    if not pilgrim.hotel_id:
        raise HTTPException(
            status_code=404,
            detail="Pilgrim has no hotel assigned"
        )
    
    hotel = db.query(Hotel).filter(Hotel.id == pilgrim.hotel_id).first()
    if not hotel:
        raise HTTPException(
            status_code=404,
            detail="Hotel not found"
        )
    
    return LocationResponse(
        id=hotel.id,
        gps_lat=hotel.gps_lat,
        gps_lng=hotel.gps_lng,
        name=hotel.name,
        floor=hotel.floor,
        room=hotel.room
    )

