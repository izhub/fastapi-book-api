from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# -----------------------------------------------------
# Configures the database connection and session.
# ----------------------------------------------------- 

# Database configuration
DATABASE_URL = "sqlite:///./books.db"

# Create the SQLAlchemy engine, connects SQLAlchemy to SQLite.
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Create a configured "Session" class
SessionLocal = sessionmaker(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create a base class for our models
Base = declarative_base()
