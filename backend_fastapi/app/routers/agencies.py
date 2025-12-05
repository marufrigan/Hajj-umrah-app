"""
Agency management router
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from typing import List
from uuid import UUID

from app.database import get_db
from app.models.agency import Agency
from app.models.tent import Tent
from app.models.hotel import Hotel
from app.models.pilgrim import Pilgrim
from app.routers.auth import get_current_agency

router = APIRouter()


class TentCreate(BaseModel):
    block: str
    tent_number: str
    gps_lat: float
    gps_lng: float


class HotelCreate(BaseModel):
    name: str
    gps_lat: float
    gps_lng: float
    floor: int = None
    room: str = None


class TentResponse(BaseModel):
    id: UUID
    block: str
    tent_number: str
    gps_lat: float
    gps_lng: float

    model_config = ConfigDict(from_attributes=True)


class HotelResponse(BaseModel):
    id: UUID
    name: str
    gps_lat: float
    gps_lng: float
    floor: int = None
    room: str = None

    model_config = ConfigDict(from_attributes=True)


class PilgrimResponse(BaseModel):
    id: UUID
    name: str
    phone: str
    language: str
    tent_id: UUID = None
    hotel_id: UUID = None

    model_config = ConfigDict(from_attributes=True)


@router.post("/uploadTent")
async def upload_tent(
    tent_data: TentCreate,
    current_agency: Agency = Depends(get_current_agency),
    db: Session = Depends(get_db)
):
    """Upload tent location"""
    new_tent = Tent(
        block=tent_data.block,
        tent_number=tent_data.tent_number,
        gps_lat=tent_data.gps_lat,
        gps_lng=tent_data.gps_lng,
        agency_id=current_agency.id
    )
    
    db.add(new_tent)
    db.commit()
    db.refresh(new_tent)
    
    return {
        "message": "Tent uploaded successfully",
        "tent_id": str(new_tent.id)
    }


@router.post("/uploadHotel")
async def upload_hotel(
    hotel_data: HotelCreate,
    current_agency: Agency = Depends(get_current_agency),
    db: Session = Depends(get_db)
):
    """Upload hotel location"""
    new_hotel = Hotel(
        name=hotel_data.name,
        gps_lat=hotel_data.gps_lat,
        gps_lng=hotel_data.gps_lng,
        floor=hotel_data.floor,
        room=hotel_data.room,
        agency_id=current_agency.id
    )
    
    db.add(new_hotel)
    db.commit()
    db.refresh(new_hotel)
    
    return {
        "message": "Hotel uploaded successfully",
        "hotel_id": str(new_hotel.id)
    }


@router.get("/pilgrims", response_model=List[PilgrimResponse])
async def get_agency_pilgrims(
    current_agency: Agency = Depends(get_current_agency),
    db: Session = Depends(get_db)
):
    """Get all pilgrims assigned to agency's tents/hotels"""
    # Get all tent and hotel IDs for this agency
    tent_ids = [tent.id for tent in current_agency.tents]
    hotel_ids = [hotel.id for hotel in current_agency.hotels]
    
    # Get pilgrims assigned to these tents or hotels
    pilgrims = db.query(Pilgrim).filter(
        (Pilgrim.tent_id.in_(tent_ids)) | (Pilgrim.hotel_id.in_(hotel_ids))
    ).all()
    
    return pilgrims


@router.get("/tents", response_model=List[TentResponse])
async def get_agency_tents(
    current_agency: Agency = Depends(get_current_agency),
    db: Session = Depends(get_db)
):
    """Get all tents for current agency"""
    return current_agency.tents


@router.get("/hotels", response_model=List[HotelResponse])
async def get_agency_hotels(
    current_agency: Agency = Depends(get_current_agency),
    db: Session = Depends(get_db)
):
    """Get all hotels for current agency"""
    return current_agency.hotels

