"""
Tests for pilgrim management endpoints
"""
import pytest
from fastapi import status


def test_register_pilgrim(client, test_tent, test_hotel):
    """Test registering a new pilgrim"""
    response = client.post(
        "/pilgrim/register",
        json={
            "name": "Ahmed Ali",
            "phone": "+3333333333",
            "language": "bn",
            "tent_id": str(test_tent.id),
            "hotel_id": str(test_hotel.id)
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["name"] == "Ahmed Ali"
    assert response.json()["phone"] == "+3333333333"


def test_register_pilgrim_duplicate_phone(client, test_pilgrim):
    """Test registering pilgrim with duplicate phone"""
    response = client.post(
        "/pilgrim/register",
        json={
            "name": "Another Pilgrim",
            "phone": test_pilgrim.phone,  # Duplicate phone
            "language": "en"
        }
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_get_pilgrim_by_id(client, test_pilgrim):
    """Test getting pilgrim by ID"""
    response = client.get(f"/pilgrim/{test_pilgrim.id}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["id"] == str(test_pilgrim.id)
    assert response.json()["name"] == test_pilgrim.name


def test_get_pilgrim_by_phone(client, test_pilgrim):
    """Test getting pilgrim by phone"""
    response = client.get(f"/pilgrim/phone/{test_pilgrim.phone}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["phone"] == test_pilgrim.phone


def test_get_pilgrim_not_found(client):
    """Test getting non-existent pilgrim"""
    import uuid
    fake_id = uuid.uuid4()
    response = client.get(f"/pilgrim/{fake_id}")
    assert response.status_code == status.HTTP_404_NOT_FOUND

