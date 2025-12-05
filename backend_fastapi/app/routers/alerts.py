"""
Alerts router for heat and crowd warnings
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime

from app.database import get_db
from app.models.heat_alert import HeatAlert
from app.models.crowd_zone import CrowdZone
from app.utils.firebase_push import send_push_notification

router = APIRouter()


class HeatAlertResponse(BaseModel):
    id: str
    temperature: float
    heat_index: float
    level: str
    timestamp: datetime
    message: str

    model_config = ConfigDict(from_attributes=True)


class CrowdAlertResponse(BaseModel):
    id: str
    zone_name: str
    density_score: float
    gps_lat: float = None
    gps_lng: float = None
    timestamp: datetime
    message: str

    model_config = ConfigDict(from_attributes=True)


@router.get("/heat", response_model=List[HeatAlertResponse])
async def get_heat_alerts(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get recent heat alerts"""
    alerts = db.query(HeatAlert).order_by(
        HeatAlert.timestamp.desc()
    ).limit(limit).all()
    
    result = []
    for alert in alerts:
        # Generate message based on level and language (default Bangla)
        if alert.level == "danger":
            message = "⚠️ বিপদ! এখন খুবই গরম (৫০°C+). দয়া করে রোদে বের হবেন না।"
        elif alert.level == "level_2":
            message = "⚠️ সতর্কতা: এখন খুব গরম (৪৫°C+). দয়া করে রোদে বের হবেন না।"
        elif alert.level == "level_1":
            message = "⚠️ এখন গরম (৪০°C+). দয়া করে রোদে বের হবেন না।"
        else:
            message = "তাপমাত্রা স্বাভাবিক।"
        
        result.append(HeatAlertResponse(
            id=str(alert.id),
            temperature=alert.temperature,
            heat_index=alert.heat_index,
            level=alert.level,
            timestamp=alert.timestamp,
            message=message
        ))
    
    return result


@router.get("/crowd", response_model=List[CrowdAlertResponse])
async def get_crowd_alerts(
    limit: int = 10,
    db: Session = Depends(get_db)
):
    """Get recent crowd alerts"""
    alerts = db.query(CrowdZone).order_by(
        CrowdZone.timestamp.desc()
    ).limit(limit).all()
    
    result = []
    for alert in alerts:
        if alert.density_score > 0.7:
            message = "⚠️ বিপদ! বর্তমানে এই এলাকায় ভিড় খুব বেশি। দয়া করে অপেক্ষা করুন।"
        elif alert.density_score > 0.5:
            message = "⚠️ সতর্কতা: বর্তমানে এই এলাকায় ভিড় বেশি। দয়া করে অপেক্ষা করুন।"
        else:
            message = "বর্তমানে এই এলাকায় ভিড় স্বাভাবিক।"
        
        result.append(CrowdAlertResponse(
            id=str(alert.id),
            zone_name=alert.zone_name,
            density_score=alert.density_score,
            gps_lat=alert.gps_lat,
            gps_lng=alert.gps_lng,
            timestamp=alert.timestamp,
            message=message
        ))
    
    return result


@router.post("/push")
async def send_alert_push(
    title: str,
    body: str,
    fcm_token: str = None
):
    """Send push notification (for testing or manual alerts)"""
    if fcm_token:
        result = send_push_notification(fcm_token, title, body)
        return {"message": "Push notification sent", "result": result}
    else:
        # Broadcast to all registered devices (implement device token storage)
        return {"message": "Broadcast push notification (implement device token storage)"}

