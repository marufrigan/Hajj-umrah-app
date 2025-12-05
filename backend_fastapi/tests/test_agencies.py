"""
Tests for agency management endpoints
"""
import pytest
from fastapi import status


def test_upload_tent(client, auth_token):
    """Test uploading a tent"""
    response = client.post(
        "/agency/uploadTent",
        json={
            "block": "B",
            "tent_number": "202",
            "gps_lat": 21.4225,
            "gps_lng": 39.8261
        },
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == status.HTTP_200_OK
    assert "tent_id" in response.json()


def test_upload_tent_unauthorized(client):
    """Test uploading tent without authentication"""
    response = client.post(
        "/agency/uploadTent",
        json={
            "block": "B",
            "tent_number": "202",
            "gps_lat": 21.4225,
            "gps_lng": 39.8261
        }
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_upload_hotel(client, auth_token):
    """Test uploading a hotel"""
    response = client.post(
        "/agency/uploadHotel",
        json={
            "name": "Grand Hotel",
            "gps_lat": 21.4225,
            "gps_lng": 39.8262,
            "floor": 10,
            "room": "1001"
        },
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == status.HTTP_200_OK
    assert "hotel_id" in response.json()


def test_get_agency_tents(client, auth_token, test_tent):
    """Test getting agency tents"""
    response = client.get(
        "/agency/tents",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_agency_hotels(client, auth_token, test_hotel):
    """Test getting agency hotels"""
    response = client.get(
        "/agency/hotels",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0


def test_get_agency_pilgrims(client, auth_token, test_pilgrim):
    """Test getting agency pilgrims"""
    response = client.get(
        "/agency/pilgrims",
        headers={"Authorization": f"Bearer {auth_token}"}
    )
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.json(), list)

