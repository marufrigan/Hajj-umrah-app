"""
Crowd prediction and alert system
"""
from datetime import datetime, time, timezone
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.cron import CronTrigger
import numpy as np

from app.database import SessionLocal
from app.models.crowd_zone import CrowdZone
from app.utils.firebase_push import send_broadcast_push

# Fixed crowd zones with known high-density areas
CROWD_ZONES = {
    "Jamarat": {"lat": 21.4225, "lng": 39.8261, "base_density": 0.3},
    "Tawaf": {"lat": 21.4225, "lng": 39.8262, "base_density": 0.4},
    "Safa_Marwa": {"lat": 21.4226, "lng": 39.8263, "base_density": 0.35},
    "Arafat": {"lat": 21.3522, "lng": 39.9842, "base_density": 0.2}
}

# Peak times (in Mecca time, UTC+3)
PEAK_HOURS = [
    (8, 10),   # Morning peak
    (12, 14),  # Noon peak
    (17, 19),  # Evening peak
    (22, 24),  # Night peak
]


def is_peak_time(current_time: datetime) -> bool:
    """Check if current time is in peak hours"""
    hour = current_time.hour
    for start, end in PEAK_HOURS:
        if start <= hour < end:
            return True
    return False


def calculate_crowd_density(zone_name: str, current_time: datetime, user_count: int = 0) -> float:
    """
    Calculate crowd density score (0.0 to 1.0)
    Combines time-based prediction and user density
    """
    if zone_name not in CROWD_ZONES:
        return 0.0
    
    base_density = CROWD_ZONES[zone_name]["base_density"]
    
    # Time-based multiplier
    if is_peak_time(current_time):
        time_multiplier = 1.5
    else:
        time_multiplier = 0.8
    
    # User density component (if we had GPS data from users)
    # For now, simulate based on time
    user_density = min(user_count / 1000.0, 0.5) if user_count > 0 else 0.0
    
    # Combine factors
    density = base_density * time_multiplier + user_density
    
    # Add some randomness to simulate real conditions
    noise = np.random.normal(0, 0.1)
    density = max(0.0, min(1.0, density + noise))
    
    return round(density, 2)


def check_crowd_alerts():
    """Check crowd conditions and create alerts"""
    current_time = datetime.now(timezone.utc)
    db = SessionLocal()
    
    try:
        for zone_name, zone_data in CROWD_ZONES.items():
            # Calculate density (in production, get actual user GPS data)
            density = calculate_crowd_density(zone_name, current_time)
            
            # Only create alert if density is high
            if density > 0.5:
                alert = CrowdZone(
                    zone_name=zone_name,
                    density_score=density,
                    gps_lat=zone_data["lat"],
                    gps_lng=zone_data["lng"]
                )
                db.add(alert)
                
                # Send push notification if density is very high
                if density > 0.7:
                    message_bn = f"⚠️ বিপদ! {zone_name} এলাকায় বর্তমানে ভিড় খুব বেশি। দয়া করে অপেক্ষা করুন।"
                    send_broadcast_push(
                        title="ভিড় সতর্কতা",
                        body=message_bn
                    )
                elif density > 0.5:
                    message_bn = f"⚠️ সতর্কতা: {zone_name} এলাকায় বর্তমানে ভিড় বেশি। দয়া করে অপেক্ষা করুন।"
                    send_broadcast_push(
                        title="ভিড় সতর্কতা",
                        body=message_bn
                    )
        
        db.commit()
        print(f"Crowd alerts checked at {current_time}")
    except Exception as e:
        db.rollback()
        print(f"Error processing crowd alerts: {e}")
    finally:
        db.close()


def start_crowd_alert_scheduler():
    """Start the crowd alert scheduler"""
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        check_crowd_alerts,
        trigger=IntervalTrigger(minutes=15),
        id='crowd_alert_job',
        name='Check crowd conditions every 15 minutes',
        replace_existing=True
    )
    scheduler.start()
    print("Crowd alert scheduler started (runs every 15 minutes)")

