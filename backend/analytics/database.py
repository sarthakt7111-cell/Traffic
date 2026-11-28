"""
Crossroads AI - Database Configuration & Session Management
SQLAlchemy SQLite Engine for persistent traffic records, signal decisions,
emergency events, and simulation logs.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Database path: stored in backend/traffic.db
BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BACKEND_DIR, "traffic.db")
DATABASE_URL = f"sqlite:///{DB_PATH}"

# SQLite configuration with check_same_thread=False for FastAPI concurrency
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """FastAPI dependency for database sessions with safe auto-close."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initializes and creates all database tables if they do not exist."""
    import analytics.models  # Ensure models are registered with Base metadata
    Base.metadata.create_all(bind=engine)
    return DB_PATH
