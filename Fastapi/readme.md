# FastAPI Theory & Notes

## What is FastAPI?
**FastAPI** is a modern, fast (high-performance) Python web framework for building APIs based on standard Python type hints.

- **Built on:**
  - **Starlette** — for the web parts (routing, middleware, WebSockets, async support).
  - **Pydantic** — for data validation, serialization, and automatic schema generation.
- **Key Features:**
  - High performance (on par with NodeJS and Go).
  - Automatic interactive API docs (`/docs` for Swagger UI and `/redoc` for ReDoc).
  - Fewer bugs thanks to Python type hints and runtime validation.
  - Native `async` / `await` support.

---

## Core Concepts

### 1. Creating an App
```python
from fastapi import FastAPI

app = FastAPI()
```

### 2. Path Operations (Routes)
HTTP methods are mapped using decorators on the `app` instance:
- `@app.get("/")` — Read data
- `@app.post("/users")` — Create data
- `@app.put("/users/{id}")` — Update/replace data
- `@app.patch("/users/{id}")` — Partially update data
- `@app.delete("/users/{id}")` — Delete data

> Each route handler function should have a **unique name** to avoid overwriting in the module namespace and to keep OpenAPI `operationId`s clean.

### 3. Request Body & Pydantic Schemas
Use a Pydantic `BaseModel` to define and validate incoming JSON payloads:
```python
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    email: str
    age: int = Field(gt=0)
```
If validation fails, FastAPI automatically returns **422 Unprocessable Entity** with detailed error messages.

### 4. Status Codes
Specify the HTTP status code directly on the decorator:
```python
@app.post("/status", status_code=201)
def create_user_with_status(user: UserCreate):
    return {"message": "User created", "user": user}
```
Common codes:
- `200 OK` — Standard successful response
- `201 Created` — Resource successfully created
- `204 No Content` — Success with no response body
- `400 Bad Request` — Invalid client request
- `404 Not Found` — Resource does not exist
- `422 Unprocessable Entity` — Validation error

### 5. Path & Query Parameters
- **Path parameter:** `/users/{user_id}` → `def get_user(user_id: int)`
- **Query parameter:** `/users?skip=0&limit=10` → `def list_users(skip: int = 0, limit: int = 10)`

### 6. Automatic Documentation
When the server is running, FastAPI exposes:
- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`
- **OpenAPI JSON:** `http://127.0.0.1:8000/openapi.json`

---

## Running This Project

From the `Fastapi` directory:

```powershell
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Start development server with auto-reload
uvicorn app.main:app --reload
```

Or using the FastAPI CLI:
```powershell
fastapi dev app/main.py
```

---

## Project Structure
```text
Fastapi/
├── app/
│   ├── main.py       # FastAPI app and route definitions
│   └── schemas.py    # Pydantic models for request/response validation
├── requirements.txt  # Python dependencies
└── readme.md         # FastAPI theory and notes
```
