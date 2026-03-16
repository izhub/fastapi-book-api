import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from app.main import app
from app import models, crud

# ------------------------------
# In-memory SQLite for testing
# ------------------------------
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# Create a single connection for the in-memory database
connection = engine.connect()

# Create tables in the in-memory database
Base.metadata.create_all(bind=connection)

# Bind the sessionmaker to the connection
TestingSessionLocal = sessionmaker(bind=connection, autocommit=False, autoflush=False)

# ------------------------------
# Override get_db dependency
# ------------------------------
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

# ------------------------------
# TestClient
# ------------------------------
client = TestClient(app)

# ------------------------------
# Helper function to create a user
# ------------------------------
def create_test_user(username="testuser", password="password123"):
    db = next(override_get_db())
    return crud.create_user(db, username, password)

# ------------------------------
# Tests
# ------------------------------

def test_register_and_login():
    # Register
    response = client.post("/register", json={"username": "alice", "password": "123"})
    assert response.status_code == 200
    assert response.json()["username"] == "alice"

    # Login
    response = client.post("/login", data={"username": "alice", "password": "123"})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_create_and_list_books():
    # Add books
    client.post("/books", json={"title": "1984", "author": "George Orwell"})
    client.post("/books", json={"title": "Brave New World", "author": "Aldous Huxley"})

    # List books
    response = client.get("/books")
    assert response.status_code == 200
    books = response.json()
    assert len(books) == 2
    titles = [book["title"] for book in books]
    assert "1984" in titles
    assert "Brave New World" in titles

def test_delete_book():
    # Create book
    response = client.post("/books", json={"title": "To Delete", "author": "Author"})
    book_id = response.json()["id"]

    # Delete book
    response = client.delete(f"/books/{book_id}")
    assert response.status_code == 200
    assert response.json() == {"message": "Book deleted"}

    # Ensure it’s deleted
    response = client.get("/books")
    books = response.json()
    for book in books:
        assert book["id"] != book_id

def test_delete_nonexistent_book():
    # Try deleting a book that doesn’t exist
    response = client.delete("/books/9999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Book not found"}