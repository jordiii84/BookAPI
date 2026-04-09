# FastAPI Exercise - Book Management API

Build a simple book management API using FastAPI. Implement the 3 endpoints below from scratch.

## Your Challenge

You need to implement **3 endpoints** for a book management system:


### 1. POST `/books` - Create a new book
**Request:** POST http://localhost:8000/books
```json
{
  "title": "Brave New World",
  "author": "Aldous Huxley",
  "published_year": 1932,
  "available": true
}
```

### 2. GET `/books` - List all books
**Request:** GET http://localhost:8000/books

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "1984",
    "author": "George Orwell",
    "published_year": 1949,
    "available": true
  }
]
```

**Response (201 Created):**
```json
{
  "id": 2,
  "title": "Brave New World",
  "author": "Aldous Huxley",
  "published_year": 1932,
  "available": true
}
```

### 3. GET `/books/{book_id}` - Get a specific book
**Request:** GET http://localhost:8000/books/1

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "1984",
  "author": "George Orwell",
  "published_year": 1949,
  "available": true
}
```

**Error Response (404 Not Found):**
```json
{
  "detail": "Book with id 1 not found"
}
```

## What You Need to Implement

1. **Create a Pydantic model** for `Book` with fields: `id`, `title`, `author`, `published_year`, `available`
2. **Create a mock database** (Python dictionary) to store books
3. **Implement all 3 endpoints** with proper HTTP status codes and error handling

## Getting Started

### 1. Setup Environment

```powershell
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install fastapi uvicorn pydantic
```

### 3. Run the Server

```bash
python main.py
```

Visit http://localhost:8000/docs to test your endpoints interactively.

## Requirements

- Use Pydantic for request/response validation
- Use proper HTTP status codes (200, 201, 404)
- Return meaningful error messages
- Store data in a Python dictionary (mock database)
- Auto-increment book IDs when creating new books

## Testing Your API

Use the interactive documentation at http://localhost:8000/docs to:
1. Test GET /books (should return empty list initially)
2. Create a book with POST /books
3. Retrieve the book with GET /books/{id}
4. Try getting a non-existent book (should return 404)

## Tips

- Start by defining the Pydantic model
- Then create mock database variables
- Implement endpoints one at a time
- Use the Swagger UI (/docs) to test as you build

## Expected Time

This exercise should take 30-45 minutes depending on your FastAPI experience.

Good luck! 🚀
