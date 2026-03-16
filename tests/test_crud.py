import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app import crud, models

# ------------------------------
# In-memory SQLite for CRUD tests
# ------------------------------
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Create tables once
Base.metadata.create_all(bind=engine)

# Fixture for database session
@pytest.fixture
def db():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()

# ------------------------------
# User CRUD tests
# ------------------------------

def test_create_and_get_user(db):
    user = crud.create_user(db, username="alice", password="123")
    assert user.id is not None
    assert user.username == "alice"

    fetched = crud.get_user(db, "alice")
    assert fetched is not None
    assert fetched.username == "alice"

def test_create_user_unique_constraint(db):
    crud.create_user(db, username="bob", password="123")
    import sqlalchemy.exc
    with pytest.raises(sqlalchemy.exc.IntegrityError):
        crud.create_user(db, username="bob", password="456")
    db.rollback()

# ------------------------------
# Book CRUD tests
# ------------------------------

def test_create_and_get_books(db):
    book1 = crud.create_book(db, title="1984", author="Orwell")
    book2 = crud.create_book(db, title="Brave New World", author="Huxley")

    books = crud.get_books(db)
    assert len(books) == 2
    titles = [b.title for b in books]
    assert "1984" in titles
    assert "Brave New World" in titles

def test_delete_book(db):
    book = crud.create_book(db, title="To Delete", author="Author")
    result = crud.delete_book(db, book.id)
    assert result is True

    # Ensure it’s gone
    books = crud.get_books(db)
    ids = [b.id for b in books]
    assert book.id not in ids

def test_delete_nonexistent_book(db):
    result = crud.delete_book(db, 9999)
    assert result is False