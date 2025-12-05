"""
Tests for location and navigation endpoints
"""
import pytest
from fastapi import status


def test_get_tent_location(client, test_pilgrim):
    """Test getting tent location for pilgrim"""
    response = client.get(f"/location/tent/{test_pilgrim.id}")
    assert response.status_code == status.HTTP_200_OK
    assert "gps_lat" in response.json()
    assert "gps_lng" in response.json()
    assert "block" in response.json()
    assert "tent_number" in response.json()


def test_get_tent_location_no_tent(client, db_session):
    """Test getting tent location for pilgrim without tent"""
    from app.models import Pilgrim
    import uuid
    
    # Use unique phone number and ensure it's in the test database session
    unique_phone = f"+444444444{uuid.uuid4().hex[:1]}"
    pilgrim = Pilgrim(
        name="No Tent Pilgrim",
        phone=unique_phone,
        language="en"
    )
    db_session.add(pilgrim)
    db_session.commit()
    db_session.refresh(pilgrim)
    
    response = client.get(f"/location/tent/{pilgrim.id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_get_hotel_location(client, test_pilgrim):
    """Test getting hotel location for pilgrim"""
    response = client.get(f"/location/hotel/{test_pilgrim.id}")
    assert response.status_code == status.HTTP_200_OK
    assert "gps_lat" in response.json()
    assert "gps_lng" in response.json()
    assert "name" in response.json()


def test_get_hotel_location_no_hotel(client, db_session):
    """Test getting hotel location for pilgrim without hotel"""
    from app.models import Pilgrim
    import uuid
    
    # Use unique phone number and ensure it's in the test database session
    unique_phone = f"+555555555{uuid.uuid4().hex[:1]}"
    pilgrim = Pilgrim(
        name="No Hotel Pilgrim",
        phone=unique_phone,
        language="en"
    )
    db_session.add(pilgrim)
    db_session.commit()
    db_session.refresh(pilgrim)
    
    response = client.get(f"/location/hotel/{pilgrim.id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND

