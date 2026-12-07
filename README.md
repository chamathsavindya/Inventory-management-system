# Inventory API

A lightweight inventory management application built with **FastAPI**, **SQLAlchemy**, and **SQLite**, featuring a REST API for CRUD operations and a simple web frontend (`index.html`) for managing items.

## Features

- Create, read, update, and delete inventory items (`name`, `price`, `quantity`)
- Search/filter items by name via query parameter (`?search=`)
- Persistent storage using SQLite (`inventory.db`) by default, configurable via `DATABASE_URL`
- Built-in web UI served at `/`
- Interactive API documentation via FastAPI's Swagger UI (`/docs`) and ReDoc (`/redoc`)

## Tech Stack

- **Backend:** FastAPI, Uvicorn, Pydantic
- **Database:** SQLAlchemy ORM, SQLite
- **Frontend:** HTML, CSS, JavaScript (`index.html`)

## Project Structure

```text
.
├── app/
│   ├── data.py        # Sample/initial item data
│   ├── database.py    # SQLAlchemy engine, session, and Base configuration
│   ├── models.py      # SQLAlchemy ORM models
│   ├── routes.py      # /items API route definitions
│   ├── schemas.py     # Pydantic request and response schemas
│   └── utils.py       # Database CRUD helper functions
├── index.html         # Web UI for managing inventory items
├── main.py            # FastAPI app entrypoint and Uvicorn runner
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+

### Installation

Install the required dependencies:

```bash
pip install fastapi uvicorn sqlalchemy
```

### Configuration (Optional)

By default, the app uses a local SQLite database at `./inventory.db`. You can override this by setting the `DATABASE_URL` environment variable:

```bash
# Example (PowerShell)
$env:DATABASE_URL="sqlite:///./inventory.db"
```

### Running the Application

Start the server with:

```bash
python main.py
```

Or using `uvicorn` directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Once running, open your browser to:

- **Web UI:** http://localhost:8000/
- **Swagger Docs:** http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Serves the web frontend (`index.html`) |
| `GET` | `/items` | List all items (supports optional `?search=` query parameter) |
| `GET` | `/items/{item_id}` | Get a single item by ID |
| `POST` | `/items` | Create a new item |
| `PUT` | `/items/{item_id}` | Update an existing item by ID |
| `DELETE` | `/items/{item_id}` | Delete an item by ID |

### Example Request Body (`POST /items` & `PUT /items/{item_id}`)

```json
{
  "name": "Laptop",
  "price": 1200.0,
  "quantity": 5
}
```
