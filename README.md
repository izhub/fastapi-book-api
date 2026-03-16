# FastAPI Book API

A simple RESTful API for managing books and users, built with FastAPI and SQLAlchemy. Includes authentication, CRUD operations for books, and automated tests.

## Features

- User registration and login (JWT-based authentication)
- **CRUD**: Add, list, and delete books.
- Input validation with Pydantic schemas
- SQLite database (configurable)
- Fully tested with pytest
- In-memory testing for clean, isolated test runs


## Getting Started
1. Clone the repository: `git clone https://github.com/izhub/fastapi-book-api.git`

2. Create a virtual environment
    ```
    python -m venv venv
    source venv/bin/activate      # Linux / macOS
    venv\Scripts\activate         # Windows
    ```
3. Install dependencies: `pip install -r requirements.txt`

## Running the API
1. Run server: `uvicorn app.main:app --reload`
2. API will be available at: `http://127.0.0.1:8000`
3. Swagger docs: `http://127.0.0.1:8000/docs`
4. Redoc docs: `http://127.0.0.1:8000/redoc`




## API Endpoints

**Users**

    Method	Endpoint	        Description
    ----------------------------------------
    POST	/register	        Register a new user
    POST	/login	            Login and get JWT token

**Books**

    Method	Endpoint	        Description
    -----------------------------------------
    POST	/books	            Create a new book
    GET	    /books	            List all books
    DELETE	/books/{book_id}	Delete a book by ID

Note: Deleting a non-existent book returns 404 Book not found.


## Testing
- using pytest for testing
- API tests: tests/test_api.py
- CRUD tests: tests/test_crud.py

- Run all tests: `pytest -v`

## Database
- Default database: SQLite (books.db)
- Tables are automatically created via SQLAlchemy Base.metadata.create_all()
- Models:

        User:
        - id
        - username (unique)
        - password (hashed)

        Book:
        - id
        - title
        - author

## Environment Variables

Optional .env file for configuration:

    SECRET_KEY=your_jwt_secret
    DATABASE_URL=sqlite:///./books.db

Update auth.py and database.py to use these variables for production.



## FastAPI Book API Architecture Diagram

          ┌─────────────────┐
          │  HTTP Request   │
          │ (POST /books,   │
          │  GET /books,    │
          │  DELETE /books) │
          └────────┬────────┘
                   │
                   ▼
          ┌─────────────────┐
          │   main.py       │
          │  FastAPI App    │
          │  (endpoints)    │
          └────────┬────────┘
                   │ calls
                   ▼
          ┌─────────────────┐
          │    crud.py      │
          │  Database Logic │
          │ (create/get/    │
          │  delete books & │
          │  users)         │
          └────────┬────────┘
                   │ uses
                   ▼
          ┌─────────────────┐
          │   models.py     │
          │ SQLAlchemy ORM  │
          │ (Book, User)    │
          └────────┬────────┘
                   │ defines
                   ▼
          ┌──────────────────┐
          │  database.py     │
          │ SQLAlchemy Engine│
          │ SessionLocal     │
          │ get_db()         │
          └────────┬─────────┘
                   │ session
                   ▼
          ┌─────────────────┐
          │   SQLite DB     │
          │  books.db       │
          │ (tables: books, │
          │  users)         │
          └─────────────────┘


          ┌─────────────────┐
          │   tests/        │
          │ test_crud.py    │
          │ test_api.py     │
          └────────┬────────┘
                   │ overrides
                   ▼
          ┌───────────────────┐
          │ In-memory SQLite  │
          │ sqlite:///:memory:│
          └───────────────────┘
        
        
### Flow Explanation

1. HTTP Request
    - A client sends a request (e.g., `POST /books`) to your FastAPI app.
2. main.py
    - The endpoint is triggered.
    - Depends on `get_db()` for a database session.
    - Calls the relevant CRUD function (`crud.create_book`, `crud.get_books`, etc.).
3. crud.py
    - Encapsulates database operations.
    - Keeps your endpoints clean and thin.
4. models.py
    - Defines Book and User tables using SQLAlchemy ORM.
    - CRUD functions map Python objects to DB tables.
5. database.py
    - Configures the SQLite engine and sessionmaker.
    - `get_db()` dependency ensures each request has a fresh DB session.
6. SQLite Database
    - Stores your actual data (`books.db`).
    - Tables created automatically by `Base.metadata.create_all(bind=engine)`.

### Testing Layer
          ┌─────────────────┐
          │   tests/        │
          │ test_crud.py    │
          │ test_api.py     │
          └────────┬────────┘
                   │ overrides
                   ▼
          ┌───────────────────┐
          │ In-memory SQLite  │
          │ sqlite:///:memory:│
          └───────────────────┘
- Tests use an **in-memory database** for isolation.
- `override_get_db()` ensures tests don’t touch `books.db`.
- Tests cover CRUD functions and API endpoints.

## Contributing

1. Fork the repository
2. Create a new branch: `git checkout -b feature/my-feature`
3. Make your changes
4. Run tests: `pytest -v`
5. Submit a pull request