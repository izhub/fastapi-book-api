from sqlalchemy.orm import Session
from app import models

def create_user(db: Session, username: str, password: str):
    user = models.User(username=username, password=password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def create_book(db: Session, title: str, author: str):
    book = models.Book(title=title, author=author)
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


def get_books(db: Session):
    return db.query(models.Book).all()


def delete_book(db: Session, book_id: int):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        return False  
    db.delete(book)
    db.commit()
    return True