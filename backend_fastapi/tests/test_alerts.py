"""
Tests for alerts endpoints
"""
import pytest
from fastapi import status
from datetime import datetime
from app.models import HeatAlert, CrowdZone
from app.database import SessionLocal


def test_get_heat_alerts(client, db_session):
    """Test getting heat alerts"""
    # Create a test heat alert
    alert = HeatAlert(
        temperature=45.0,
        heat_index=50.0,
        level="danger"
    )
    db_session.add(alert)
    db_session.commit()
    
    response = client.get("/alerts/heat")
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    if len(response.json()) > 0:
        assert "temperature" in response.json()[0]
        assert "heat_index" in response.json()[0]
        assert "level" in response.json()[0]
        assert "message" in response.json()[0]


def test_get_crowd_alerts(client, db_session):
    """Test getting crowd alerts"""
    # Create a test crowd zone
    zone = CrowdZone(
        zone_name="Jamarat",
        density_score=0.75,
        gps_lat=21.4225,
        gps_lng=39.8261
    )
    db_session.add(zone)
    db_session.commit()
    
    response = client.get("/alerts/crowd")
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    if len(response.json()) > 0:
        assert "zone_name" in response.json()[0]
        assert "density_score" in response.json()[0]
        assert "message" in response.json()[0]


def test_get_heat_alerts_limit(client, db_session):
    """Test getting heat alerts with limit"""
    # Create multiple alerts
    for i in range(15):
        alert = HeatAlert(
            temperature=40.0 + i,
            heat_index=45.0 + i,
            level="level_1"
        )
        db_session.add(alert)
    db_session.commit()
    
    response = client.get("/alerts/heat?limit=5")
    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) <= 5

