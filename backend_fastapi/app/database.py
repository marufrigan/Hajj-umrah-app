"""
Database configuration and session management
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Database URL from environment variable
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/hajj_umrah_db"
)

# Check if psycopg2 is available, if not use SQLite for testing
try:
    import psycopg2
    # Use PostgreSQL
    engine = create_engine(DATABASE_URL, echo=False, pool_pre_ping=True, pool_timeout=5)
except ImportError:
    # Fallback to SQLite for testing when psycopg2 is not available
    print("⚠️  psycopg2 not found, using SQLite for testing")
    DATABASE_URL = "sqlite:///./test.db"
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False, "timeout": 5},
        echo=False  # Disable SQL logging for performance
    )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

