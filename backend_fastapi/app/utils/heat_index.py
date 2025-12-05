"""
Heat index calculation and alert system
"""
import httpx
import os
from datetime import datetime
from sqlalchemy.orm import Session
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger

from app.database import SessionLocal
from app.models.heat_alert import HeatAlert
from app.utils.firebase_push import send_broadcast_push

# OpenWeatherMap API (use environment variable)
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "your-api-key-here")
MECCA_LAT = 21.3891
MECCA_LNG = 39.8579


def calculate_heat_index(temperature_c: float, humidity: float) -> float:
    """
    Calculate heat index in Celsius
    Formula: HI = c1 + c2*T + c3*H + c4*T*H + c5*T^2 + c6*H^2 + c7*T^2*H + c8*T*H^2 + c9*T^2*H^2
    """
    T = temperature_c
    H = humidity
    
    # Coefficients for Celsius
    c1 = -8.78469475556
    c2 = 1.61139411
    c3 = 2.33854883889
    c4 = -0.14611605
    c5 = -0.012308094
    c6 = -0.0164248277778
    c7 = 0.002211732
    c8 = 0.00072546
    c9 = -0.000003582
    
    HI = (c1 + c2*T + c3*H + c4*T*H + c5*T*T + 
          c6*H*H + c7*T*T*H + c8*T*H*H + c9*T*T*H*H)
    
    return round(HI, 2)


def get_weather_data() -> dict:
    """Fetch weather data from OpenWeatherMap API"""
    # Skip if API key is not set or is placeholder
    if not OPENWEATHER_API_KEY or OPENWEATHER_API_KEY == "your-api-key-here":
        # Return mock data if API key is not configured
        return {
            "main": {"temp": 35.0, "humidity": 50.0},
            "weather": [{"main": "Clear"}]
        }
    
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather"
        params = {
            "lat": MECCA_LAT,
            "lon": MECCA_LNG,
            "appid": OPENWEATHER_API_KEY,
            "units": "metric"
        }
        
        with httpx.Client() as client:
            response = client.get(url, params=params, timeout=5)  # Reduced timeout
            response.raise_for_status()
            return response.json()
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        return None


def check_heat_alert():
    """Check heat conditions and create alerts"""
    weather_data = get_weather_data()
    
    if not weather_data:
        print("Failed to fetch weather data")
        return
    
    try:
        temperature = weather_data["main"]["temp"]
        humidity = weather_data["main"]["humidity"]
        
        heat_index = calculate_heat_index(temperature, humidity)
        
        # Determine alert level
        if heat_index >= 50:
            level = "danger"
            message_bn = "⚠️ বিপদ! এখন খুবই গরম (৫০°C+). দয়া করে রোদে বের হবেন না।"
        elif heat_index >= 45:
            level = "level_2"
            message_bn = "⚠️ সতর্কতা: এখন খুব গরম (৪৫°C+). দয়া করে রোদে বের হবেন না।"
        elif heat_index >= 40:
            level = "level_1"
            message_bn = "⚠️ এখন গরম (৪০°C+). দয়া করে রোদে বের হবেন না।"
        else:
            level = "normal"
            return  # No alert needed
        
        # Save to database
        db = SessionLocal()
        try:
            alert = HeatAlert(
                temperature=temperature,
                heat_index=heat_index,
                level=level
            )
            db.add(alert)
            db.commit()
            
            # Send push notification if level is danger or level_2
            if level in ["danger", "level_2"]:
                send_broadcast_push(
                    title="তাপমাত্রা সতর্কতা",
                    body=message_bn
                )
            
            print(f"Heat alert created: {level} - HI: {heat_index}°C")
        finally:
            db.close()
            
    except Exception as e:
        print(f"Error processing heat alert: {e}")


def start_heat_alert_scheduler():
    """Start the heat alert scheduler"""
    scheduler = BackgroundScheduler()
    scheduler.add_job(
        check_heat_alert,
        trigger=IntervalTrigger(minutes=10),
        id='heat_alert_job',
        name='Check heat conditions every 10 minutes',
        replace_existing=True
    )
    scheduler.start()
    print("Heat alert scheduler started (runs every 10 minutes)")

