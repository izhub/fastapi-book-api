from pydantic import BaseModel

# ----------------------------------------------------------------- 
# Defines the Pydantic models for request and response validation.
# -----------------------------------------------------------------

# Pydantic model for book creation
class BookCreate(BaseModel):
    title: str
    author: str

# The Book model for response, including the id field
class Book(BookCreate):
    id: int

    class Config:
        orm_mode = True # Enable ORM mode to work with SQLAlchemy models

# Pydantic model for book response
class BookResponse(BaseModel):
    id: int
    title: str
    author: str

    class Config:
        orm_mode = True
        
# Pydantic model for user creation
class UserCreate(BaseModel):
    username: str
    password: str
