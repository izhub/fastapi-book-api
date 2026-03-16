from sqlalchemy import Column, Integer, String
from .database import Base

# ----------------------------------------------------- 
# Defines the SQLAlchemy ORM models for the database.
# ----------------------------------------------------- 

# Define the Book model
class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    author = Column(String)

# Define the User model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True)
    password = Column(String)
