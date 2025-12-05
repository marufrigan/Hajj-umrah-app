"""
Tests for authentication endpoints
"""
import pytest
from fastapi import status


def test_health_check(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["status"] == "healthy"


def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert "message" in response.json()


def test_register_agency(client):
    """Test agency registration"""
    response = client.post(
        "/auth/registerAgency",
        json={
            "name": "New Agency",
            "contact_person": "John Doe",
            "phone": "+1111111111",
            "email": "new@agency.com",
            "password": "password123"
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_register_agency_duplicate_email(client, test_agency):
    """Test agency registration with duplicate email"""
    response = client.post(
        "/auth/registerAgency",
        json={
            "name": "Another Agency",
            "contact_person": "Jane Doe",
            "phone": "+2222222222",
            "email": test_agency.email,  # Duplicate email
            "password": "password123"
        }
    )
    assert response.status_code == status.HTTP_400_BAD_REQUEST


def test_login_success(client, test_agency):
    """Test successful login"""
    response = client.post(
        "/auth/login",
        data={
            "username": test_agency.email,
            "password": "test123"  # Updated to match test_agency fixture
        }
    )
    assert response.status_code == status.HTTP_200_OK
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client, test_agency):
    """Test login with wrong password"""
    response = client.post(
        "/auth/login",
        data={
            "username": test_agency.email,
            "password": "wrongpass"
        }
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED


def test_login_nonexistent_user(client):
    """Test login with non-existent user"""
    response = client.post(
        "/auth/login",
        data={
            "username": "nonexistent@email.com",
            "password": "password123"
        }
    )
    assert response.status_code == status.HTTP_401_UNAUTHORIZED

