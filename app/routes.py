from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from . import models
from . import database
from .schemas import schemas

router = APIRouter()

# Dependency to get the database session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CRUD operations for books
@router.post("/books")
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = models.Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@router.get("/books")
def get_books(db: Session = Depends(get_db)):
    return db.query(models.Book).all()


@router.put("/books/{book_id}")
def update_book(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    db_book.title = book.title
    db_book.author = book.author
    db.commit()
    return db_book


@router.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
    db.delete(db_book)
    db.commit()
    return {"message": "Book deleted"}
