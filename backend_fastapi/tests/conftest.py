"""
Pytest configuration and fixtures
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import Agency, Pilgrim, Tent, Hotel


# Test database URL (use in-memory SQLite for testing)
TEST_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="function")
def db_session():
    """Create a fresh database for each test"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def client(db_session):
    """Create a test client"""
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def test_agency(db_session):
    """Create a test agency"""
    import bcrypt
    # Use bcrypt directly to avoid passlib compatibility issues
    password = b"test123"
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password, salt).decode('utf-8')
    
    agency = Agency(
        name="Test Agency",
        contact_person="Test Contact",
        phone="+1234567890",
        email="test@agency.com",
        password_hash=password_hash
    )
    db_session.add(agency)
    db_session.commit()
    db_session.refresh(agency)
    return agency


@pytest.fixture
def test_tent(db_session, test_agency):
    """Create a test tent"""
    tent = Tent(
        block="A",
        tent_number="101",
        gps_lat=21.4225,
        gps_lng=39.8261,
        agency_id=test_agency.id
    )
    db_session.add(tent)
    db_session.commit()
    db_session.refresh(tent)
    return tent


@pytest.fixture
def test_hotel(db_session, test_agency):
    """Create a test hotel"""
    hotel = Hotel(
        name="Test Hotel",
        gps_lat=21.4225,
        gps_lng=39.8262,
        floor=5,
        room="501",
        agency_id=test_agency.id
    )
    db_session.add(hotel)
    db_session.commit()
    db_session.refresh(hotel)
    return hotel


@pytest.fixture
def test_pilgrim(db_session, test_tent, test_hotel):
    """Create a test pilgrim"""
    pilgrim = Pilgrim(
        name="Test Pilgrim",
        phone="+9876543210",
        language="bn",
        tent_id=test_tent.id,
        hotel_id=test_hotel.id
    )
    db_session.add(pilgrim)
    db_session.commit()
    db_session.refresh(pilgrim)
    return pilgrim


@pytest.fixture
def auth_token(client, test_agency):
    """Get authentication token"""
    response = client.post(
        "/auth/login",
        data={
            "username": test_agency.email,
            "password": "test123"  # Updated to match test_agency fixture
        }
    )
    assert response.status_code == 200
    return response.json()["access_token"]

